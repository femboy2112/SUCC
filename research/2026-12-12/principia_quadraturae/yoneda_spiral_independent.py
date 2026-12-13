"""Independent exact inverse-word, rational anchor, and link-contraction replay."""
from fractions import Fraction as F
from itertools import product
from math import gcd
import json


def T(x):
    return (3*x+1)/2 if x.numerator%2 else x/2


def inverse(y,w):
    for e in reversed(w):
        y=(2*y-e)/(3**e)
    return y


def center(w):
    a=inverse(F(0),w)
    b=inverse(F(1),w)-a
    return a/(1-b)


def first_cross(w):
    P=F(1)
    for i,e in enumerate(w):
        P*=F(2,3**e)
        if P>1:return i==len(w)-1
    return False


counts=dict(words=0,anchor=0,descent=0,repeat=0,links=0,quotient=0,reduction=0,phase=0,first_crossing=0)
for m in range(1,10):
    X=2**m
    for w in product((0,1),repeat=m):
        c=center(w);a,q=c.numerator,c.denominator
        Y=3**sum(w);D=X-Y
        assert gcd(q,6)==1 and D%q==0
        r=a*pow(q,-1,X)%X
        z=F(r);refs=[z];scales=[X]
        for e in w:
            assert z.numerator%2==e
            z=T(z);refs.append(z)
            scales.append(scales[-1]*3**e//2)
        assert all(u.denominator==1 for u in refs)
        assert scales[-1]==Y
        counts['words']+=1;counts['first_crossing']+=first_cross(w)
        for h in (0,2,11):
            n=r+X*h
            d=F(q*n-a,X)
            assert d.denominator==1 and gcd(d.numerator,q)==1
            x=F(n)
            for i,e in enumerate(w):
                assert x.numerator%2==e
                assert x==refs[i]+scales[i]*h
                y=T(x)
                assert inverse(y,(e,))==x
                assert y==refs[i+1]+scales[i+1]*h
                x=y;counts['links']+=1
            assert x-n==-(D//q)*d
            assert q*x-a==Y*d
            counts['anchor']+=1
            if D>0 and q>1 and a<X and n>0:
                assert x<n;counts['descent']+=1
            if n>0 and q*n!=a:
                k=abs(q*n-a);v=0
                while k%2==0:k//=2;v+=1
                x=F(n);rpt=0
                for _ in range(4):
                    y=x
                    for e in w:
                        if y.numerator%2!=e:break
                        y=T(y)
                    else:
                        rpt+=1;x=y;continue
                    break
                assert rpt==min(4,v//m);counts['repeat']+=1
        for N in (3,4,11):
            for i,d in enumerate(scales):
                residues=[int(refs[i]+d*h)%(d*N) for h in range(N)]
                assert len(set(residues))==N
                counts['quotient']+=1
                if i<m:
                    # Direct integer quotient transport using arbitrary representatives.
                    for h in range(N):
                        x=F(residues[h]);y=T(x)
                        assert y.denominator==1
                        assert int(y)%(scales[i+1]*N)==int(refs[i+1]+scales[i+1]*h)%(scales[i+1]*N)
                        counts['phase']+=1
                for h in range(2*N):
                    a0=int(refs[i]+d*h)%(2*N*d)
                    assert a0%(N*d)==residues[h%N]
                    counts['reduction']+=1

# Full-state phase data differ although the marked measurement support is identical.
for N in range(2,25):
    diag=[1]*N;twist=[-1]+[1]*(N-1)
    assert [v*v for v in diag]==[v*v for v in twist]
    overlap=F(sum(a*b for a,b in zip(diag,twist)),N)
    assert overlap==F(N-2,N) and abs(overlap)<1
    # Normalized link contraction has squared success norm 1/N^2.
    raw=[[sum(int(i==j)*int(j==k) for j in range(N)) for k in range(N)] for i in range(N)]
    assert F(sum(x*x for row in raw for x in row),N**3)==F(1,N*N)

print(json.dumps(counts,indent=2))
