#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from collections import Counter
C=Counter()
def ck(k,v):
    if not v:raise AssertionError(k)
    C[k]+=1
# classify all two-state binary matrices independently via Boolean powers
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
valid=[]
for a,b,c,d in product(range(2),repeat=4):
    A=((a,b),(c,d));P=A;primitive=False
    for _ in range(1,7):
        primitive|=all(x>0 for row in P for x in row)
        P=mul(P,A)
    expected=(b==c==1 and (a+d)>=1)
    ck("primitive-classification",primitive==expected)
    if primitive and 0 in (a,b,c,d):valid.append(A)
ck("unique-up-to-label",set(valid)=={((1,1),(1,0)),((0,1),(1,1))})
# raw and shortcut independent implementations; enumerate exact uniform residue classes.
def raw(n,a=3,b=1):return a*n+b if n&1 else n//2
def short(n,a=3,b=1):return (a*n+b)//2 if n&1 else n//2
def word(n,k,T,a=3,b=1):
    w=[]
    for _ in range(k):
        w.append(n&1);n=T(n,a,b)
    return tuple(w)
def parse(w):
    t=[];i=0
    while i<len(w):
        if w[i]:
            t.append(1)
            if i+1<len(w) and w[i+1]!=0:raise ValueError("forbidden")
            i+=2
        else:t.append(0);i+=1
    return tuple(t)
for a,b in [(3,1),(5,1),(1,1),(7,3)]:
    A,B=1,0
    for m in range(1,12):
        N=2**m
        short_counts=Counter(word(n,m,short,a,b) for n in range(1,N+1))
        ck("shortcut-bijection",len(short_counts)==N and all(x==1 for x in short_counts.values()))
        counts=Counter(word(n,m,raw,a,b) for n in range(1,N+1))
        possible={w for w in product(range(2),repeat=m) if all(not(w[i] and w[i+1]) for i in range(m-1))}
        A,B=A+B,A
        ck("raw-support",set(counts)==possible)
        ck("Fibonacci-end-count",sum(w[-1]==0 for w in counts)==A and sum(w[-1]==1 for w in counts)==B)
        for w,c in counts.items():
            v=parse(w);k=len(v)
            ck("token-length",k==m-sum(w)+w[-1])
            ck("cylinder-density",F(c,N)==F(1,2**k))
            ch=F(1,2)
            for i,j in zip(w,w[1:]):
                ch*=F(1,2) if i==0 else F(1)
            ck("Markov-density",F(c,N)==ch)
        # independent pressure calculation for integer q=0,1,2,3
        for q in range(4):
            exact=sum(F(c,N)**q for c in counts.values())
            x=y=F(1,2**q)
            t=F(1,2**q)
            for _ in range(m-1):x,y=t*x+y,t*x
            ck("source-pressure",x+y==exact)
# shifted class next parity flip and exact translation formula independently
for k in range(1,9):
    for n in range(1,2**k+1):
        a,b=n,n+2**k;s=0
        for _ in range(k):
            ck("same-parity",a%2==b%2);s+=a%2
            a=short(a);b=short(b)
        ck("shortcut-translation",b-a==3**s)
        ck("next-bit-flips",a%2!=b%2)
# Null successor and actual stationary Haar odds
for m in range(2,10):
    seq={tuple((n+k)%2 for k in range(m)) for n in (1,2)}
    ck("successor-flip-control",len(seq)==2)
p,q=F(2,3),F(1,3)
ck("stationary-Haar",p/2+q==p and p/2==q and q/p==F(1,2))
# weighted recurrence bounded by adjacent rationals; limit enclosure
for beta in (2,3,5):
    r=F(0)
    for n in range(1,81):
        z=F(2*n-1,2*n)**beta
        r=z/(1+r)
        ck("positive-weighted-return",0<r<1)
    ck("weighted-approaches-golden",F(3,5)<r<F(5,8))
# finite authentic Gibbs pushforward: literal labels versus residue series truncated at cutoff
for beta in (2,3):
    N=96
    Z=sum(F(1,n**beta) for n in range(1,N+1))
    for m in range(1,7):
        P=Counter()
        for n in range(1,N+1):
            P[word(n,m,raw)]+=F(1,n**beta)/Z
        for w,v in P.items():
            k=len(parse(w));M=2**k
            a=next(a for a in range(1,M+1) if word(a,k,short)==parse(w))
            direct=sum(F(1,(a+M*j)**beta) for j in range(1+(N-a)//M))/Z
            ck("Gibbs-cylinder-pushforward",v==direct)
        ck("Gibbs-total",sum(P.values())==1)
print("all exact finite checks passed")
for k,v in sorted(C.items()):print(k,v)
print("check invocations",sum(C.values()))
