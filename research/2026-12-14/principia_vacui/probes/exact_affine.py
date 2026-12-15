#!/usr/bin/env python3
"""Exact finite controls for VA-01/02/04/05/06/07; continuum proofs in THEOREMS.
No finite numerical simulation of modular spectra, physical geometry or heat.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import random
counts=Counter()
def check(name, predicate):
    if not predicate: raise AssertionError(name)
    counts[name]+=1

# Full integer label transport vs quotient/remainder and direct affine action.
for p,q in product((2,3,4,5,7),repeat=2):
    for m in range(41):
        n=m+1
        check("successor-stretch", p*(n+1)==p*n+p)
        for r,s in product(range(p), range(q)):
            direct=p*(q*m+s)+r
            check("refinement-label", direct==p*q*m+r+p*s)
            check("refinement-inverse", divmod(direct,p*q)==(m,r+p*s))
        for r in range(p):
            k=p*m+r+1
            check("Cuntz-label", divmod(k-1,p)==(m,r))
        for N in (1,2,5,13):
            check("tail-support", (m+1>=N)==(p*m+1>=p*(N-1)+1))
            check("defect-rank", len(set(range(p)))>1)
for beta in (2,3,5):
    for p in (2,3,5,11):
        # Exact unnormalized Gibbs weights; normalization common cancels.
        check("faithful-defect", sum(F(1,n**beta) for n in range(1,p+1))>1)
# Finite truncation trace degeneracy and Gibbs pushforward independent enumeration.
for beta in (3,4,6):
    for N in (1,2,5,13,31):
        w={(r,n):F(1,n**beta) for n in range(1,N+1) for r in range(n)}
        Z=sum(w.values())
        check("affine-trace", Z==sum(F(1,n**(beta-1)) for n in range(1,N+1)))
        for n in range(1,N+1):
            check("affine-pushforward",sum(w[r,n] for r in range(n))/Z==F(1,n**(beta-1))/Z)
# TFD / Haar packet amplitude with complex rational pair (sqrt2 factors removed).
rng=random.Random(21897)
def rand(): return (F(rng.randrange(-8,9),rng.randrange(1,6)),F(rng.randrange(-8,9),rng.randrange(1,6)))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def sub(x,y): return add(x,neg(y))
def mulr(x,a): return(x[0]*a,x[1]*a)
def norm(x): return x[0]**2+x[1]**2
def realip(x,y): return x[0]*y[0]+x[1]*y[1]
for i in range(120):
    a,b=rand(),rand()
    plus,minus=add(a,b),sub(a,b) # true B,D divided by sqrt2
    check("haar-norm", (norm(plus)+norm(minus))/2==norm(a)+norm(b))
    check("haar-inverse", mulr(add(plus,minus),F(1,2))==a and mulr(sub(plus,minus),F(1,2))==b)
    e,f=F(i+1,7),F(i+2,5) # independent unequal exact energy parameters
    diag=(e+f)/2; delta=(e-f)/2
    direct=e*norm(a)+f*norm(b)
    rotated=diag*(norm(plus)+norm(minus))/2+delta*realip(plus,minus)
    check("haar-energy", direct==rotated)
    if delta*realip(plus,minus):
        check("discard-cross-energy-mutation", direct!=diag*(norm(plus)+norm(minus))/2)
    # Phase flip deliberately interchanges bright/dark.
    check("control-phase", norm(add(a,neg(b)))==norm(minus))
    if norm(minus):
        check("discard-tag-mutation",norm(plus)/2<norm(a)+norm(b))
# explicit matched, antimatched and incoherent cases
a=(F(1),F(0))
check("bright-only",norm(sub(a,a))==0)
check("dark-only",norm(add(a,neg(a)))==0)
# rational pure amplitudes from Pythagorean pairs; compare direct density contraction.
for t in (F(1,2), F(1,3),F(2,3),F(3,5),F(4,7),F(7,11)):
    x,y=(1-t*t)/(1+t*t), 2*t/(1+t*t)
    for lam in (F(0),F(1,9),F(1,2),F(4,5),F(1)):
        rho=[[x*x,lam*x*y],[lam*x*y,y*y]]
        table=[]
        for a,b in product((1,-1), repeat=2):
            v=[1,a*b] # true projection coefficient v/2
            direct=sum(v[r]*rho[r][s]*v[s] for r,s in product(range(2),repeat=2))/4
            check("pair-covariance",direct==F(1,4)+a*b*lam*x*y/2)
            check("pair-positivity",direct>=0)
            table.append(direct)
        check("pair-marginal",table[0]+table[1]==table[0]+table[2]==F(1,2))
        check("pair-total",sum(table)==1)
        if lam:
            check("dephased-mutation", table[0]>F(1,4))
        if lam==1:
            check("mismatch",table[1]==(x-y)**2/4)
# finite dyadic wavefront: exact block average and independent total detail ledger.
for base in (2,3,5):
    for d in (1,2,3):
        N=base**d
        for trial in range(8):
            x=[F(rng.randrange(-10,11),rng.randrange(1,6)) for _ in range(N)]
            prev=x; detail=0
            for m in range(1,d+1):
                b=base**m
                cur=[sum(x[(i//b)*b:(i//b+1)*b])/b for i in range(N)]
                diff=[a-c for a,c in zip(prev,cur)]
                check("wavefront-orthogonal",sum(a*c for a,c in zip(diff,cur))==0)
                detail+=sum(z*z for z in diff)
                prev=cur
            check("wavefront-ledger",detail+sum(z*z for z in prev)==sum(z*z for z in x))
        weights=[F(1,n*n) for n in range(1,N+1)]
        Z=sum(weights)
        for m in range(d+1):
            b=base**m
            check("diagonal-ledger",sum(w/b for w in weights)/Z==F(1,b))
            fake=list(range(1,N+1))
            check("fake-diagonal-control",sum(F(w,b) for w in fake)/sum(fake)==F(1,b))
# Exact rational interval lattice/affine covariance, common-cell Gram, continuity.
def overlap(A,B):
    return max(F(0),min(A[1],B[1])-max(A[0],B[0]))
def length(A):return A[1]-A[0]
def shift(A,x):return(A[0]+x,A[1]+x)
def stretch(A,r):return (A[0]*r,A[1]*r)
def gram_sq(A,B):return overlap(A,B)**2/(length(A)*length(B))
for j in range(100):
    a=F(rng.randrange(-12,13),rng.randrange(1,8))
    b=a+F(rng.randrange(1,12),rng.randrange(1,8))
    c=F(rng.randrange(-12,13),rng.randrange(1,8))
    d=c+F(rng.randrange(1,12),rng.randrange(1,8))
    A,B=(a,b),(c,d); r=F(rng.randrange(1,12),rng.randrange(1,8)); s=F(rng.randrange(-9,10),rng.randrange(1,8))
    check("interval-affine",stretch(shift(A,s),r)==shift(stretch(A,r),r*s))
    check("interval-gram-stretch",gram_sq(A,B)==gram_sq(stretch(A,r),stretch(B,r)))
    check("interval-gram-translate",gram_sq(A,B)==gram_sq(shift(A,s),shift(B,s)))
    mid=(a+b)/2
    check("interval-refine",overlap(A,B)==overlap((a,mid),B)+overlap((mid,b),B))
    check("interval-disjoint-children",overlap((a,mid),(mid,b))==0)
for n in (2,3,5,7,16,31,101,997):
    # |1_[0,1]-1_[a,1+a]|²=2a, vs orthogonal counting basis norm²=2.
    z=F(1,n); A=(F(0),F(1))
    d2=2-2*overlap(A,shift(A,z))
    check("real-continuity",d2==2*z and d2<2)
    check("discrete-discontinuity",z!=0)
for name,n in sorted(counts.items()):print(f"{name}: {n}")
print("total:",sum(counts.values()))
