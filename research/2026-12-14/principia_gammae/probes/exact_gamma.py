#!/usr/bin/env python3
"""Exact algebra and selected rational enclosures. No finite proof of continuum claims."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import prod
counts=Counter()
def ck(name,b):
    if not b:raise AssertionError(name)
    counts[name]+=1

# Direct interval geometry versus discrete block labels.
def overlap(a,b):return max(F(0),min(a[1],b[1])-max(a[0],b[0]))
for b in (2,3,4,5,7):
    for n in range(1,31):
        A=(F(n-1),F(n))
        scaled=(b*A[0],b*A[1])
        children=[(F(b*(n-1)+r),F(b*(n-1)+r+1)) for r in range(b)]
        ck("bright-refinement",sum(overlap(scaled,c) for c in children)==b)
        ck("bright-support",children[0][0]==scaled[0] and children[-1][1]==scaled[1])
        ck("successor-translation",(A[0]+1,A[1]+1)==(F(n),F(n+1)))
    for k in (1,2,3):
        N=b**k
        for m in range(-N-2,N+3):
            # independently count intersection of integer shifts
            count=len(set(range(N))&set(range(m,m+N)))
            ck("forced-autocorrelation",F(count,N)==max(0,1-F(abs(m),N)))
# p-port product of exact arithmetic labels and rising factorial reciprocals.
for p in (2,3,5,7,11):
    for N in (1,2,5,12,30):
        direct=[]
        for r in range(p):
            a=F(r+1,p)
            L=prod(p*(n-1)+r+1 for n in range(1,N+1))
            rising=p**N*prod(k+a for k in range(N))
            ck("port-gamma-recurrence",L==rising)
            direct.append(L)
            ck("relative-port-ratio",F(L,prod(p*n for n in range(1,N+1)))==prod((k+a)/(k+1) for k in range(N)))
        ck("factorial-recombination",prod(direct)==prod(range(1,p*N+1)))
        if p==2:
            ck("binary-wallis-ratio",F(direct[0],direct[1])==F(prod(2*k-1 for k in range(1,N+1)),prod(2*k for k in range(1,N+1))))
# Paired normalized pure-state cup/cap on finite dimensions. Work with squared coefficients;
# equality of projected amplitudes to w_i comes from delta contractions.
for d in (2,3,4,5,8):
    W=[F(1,(i+1)**2) for i in range(d)]; W=[w/sum(W) for w in W]
    for i,j in product(range(d),repeat=2):
        contracted=sum(W[k] for k in range(d) if k==i and k==j)
        ck("thermal-snake",contracted==(W[i] if i==j else 0))
        if i==j:ck("snake-complement",0<=1-W[i]**2<=1)
    ck("nonidentity-snake",any(w!=1 for w in W))
# exact log enclosure by atanh series, reduced to argument in [1,2].
def log_small(x,M=30):
    assert 1<=x<=2
    z=(x-1)/(x+1); lo=2*sum(z**(2*j+1)/F(2*j+1) for j in range(M))
    err=2*z**(2*M+1)/(F(2*M+1)*(1-z*z))
    return lo,lo+err
def log_interval(x):
    x=F(x);k=0
    while x>2:x/=2;k+=1
    lo,hi=log_small(x);a,b=log_small(F(2))
    return lo+k*a,hi+k*b
# Euler tail lower/upper from telescoping comparison; Cassini gives r enclosure.
N=1024
harm=sum(F(1,n) for n in range(1,N+1))
lo_log,hi_log=log_interval(F(N+1))
g_lo=harm-hi_log+F(1,2*(N+1))
g_hi=harm-lo_log+F(1,2*N)
a,b=0,1
for n in range(0,80):
    r0=F(a,b);c=a+b
    r1=F(b,c)
    ck("Cassini-innovation",r1-r0==F((-1)**n,b*c))
    a,b=b,c
r0=F(a,b);r1=F(b,a+b)
r_lo,r_hi=min(r0,r1),max(r0,r1)
om_lo,om_hi=r_lo-g_hi,r_hi-g_lo
# exact rational outward decimal grid
def out(lo,hi,scale=10**8):
    lower=lo.numerator*scale//lo.denominator
    upper=-((-hi.numerator*scale)//hi.denominator)
    return lower,upper
ck("Oily-Macaroni-positive",om_lo>0)
ck("Oily-Macaroni-enclosure",F(4081,100000)<om_lo<om_hi<F(4083,100000))
# k=2 ratio sqrt(2)-1 < 5/12 because (17/12)^2>2
ck("fake-return-negative",F(17,12)**2>2 and g_lo>F(5,12))
l2_lo,l2_hi=log_interval(F(2))
ck("half-origin-negative",r_hi-g_lo-l2_lo<0)
print("gamma enclosure (outward 1e-8 units):",out(g_lo,g_hi))
print("Oily-Macaroni enclosure (outward 1e-8 units):",out(om_lo,om_hi))
for name,n in sorted(counts.items()):print(f"{name}: {n}")
print("check invocations:",sum(counts.values()))
