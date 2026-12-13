from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, lcm
import json


def B(w):
    return sum(e*2**j*3**sum(w[j+1:]) for j,e in enumerate(w))


def T(x):
    return (3*x+1)/2 if x.numerator%2 else x/2


def order(a,q,cap):
    if q==1:return 1
    z=1
    for j in range(1,cap+1):
        z=z*a%q
        if z==1:return j
    raise AssertionError('order cap')


def H(n):
    return sum((F(1,j) for j in range(1,n+1)),F(0))


def charges(xs, cuts):
    return lcm(*( (xs[i]-xs[cuts[0]]).denominator for i in cuts))


def replay(w):
    x=F(B(w),2**len(w)-3**sum(w));xs=[x]
    for e in w:
        assert xs[-1].numerator%2==e
        xs.append(T(xs[-1]))
    assert xs[-1]==x
    return xs


counts=dict(cycles=0,partition=0,single_clock=0,determinant=0,equal_block=0,strides=0,harmonic=0,fixtures=0)
for p in range(1,11):
    for w in product((0,1),repeat=p):
        xs=replay(w);q=xs[0].denominator
        assert all(x.denominator==q for x in xs)
        counts['cycles']+=1
        for i in range(p):
            assert (xs[i+1]-xs[i]).denominator==q
            counts['single_clock']+=1
        # Distinct contiguous partitions, including the single block and finest partition.
        partitions={tuple(range(p+1)),(0,p)}
        for j in range(1,p):partitions.add((0,j,p))
        for cuts in partitions:
            pairs=[(j-i,sum(w[i:j])) for i,j in zip(cuts,cuts[1:])]
            g=gcd(q,*(2**a-3**b for a,b in pairs))
            assert charges(xs,cuts)==q//g
            counts['partition']+=1
            for (a,b),(c,d) in combinations(pairs,2):
                D=abs(a*d-b*c)
                if D:
                    assert gcd(2**D-1,3**D-1)%g==0
                    counts['determinant']+=1
        for ell in range(1,p+1):
            if p%ell:continue
            r=p//ell;k=sum(w[:ell])
            if any(sum(w[i:i+ell])!=k for i in range(0,p,ell)):continue
            X,Y=2**ell,3**k
            h=order(Y*pow(X,-1,q)%q,q,r) if q>1 else 1
            assert r%h==0
            counts['equal_block']+=1
            for d in range(1,r+1):
                Q=q//gcd(q,X**d-Y**d)
                for i in range(r):
                    assert (xs[((i+d)%r)*ell]-xs[i*ell]).denominator==Q
                    counts['strides']+=1
                assert (Q==1)==(d%h==0)
            N=2*r+1
            S=sum((F(1,d) for d in range(1,N+1) if q//gcd(q,X**d-Y**d)==1),F(0))
            assert h*S==H(N//h)
            assert H(N)-h*S==H(N)-H(N//h)
            counts['harmonic']+=1

# Separate probes of the full prime-aperture harmonic decomposition.
# This checks an exact identity in the formal coefficients log(prime), not floating logs.
def factor(n):
    p=2;out=[]
    while p*p<=n:
        a=0
        while n%p==0:n//=p;a+=1
        if a:out.append((p,a))
        p+=1
    if n>1:out.append((n,1))
    return out

prime_checks=0
for q in range(1,151,2):
    if q%3==0:continue
    for a,b in [(1,0),(1,1),(2,1),(5,3),(6,2)]:
        X,Y=2**a,3**b
        N=31
        for prime,k in factor(q):
            lhs=F(0);rhs=k*H(N)
            for d in range(1,N+1):
                Q=q//gcd(q,X**d-Y**d);v=0
                while Q%prime==0:Q//=prime;v+=1
                lhs+=F(v,d)
            for j in range(1,k+1):
                P=prime**j;h=order(Y*pow(X,-1,P)%P,P,P)
                rhs-=H(N//h)/h
            assert lhs==rhs
            prime_checks+=1

fixtures=[]
for blocks in [('101000','000011'),('10110','11010','11010'),('01','01')]:
    w=tuple(map(int,''.join(blocks)));xs=replay(w);ell=len(blocks[0]);q=xs[0].denominator;X=2**ell;Y=3**sum(w[:ell]);h=order(Y*pow(X,-1,q)%q,q,len(blocks)) if q>1 else 1
    fixtures.append(dict(blocks=blocks,q=q,Q1=q//gcd(q,X-Y),h=h,states=[str(xs[i]) for i in range(0,len(w),ell)]))
    counts['fixtures']+=1
assert [(x['q'],x['Q1'],x['h']) for x in fixtures]==[(55,1,1),(2617,2617,3),(1,1,1)]
print(json.dumps(dict(counts=counts,prime_checks=prime_checks,fixtures=fixtures),indent=2))
