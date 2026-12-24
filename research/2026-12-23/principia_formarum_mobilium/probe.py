"""Native moving-frame higher differential action and invariant-rail receipts."""
from collections import defaultdict
from fractions import Fraction as Q
from math import comb, prod
from pathlib import Path
import importlib.util
import json

path=Path(__file__).resolve().parents[1]/'principia_bernoulli_jet/probe.py'
spec=importlib.util.spec_from_file_location('mobile_jet',path)
J=importlib.util.module_from_spec(spec);spec.loader.exec_module(J)
X,V,B,E,U=J.X,J.V,J.B,J.E,J.U
SIXTH=Q(1,6)

def moment(m,d):
    """Mean |z-1|^(2d) on m-th roots, exact binomial alias sum."""
    if m<1 or d<1:raise ValueError('positive order/rank')
    return sum((-1)**(d+i)*comb(2*d,i) for i in range(2*d+1) if (i-d)%m==0)

def moment_oracle(m,d):
    c=[(-1)**(d-i)*comb(d,i) for i in range(d+1)]
    return sum(a*b for i,a in enumerate(c) for j,b in enumerate(c) if (i-j)%m==0)

def real_moment(values,d):
    L=len(values);c=[(-1)**(d-i)*comb(d,i) for i in range(d+1)]
    return sum((sum((a*values[(t+v*i)%L] for i,a in enumerate(c)),Q())**2
                for t in range(L) for v in range(L)),Q())/L**2

def real_layers(values,p):
    L=len(values);lam=E.vp(L,p)
    if p**lam!=L:raise ValueError('prime power grid')
    energies=[]
    for j in range(lam+1):
        q=p**j
        energies.append(sum((B.mean(values[i::q])**2 for i in range(q)),Q())/q)
    return [energies[0]]+[energies[j]-energies[j-1] for j in range(1,len(energies))]

def invert(p,lam,total,moments):
    nonzero=Q(moments[1],2);out=[total-nonzero]
    for j in range(1,lam+1):
        d=p**j;c=comb(2*d,d)
        rhs=c*nonzero-moments[d]-sum((c-moment(p**i,d))*out[i] for i in range(1,j))
        diag=c-moment(p**j,d)
        assert diag==2 # odd prime; for p=2 sign differs
        out.append(rhs/diag)
    assert sum(out,Q())==total
    return out

def tomography(p,lam):
    vals=[Q((i*i+7*i+3)%19,19) for i in range(p**lam)]
    layers=real_layers(vals,p)
    ds=[1]+[p**j for j in range(1,lam+1)]
    moments={d:real_moment(vals,d) for d in ds}
    out=invert(p,lam,B.mean([v*v for v in vals]),moments)
    assert out==layers
    for d in ds:assert moments[d]==sum((layers[j]*moment(p**j,d) for j in range(lam+1)),Q())
    # An additive invariant is invisible at every positive differential order.
    assert real_moment([v+Q(7,5) for v in vals],3)==real_moment(vals,3)
    return dict(p=p,lam=lam,layers=[str(v) for v in layers],
                moments={str(d):str(v) for d,v in moments.items()})

def band_energy(z,coords,p,axis,a,j):
    return J.mean_cond([p**a*y for y in z],J.label_keys(coords,axis,p,j),
                       lambda vals:J.primitive(vals,p))/p**(2*a)

