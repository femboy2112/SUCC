"""Outward rational source-only Cayley passivity coefficients at s0=8.
No nontrivial zero data; no external libraries. Exact tests of toy controls.
"""
from fractions import Fraction as Q
from math import comb, factorial, isqrt
from functools import lru_cache
import json
S=10**36

def down(x): return Q((Q(x)*S).__floor__(), S)
def up(x): return -down(-Q(x))
class I:
    def __init__(self,a,b=None):
        self.a,self.b=Q(a),Q(a if b is None else b)
        assert self.a<=self.b
    def __add__(self,o):
        o=iv(o);return I(down(self.a+o.a),up(self.b+o.b))
    __radd__=__add__
    def __neg__(self): return I(-self.b,-self.a)
    def __sub__(self,o): return self+-iv(o)
    def __rsub__(self,o): return iv(o)+-self
    def __mul__(self,o):
        o=iv(o);v=[x*y for x in (self.a,self.b) for y in (o.a,o.b)]
        return I(down(min(v)),up(max(v)))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=iv(o);assert o.a>0 or o.b<0
        return self*I(down(1/o.b),up(1/o.a))
    def absmax(self):return max(abs(self.a),abs(self.b))
    def out(self):return [str(self.a),str(self.b)]
def iv(x):return x if isinstance(x,I) else I(x)
@lru_cache(None)
def logunit(x):
    assert 1<=x<=2
    t=(x-1)/(x+1);v=sum((2*t**(2*k+1)/Q(2*k+1) for k in range(34)),Q())
    return I(down(v),up(v+2*t**69/(69*(1-t*t))))
@lru_cache(None)
def logq(x):
    x=Q(x);assert x>0;k=0
    while x>=2:x/=2;k+=1
    while x<1:x*=2;k-=1
    return logunit(x)+k*logunit(Q(2))
def atan(t):
    v=sum(((-1)**k*t**(2*k+1)/Q(2*k+1) for k in range(40)),Q())
    return I(down(v),up(v+t**81/81))
pi=16*atan(Q(1,5))-4*atan(Q(1,239))
logpi=I(logq(pi.a).a,logq(pi.b).b)
N0=64
H=sum((Q(1,k) for k in range(1,N0+1)),Q())
# Euler-Maclaurin bound for gamma with the next term as absolute remainder.
g=I(H-Q(1,2*N0)+Q(1,12*N0**2)-Q(1,120*N0**4)+Q(1,252*N0**6))-logq(N0)
gamma=I(g.a-Q(1,240*N0**8),g.b)

def gamma_sum(s,M=64):
    # Sum j>=4 j^-s, s>=2. EM through B8, with remainder <= |last term|.
    head=sum((Q(1,j**s) for j in range(4,M+1)),Q())
    v=head+Q(1,(s-1)*M**(s-1))-Q(1,2*M**s)
    def rise(k):
        a=1
        for j in range(k):a*=s+j
        return a
    v+=Q(s,12*M**(s+1))-Q(rise(3),720*M**(s+3))+Q(rise(5),30240*M**(s+5))-Q(rise(7),1209600*M**(s+7))
    err=Q(rise(7),1209600*M**(s+7))
    return I(v-err,v+err)

