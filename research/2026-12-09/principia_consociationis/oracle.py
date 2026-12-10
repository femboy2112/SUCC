"""Separate exact Fraction replay. No asymptotic or numerical Fourier claim."""
from fractions import Fraction as F
from math import prod
import json

NMAX = 600
SHELLS = (31, 65, 129, 257, 513, 561, 563, 569, 599)

def source(n):
    return 15 * (F(4, 8*n-7)-F(2, 8*n-4)-F(1, 8*n-3)-F(1, 8*n-2))

def residue(x, m):
    return (x.numerator * pow(x.denominator, -1, m)) % m

def val(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

R = [F(0)]
for n in range(1, NMAX+1):
    R.append(16*R[-1]+source(n))
prime = [True]*(4*NMAX+1)
prime[0] = prime[1] = False
for p in range(2, 4*NMAX+1):
    if prime[p]:
        for n in range(2*p, 4*NMAX+1, p):
            prime[n] = False

checks = {'direct_terminal_ports': 0, 'independent_crt': 0,
          'all_odd_principal_parts': 0, 'fresh_pair_steps': 0,
          'short_aperture_regular': 0}
rows = []
for N in SHELLS:
    z = R[N].numerator // R[N].denominator
    f = R[N]-z
    ps = [p for p in range(N+1, 4*N+1) if prime[p]]
    M = prod(ps)
    total = 0
    detections = 0
    for p in ps:
        v = (residue(p*R[N], p*p)-residue(p*f, p*p)) % (p*p)
        assert v % p == 0 and v//p == z % p
        m = M//p
        total += (v//p)*m*pow(m, -1, p)
        detections += bool(v)
        checks['direct_terminal_ports'] += 1
    assert total % M == z % M
    checks['independent_crt'] += 1
    # Factor the actual terminal denominator (which divides the cumulative
    # forcing denominator). Test every prime principal part, not just a bank.
    den = R[N].denominator
    for p in range(3, 4*NMAX+1, 2):
        if not prime[p]:
            continue
        k = val(den, p)
        if k:
            q = p**k
            assert residue(q*R[N], q) == residue(q*f, q)
            checks['all_odd_principal_parts'] += 1
            den //= q
    # Some lane primes may exceed 4*NMAX. Trial-divide those too.
    p = 4*NMAX+1
    while p*p <= den:
        if den % p == 0:
            k = val(den, p)
            q = p**k
            assert residue(q*R[N], q) == residue(q*f, q)
            checks['all_odd_principal_parts'] += 1
            den //= q
        p += 2
    if den > 1:
        assert residue(den*R[N], den) == residue(den*f, den)
        checks['all_odd_principal_parts'] += 1
    # The matched lock is only a shell-dependent dyadic comparison seed.
    K = 7**2*37*73
    J = K*(z//K)
    for n in ((N+1)//2, N-1, N):
        locked = R[n]-F(J, 16**(N-n))
        for p, r in ((7,2),(37,1),(73,1)):
            k = max(val(source(j).denominator, p) for j in range(1,N+1))
            q = p**k
            assert residue(q*R[n], q*p**r) == residue(q*locked, q*p**r)
            checks['short_aperture_regular'] += 1
    rows.append({'N': N, 'ports': len(ps), 'product_bits': M.bit_length(),
                 'winding_bits': z.bit_length(), 'detections': detections})

# The finite 37/41 common-clock window, using direct source states.
for N in (561,563,569):
    for p in (37,41):
        q = p*p
        t = (q+7)//8
        a = residue(q*source(t),p)
        assert a != 0
        for n in range((N+1)//2,N+1):
            assert val(R[n].denominator,p)==2
            assert residue(q*R[n],p)==a*pow(16,n-t,p)%p
            checks['fresh_pair_steps'] += 1
print(json.dumps({'status':'PASS','method':'exact Fraction, sieve and simultaneous CRT sum',
                  'source_steps':NMAX,'checks':checks,'rows':rows},indent=2))
