"""Exact tests for cyclic forcing obstruction: no external dependencies."""
from itertools import product, combinations
from math import gcd, comb
from fractions import Fraction
import json

def B(w,a=3):
    b,p=0,1
    for e in w:
        b=a**e*b+e*p;p*=2
    return b

def delta(w,a=3):return 2**len(w)-a**sum(w)
def q(w,a=3):
    d=abs(delta(w,a));return d//gcd(d,B(w,a))
def T(x,a=3):return (a*x+1)/2 if x.numerator%2 else x/2

def mech(p,s,i=0):return tuple(((j+1)*s+i)//p-(j*s+i)//p for j in range(p))

def words(l,s):
    for inds in combinations(range(l),s):
        z=set(inds);yield tuple(int(i in z) for i in range(l))

adj=0; balanced=0; period_checks=0; near=0; excluded=0; qchecks=0; fibers=0; examples=[]; mutant=[]; full=0; min_ratio=None
# All words through length 12, exact adjacent swap and integer denominator invariance.
for p in range(1,13):
    for w in product((0,1),repeat=p):
        s=sum(w);D=delta(w);b=B(w);x=Fraction(b,D)
        y=x
        for e in w:
            assert y.numerator%2==e
            y=T(y);assert y.denominator==x.denominator
            period_checks+=1
        assert y==x
        for j in range(p-1):
            if w[j:j+2]==(1,0):
                z=w[:j]+(0,1)+w[j+2:]
                assert B(z)-b==2**j*3**sum(w[j+2:])
                assert gcd(gcd(abs(D),b),gcd(abs(D),B(z)))==1
                adj+=1
# Mechanically balanced words and rotations, primitive and repeated.
for p in range(2,101):
    for s in range(1,p):
        g=gcd(p,s);l,k=p//g,s//g
        w=mech(p,s);u=mech(l,k);v=mech(l,k,1)
        assert w==u*g
        assert sum(a!=b for a,b in zip(u,v))==2
        at=[j for j,(a,b) in enumerate(zip(u,v)) if a!=b]
        assert at[1]==at[0]+1
        h=pow(k,-1,l)
        assert v==u[h:]+u[:h]
        assert q(w)==abs(delta(u))==q(u)==q(v)
        if delta(w)>0 and q(w)==1:assert u==(0,1) and l==2
        balanced+=1
# A localized defect V replaces t repeats of a base U, preserving total count.
for l in range(2,7):
    for u in product((0,1),repeat=l):
        k=sum(u);X,Y=2**l,3**k
        if not (0<k<l and X>Y):continue
        for t in (1,2):
            if l*t>10:continue
            us=u*t
            for v in words(l*t,k*t):
                if v==us:continue
                diff=B(v)-B(us)
                assert diff!=0
                R=(2**((l-k)*t)-1)*(3**(k*t)-2**(k*t))
                assert abs(diff)<=R
                for r in (t+1,2*t+1,2*t+3):
                    w=v+u*(r-t);D=delta(w);C=(X**r-Y**r)//(X-Y)
                    assert D==(X-Y)*C
                    assert gcd(C,B(w))==gcd(C,diff)
                    charge=C//gcd(C,diff)
                    assert q(w)%charge==0
                    qchecks+=1
                    if C>abs(diff):
                        assert q(w)>1
                        excluded+=1
                    if r>=2*t+1:assert C>abs(diff) and q(w)>1
                    near+=1
                    if l==5 and u==(1,1,0,1,0) and v==(1,0,1,1,0) and r==3:
                        examples.append(dict(u=''.join(map(str,u)),v=''.join(map(str,v)),r=r,delta=D,factor=C,diff=diff,q=q(w)))
# Each block-fiber is a finite integer arithmetic code; no extrapolation.
for p in range(2,11):
    for s in range(1,p):
        D=2**p-3**s
        if D<=0:continue
        for l in range(1,p+1):
            a=(p-l)//2
            buckets={}
            for w in words(p,s):
                r=sum(w[a:a+l]);key=(w[:a],w[a+l:],r)
                buckets.setdefault(key,[]).append(B(w[a:a+l]))
            for (_,_,r),vals in buckets.items():
                R=(2**(l-r)-1)*(3**r-2**r)
                assert len(vals)==comb(l,r)==len(set(vals))
                assert max(vals)-min(vals)==R
                hist={}
                for v in vals:hist[v%D]=hist.get(v%D,0)+1
                assert max(hist.values())<=1+R//D
                fibers+=1
# All positive candidate words within period 20, with direct numerator recurrence.
# Full residue test, not a claim of a new record bound.
counts=[]
for p in range(1,21):
    positive=integral=0
    for s in range(1,p+1):
        D=2**p-3**s
        if D<=0:continue
        for inds in combinations(range(p),s):
            b=sum(2**j*3**(s-i-1) for i,j in enumerate(inds))
            positive+=1
            if b%D==0:
                integral+=1
                assert Fraction(b,D) in (1,2)
    counts.append([p,positive,integral]);full+=positive
# Full forcing class does vanish in the same decoder formalism for a mutant.
w=(1,1,1,0,0,0,0)
for a in (1,3,5,7):
    mutant.append([a,str(Fraction(B(w,a),delta(w,a))),q(w,a)])
assert mutant[2]==[5,'13',1]
print(json.dumps(dict(adjacent=adj,balanced=balanced,period_steps=period_checks,defect_rules=near,defect_exclusions=excluded,charge_checks=qchecks,block_fibers=fibers,examples=examples,positive_words=full,counts=counts,mutant=mutant),indent=2))
