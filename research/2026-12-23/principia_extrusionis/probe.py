"""Native four-corner extrusions, two-period sieve, and transverse path action.
Only literal marked BBP input; all finite Green receipts rational/outward.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd
from pathlib import Path
from itertools import product
import importlib.util
import json

path=Path(__file__).resolve().parents[1]/'principia_vacui_cofinalis/probe.py'
spec=importlib.util.spec_from_file_location('ext_vac',path)
V=importlib.util.module_from_spec(spec);spec.loader.exec_module(V)
B,E,U=V.B,V.E,V.U
SIXTH=Q(1,6)

def signed_force_path(n,l):
    if n<0 or l<0:raise ValueError('nonnegative chronology')
    return sum((16**(l-u)*U.native_force(n+u) for u in range(1,l+1)),Q())

@lru_cache(None)
def X(n):
    return U.direct_prefix(n,n)

def shell_return(p,s):
    return U.order16(p)*p**(2*s)

def killed(p,s,k,l):
    if p=='Z':return True
    if p==2:return k%16==0 or l%16==0
    T=shell_return(p,s)
    return k%T==0 or l%T==0

def cell(n,k,l):
    """All lane/prime/Z real-lift marks; independent direct four-corner oracle."""
    if n<2 or k<0 or l<0 or k%16 or l%16:
        raise ValueError('post-seed stride multiples of sixteen')
    ends=[(n,1),(n+k,-1),(n+l,-1),(n+k+l,1)]
    marks=defaultdict(Q)
    for j in range(1,n+k+l+1):
        w=sum(sign*16**(t-j) for t,sign in ends if t>=j)
        for label,a in U.tick_atoms(j):marks[label]+=w*a
    real=sum(marks.values(),Q())
    direct=sum((sign*X(t) for t,sign in ends),Q())
    assert real==direct
    # Independent chronological integral transport; signs NOT discarded.
    path=(16**l-1)*(X(n+k)-X(n))+signed_force_path(n+k,l)-signed_force_path(n,l)
    assert path==direct
    shells=defaultdict(Q)
    for (lane,p,s),a in marks.items():shells[p,s]+=a
    removed=[];active=[]
    for (p,s),a in sorted(shells.items(),key=lambda z:(str(z[0][0]),z[0][1])):
        a=a%1
        if killed(p,s,k,l):
            assert a==0
            removed.append([p,s])
        else:active.append([p,s,str(a)])
    assert (sum((Q(a) for p,s,a in active),Q())-direct)%1==0
    return dict(n=n,k=k,l=l,marked_lanes=len(marks),removed_shells=removed,
                active_shells=active,active_nonzero=sum(Q(a)!=0 for p,s,a in active),
                forward_cell_mod1=str(direct%1),
                tail_bound=str(U.native_remainder_bound(n,n)))

def survival(L,u):
    """Ordered pair proportion not eliminated by the second return."""
    if L<1 or u<1:raise ValueError('positive parameters')
    q,r=divmod(L,u)
    return 1-Q(u*q*q+2*r*q+r,L*L)

def kernel(x,m):
    return B.B2(x)-B.B2(m*x)/m**2

def cap(m):
    if m<1:raise ValueError('positive modulus')
    return SIXTH*(1-Q(1,m*m))

def fiber_energy(phases,indices,m):
    vals=[phases[t] for t in indices]
    return B.green(vals)-B.green([m*y for y in vals])/m**2

def path_action(phases,coords,axes,m):
    """Uniform subgroup translations: fiber Green norm and independent path oracle."""
    L=len(phases)
    if not L or len(coords)!=L or len(set(coords))!=L:raise ValueError('complete labels needed')
    dims=[len(set(x[a] for x in coords)) for a in range(len(coords[0]))]
    if len(coords)!=__import__('math').prod(dims):raise ValueError('incomplete product')
    if any(not 0<=a<len(dims) for a in axes):raise ValueError('invalid axis')
    groups=defaultdict(list)
    for t,x in enumerate(coords):
        groups[tuple(z for a,z in enumerate(x) if a not in axes)].append(t)
    T=sum((Q(len(ix),L)*fiber_energy(phases,ix,m) for ix in groups.values()),Q())
    # Independent all-pairs kernel calculation; weights on actual complete fibers.
    direct=sum((sum((kernel(phases[i]-phases[j],m) for i in ix for j in ix),Q())/
                 (len(ix)*L) for ix in groups.values()),Q())
    assert T==direct and 0<=T<=cap(m)
    return cap(m)-T

def ledger(phases,coords,m):
    C=cap(m)
    a=path_action(phases,coords,{0},m)
    b=path_action(phases,coords,{1},m)
    joint=path_action(phases,coords,{0,1},m)
    null=path_action(phases,coords,set(),m)
    mixed=a+b-joint
    assert null==0 and max(a,b)<=joint<=C and 0<=mixed<=min(a,b)
    return dict(cap=C,A3=a,A5=b,A35=joint,mixed=mixed,
                transverse=C-joint,upper_after3=C-a,upper_after5=C-b)

def intervals(vals,err,m):
    # On circle G_m has Lipschitz constant <=1+1/m.
    eps=2*(1+Q(1,m))*B.mean(err)
    C=cap(m)
    out={}
    for name,value in vals.items():
        e=0 if name=='cap' else (3*eps if name=='mixed' else eps)
        out[name]=V.outward((max(Q(),value-e),min(C,value+e)))
    return out

def native(fresh,offset,lags):
    c=V.parameters([],fresh,max(lags)+1)
    n0=c['b']+offset;M,L,D=(c[k] for k in ('M','L','D'))
    raw={}
    def endpoint(n):
        if n not in raw:raw[n]=E.floor_phase(n)
        z,e=raw[n];return Q(z,E.C.SCALE),e
    rows=[]
    for d in lags:
        m=D//gcd(D,d);k=M*d
        ticks=[n0+M*t for t in range(L)]
        coords=[V.coord(c,n) for n in ticks]
        z=[];err=[];w=[]
        for n in ticks:
            y,e=endpoint(n);yy,ee=endpoint(n+k)
            z.append(yy-y);err.append(ee+e)
            w.append((V.vacuum(c,n+k)-V.vacuum(c,n))%1)
        assert len(set(w))==m
        values=ledger(z,coords,m)
        assert values['transverse']==B.green(z)-B.green([m*y for y in z])/m**2
        # Cross-check exact Green and signed action using the inherited receipt.
        budget=B.budget(z,err,m)
        ib=intervals(values,err,m)
        assert ib['transverse'][0]<=V.outward(budget['transverse'])[1]
        assert V.outward(budget['transverse'])[0]<=ib['transverse'][1]
        rows.append(dict(d=d,k=k,m=m,intervals=ib,center={key:str(v) for key,v in values.items()}))
    return dict(parameters=c,start=n0,scale=10**12,pairs=rows,
                raw_n_floor_error=[[n,z,str(e)] for n,(z,e) in sorted(raw.items())])

def controls():
    coords=list(product(range(3),range(5)));m=15
    w=[Q(a,3)+Q(b,5) for a,b in coords]
    pure=ledger(w,coords,m)
    coherent=ledger([Q()]*len(w),coords,m)
    # Nonzero mixed action: both axes individually destroy the same structure.
    assert pure['transverse']==0 and pure['mixed']>0
    assert coherent['A35']==0 and coherent['transverse']==cap(m)
    assert ledger(w,coords,1)['A35']==0
    return {key:{k:str(v) for k,v in val.items()} for key,val in
            [('uniform_grid',pure),('coherent_counterrotation',coherent)]}

def run():
    E.C.calibrate()
    audits=[cell(*x) for x in [(37,16,32),(49,144,16),(34,144,288),(7,16,16),(19,16,0)]]
    # Actual count of surviving ordered pairs, independently enumerated.
    for L in (1,7,45):
        for u in (1,2,3,7,50):
            assert survival(L,u)==Q(sum((t-s)%u!=0 for t in range(L) for s in range(L)),L*L)
    return dict(scope='native source path localization and exact path-action ledger; no normality proof',
                audits=audits,controls=controls(),
                native=[native([(3,3),(5,2)],2,[1,2,3]),
                        native([(3,2),(5,3)],9,[1,2,5])])
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
