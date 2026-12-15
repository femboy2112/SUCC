#!/usr/bin/env python3
"""Exact integer/rational circle Gram and sine reachability coefficients."""
from fractions import Fraction as F
from math import gcd
import json

def mobius(n):
    p=2;sgn=1
    while p*p<=n:
        if n%p==0:
            n//=p;sgn=-sgn
            if n%p==0:return 0
        p+=1
    return -sgn if n>1 else sgn

def divisors(n):return [d for d in range(1,n+1) if n%d==0]
def J2(n):
    return sum(mobius(n//d)*d*d for d in divisors(n))
def main():
    N=200
    ds=[[]]+[divisors(n) for n in range(1,N+1)]
    J=[0]+[J2(n) for n in range(1,N+1)]
    checks=0
    for m in range(1,N+1):
        for n in range(1,N+1):
            assert sum(J[d] for d in ds[gcd(m,n)])==gcd(m,n)**2
            checks+=1
    # independent innovation combinations: inner product of divisor Möbius vectors.
    for m in range(1,33):
        for n in range(1,33):
            dot=sum(mobius(m//a)*mobius(n//b)*gcd(a,b)**2 for a in ds[m] for b in ds[n])
            assert dot==(J[n] if m==n else 0)
    total=F(0);rows=[]
    for n in range(1,N+1):
        total+=F(mobius(n)**2,J[n])
        rows.append(dict(N=n,innovation_normalized=str(F(J[n],n*n)),
            sine_distance_exact=f"1 - (6/pi^2)*({total})"))
    # A fake independent 6 cannot be admitted as third actual prime address:
    assert J[6]==J[2]*J[3] and F(J[6],36)==F(3,4)*F(8,9)
    assert sum(J[d] for d in ds[6])==36
    return dict(status="exact circle bank passed",gcd_gram_cases=checks,orthogonal_innovation_cases=1024,
      convention="Unit normalized Gram K_mn=gcd²/(mn); target sqrt(2)sin(2pi x). Constant target residual always 1.",
      distances=rows)
if __name__=="__main__":print(json.dumps(main(),indent=2))
