"""Exact source rail replay and finite completed-BBP readouts. No external digits."""
import json
import math
from fractions import Fraction
from itertools import combinations
import numpy as np


def primes_between(a, b):
    out=[]
    for p in range(max(3,a), b+1):
        if p%2 and all(p%d for d in range(3,math.isqrt(p)+1,2)):
            out.append(p)
    return out


def order(p):
    a=16%p; d=1
    while a!=1:
        a=a*16%p; d+=1
    return d


def candidates(B):
    return primes_between(math.isqrt(8*B)+1,math.isqrt(8*(B+B//8)-7))


def replay_rails(B):
    N=2*B-1; start=B+B//4; s=N-start+1
    ps=candidates(B); ds=[order(p) for p in ps]
    if not ps: return None
    ticks=np.arange(1,N+1,dtype=np.int64)
    den=[8*ticks-k for k in (7,4,3,2)]
    counts=np.zeros(s,dtype=np.int16)
    for p,d in zip(ps,ds):
        # Directly apply all four rational terms in the p^2-scaled residue.
        # Every denominator is <2p^2; if it is not p^2 its reduced term is 0 mod p.
        assert all(int(arr.max())<2*p*p for arr in den)
        force=np.zeros(N,dtype=np.int16)
        for arr,w in zip(den,(4,-2,-1,-1)):
            force+=(w*(arr==p*p)).astype(np.int16)
        t=(p*p+7)//8
        assert np.count_nonzero(force)==1 and force[t-1]==4
        v=0; expect=0
        for n,r in enumerate(force,1):
            v=(16*v+int(r))%p
            if n==t: expect=4%p
            elif n>t: expect=16*expect%p
            assert v==expect
        assert pow(16,d,p)==1 and len({pow(16,j,p) for j in range(d)})==d
        counts[d::d]+=1
    worst=int(counts[1:].max()) if s>1 else 0
    # Every seven-set injects iff there is no lag common to seven rail orders.
    assert (worst<7)==all(math.lcm(*v)>=s for v in combinations(ds,7))
    g=math.gcd(*ds)
    # Connected components of the union of equal-residue cliques.
    parent=list(range(s))
    def root(i):
        while i!=parent[i]:
            parent[i]=parent[parent[i]]; i=parent[i]
        return i
    for d in ds:
        for n in range(d,s):
            a,b=root(n),root(n-d)
            if a!=b: parent[a]=b
    comps=len({root(i) for i in range(s)})
    assert s>=2*max(ds) and comps==g
    return dict(B=B,s=s,primes=ps,orders=ds,rail_steps=N*len(ps),worst_lag_multiplicity=worst,gcd=g,components=comps,seven_subsets=math.comb(len(ps),7) if len(ps)>=7 else 0)


def bbp_prefix(P):
    # L <= 16^P*(pi/16) < L+P+1 by positive rational forcing and r(n)<4.
    L=0
    for n in range(1,P+1):
        a=8*n-7
        # r=6/[a(a+3)]+4/[a(a+4)]+5/[a(a+5)]
        # Sum these into the exact reduced-or-unreduced rational fraction.
        r=Fraction(6,a*(a+3))+Fraction(4,a*(a+4))+Fraction(5,a*(a+5))
        assert 0<r<4
        L+=(r.numerator<<(4*(P-n)))//r.denominator
    return L,L+P+1


def source_phase_probe(B, h_list=(1,2,3,5), digits=8):
    start=B+B//4; end=2*B; s=end-start; P=end+digits+12
    lo,hi=bbp_prefix(P)
    scale=16**digits; mask=scale-1
    ds=[order(p) for p in candidates(B)]
    y=[]
    for n in range(start,end):
        shift=4*(P-n-digits)
        a,b=lo>>shift,hi>>shift
        assert a==b, (B,n,'uncertified digit')
        y.append(a&mask)
    # Numerical character readout of the certified phase cells; analytic cell
    # error <= 2*pi*abs(h)/scale, not an interval claim for floating-point math.
    arr=np.array(y,dtype=np.float64)/scale
    record=[]
    for h in h_list:
        z=np.exp(2j*np.pi*h*arr); w=abs(z.mean())**2
        vals=[]
        for d in ds:
            ids=np.arange(s)%d
            sizes=np.bincount(ids,minlength=d)
            sm=np.bincount(ids,weights=z.real,minlength=d)+1j*np.bincount(ids,weights=z.imag,minlength=d)
            D=float(np.sum(np.abs(sm)**2/np.maximum(1,sizes))/s)
            assert w<=D+1e-12
            vals.append(D)
        record.append(dict(h=h,weyl_squared=w,min_conditional=min(vals),max_conditional=max(vals),cell_error=2*math.pi*h/scale))
    return dict(B=B,s=s,hex_digits=digits,certified_cells=s,records=record)


def finite_channel_controls():
    cases=labels=pair_checks=0
    for s in range(2,33):
        for d in range(1,s+3):
            groups=[[n for n in range(s) if n%d==b] for b in range(min(s,d))]
            counts=[len(g) for g in groups]
            m,r=divmod(s,d)
            assert sum(n*n for n in counts)==(d-r)*m*m+r*(m+1)**2
            # Count exactly the nonzero off-diagonal entries after erasing tags.
            nonzero=sum(int(n%d==m0%d) for n in range(s) for m0 in range(s))
            assert nonzero==sum(n*n for n in counts)
            F=Fraction(nonzero,s*s)
            assert F<=Fraction(1,d)+Fraction(1,s)
            neg=Fraction(nonzero-s,2*s)
            assert neg>=0 and (neg==0)==(d>=s)
            cases+=1; labels+=s; pair_checks+=s*s
    return dict(channel_cases=cases,channel_labels=labels,matrix_support_checks=pair_checks)


if __name__=='__main__':
    result={'rails':[replay_rails(B) for B in (8192,16384,65536,131072,262144)],
            'selected_phases':[source_phase_probe(B) for B in (4096,8192,16384,65536)],
            'channels':finite_channel_controls()}
    print(json.dumps(result,indent=2))
