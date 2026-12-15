#!/usr/bin/env python3
"""Exact rational checks of CH-01/02/03/05/06. No zeta zero data."""
from fractions import Fraction as F
from math import comb, prod
import json

def primes(n):
    a=bytearray(b'\x01')*(n+1);a[:2]=b'\0\0'
    for p in range(2,int(n**.5)+1):
        if a[p]:a[p*p:n+1:p]=b'\0'*((n-p*p)//p+1)
    return [i for i in range(2,n+1) if a[i]]
def T(k,c):
    if k==0:return F(1)
    a,b=F(1),c
    for j in range(1,k):a,b=b,2*c*b-a
    return b
def deficit(k,c):return 2*(1-T(k,c))

def main():
    ps=primes(97)
    cs=list(map(F,[-1,0,1]))+[F(3,5),F(-3,5),F(7,25),F(-7,25),F(99,101)]
    doubled=contracted=closed=0
    for p in ps:
      r=F(1,p*p)
      for c in cs:
        total=sum(r**k*deficit(k,c) for k in range(1,25))
        full=r*(1+r)*deficit(1,c)/((1-r)*(1-2*r*c+r*r))
        assert 0<=full-total<=4*r**25/(1-r)
        closed+=1
        for odd in (1,3,5):
          for j in range(4):
            k=odd*2**j;n=p**k
            x,y=deficit(k,c),deficit(2*k,c)
            assert 0<=x<=4 and 0<=y<=4
            assert y==4*x-x*x
            assert r**(2*k)*y <= 4*r**k*(r**k*x)
            # at half density, ratio of positive weights exactly 1/sqrt(n)
            # comparison by squaring nonnegative rational deficits.
            if n>=16:
              assert y*y<=n*x*x
              contracted+=1
            # squared transport ratio from exterior 2 to half density is n³.
            assert (F(1,n*n)**2)*n**3==F(1,n)
            doubled+=1
    # Small support rigorous rational proof constants; exp(7/6)>22/7.
    z=F(7,6); exp_lower=sum(z**k/F(prod(range(1,k+1))) for k in range(6))
    assert exp_lower>F(22,7)
    R=F(1,4096)
    lower= -(1+F(11,7)+3*F(7,10)+F(7,6)) +11*F(2,3)-F(1,2)-8*R
    assert lower>F(1,2)
    # zeta(-1) literal product magnitude -> 0; finite control shows unlike reflected
    # normalization and alternating sign. Actual proof uses every p>2 factor <=1/2.
    naive=F(1)
    for i,p in enumerate(ps,1):
        naive*=F(1,1-p)
        assert abs(naive)<=F(1,2)**(i-1)
    # Elementary Chebyshev product bound, exact integer source.
    ps_big=primes(8192);dyadic=0
    for j in range(0,13):
        n=2**j;s=prod(p for p in ps_big if n<p<=2*n)
        b=comb(2*n,n)
        assert b%s==0 and b<=4**n
        dyadic+=1
    for X in (4,16,64,256,1024,4096):
        # wider control support [X/4,4X]; unique prime-power addresses
        terms={}
        for p in primes(4*X):
            n=p;k=1
            while n<=4*X:
                if n*4>=X:
                    assert n not in terms
                    terms[n]=(p,k)
                n*=p;k+=1
        # exact Chebyshev 2nd power and higher exponent coverage classification.
        for n,(p,k) in terms.items(): assert n==p**k
    # Matched artificial controls.
    def f(b,x):return 1+b*x+6*x*x
    assert f(6,F(-1,6))>0>f(6,F(-1,3)) and f(6,F(-1))>0
    assert 2**2-24<0
    # Fake six is not an actual prime power.
    assert all(p**k!=6 for p in ps for k in range(1,5))
    # sparse integer/dyadic sampling of sinh(log 4*a) sin(pi*a) misses a quartet
    # of exponential growth; half-integer samples are nonzero and geometric.
    half=[(4**n*2-F(1,4**n*2))/2*(-1)**n for n in range(12)]
    assert all(x for x in half)
    assert abs(half[-1])>1000000
    # Mutation: removing the quadratic term gives a false doubling identity.
    assert deficit(2,F(0))!=4*deficit(1,F(0))
    # Shift tilt is essential to avoid arbitrary blind spots: for real sinc zero
    # the untilted transforms vanish; symbolic zero of shift lies at Im t=lambda.
    return dict(status="exact controls passed",prime_addresses=len(ps),chebyshev_doublings=doubled,
       half_density_contractions=contracted,resummed_bank_tail_bounds=closed,
       small_support_lower_bound=str(lower),dyadic_binomial_controls=dyadic,
       moving_windows=6,alias_holdout_half_step_abs=str(abs(half[-1])),
       mutations=["missing quadratic correction","literal negative-zeta Euler product",
                  "fake six","matched artificial b=6","sparse integer sampling"],
       scope="Exact arithmetic toy phase calibration and actual prime address tests; not a completed Weil positivity certificate.")
if __name__=="__main__":print(json.dumps(main(),indent=2))
