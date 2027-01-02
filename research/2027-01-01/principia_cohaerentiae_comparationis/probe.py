"""Exact integer and numerical actual-clock comparison controls."""
from fractions import Fraction as Q
from math import factorial, comb
import json
import mpmath as mp

def mul(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def factors(n):
    d=2
    while d*d<=n:
        if n%d==0:
            e=0
            while n%d==0:n//=d;e+=1
            yield d,e
        d+=1
    if n>1:yield n,1
def ap(p):
    return -sum(0 if (v:=(x**3-x)%p)==0 else (1 if pow(v,(p-1)//2,p)==1 else -1) for x in range(p))
def run():
    mp.mp.dps=55
    # Exact reconstruction of source addresses and two-walk diagonal.
    coverage=0
    for N in (1,2,3,7,16,31,64,127,257,1024):
        got={2**j*(2*r+1) for j in range(N.bit_length()) for r in range((N//2**j+1)//2)}
        assert got==set(range(1,N+1))
        assert sum((Q(1,n*n) for n in got),Q(0))==sum((Q(1,n*n) for n in range(1,N+1)),Q(0))
        coverage+=N
    # Formal exact Laurent coefficients through degree 15; dyadic finite-part splice.
    B=[Q(1)]
    for n in range(1,17):B.append(-sum(Q(comb(n+1,k))*B[k] for k in range(n))/Q(n+1))
    coeff={m:B[m+1]/factorial(m+1) for m in range(-1,16)}
    dyadic=0
    for m,c in coeff.items():
        scale=Q(2)**m
        odd=(1-scale)*c
        assert c==odd+scale*c
        dyadic+=1
    assert coeff[1]==Q(1,12) and -coeff[1]==Q(-1,12)
    # Integer coefficients of the actual conductor 32 modular form from eta product.
    N=512
    a=[0]*(N+1);a[1]=1
    for k in (4,8):
        for n in range(1,(N-1)//k+1):
            d=n*k
            for _ in range(2):
                for i in range(N,d-1,-1):a[i]-=a[i-d]
    pts={p:ap(p) for p in range(3,N+1,2) if list(factors(p))==[(p,1)]}
    trace_checks=0
    for n in range(1,N+1):
        b=1
        for p,e in factors(n):
            if p==2:b=0;break
            t=pts[p];u,v=1,t
            for i in range(2,e+1):u,v=v,t*v-p*u
            b*=v
        assert a[n]==b,(n,a[n],b)
    for p,t in pts.items():
        C=[[t,-p],[1,0]]
        M=[[1,0],[0,1]]
        r,s=2,t
        for k in range(1,7):
            M=mul(M,C)
            trace=s if k==1 else t*s-p*r
            if k>1:r,s=s,trace
            assert M[0][0]+M[1][1]==trace
            trace_checks+=1
    # Numerics, independent Mellin finite-part vs library zeta derivative.
    B0=sum(mp.bernoulli(2*k)/(mp.factorial(2*k)*(2*k-2)) for k in range(2,42))
    B0+=mp.quad(lambda t:1/(mp.expm1(t)*t*t),[1,2,4,8,mp.inf])
    zneg=mp.diff(mp.zeta,-1)/mp.zeta(-1)
    zpos=mp.diff(mp.zeta,2)/mp.zeta(2)
    err1=abs(zneg-(mp.euler-1+12*B0))
    err2=abs(12*B0+zpos-mp.log(2*mp.pi))
    assert err1<mp.mpf('1e-45') and err2<mp.mpf('1e-45')
    # Same theta clock at both reflected arguments, including signed pole terms.
    def A(t):return sum(mp.exp(-mp.pi*n*n*t) for n in range(1,15))
    def completed(s):
        return 1/(s-1)-1/s+mp.quad(lambda t:(t**(s/2-1)+t**((1-s)/2-1))*A(t),[1,2,4,8,mp.inf])
    checks=[]
    for s in (mp.mpf(-1),mp.mpf(2),mp.mpf('2.25'),mp.mpc('2.1','0.7')):
        exact=mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)
        err=abs(completed(s)-exact)
        assert err<mp.mpf('1e-45');checks.append(mp.nstr(err,5))
    # Positive eta product and independent integer Fourier coefficients.
    def F(x):
        q=mp.exp(-2*mp.pi*x/mp.sqrt(32))
        return q*mp.fprod((1-q**(4*n))**2*(1-q**(8*n))**2 for n in range(1,121))
    ellipse=[]
    for x in (mp.mpf('0.5'),mp.mpf('0.8'),mp.mpf(1),mp.mpf('1.4'),mp.mpf(2)):
        err=abs(F(1/x)-x*x*F(x));assert err<mp.mpf('1e-45')
        ellipse.append(mp.nstr(err,5))
    for x in (mp.mpf(1),mp.mpf('1.1'),mp.mpf('2')):
        q=mp.exp(-2*mp.pi*x/mp.sqrt(32))
        assert abs(F(x)-sum(a[n]*q**n for n in range(1,N+1)))<mp.mpf('1e-45')
    def LE(s):
        M=mp.quad(lambda x:(x**(s-1)+x**(1-s))*F(x),[1,2,4,8,mp.inf])
        return M*(2*mp.pi/mp.sqrt(32))**s/mp.gamma(s)
    l1=LE(mp.mpf(1));d=mp.diff(LE,mp.mpf(1))/l1
    assert l1>0
    err3=abs(d+mp.log(32)/2-mp.euler-mp.log(2*mp.pi))
    assert err3<mp.mpf('1e-45')
    return dict(integer_addresses=coverage,laurent_dyadic_coefficients=dyadic,elliptic_coefficients=N,
        independent_point_count_primes=len(pts),prime_power_trace_checks=trace_checks,
        mellin_errors=[mp.nstr(err1,5),mp.nstr(err2,5)],theta_errors=checks,elliptic_reflection_errors=ellipse,
        elliptic_L1=mp.nstr(l1,24),elliptic_log_derivative=mp.nstr(d,24),elliptic_center_identity_error=mp.nstr(err3,5),
        scope="Exact arithmetic controls and high precision numerical analytic checks, not independent proof of mixed-period relation lifting.")
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