def group_gram(z,coords,p,axis,a,j):
    """Gram entries for projected fields on each cyclic p-subfiber."""
    by=defaultdict(lambda:defaultdict(list))
    q=p**(j-1)
    for y,x in zip(z,coords):
        other=tuple(v for i,v in enumerate(x) if i!=axis)
        label=x[axis]%(q*p)
        by[other+(label%q,)][label//q].append(p**a*y)
    matrices=[]
    for digit in by.values():
        assert set(digit)==set(range(p))
        assert len({len(v) for v in digit.values()})==1
        M=[[None]*p for _ in range(p)]
        for i in range(p):
            for l in range(i,p):
                v=sum((B.B2(x-y)-B.B2(p*(x-y))/p**2
                       for x in digit[i] for y in digit[l]),Q())/(
                           len(digit[i])*len(digit[l])*p**(2*a))
                M[i][l]=M[l][i]=v
        matrices.append(M)
    return matrices

def differential_gram(matrices,p,d):
    """Independent signed binomial Gram evaluation of repeated same-shift differences."""
    out=Q()
    for G in matrices:
        for v in range(p):
            for x in range(p):
                c=[0]*p
                for i in range(d+1):c[(x+v*i)%p]+=(-1)**(d-i)*comb(d,i)
                out+=sum((a*b*G[i][j] for i,a in enumerate(c) for j,b in enumerate(c)),Q())
    return out/(len(matrices)*p*p)

def ledger(z,r,coords,axis,p,A,m,errors,orders):
    inherited=J.axis_ledger(z,r,coords,axis,p,A,m,errors)
    avg=B.mean(errors)
    bands=[];matched=first=jet_sum=err_sum=Q()
    for a in range(A):
        b=A-a
        vals=[band_energy(z,coords,p,axis,a,j) for j in range(b+1)]
        cap=SIXTH*(1-Q(1,p*p))/p**(2*a)
        eps=2*(1+Q(1,p))*avg/p**a
        bound=Q(inherited['jets'][a]['jet'])
        assert vals[0]==Q(inherited['jets'][a]['matched'])
        assert 0<=vals[0]<=vals[b-1]<=bound<=cap
        assert all(0<=x<=y<=cap for x,y in zip(vals,vals[1:]))
        actions=[]
        # All descended levels, not only convenient snapshots.
        for j in range(1,b):
            G=group_gram(z,coords,p,axis,a,j)
            readings=[]
            for d in orders:
                raw=differential_gram(G,p,d)
                lam=moment(p,d)
                assert lam>0 and raw/lam==vals[j]-vals[j-1]
                readings.append(dict(d=d,normalization=lam,raw=str(raw),normalized=str(raw/lam)))
            actions.append(dict(j=j,readings=readings))
        first+=vals[b-1];matched+=vals[0];jet_sum+=bound;err_sum+=eps
        bands.append(dict(a=a,b=b,energies=[str(v) for v in vals],jet=str(bound),
                          first_interval=V.outward((max(Q(),vals[b-1]-eps),min(cap,vals[b-1]+eps))),
                          matched_interval=V.outward((max(Q(),vals[0]-eps),min(cap,vals[0]+eps))),
                          actions=actions))
    cap=SIXTH/p**(2*A)-SIXTH/m**2
    assert cap>=0 and matched<=first<=jet_sum
    assert Q(inherited['target'])<=matched+cap
    return dict(p=p,A=A,m=m,bands=bands,matched=str(matched),first_descent=str(first),
                selected_jet=str(jet_sum),axis_target=inherited['target'],
                previous_bound=inherited['new_upper'],coarse_bound=inherited['old_upper'],
                other_axis_cap=str(cap),selected_bound=str(min(X.cap(m),cap+jet_sum+2*err_sum)),
                first_bound=str(min(X.cap(m),cap+first+err_sum)),
                matched_bound=str(min(X.cap(m),cap+matched+err_sum)),
                first_interval=V.outward((max(Q(),first-err_sum),min(SIXTH,first+err_sum))),
                axis_target_interval=inherited['target_interval'])

def native(fresh,offset,lags,axis):
    c=V.parameters([],fresh,max(lags)+1)
    M,L,D=(c[k] for k in ('M','L','D'));n0=c['b']+offset
    ticks=[n0+M*t for t in range(L)];coords=J.normalize(c,ticks)
    raw={}
    def endpoint(n):
        if n not in raw:raw[n]=E.floor_phase(n)
        f,e=raw[n];return Q(f,E.C.SCALE),e
    rows=[];p=c['atoms'][axis]['p']
    for d in lags:
        k=M*d;m=D//__import__('math').gcd(D,d);A=E.vp(m,p)
        z=[];rr=[];es=[]
        for n in ticks:
            a,ae=endpoint(n);b,be=endpoint(n+k)
            y=b-a;w=V.vacuum(c,n+k)-V.vacuum(c,n)
            z.append(y);rr.append(y-w);es.append(ae+be)
        out=ledger(z,rr,coords,axis,p,A,m,es,[1,2,p])
        out.update(d=d,k=k);rows.append(out)
    return dict(parameters=c,axis=axis,start=n0,scale=10**12,rows=rows,
                raw_n_floor_error=[[n,f,str(e)] for n,(f,e) in sorted(raw.items())])

def controls():
    p=3;A=3;m=p**A
    coords=[(i,0) for i in range(m)];w=[Q(i,m) for i in range(m)];zero=[Q()]*m
    cases={}
    # Higher moving-character overlap: co-rotation has selected jet but
    # demodulated field at full conductor; counter-rotation is invariant.
    for name,r in [('constant',zero),('counterrotation',[-x for x in w]),('co-rotation',w),
                   ('descends_one',[(p-1)*x for x in w])]:
        z=[x+y for x,y in zip(w,r)]
        cases[name]=ledger(z,r,coords,0,p,A,m,zero,[1,2,p])
    assert Q(cases['co-rotation']['first_descent'])==0
    assert Q(cases['co-rotation']['selected_jet'])>0
    assert Q(cases['counterrotation']['matched'])==Q(cases['counterrotation']['first_descent'])
    assert Q(cases['counterrotation']['matched'])>0
    assert Q(cases['descends_one']['first_descent'])>Q(cases['descends_one']['matched'])
    return cases

def run():
    E.C.calibrate()
    aliases=[]
    for p in (3,5,7):
        for d in (1,2,p-1,p,p+1,2*p):
            m=moment(p,d);assert m==moment_oracle(p,d)
            aliases.append(dict(p=p,d=d,moment=m,binomial=comb(2*d,d)))
    return dict(scope='native covariant invariant rail, conductor descent and higher differential ledger; no pi normality proof',
                aliases=aliases,tomography=[tomography(3,2),tomography(5,2)],controls=controls(),
                native=[native([(3,5),(5,2)],5,[1,3],0),
                        native([(3,2),(5,4)],13,[1,5],1)])

if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
