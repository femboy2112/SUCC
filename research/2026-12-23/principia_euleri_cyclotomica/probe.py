"""Native cyclotomic lag identities, coupled CRT vacuum, signed complement.
No external digits; inherited certified BBP endpoints evaluated at fixed harmonic.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd,lcm,prod
from pathlib import Path
import importlib.util
import json

root=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('euler_ptol',root/'principia_ptolemaica/probe.py')
P=importlib.util.module_from_spec(spec);spec.loader.exec_module(P)
U,C=P.U,P.C
B=16


def vp(n,p):
    if n==0 or p<2: raise ValueError('nonzero integer and prime required')
    n=abs(n);v=0
    while n%p==0:n//=p;v+=1
    return v


def odd_prime(p):
    if p<3 or list(U.powers(p))!=[(p,1,p)]:raise ValueError('odd prime required')


def order_depth(p,s):
    odd_prime(p)
    if s<1:raise ValueError('positive depth required')
    d=U.order16(p);a=vp(B**d-1,p)
    return d*p**max(0,s-a)


def lag_valuation(p,k,h=1,i=0,M=1):
    if k<1 or h==0 or i<0 or M<1:raise ValueError('invalid lag')
    if p==2:return vp(h,2)+4*M*i
    odd_prime(p)
    d=U.order16(p);a=vp(B**d-1,p)
    return vp(h,p)+(a+vp(k//d,p) if k%d==0 else 0)


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


@lru_cache(None)
def cyclo_value(n):
    """Evaluate Phi_n(16) by exact proper-divisor decomposition."""
    if n<1:raise ValueError('positive index required')
    x=B**n-1
    for d in divisors(n)[:-1]:
        q,r=divmod(x,cyclo_value(d));assert r==0;x=q
    return x


def shell_certificate(p,s):
    T=U.order16(p)*p**(2*s)
    beta=U.periodic_shadow(lambda j:U.shell_force(j,p,s),T)
    D=beta.denominator
    assert (B**T-1)%D==0
    minimal=next(t for t in divisors(T) if pow(B,t,D)==1%D)
    rows=[]
    for k in sorted(set((1,minimal,T,T+1))):
        for h in (1,3):
            reduced=D//gcd(D,h*(B**k-1))
            assert ((h*(B**k-1)*beta).denominator==reduced)
            rows.append([k,h,str(reduced)])
    return {'p':p,'s':s,'period_bound':T,'minimal_completed_period':minimal,
            'beta':str(beta),'denominator':str(D),'lag_residual_denominators':rows}


def atom(p,s):
    """Isolated actual lane-0 atom, not presumed first global shell birth."""
    odd_prime(p)
    if s<1:raise ValueError('positive depth required')
    q=p**s;c=pow(q,-1,8)
    while c%p==0:c+=8
    j=(q*c+7)//8
    a,d=U.lanes(j)[0]
    assert d==16*q*c and vp(d,p)==s
    v=U.lane_atoms(a,d)[(p,s)]
    assert v.denominator==q and gcd(v.numerator,q)==1
    return {'p':p,'s':s,'q':q,'tick':j,'numerator':v.numerator,'multiplier':c}


def chart(bank,fresh,h=1):
    if not fresh or len({p for p,s in fresh})!=len(fresh):raise ValueError('distinct fresh primes required')
    if set(bank)&set(fresh):raise ValueError('selected atom overlaps old shell')
    atoms=[atom(p,s) for p,s in fresh]
    M=lcm(U.cohort_bank(bank),*(U.order16(p) for p,s in fresh))
    start=max(a['tick'] for a in atoms)+M
    for a in atoms:
        p,s,q,j,v=(a[k] for k in ('p','s','q','tick','numerator'))
        a['a']=vp(B**U.order16(p)-1,p)+vp(M//U.order16(p),p)
        a['g']=p**min(a['a'],s);a['L']=q//a['g']
        a['initial']=v*pow(B,start-j,q)%q;a['offset']=a['initial']%a['g']
        a['fold_modulus']=p**max(0,s-2*a['a']-vp(h,p))
        assert pow(B,M*a['L'],q)==1
    L=prod(a['L'] for a in atoms)
    fold=prod(a['fold_modulus'] for a in atoms)
    old=sum((U.periodic_shadow(lambda j,p=p,s=s:U.shell_force(j,p,s),
                              U.order16(p)*p**(2*s)) for p,s in bank),Q())
    assert pow(B,M,old.denominator)==1%old.denominator
    return {'bank':[list(x) for x in bank],'atoms':atoms,'M':M,'start':start,'L':L,
            'h':h,'fold_modulus':fold,'old_phase':str((pow(B,start,old.denominator)*old)%1)}


def coords(c,i):
    out=[]
    for a in c['atoms']:
        r=a['initial']*pow(B,c['M']*i,a['q'])%a['q']
        assert r%a['g']==a['offset']
        out.append((r-a['offset'])//a['g'])
    return tuple(out)


def value(c,x):
    return sum((Q(a['offset'],a['q'])+Q(j,a['L']) for a,j in zip(c['atoms'],x)),Q())


def pure_lag(c,d):
    if d<1:raise ValueError('positive lag required')
    X=[coords(c,i) for i in range(c['L'])]
    assert len(set(X))==c['L']==prod(a['L'] for a in c['atoms'])
    active=[a['p'] for a in c['atoms']
            if lag_valuation(a['p'],c['M']*d,c['h'])<a['s']-min(a['a'],a['s'])]
    assert bool(active)==(d%c['fold_modulus']!=0)
    z=[(c['h']*(value(c,coords(c,i+d))-value(c,x)))%1 for i,x in enumerate(X)]
    hist=Counter(z)
    if active:
        # Product of coprime uniform cyclic images: all phases in a
        # coset of a finite uniform subgroup, so first harmonic vanishes.
        assert len(hist)>1 and len(set(hist.values()))==1
        q=len(hist);offset=min(hist)
        assert set(hist)=={(offset+Q(i,q))%1 for i in range(q)}
    else:assert len(hist)==1
    return active,X,hist


def folded_pairs(K,D):
    if K<2 or D<1:raise ValueError('K>=2 and positive modulus required')
    m=(K-1)//D
    return Q(2*m*K-D*m*(m+1),K*(K-1))


@lru_cache(None)
def floor_phase(n):
    return C.floor_phase(n)


def native_case(bank,fresh,lags,h=1):
    c=chart(bank,fresh,h)
    rows=[]
    for d in lags:
        active,X,hist=pure_lag(c,d)
        total=[];residual=[];raw=[]
        for i,x in enumerate(X):
            n=c['start']+i*c['M'];t=n+d*c['M']
            a,ea=floor_phase(n);b,eb=floor_phase(t)
            delta=Q(b-a,C.SCALE);w=value(c,coords(c,i+d))-value(c,x)
            r=(delta-w)%1
            assert (w+r-delta)%1==0
            err=ea+eb
            total.append((delta,err));residual.append((r,err))
            raw.append([n,t,list(x),list(coords(c,i+d)),a,b,str(ea),str(eb)])
        box=C.char_box(total,h)
        joined=C.char_box([((r+value(c,coords(c,i+d))-value(c,X[i]))%1,e)
                           for i,(r,e) in enumerate(residual)],h)
        assert box==joined
        rows.append({'lag_blocks':d,'lag_ticks':c['M']*d,'active_primes':active,
            'pure_vacuum_exact_zero':bool(active),
            'pure_histogram':{str(z):n for z,n in sorted(hist.items())},
            'actual_lag_box':box,'nonzero_actual':box['modulus_squared'][0]>0,
            'raw_n_t_coords_floors_errors':raw})
    return {**c,'lags':rows}


def interaction(values,dimensions,active):
    """Exact conditional-centering product on declared CRT grid."""
    keys=list(product(*(range(d) for d in dimensions)))
    if set(values)!=set(keys):raise ValueError('complete grid required')
    out=dict(values)
    for a in active:
        prev=out
        out={x:prev[x]-sum(prev[x[:a]+(j,)+x[a+1:]] for j in range(dimensions[a]))/dimensions[a] for x in keys}
    return out


def run():
    C.calibrate()
    identities=[]
    for k in (1,2,3,6,12,18,36):
        cs=[(d,cyclo_value(d)) for d in divisors(k)]
        assert prod(v for _,v in cs)==B**k-1
        for p in (2,3,5,7,11,17):
            assert lag_valuation(p,k,3,2,4)==vp(3*B**8*(B**k-1),p)
        identities.append({'k':k,'cyclotomic_factors':[[d,str(v)] for d,v in cs]})
    cases=[native_case([],[(3,3),(5,3)],[1,3,5,15]),
           native_case([(3,1)],[(3,4),(5,3)],[1,5])]
    return {'scope':'native marked BBP atoms and finite lag-character intervals; no normality claim',
            'cyclotomic':identities,'completed_shells':[shell_certificate(*x) for x in [(3,1),(5,1),(3,2)]],
            'native':cases,'floor_scale':C.SCALE,
            'folded_pair_examples':[{ 'K':K,'D':D,'fraction':str(folded_pairs(K,D))} for K,D in [(16,15),(31,15),(16,5)]]}

if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