def prime_powers(N):
    # Independent sieve, no zero ordinates.
    sieve=bytearray(b'\x01')*(N+1);sieve[:2]=b'\x00\x00'
    for p in range(2,isqrt(N)+1):
        if sieve[p]:sieve[p*p:N+1:p]=b'\x00'*((N-p*p)//p+1)
    out=[]
    for p in range(2,N+1):
        if sieve[p]:
            n=p
            while n<=N:out.append((n,p));n*=p
    return sorted(out)

def prime_tail(k,N):
    L=logq(N);assert L.a>Q(k+1,8)
    power=[iv(1)]
    for _ in range(k+1):power.append(power[-1]*L)
    # Integral_N^infty (log x)^(k+1) x^-8 dx.
    return (sum((Q(factorial(k+1),factorial(k+1-j)*7**(j+1))*power[k+1-j] for j in range(k+2)),iv(0))*Q(1,N**7)).b

def source_coeffs(K=6,N=4096,mode='true'):
    tape=prime_powers(N);assert (6,6) not in tape and (49,7) in tape
    if mode=='fake6':tape=tape+[(6,6)]
    sums=[iv(0) for _ in range(K+1)]
    for n,p in tape:
        ln=logq(n); v=logq(p)*Q(1,n**8)
        if mode=='wrong_density':
            r=isqrt(n*S*S);v=v*I(Q(S,r+1),Q(S,r))
        for k in range(K+1):sums[k]=sums[k]+v;v=v*ln
    cs=[]
    for k in range(K+1):
        tail=prime_tail(k,N);s=I(sums[k].a,sums[k].b+tail)
        pole=(-1)**k*(Q(1,8**(k+1))+Q(1,7**(k+1)))
        arch=(Q(11,6)-gamma-logpi)*Q(1,2) if k==0 else (-1)**(k+1)*gamma_sum(k+1)*Q(1,2**(k+1))
        cs.append(pole+arch+(-1)**(k+1)*s*Q(1,factorial(k)))
    bs=[cs[0]]+[sum((comb(n-1,k-1)*15**k*cs[k] for k in range(1,n+1)),iv(0)) for n in range(1,K+1)]
    return cs,bs

def toeplitz_ldl(b,n):
    L=[[iv(int(i==j)) for j in range(n)]for i in range(n)];d=[]
    for j in range(n):
        p=b[0]-sum((L[j][k]*L[j][k]*d[k] for k in range(j)),iv(0))
        if p.a<=0:return False,d+[p]
        d.append(p)
        for i in range(j+1,n):
            L[i][j]=(b[i-j]*Q(1,2)-sum((L[i][k]*L[j][k]*d[k] for k in range(j)),iv(0)))/p
    return True,d

def toy():
    # Even real function with centered poles ±1/4±i. Exact rational complex arithmetic.
    def cm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    def ci(a):d=a[0]**2+a[1]**2;return (a[0]/d,-a[1]/d)
    def add(a,b):return (a[0]+b[0],a[1]+b[1])
    w=[(Q(d,4),Q(g))for d in (-1,1)for g in (-1,1)]
    def m(z):return sum((ci((z[0]-x,z[1]-y))[0] for x,y in w),Q())
    assert m((Q(1,4)-Q(1,1000),Q(1)))<0
    assert all(m((Q(a,2),Q(b,3)))>0 for a in range(1,9)for b in range(-15,16))
    a=Q(15,2);b0=m((a,Q(0)))
    cs=[]
    for x,y in w:
        inv=ci((a-x,-y));r=cm((-(a+x),-y),inv)
        c=cm(inv,inv);c=(-2*a*c[0],-2*a*c[1]);cs.append([c,r])
    first=None
    for n in range(1,401):
        b=sum((c[0]for c,r in cs),Q())
        if abs(b)>2*b0:first=n;break
        cs=[[cm(c,r),r]for c,r in cs]
    assert first is not None
    # Exact integer-clock indefinite correlation, fully computable.
    for n in range(2,65,2):
        K=(-1)**(n//2)*(Q(3,2)**n+Q(2,3)**n)/2
        assert 1-K*K<0
    return {'first_cayley_pair_failure':first,'negative_real_response':str(m((Q(249,1000),Q(1)))),'strong_damping_positive_grid':248,'computable_indefinite_pairs':32}

def main():
    c,b=source_coeffs();assert b[0].a>0
    assert all(x.absmax()<2*b[0].a for x in b[1:])
    results=[]
    for n in range(2,len(b)+1):
        ok,d=toeplitz_ldl(b,n);results.append({'size':n,'certified':ok,'pivot_lower':[str(x.a)for x in d]})
    # Explicit source mutants: prove their value at the base differs, not assume negativity.
    _,fake=source_coeffs(mode='fake6');_,wrong=source_coeffs(mode='wrong_density')
    assert fake[0].b<b[0].a and wrong[0].a>b[0].b
    print(json.dumps({'center':'15/2','dirichlet_s0':8,'prime_tape_cutoff':4096,'coefficients':[x.out()for x in b],'pair_certificates':len(b)-1,'toeplitz':results,'fake6_b0':fake[0].out(),'wrong_density_b0':wrong[0].out(),'toy':toy()},indent=2))
if __name__=='__main__':main()
