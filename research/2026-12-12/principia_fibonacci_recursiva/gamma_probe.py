"""Exact arithmetic checks and high precision smoke tests; not interval certificates."""
from fractions import Fraction as F
from math import isqrt
import mpmath as mp
import json


def golden_floor(n):
    return (isqrt(5*n*n)-n)//2


def fibs(limit):
    a,b=1,2
    while b<=limit:
        yield a,b
        a,b=b,a+b


def main():
    # Centered rational potentials, exact integer partial sums, Cassini reflection.
    clocks=sites=orbits=0
    for p,q in fibs(50000):
        v=[2*((n*p)%q)-(q-1) for n in range(q)]
        assert sum(v)==0
        cumul=0
        for i in range(1,q+1):
            cumul+=v[i%q]
            # Conservative Fibonacci-block bound 5*(1+ceil(log_2(N+1))*2).
            assert abs(cumul)<=2*q*5*(1+2*(i+1).bit_length())
            a=(i+1)*p//q-i*p//q
            assert v[i%q]-v[(i+1)%q]==2*(q*a-p)
            sites+=1
        # Weighted value at s=0, expressed in exact rational arithmetic.
        # Use exact numerator of D(0) instead, including even q.
        assert -2*sum(r*(q*((r+1)*p//q-r*p//q)-p) for r in range(1,q+1))==q*(2*p-q+1)
        inv=pow(p,-1,q)
        for h in range(1,q):
            r=(-inv*h)%q
            if (-inv)*(-inv)%q==q-1:
                assert (-inv*r)%q==q-h
                orbits+=1
        clocks+=1
    # High-precision gamma reflection and normalized product checks.
    mp.mp.dps=55
    reflection_checks=0
    for p,q in fibs(144):
        inv=pow(p,-1,q); w=mp.exp(2j*mp.pi/q)
        for h in range(1,q):
            r=(-inv*h)%q; x=mp.mpf(h)/q; y=mp.mpf(r)/q
            lhs=(1-w**h)/(1-w**r)
            rhs=mp.exp(mp.pi*1j*(x-y))*mp.gamma(y)*mp.gamma(1-y)/(mp.gamma(x)*mp.gamma(1-x))
            assert abs(lhs-rhs)<mp.mpf('1e-49')
            reflection_checks+=1
    points=[mp.mpf('0.25'),mp.mpf('1.3'),mp.mpc('0.4','0.8'),mp.mpf('-1.4')]
    errors=[]
    for p,q in list(fibs(2584))[-5:]:
        m=q//2
        scale=q*mp.sin(mp.pi*m/q)/mp.pi
        es=[]
        for z in points:
            # Product, not logarithm, retains signs for negative real z.
            g=scale**z*mp.fprod(mp.sin(mp.pi*n/q)/mp.sin(mp.pi*(n+z)/q) for n in range(1,m+1))
            es.append(abs(g/mp.gamma(1+z)-1))
        gamma_slope=mp.log(scale)-mp.pi/q*mp.fsum(mp.cot(mp.pi*n/q) for n in range(1,m+1))
        errors.append({'q':q,'max_relative_error':mp.nstr(max(es),10),'slope_error':mp.nstr(abs(gamma_slope+mp.euler),10)})
    assert max(es)<mp.mpf('.003') and abs(gamma_slope+mp.euler)<mp.mpf('.003')
    # Independent convergent-series vs finite rational weighted Gamma finite part.
    N=100000
    lam=(mp.sqrt(5)-1)/2
    target=mp.fsum((n*lam-golden_floor(n)-mp.mpf('.5'))*mp.log1p(-mp.mpf(1)/n) for n in range(2,N+1))
    parts=[]
    for p,q in list(fibs(2584))[-5:]:
        d0=mp.mpf(2*p-q+1)/(2*q)
        g=mp.fsum(mp.mpf(q*((r+1)*p//q-r*p//q)-p)/q*mp.loggamma(mp.mpf(r)/q) for r in range(1,q+1))-mp.log(q)*d0
        parts.append({'q':q,'difference_from_truncated_irrational':mp.nstr(abs(g-target),10)})
    assert abs(g-target)<mp.mpf('.02')
    print(json.dumps(dict(clocks=clocks,exact_sites=sites,quarter_turn_labels=orbits,reflection_smoke_checks=reflection_checks,gamma_product_smoke=errors,weighted_gamma_smoke=parts,irrational_truncation=mp.nstr(target,15)),indent=2))

if __name__=='__main__': main()
