"""Prime depth Green innovation and analytic source jet receipts.
Rational exact norms on actual marked CRT grids, no pi digit oracle.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import factorial, gcd, prod
from pathlib import Path
import importlib.util
import json

path=Path(__file__).resolve().parents[1]/'principia_extrusionis/probe.py'
spec=importlib.util.spec_from_file_location('jet_ext',path)
X=importlib.util.module_from_spec(spec);spec.loader.exec_module(X)
V,B,E,U=X.V,X.B,X.E,X.U
SIXTH=Q(1,6)

def beta(n,d):
    return Q(factorial(d+1),prod(8*n+j for j in range(1,d+3)))

def analytic_bounds(n,sides):
    if n<0 or any(k<1 for k in sides):raise ValueError('positive sides')
    d=len(sides);ms=[8*k for k in sides]
    upper=Q(prod(ms),16)*beta(n,d)
    C=4+sum((Q(m-1,2) for m in ms),Q())
    rel=C*Q(d+2,8*n+d+3)
    return max(Q(),upper*(1-rel)),min(U.native_remainder_bound(n,n),upper)

def mul(x,y):
    z=[Q() for _ in range(len(x)+len(y)-1)]
    for i,a in enumerate(x):
        for j,b in enumerate(y):z[i+j]+=a*b
    return z

def analytic_oracle(n,sides,J=80):
    """Independent exact polynomial geometric integration of 1/D(t).
    D(t)=(2-t²)(2-2t+t²), 1<=D<=4. Truncation positive."""
    if n<0 or J<1 or any(k<1 for k in sides):raise ValueError('invalid jet')
    D=mul([Q(2),0,-1],[Q(2),-2,1])
    r=[-x/4 for x in D];r[0]+=1
    P=[Q(1),-1]
    for k in sides:P=mul(P,[Q(1)]+[Q() for _ in range(8*k-1)]+[Q(-1)])
    # Direct polynomial moment recurrence, retaining signed coefficients.
    term=P;low=Q()
    for _ in range(J):
        low+=sum((a/Q(8*n+i+1) for i,a in enumerate(term)),Q())/64
        term=mul(term,r)
    # Nonnegative product in P; integral error <= (3/4)^J integral P /16.
    err=Q(3,4)**J*sum((a/Q(8*n+i+1) for i,a in enumerate(P)),Q())/16
    return low,low+err

def analytic_case(n,sides):
    lo,hi=analytic_bounds(n,sides)
    a,b=analytic_oracle(n,sides)
    assert lo<=a<=b<=hi
    return dict(n=n,sides=list(sides),bound=[str(lo),str(hi)],oracle=[str(a),str(b)])

def primitive(phases,p):
    return B.green(phases)-B.green([p*y for y in phases])/p**2

def mean_cond(phases,keys,fn):
    groups=defaultdict(list)
    for y,key in zip(phases,keys):groups[key].append(y)
    assert len(phases)==len(keys) and phases
    return sum((Q(len(group),len(phases))*fn(group) for group in groups.values()),Q())

def label_keys(coords,axis,p,j):
    return [tuple(z for i,z in enumerate(x) if i!=axis)+(x[axis]%(p**j),) for x in coords]

def axis_ledger(z,residual,coords,axis,p,A,m,errors):
    """Depth-resolved exact center budgets plus certified native interval accounting."""
    if A<0 or len(z)!=len(coords) or not z:raise ValueError('invalid chart')
    assert len(set(coords))==len(coords)
    dims=[len(set(x[i] for x in coords)) for i in range(len(coords[0]))]
    assert prod(dims)==len(coords) and dims[axis]%p**A==0
    base=label_keys(coords,axis,p,0)
    jets=[];jet_sum=matched_sum=err_sum=Q()
    avg=B.mean(errors)
    for a in range(A):
        b=A-a
        rp=[p**a*x for x in residual];zp=[p**a*x for x in z]
        fn=lambda values:primitive(values,p)
        prev=mean_cond(rp,label_keys(coords,axis,p,b-1),fn)
        curr=mean_cond(rp,label_keys(coords,axis,p,b),fn)
        power=Q(1,p**(2*a))
        dep=power*(curr-prev)
        mat=power*mean_cond(zp,base,fn)
        assert 0<=mat<=dep
        eps=2*(1+Q(1,p))*avg/p**a
        cap=SIXTH*(1-Q(1,p*p))*power
        # Difference of two primitive conditional energies.
        jets.append(dict(valuation=a,depth=b,matched=str(mat),jet=str(dep),
                         matched_interval=V.outward((max(Q(),mat-eps),min(cap,mat+eps))),
                         jet_interval=V.outward((max(Q(),dep-2*eps),min(cap,dep+2*eps)))))
        jet_sum+=dep;matched_sum+=mat;err_sum+=2*eps
    folded_cap=SIXTH/p**(2*A)
    target=mean_cond(z,base,lambda x:B.green(x)-B.green([m*y for y in x])/m**2)
    # Other-axis transverse modes may survive this selected prime's fold.
    assert matched_sum<=target<=matched_sum+folded_cap
    old=SIXTH-mean_cond(residual,base,B.green)
    assert 0<=jet_sum<=old
    assert target<=jet_sum+folded_cap
    target_err=2*(1+Q(1,m))*avg
    return dict(p=p,A=A,m=m,jets=jets,matched_sum=str(matched_sum),jet_sum=str(jet_sum),
                old_cost=str(old),target=str(target),folded_cap=str(folded_cap),
                new_upper=str(min(SIXTH,folded_cap+jet_sum+err_sum)),
                old_upper=str(min(SIXTH,folded_cap+old+2*avg)),
                target_interval=V.outward((max(Q(),target-target_err),min(X.cap(m),target+target_err))),
                jet_sum_interval=V.outward((max(Q(),jet_sum-err_sum),min(SIXTH,jet_sum+err_sum))))

def normalize(c,ticks):
    raw=[V.coord(c,n) for n in ticks]
    offsets=[raw[0][i]%a['g'] for i,a in enumerate(c['atoms'])]
    coords=[tuple((x-off)//a['g'] for x,off,a in zip(row,offsets,c['atoms'])) for row in raw]
    assert len(set(coords))==c['L']
    for axis,a in enumerate(c['atoms']):
        p=a['p'];depth=E.vp(a['L'],p)
        for j in range(depth+1):
            # Equivalent partition, independent of initial unit: chronological t mod p^j.
            f={};rev={}
            for t,row in enumerate(coords):
                x=row[axis]%p**j;y=t%p**j
                assert f.setdefault(x,y)==y and rev.setdefault(y,x)==x
    return coords

def native(fresh,offset,lags,axis):
    c=V.parameters([],fresh,max(lags)+1)
    M,L,D=(c[k] for k in ('M','L','D'));n0=c['b']+offset
    ticks=[n0+M*t for t in range(L)];coords=normalize(c,ticks)
    raw={}
    def endpoint(n):
        if n not in raw:raw[n]=E.floor_phase(n)
        f,e=raw[n];return Q(f,E.C.SCALE),e
    rows=[]
    p=c['atoms'][axis]['p']
    for d in lags:
        k=M*d;m=D//gcd(D,d);A=E.vp(m,p)
        z=[];rr=[];es=[]
        for n in ticks:
            a,ae=endpoint(n);b,be=endpoint(n+k)
            lag=b-a;vac=V.vacuum(c,n+k)-V.vacuum(c,n)
            z.append(lag);rr.append(lag-vac);es.append(ae+be)
        out=axis_ledger(z,rr,coords,axis,p,A,m,es)
        out['d']=d;out['k']=k;rows.append(out)
    return dict(parameters=c,axis=axis,start=n0,scale=10**12,rows=rows,
                raw_n_floor_error=[[n,f,str(e)] for n,(f,e) in sorted(raw.items())])

def jet_controls():
    p=3;A=3;m=p**A
    coords=list(product(range(m),range(5)))
    w=[Q(a,m) for a,b in coords];zero=[Q()]*len(w)
    out={}
    for name,rr in [('constant',zero),('lower_depth',[p*x for x in w]),
                    ('counterrotation',[-x for x in w]),('reinforcement',w)]:
        z=[x+y for x,y in zip(w,rr)]
        out[name]=axis_ledger(z,rr,coords,0,p,A,m,zero)
    assert Q(out['lower_depth']['jet_sum'])==0
    assert Q(out['lower_depth']['old_cost'])>0
    assert Q(out['counterrotation']['jet_sum'])==Q(out['counterrotation']['matched_sum'])
    assert Q(out['reinforcement']['jet_sum'])>0 and Q(out['reinforcement']['matched_sum'])==0
    return out

def primitive_return(L,p,j,u):
    """Survival fraction of the second return conditional on a native step jet."""
    from math import lcm
    if L<1 or p<2 or j<0 or L%(p**(j+1)) or u<1:raise ValueError('jet range')
    # Divisibility occupancy on the integer representatives of the fiber.
    mass=Q(1,p**j)-Q(1,p**(j+1))
    killed=X.survival(L,lcm(u,p**(j+1)))-X.survival(L,lcm(u,p**j))
    assert 0<=killed<=mass
    return 1-killed/mass

def run():
    E.C.calibrate()
    # Independent exact polynomial integration, not fitted asymptotic values.
    a=[analytic_case(n,sides) for n,sides in [(1,()),(13,(1,)),(37,(1,2)),(81,(1,2,1)),(243,(2,3)),(625,(1,))]]
    for p,L in [(3,27),(5,25)]:
        for j in range(E.vp(L,p)):
            for u in [1,p,p**2,2,7,2*p]:
                pairs=[abs(t-s) for t in range(L) for s in range(L)
                       if t!=s and E.vp(abs(t-s),p)==j]
                assert primitive_return(L,p,j,u)==Q(sum(x%u!=0 for x in pairs),len(pairs))
    return dict(scope='native prime-depth selected Green jets and controlled analytic jets; no normality proof',
                analytic=a,controls=jet_controls(),
                native=[native([(3,4),(5,2)],3,[1,3],0),
                        native([(3,2),(5,4)],11,[1,5],1)])

if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
