"""Exact finite tests of IS-1 to IS-3. Run with assertions enabled."""

from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations
from json import dumps
from math import lcm, prod


@lru_cache(None)
def factors(u):
    f = Counter()
    p = 2
    while p*p <= u:
        while u % p == 0:
            f[p] += 1
            u //= p
        p += 1
    if u > 1:
        f[u] += 1
    return f


def addresses(n):
    return [8*n-d for d in (7, 4, 3, 2)]


def tap(n):
    return sum(Q(a, u) for a, u in zip((4, -2, -1, -1), addresses(n)))


def data(start, w, seed):
    pp = [u for n in range(start, start+w) for u in addresses(n)]
    assert len(set(pp)) == 4*w
    lifted = {start: seed}
    for n in range(start+1, start+w):
        lifted[n] = 16*lifted[n-1] + tap(n)
    high = [p for u in pp for p in factors(u) if p > 8*w]
    assert len(high) == len(set(high))
    power = prod(p**(e-1) for u in pp for p, e in factors(u).items())
    return lifted, set(high), power, lcm(*pp)


def witness(matching):
    a = Counter(m-n for n, m in matching)
    d, freq = a.most_common(1)[0]
    if 3*freq >= len(matching):
        g = sorted((n, m) for n, m in matching if m-n == d)
        return [g[0], g[-1]], [16**(g[-1][0]-g[0][0]), -1]
    first = min(matching)
    d1 = first[1]-first[0]
    last = max((n, m) for n, m in matching if m-n != d1)
    d2 = last[1]-last[0]
    third = next((n, m) for n, m in matching if m-n not in (d1, d2))
    pairs = [first, last, third]
    x, y = zip(*pairs)
    x = [16**(n-min(x)) for n in x]
    y = [16**(m-min(y)) for m in y]
    a = [x[i-2]*y[i-1] - x[i-1]*y[i-2] for i in range(3)]
    return pairs, a


def determinant(P, R, matching, w, c, counts):
    edges, a = witness(matching)
    cols = list(zip(*edges))
    spans = [max(v)-min(v) for v in cols]
    t = max(spans)
    assert 6*t >= len(matching)
    assert all(0 < abs(k) <= 16**(2*t) for k in a)
    for v in cols:
        terms = [k*16**(i-min(v)) for k, i in zip(a, v)]
        assert sum(terms) == 0
        assert sum(terms[1:])-terms[0] != 0  # reversed sign
    counts['sign_mutations_rejected'] += 1
    counts['rank_'+str(len(a)-1)] += 1
    A = c*sum(k*(P[0][n]-R[0][m]) for k, (n, m) in zip(a, edges))
    assert (P[3]*R[3]) % A.denominator == 0
    # Rebuild A with both incoming states dropped and independent tap sums.
    total = Q()
    chosen = spans.index(t)
    for j, v in enumerate(cols):
        weights = {}
        for i in range(min(v)+1, max(v)+1):
            weights[i] = (-1)**j*c*sum(k*16**(n-i) for k, n in zip(a, v) if n >= i)
            total += weights[i]*tap(i)
        if j == chosen:
            z = sorted(v)
            u, end = max(zip(z, z[1:]), key=lambda ab: ab[1]-ab[0])
            K = weights[end]
            assert 0 < abs(K) <= c*16**(3*t)
            assert 2*(end-u) >= t
            assert all(weights[i] == K*16**(end-i) for i in range(u+1, end+1))
            seg = [8*i-7 for i in range(u+1, end+1)]
    assert A == total
    side, other = (P, R) if chosen == 0 else (R, P)
    shared = side[1] & other[1]
    small = Counter(p for u in seg for p in factors(u) if p <= 8*w)
    for p, count in small.items():
        assert count <= len(seg)//p+1
    unshared = {p for u in seg for p in factors(u) if p > 8*w and p not in shared}
    assert unshared <= side[1]
    # At a nonintegral determinant, replace the integrality budget |K| by
    # |K| times the reduced denominator. No large prime may escape both.
    assert (K*A.denominator) % prod(unshared) == 0
    paid = prod(p**e for p, e in small.items())*side[2]*prod(shared)
    assert prod(seg) <= paid*abs(K)*A.denominator
    if prod(seg) > paid*abs(K):
        assert A.denominator > 1
        counts['product_forces_nonintegrality'] += 1
    if prod(unshared) > abs(K):
        assert A.denominator > 1
        counts['unique_poles_force_nonintegrality'] += 1
    if A.denominator == 1:
        counts['integral'] += 1


