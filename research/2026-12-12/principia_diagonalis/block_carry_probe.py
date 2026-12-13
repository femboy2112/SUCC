"""Exact block obstruction and carry-bound validation."""
from itertools import product, combinations
from fractions import Fraction
from math import gcd
from random import Random
import json


def B(w):
    return sum(e * 2**j * 3**sum(w[j+1:]) for j,e in enumerate(w))


def check(X,Y,bs):
    r=len(bs)
    C=sum(X**i*Y**(r-1-i) for i in range(r))
    b=sum(bi*X**i*Y**(r-1-i) for i,bi in enumerate(bs))
    avg=Fraction(b,C);q=avg.denominator;a=avg.numerator
    c=[q*bi-a for bi in bs]
    # Direct integer division by Yz-X, with zero boundary carries.
    carry=0;hs=[]
    for i,v in enumerate(c):
        h,rem=divmod(Y*carry-v,X)
        assert rem==0
        hs.append(h);carry=h
    assert carry==0
    R=max(bs)-min(bs)
    if R:
        assert q*R>=X+Y
        if q*R==X+Y and len({bi%X for bi in bs})==len(set(bs)):
            assert r%2==0 and len(set(bs))==2
            assert all(bs[i]==bs[i%2] for i in range(r))
    else:assert q==1 and not any(hs)
    return q,R,C,b,hs

abstract=0;equality=0
for X in range(2,10):
    for Y in range(1,X):
        if gcd(X,Y)!=1:continue
        for r in range(2,6):
            for bs in product(range(4),repeat=r):
                q,R,_,_,_=check(X,Y,bs);abstract+=1
                equality+=int(R>0 and q*R==X+Y)
block_count=full_charge=equal_blocks=0
for l in range(2,7):
    for k in range(1,l):
        X,Y=2**l,3**k
        if X<=Y:continue
        vals=[B(w) for w in product((0,1),repeat=l) if sum(w)==k]
        assert len({b%X for b in vals})==len(vals)
        for r in (2,3,4):
            if len(vals)**r>20000:continue
            for bs in product(vals,repeat=r):
                q,R,C,b,_=check(X,Y,bs)
                dw=(X-Y)*C
                total=dw//gcd(dw,b)
                assert total%q==0
                if 0<R<X+Y:assert total>1
                if R>0 and q==1:full_charge+=1
                equal_blocks+=int(R>0 and q*R==X+Y)
                block_count+=1
# Reproducible broad intervals, long sequences and count-close blocks.
rng=Random(1226);holdouts=0
for l in (8,13,21,34,55,89):
    # Use integer comparisons, not approximated critical slopes.
    k=max(j for j in range(l) if 3**j<2**l)
    X,Y=2**l,3**k
    u=[1]*k+[0]*(l-k)
    rng.shuffle(u)
    # Place one adjacent 10 at the last two positions so signal difference is 2^(l-2).
    j=u.index(1);u[j],u[-2]=u[-2],u[j]
    j=next(i for i,v in enumerate(u) if v==0);u[j],u[-1]=u[-1],u[j]
    assert u[-2:]==[1,0]
    v=u[:-2]+[0,1]
    b0,b1=B(u),B(v);assert b1-b0==X//4
    for r in (3,7,16,31,127):
        bs=[b0,b1]+[rng.choice((b0,b1)) for _ in range(r-2)]
        q,R,C,b,_=check(X,Y,bs)
        assert q*R>=X+Y and q>1
        holdouts+=1
# Sharp cancellation fixture. Both blocks are lawful inverse decoders.
u=(1,0,1,0,0,0);v=(0,0,0,0,1,1)
q,R,C,b,hs=check(64,9,[B(u),B(v)])
assert q==1 and R==73 and C==73
assert Fraction(b,4015).denominator==55
print(json.dumps(dict(abstract_checks=abstract,abstract_equality=equality,collatz_block_sequences=block_count,geometric_cancellations=full_charge,collatz_equality=equal_blocks,long_holdouts=holdouts,sharp_fixture=dict(X=64,Y=9,signals=[B(u),B(v)],qC=q,qFull=55,carries=hs)),indent=2))
