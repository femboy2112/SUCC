"""Exact independent checks for reflected CUCC and local completed Weil band.
No nontrivial zero ordinates, numerical sign guesses, or external packages.
The proof of the continuum local bound is analytic, not a grid extrapolation.
"""
from fractions import Fraction as Q
from math import gcd, factorial
from functools import lru_cache
import json

SCALE = 10**30

def lo(x):
    return Q((Q(x)*SCALE).__floor__(), SCALE)

def hi(x):
    return -lo(-Q(x))

class I:
    def __init__(self, a, b=None):
        self.a, self.b = Q(a), Q(a if b is None else b)
        assert self.a <= self.b
    def __add__(self, other):
        z = iv(other)
        return I(lo(self.a+z.a), hi(self.b+z.b))
    __radd__ = __add__
    def __neg__(self):
        return I(-self.b, -self.a)
    def __sub__(self, other):
        return self + -iv(other)
    def __rsub__(self, other):
        return iv(other) + -self
    def __mul__(self, other):
        z = iv(other)
        p = [x*y for x in (self.a,self.b) for y in (z.a,z.b)]
        return I(lo(min(p)), hi(max(p)))
    __rmul__ = __mul__
    def __truediv__(self, other):
        z = iv(other)
        assert z.a > 0
        return self*I(lo(1/z.b),hi(1/z.a))

def iv(x):
    return x if isinstance(x,I) else I(x)

@lru_cache(None)
def log_unit(x):
    assert 1<=x<=2
    t=(x-1)/(x+1)
    s=sum((2*t**(2*k+1)/Q(2*k+1) for k in range(35)), Q())
    return I(lo(s), hi(s+2*t**71/(71*(1-t*t))))

@lru_cache(None)
def logq(x):
    x=Q(x); assert x>0
    k=0
    while x>2: x/=2; k+=1
    while x<1: x*=2; k-=1
    return log_unit(x)+k*log_unit(Q(2))

def atan(x):
    s=sum(((-1)**k*x**(2*k+1)/Q(2*k+1) for k in range(30)),Q())
    return I(lo(s),hi(s+x**61/61))

pi=16*atan(Q(1,5))-4*atan(Q(1,239))
N=32
H=sum((Q(1,j) for j in range(1,N+1)),Q())
# Alternating Euler-Maclaurin remainder for gamma at positive integer N.
g0=I(H-Q(1,2*N)+Q(1,12*N*N)-Q(1,120*N**4)+Q(1,252*N**6))-logq(N)
gamma=I(g0.a-Q(1,240*N**8),g0.b)
contact=gamma+pi/2+3*logq(2)+I(logq(pi.a).a,logq(pi.b).b)
assert (H-logq(N).a)<Q(3,5) and gamma.b<Q(3,5)
assert pi.b<Q(22,7)
assert sum((Q(19,10)**k/factorial(k) for k in range(6)),Q())>Q(44,7)
assert logq(8).a>2 and logq(2).a>Q(5,8)
# For |x|<=5/16, cosh(x)<=1/(1-x^2/2)<3/2.
assert 1/(1-Q(5,16)**2/2)<Q(3,2)

@lru_cache(None)
def exneg(x):
    x=Q(x); assert x>=0
    if x>=128: return I(0,Q(1,2**128))
    k=0
    while x>Q(1,2): x/=2; k+=1
    v=Q(1); s=v
    for j in range(1,40): v=-v*x/j; s+=v
    e=I(lo(s),hi(s-v*x/40))
    for _ in range(k): e=e*e
    return e

@lru_cache(None)
def primitive(r):
    r=abs(Q(r))
    assert r<logq(2).a
    if r==0: return I(0)
    e=exneg(r/2)
    g=-4*(e+I(1)/e-2)+contact*r/2
    J=512
    for j in range(J):
        d=4*j+1
        g+=Q(4,d*d)*(exneg(d*r/2)-1)
    d=4*J+1
    return I(g.a-Q(4,d*d)-Q(1,d),g.b)

def invert(a):
    n=len(a)
    M=[[Q(v) for v in row]+[Q(i==j) for j in range(n)] for i,row in enumerate(a)]
    for i in range(n):
        p=next(j for j in range(i,n) if M[j][i])
        M[i],M[p]=M[p],M[i]
        v=M[i][i]; M[i]=[x/v for x in M[i]]
        for j in range(n):
            if j==i: continue
            v=M[j][i]
            M[j]=[x-v*y for x,y in zip(M[j],M[i])]
    assert all(M[i][j]==(i==j) for i in range(n) for j in range(n))
    return [r[n:] for r in M]

def main():
    rows=[]; cases=0
    for ell in (Q(1,8),Q(1,4),Q(1,2)):
        for h in range(1,17):
            t=Q(h,128)
            if t>min(ell/2,Q(1,8)): continue
            # K(0)-K(t) computed directly from the genuine primitive.
            D=primitive(ell+t)+primitive(ell-t)-2*primitive(ell)-2*primitive(t)
            assert D.a>t/8
            rows.append(dict(ell=str(ell),t=str(t),lower=str(D.a),upper=str(D.b)))
            cases+=1
    inverse_cases=0
    for n in range(1,15):
        for h in range(n):
            d=gcd(n,2*h); l=n//d
            # All calculations on the original cyclic matrix, not a closed Green column.
            A=[[Q(2*(i==j)-((i-j-2*h)%n==0)-((i-j+2*h)%n==0),4) for j in range(n)] for i in range(n)]
            P=[[Q((i-j)%d==0,l) for j in range(n)] for i in range(n)]
            B=invert([[A[i][j]+P[i][j] for j in range(n)] for i in range(n)])
            G=[[B[i][j]-P[i][j] for j in range(n)] for i in range(n)]
            assert sum(G[i][i] for i in range(n))==Q(d*(l*l-1),3)
            assert all(sum(A[i][k]*G[k][j] for k in range(n))==Q(i==j)-P[i][j] for i in range(n) for j in range(n))
            inverse_cases+=1
    print(json.dumps(dict(interval_cases=cases,inverse_cases=inverse_cases,rows=rows),indent=2))

if __name__=='__main__': main()
