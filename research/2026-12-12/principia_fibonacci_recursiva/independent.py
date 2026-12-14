"""Exact independent arithmetic checks; high-precision analytic smoke checks."""
from fractions import Fraction as F
from math import gcd, isqrt
import hashlib
import json
import mpmath as mp


def golden_a(n):
    # Integer binary search of k < phi*n, independent of the JS square-root algorithm.
    lo, hi = n, 2*n
    while hi-lo > 1:
        k = (lo+hi)//2
        if (2*k-n)**2 < 5*n*n:
            lo = k
        else:
            hi = k
    return lo


def log_interval(x, terms=32):
    # Exact rational atanh series and geometric tail, for 1 <= x <= 2.
    assert 1 <= x <= 2
    t = (x-1)/(x+1)
    s = sum((2*t**(2*j+1)/F(2*j+1) for j in range(terms)), F(0))
    return s, s+2*t**(2*terms+1)/((2*terms+1)*(1-t*t))


def main():
    w = '1'
    while len(w) < 90000:
        w = ''.join('10' if a=='1' else '1' for a in w)
    holdout = 0
    for n in range(60001,90001):
        k = golden_a(n+1)-(n+1)
        d = k-(golden_a(n)-n)
        assert d == int(w[n-1])
        parent = k if d else n-k
        assert 1 <= parent < n
        assert golden_a(parent)+(0 if d else parent) == n
        holdout += 1

    # Direct cumulative solve of the mean-zero potential for general rational clocks.
    green_cases = green_sites = 0
    for q in range(7,42):
        for p in range(1,q):
            if gcd(p,q)!=1:
                continue
            f = [q*((n+1)*p//q-n*p//q)-p for n in range(q)]
            V = [0]
            for a in f[:-1]:
                V.append(V[-1]-a)
            assert V[-1]-V[0] == f[-1]
            mean = F(sum(V),q)
            potential = [(F(v)-mean)/q for v in V]
            assert sum(v*v for v in potential)/q == F(q*q-1,12*q*q)
            assert sum(potential)==0
            green_cases += 1
            green_sites += q

    # Rigorous rational interval for the golden Shannon entropy; no floating log.
    den = 10**30
    root = isqrt(5*den*den)
    l, h = (F(root,den)-1)/2,(F(root+1,den)-1)/2
    loglo,_ = log_interval(1/h)
    _,loghi = log_interval(1/l)
    elo,ehi = (2-h)*loglo,(2-l)*loghi
    rational_excess = []
    for N in (127,511,1023):
        S = sum((F(1,golden_a(n))+F(1,golden_a(n)+n)-F(1,n) for n in range(1,N+1)),F(0))
        assert S < elo <= ehi < S+F(2,N)
        rational_excess.append(N)

    # High-precision smoke checks: separate exact analytic bounds in README.
    mp.mp.dps = 65
    alpha = (mp.sqrt(5)-1)/2
    beta = 1-alpha
    H = -alpha*mp.log(alpha)-beta*mp.log(beta)
    N=4096
    ab = [(golden_a(n),golden_a(n)+n) for n in range(1,N+1)]
    eprime = mp.fsum((mp.log(n)+H)/n-mp.log(a)/a-mp.log(b)/b for n,(a,b) in enumerate(ab,1))
    M2 = alpha*mp.log(alpha)**2+beta*mp.log(beta)**2
    gamma_est = (eprime+M2/2)/H
    gamma_bound = 2*(2+mp.log(N)+2*mp.log(1/alpha))/(N*H)
    assert abs(gamma_est-mp.euler) < gamma_bound
    complex_checks = []
    for s in (mp.mpf(2), mp.mpf(3), mp.mpc('1.5','2'), 1+2j*mp.pi/mp.log(1/alpha), 1+4j*mp.pi/mp.log(1/alpha)):
        E = mp.fsum(mp.power(a,-s)+mp.power(b,-s)-(mp.power(alpha,s)+mp.power(beta,s))*mp.power(n,-s) for n,(a,b) in enumerate(ab,1))
        sig=mp.re(s)
        target = (1-mp.power(alpha,s)-mp.power(beta,s))*mp.zeta(s)
        tail=2*abs(s)/(sig*N**sig)
        assert abs(E-target)<tail
        complex_checks.append({'s':str(s),'error':mp.nstr(abs(E-target),9),'tail':mp.nstr(tail,9)})
    # Independent digamma and finite Fourier log at roots of unity.
    dft_cases = 0
    dft_max = mp.mpf(0)
    for p,q in ((3,5),(5,8),(8,13),(13,21),(21,34),(34,55),(55,89),(89,144)):
        w = [mp.mpf((n+1)*p//q-n*p//q)-mp.mpf(p)/q for n in range(q)]
        dig = -mp.fsum(w[r%q]*mp.digamma(mp.mpf(r)/q) for r in range(1,q+1))/q
        root=mp.exp(2j*mp.pi/q)
        # Direct transform of marked samples, not the Cassini formula.
        c=[mp.fsum(w[n]*root**(-l*n) for n in range(q))/q for l in range(1,q)]
        poly=-mp.fsum(c[l-1]*mp.log(1-root**l) for l in range(1,q))
        assert abs(dig-poly)<mp.mpf('1e-57')
        dft_max=max(dft_max,abs(dig-poly)); dft_cases+=1
    result = dict(golden_holdout=holdout,green_cases=green_cases,green_sites=green_sites,
        rational_excess_N=rational_excess, gamma_estimate=mp.nstr(gamma_est,15),
        gamma_tail_bound=mp.nstr(gamma_bound,10),complex_smoke=complex_checks,
        cyclotomic_log_smoke=dft_cases,max_log_discrepancy=mp.nstr(dft_max,8))
    print(json.dumps(result,sort_keys=True))

if __name__=='__main__': main()
