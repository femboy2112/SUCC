"""Exact finite controls for IA-1 through IA-3. Run under Python 3.10+."""

from collections import Counter
from fractions import Fraction as Q
from math import comb, factorial, lcm
from json import dumps


def tap(n):
    return (Q(4, 8*n-7) - Q(2, 8*n-4)
            - Q(1, 8*n-3) - Q(1, 8*n-2))


def split(n):
    a = 8*n-7
    return Q(6, a*(a+3)) + Q(4, a*(a+4)) + Q(5, a*(a+5))


def force_series(n, t, kick):
    out = [Q()]
    for i in range(1, t+1):
        out.append(16*out[-1]+kick(n+i))
    return out


def circle(x):
    return abs((x+Q(1, 2)) % 1-Q(1, 2))


def big_prime_part(product, bound):
    # Strip all small primes. Composite indices then have no effect.
    for p in range(2, bound+1):
        while product % p == 0:
            product //= p
    return product


def triple(n, s, t, tally):
    f = force_series(n, t, tap)
    x = force_series(0, n, split)[-1] % 1
    y = [16**j*x+f[j] for j in (s, t)]
    a = (16**t-1)*f[s]-(16**s-1)*f[t]
    assert a == (16**t-1)*(y[0]-x)-(16**s-1)*(y[1]-x)
    assert a > 0
    tally['triples'] += 1
    if a < 1:
        tally['small_positive'] += 1
    q = lcm(*range(8*n+1, 8*(n+t)+1))
    assert (comb(8*(n+t), 8*t)*lcm(*range(1, 8*t+1))) % q == 0
    assert q % a.denominator == 0
    prod = 1
    expanded = Q()
    for i in range(1, t+1):
        if i <= s:
            factor = 16**(s-i)*(16**(t-s)-1)
        else:
            factor = -(16**(t-i))*(16**s-1)
        expanded += factor*split(n+i)
        if (i <= s) == (s >= t-s):
            prod *= 8*(n+i)-7
    assert expanded == a
    # Deliberately reverse the second segment's sign.
    assert expanded+2*(16**s-1)*(f[t]-16**(t-s)*f[s]) != a
    heavy = big_prime_part(prod, 8*t)
    d = min(s, t-s)
    m = t-d
    assert prod >= (8*n)**m
    # For this integer check the prime count may safely overcount 2.
    pi = sum(all(k % j for j in range(2, k)) for k in range(2, 8*t+1))
    assert prod <= heavy*factorial(m)*(16*n)**pi
    assert ((16**d-1)*a.denominator) % heavy == 0
    if heavy > 16**d:
        tally['large_prime_certificates'] += 1
    # Finite cases may use either proof, or the actual reduced denominator.
    assert a.denominator > 1
    assert Q(1, q) <= circle(a) <= 2*16**t*max(circle(z-x) for z in y)
    double = -f[s]/(16**s-1)
    assert double == 16**s*double+f[s]
    assert circle(16**t*double+f[t]-double) > 0
    fixed = force_series(n, t, lambda _: tap(n))
    assert (16**t-1)*fixed[s] == (16**s-1)*fixed[t]
    if a != (16**t-1)*f[s]+(16**s-1)*f[t]:
        tally['sign_mutations_rejected'] += 1


def shell(B):
    xs, vs, h, x = [], [], 3, Q()
    for n in range(1, 2*B):
        h = lcm(h, 2*n-1)
        assert tap(n) == split(n)
        x = (16*x+tap(n)) % 1
        if n >= B:
            xs.append(x)
            vs.append(Q(int(h*x), h))
            assert 0 <= x-vs[-1] < Q(1, h)
    out = {}
    for label, points in [('raw', xs), ('cofactor', vs)]:
        grid = lcm(*(p.denominator for p in points))
        assert grid % 2 == 1
        residues = [int(grid*p) for p in points]
        freqs = Counter(residues)
        zero_pairs = sum(k*k for k in freqs.values())
        assert zero_pairs == B  # finite fixtures only
        for c in (1, 16):
            gaps = [(c*(i-j)) % grid for i in residues for j in residues]
            assert gaps.count(0) == zero_pairs
            assert min((min(g, grid-g) for g in gaps if g)) >= 1
        out[label] = {'zero_pairs': zero_pairs, 'grid_bits': grid.bit_length()}
    return out


def main():
    if not __debug__:
        raise RuntimeError('Assertions required for this probe')
    tally = Counter()
    for n in (37, 83, 211, 509):
        for t in (2, 3, 6, 11, 23, 31):
            for s in sorted({1, t//2, t-1}):
                triple(n, s, t, tally)
    assert tally['small_positive'] and tally['large_prime_certificates']
    assert tally['triples'] == tally['sign_mutations_rejected']
    print(dumps({'determinants': tally, 'shells': {B: shell(B) for B in (17, 61, 137)}},
                sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
