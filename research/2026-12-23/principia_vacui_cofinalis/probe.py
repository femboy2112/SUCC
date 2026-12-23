"""Cofinal native chart coverage and full-spectrum finite receipts."""
from fractions import Fraction as Q
from math import gcd, lcm, prod
from collections import Counter
from pathlib import Path
import importlib.util
import json

path=Path(__file__).resolve().parents[1]/'principia_bernoulli_euler/probe.py'
spec=importlib.util.spec_from_file_location('vac_bern',path)
B=importlib.util.module_from_spec(spec);spec.loader.exec_module(B)
E,U=B.E,B.E.U
SIXTH=Q(1,6)

def parameters(bank,fresh,K):
    if K<2: raise ValueError('K>=2')
    if not fresh or len(set(p for p,s in fresh))!=len(fresh) or set(bank)&set(fresh):
        raise ValueError('distinct fresh axes')
    M=lcm(U.cohort_bank(bank),*(U.order16(p) for p,s in fresh))
    atoms=[E.atom(p,s) for p,s in fresh]
    for atom in atoms:
        p,s=atom['p'],atom['s']
        a=E.lag_valuation(p,M)
        atom.update(a=a,g=p**min(a,s),L=p**max(0,s-a),
                    D=p**max(0,s-2*a))
        assert pow(16,M*atom['L'],atom['q'])==1
        if atom['L']>1:
            assert pow(16,M*(atom['L']//p),atom['q'])!=1
    return dict(bank=[list(x) for x in bank],atoms=atoms,M=M,
                L=prod(a['L'] for a in atoms),D=prod(a['D'] for a in atoms),
                b=max(a['tick'] for a in atoms),K=K)

def cofinal(r,previous=0):
    if r<1:raise ValueError('depth starts at one')
    primes=[p for p in range(3,2*r+4,2) if list(U.powers(p))==[(p,1,p)]]
    bank=[(p,s) for p in primes for s in range(1,r+1)]
    M=lcm(U.cohort_bank(bank),U.order16(3),U.order16(5))
    fresh=[(p,2*E.lag_valuation(p,M)+r) for p in (3,5)]
    c=parameters(bank,fresh,r+1)
    assert c['M']==M and c['D']==15**r and c['L']>=c['D']
    c['r']=r
    c['H']=max(previous+1,r*r*(c['b']+c['M']*c['L']))
    return c

def coverage(c,N):
    """First N ticks 0..N-1. Each full block is M disjoint stride-M cohorts."""
    b,M,L=(c[k] for k in ('b','M','L'))
    if N<b: raise ValueError('horizon before birth')
    blocks=(N-b)//(M*L)
    covered=blocks*M*L
    assert N-covered<b+M*L
    return dict(N=N,blocks=blocks,cohorts=blocks*M,covered=covered,
                uncovered=N-covered,delta=str(Q(N-covered,N)))

def starts(c,N):
    n=coverage(c,N)['blocks']
    return (c['b']+j*c['M']*c['L']+a for j in range(n) for a in range(c['M']))

def coord(c,n):
    return tuple(atom['numerator']*pow(16,n-atom['tick'],atom['q'])%atom['q']
                 for atom in c['atoms'])

def vacuum(c,n):
    return sum((Q(x,a['q']) for x,a in zip(coord(c,n),c['atoms'])),Q())

def outward(values,scale=10**12):
    lo,hi=map(Q,values)
    return [lo.numerator*scale//lo.denominator,
            -((-hi.numerator*scale)//hi.denominator)]

def certify_native(fresh,K,blocks,tail):
    c=parameters([],fresh,K)
    M,L,D,b=(c[k] for k in ('M','L','D','b'))
    N=b+blocks*M*L+tail
    cover=coverage(c,N)
    assert cover['blocks']==blocks
    seen=[]; rows=[]; raw={}
    def endpoint(n):
        if n not in raw:raw[n]=E.floor_phase(n)
        f,e=raw[n];return Q(f,E.C.SCALE),e
    transverse_sum=[Q(),Q()]; expected=Q()
    full_lag=[]
    for n0 in starts(c,N):
        ticks=[n0+t*M for t in range(L)]
        seen+=ticks
        marks=[coord(c,n) for n in ticks]
        assert len(set(marks))==L
        endpoints=[endpoint(n0+t*M) for t in range(L+K-1)]
        ys,es=map(list,zip(*endpoints))
        ws=[vacuum(c,n0+t*M) for t in range(L+K-1)]
        pairs=[]
        for i in range(K):
            for j in range(i+1,K):
                d=j-i;m=D//gcd(D,d)
                w=Counter((ws[t+j]-ws[t+i])%1 for t in range(L))
                assert len(w)==m and len(set(w.values()))==1
                z=min(w);assert set(w)=={(z+Q(a,m))%1 for a in range(m)}
                lag=[ys[t+j]-ys[t+i] for t in range(L)]
                err=[es[t+j]+es[t+i] for t in range(L)]
                # signed native complement, not a resampled residual.
                assert all((z+(y-z)-y)%1==0 for z,y in zip(
                    [ws[t+j]-ws[t+i] for t in range(L)],lag))
                out=B.budget(lag,err,m)
                if i==0 and j==1:full_lag.extend(zip(lag,err))
                for k in range(2):transverse_sum[k]+=Q(out['transverse'][k])
                expected+=(1-Q(1,m*m))*SIXTH/L
                pairs.append(dict(i=i,j=j,m=m,transverse=outward(out['transverse']),
                                  signed_trace=outward(out['signed_trace'])))
        rows.append(dict(start=n0,phase=outward(B.green_interval(ys[:L],es[:L])),pairs=pairs))
    assert sorted(seen)==list(range(b,b+cover['covered']))
    count=len(rows)*K*(K-1)//2
    y,e=map(list,zip(*full_lag))
    global_lag=B.budget(y,e,D)
    return dict(parameters=c,coverage=cover,scale=10**12,
                mean_transverse=outward([x/count for x in transverse_sum]),
                haar_reference=str(expected/count),
                global_first_lag_transverse=outward(global_lag['transverse']),
                global_first_lag_green=outward(global_lag['green']),
                cohorts=rows,raw_n_floor_error=[[n,f,str(e)] for n,(f,e) in sorted(raw.items())])

def oracle_controls():
    # For Haar seed and distinct integer multipliers, a finite root grid
    # integrates every pairwise B2 exactly up to its known folded trace.
    # Q prime > all multipliers; multiplication permutes that grid.
    multipliers=[1,16,256];L=len(multipliers);m=5;q=257
    vals=[B.green([Q(a*x,q) for a in multipliers])-
          B.green([Q(m*a*x,q) for a in multipliers])/m**2 for x in range(q)]
    target=(1-Q(1,m*m))*SIXTH*(Q(1,L)+Q(L-1,L*q*q))
    assert B.mean(vals)==target
    # Exact hostile coupling and cancellation of local defects.
    uniform=[Q(x,m) for x in range(m)]
    local=B.mean([B.green([x])-B.green([m*x])/m**2 for x in uniform])
    aggregate=B.green(uniform)-B.green([m*x for x in uniform])/m**2
    assert local==(1-Q(1,m*m))*SIXTH and aggregate==0
    return dict(finite_haar_grid_q=q,mean_transverse=str(target),
                coherent_transverse=str(local),aggregate_transverse=str(aggregate))

def run():
    E.C.calibrate()
    schedules=[];H=0
    for r in range(1,6):
        c=cofinal(r,H);H=c['H']
        cover=coverage(c,H)
        assert Q(cover['delta'])<=Q(1,r*r)
        schedules.append(dict(parameters=c,coverage=cover))
    return dict(scope='exact arithmetic coverage, rational finite native Green intervals; no normality proof',
                schedules=schedules,controls=oracle_controls(),
                native=[certify_native([(3,3),(5,2)],3,1,11),
                        certify_native([(3,2),(5,3)],3,1,7)])

if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
