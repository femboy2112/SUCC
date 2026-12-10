from fractions import Fraction as F
from math import gcd, lcm, isqrt
from collections import Counter

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))
W=(4,-2,-1,-1); C=(7,4,3,2)
WQ=(8,4,4,-1); CQ=(6,5,4,1)
def force(n,w,c):return sum(F(a,8*n-d) for a,d in zip(w,c))
U=[F(0)]; V=[F(0)]; H=[1]; X=[F(0)]
for n in range(1,134):
    U.append(16*U[-1]+force(n,W,C));V.append(16*V[-1]+force(n,WQ,CQ)/2)
    H.append(lcm(H[-1],3,2*n-1));x=U[-1]%1;X.append(F(int(x*H[-1]),H[-1]))
def v5(a):
    def v(n):
        n=abs(n);assert n;k=0
        while n%5==0:n//=5;k+=1
        return k
    return v(a.numerator)-v(a.denominator)
def fold(n,L):
    m=[F(0)]*L
    for t in range(1,L+1):
        for w,c in zip(W,C):m[(8*(n+t)-c)%L]+=F(w*16**(L-t),16**L-1)
    return m
fchecks=0
for p in (2,3,5,7,11):
    for n in (0,7):
        a,b=fold(n,p),fold(n,p*p)
        assert sum(a)==sum(b)==0
        for i in range(p):
            assert a[i]==sum(b[i::p]);fchecks+=1
        assert all(x.denominator%p for x in a+b);fchecks+=len(a)+len(b)
for k in range(3):
    a=fold(0,2*5**k)
    assert all(v5(x)==-k-1 for x in a);fchecks+=len(a)
print('Independent rational cylinder checks:',fchecks)
# Integer moment recurrence uses Fermat's test; true local primary comes from reduced original fractions.
checks=pairchecks=0
for B in (31,67):
    ps=[p for p in range(4*B+1,8*B+1) if prime(p)]
    tapes={}
    for p in ps:
        w,c,state,scale=(W,C,U,1) if p%4==1 else (WQ,CQ,V,2)
        M=0;tape=[]
        for n in range(1,2*B):
            M=(16*M+sum(a*(1-pow(8*n-d,p-1,p)) for a,d in zip(w,c)))%p
            if n>=B:
                x=p*state[n];assert x.denominator%p
                y=x.numerator*pow(x.denominator,-1,p)%p
                assert y==M*pow(scale,-1,p)%p!=0
                tape.append(y);checks+=1
        tapes[p]=tape
    # Complete bank must separate every actual pair; inspect a single-prime finite fixture as well.
    p=next(p for p in ps if len(set(tapes[p]))==B)
    full=mean=F(0)
    for i in range(B):
        for j in range(B):
            u=(X[B+i]-X[B+j])%1;d=min(u,1-u);k=16*max(1-16*d,0)-1
            full+=k
            if tapes[p][i]==tapes[p][j]:mean+=k
            assert (i==j)==all(tapes[q][i]==tapes[q][j] for q in ps)
            pairchecks+=1
    assert mean/B**2==F(15,B)
    expected={31:436693097,67:151507206}[B]
    assert int(full/B**2*10**9)==expected
    print('B',B,'first injective prime',p,'exact projected energy',mean/B**2,'unmodulated display',expected)
print('Independent selected prime checks:',checks,'ordered pairs:',pairchecks)