def averages(B, w):
    meet, high, addresses_seen = Counter(), Counter(), set()
    blocks = []
    for start in range(B, 2*B, w):
        primes = set()
        for n in range(start, min(start+w, 2*B)):
            for u in addresses(n):
                assert u not in addresses_seen
                addresses_seen.add(u)
                for p, e in factors(u).items():
                    if p > 8*w:
                        assert p not in primes
                        primes.add(p)
                    high[p] += e-1
        blocks.append(primes)
        meet.update(primes)
    assert all(e*p*(p-1) <= 16*B for p, e in high.items())
    assert all(k*p <= 16*B for p, k in meet.items())
    direct = Counter(p for P in blocks for R in blocks for p in P & R)
    assert direct == Counter({p: k*k for p, k in meet.items()})
    return dict(B=B, w=w, blocks=len(blocks), repeated_powers=sum(high.values()),
                common_primes_with_multiplicity=sum(direct.values()))


def greedy_test():
    checked = 0
    for c in (1, 2, 16):
        for r in (6, 15, 23):
            edges = [(i, (i+h) % r) for i in range(r) for h in range(min(r, 2*c))]
            left, right = set(), set()
            for i, j in edges:
                if i not in left and j not in right:
                    left.add(i)
                    right.add(j)
            assert 4*c*len(left) >= len(edges)
            checked += 1
    return checked


def locked_control(B):
    # A rational finite-horizon lock U_(2B)=0. Solving the recurrence
    # backwards chooses a single altered seed, with no pi digits as input.
    raw = {2*B: Q()}
    for n in range(2*B, 0, -1):
        raw[n-1] = (raw[n]-tap(n))/16
    assert raw[0] != 0
    h = 3
    points = []
    for n in range(1, 2*B):
        h = lcm(h, 2*n-1)
        if n >= B:
            assert -Q(1, (8*n+1)**2) <= raw[n] < 0
            points.append(Q((h*raw[n])//1, h))
    spread = max(points)-min(points)
    assert spread < Q(1, 32*B*B)
    # For k <= B^2 the pair cosine is at least 1-(8/32)^2/2 by pi<4.
    assert 1-Q(1, 4)**2/2 == Q(31, 32)
    # Zero forcing with seed zero is identical at all times.
    z = [Q()]
    for _ in range(2*B):
        z.append(16*z[-1])
    assert sum(x == y for x in z[B:2*B] for y in z[B:2*B]) == B*B
    return dict(B=B, distinct_locked=len(set(points)), zero_forcing_pairs=B*B,
                locked_squared_modulus_lower_bound_through_B_squared='31/32')


def period_test():
    rows = []
    for q in (3, 5, 15, 17, 31, 315, 1001, 16):
        bins = Counter(k % q for k in range(q+1, 17*q+1) if k % 16)
        assert sum(bins.values()) == 15*q
        if q % 2:
            assert len(bins) == q and set(bins.values()) == {15}
        else:
            assert bins[0] == 0 and len(bins) == 15
        rows.append([q, len(bins), bins[0]])
    return dict(columns=['q', 'residues_seen', 'zero_residue_multiplicity'], rows=rows)


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    counts = Counter()
    w = 6
    for n, m in [(43, 43), (101, 155), (1009, 1811), (50021, 62207)]:
        P, R = data(n, w, Q(17, 19)), data(m, w, Q(-13, 23))
        for perm in permutations(range(w)):
            matching = [(n+i, m+perm[i]) for i in range(w)]
            for c in (1, 16):
                determinant(P, R, matching, w, c, counts)
    assert min(counts[k] for k in ('rank_1', 'rank_2', 'integral',
               'product_forces_nonintegrality', 'unique_poles_force_nonintegrality')) > 0
    print(dumps(dict(determinants=counts, greedy_graphs=greedy_test(), period=period_test(),
                     controls=[locked_control(B) for B in (31, 64, 127)],
                     averages=[averages(B, w) for B, w in ((97, 6), (509, 11), (2027, 29))]),
                sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
