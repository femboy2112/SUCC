"""Exact integer and rational checks for CURRENT.md. Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json

LANES = ((7, 60), (4, -30), (3, -15), (2, -15))
checks = Counter()


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)
    checks[name] += 1


def part(d, p):
    q = 1
    while d % p == 0:
        d //= p
        q *= p
    return d, q


def primary(x):
    """Project reduced rational x onto 3 and 5 together."""
    d, q3 = part(x.denominator, 3)
    e, q5 = part(d, 5)
    q = q3*q5
    a = F(x.numerator*pow(e, -1, q) % q, q)
    u = F(x.numerator*pow(q, -1, e) % e, e)
    check((x-a-u).denominator == 1, 'CRT reconstruction')
    return a, u, q3, q5


def forcing(n):
    return sum(F(c, 8*n-k) for k, c in LANES)


def table(p, r):
    out = []
    grid = p**(r-1)
    for j in range(p**(2*r-1)):
        num = 0
        for n, w in ((2*j+2, 16), (2*j+3, 1)):
            for k, c in LANES:
                u, q = part(8*n-k, p)
                if q > p**r:
                    num = None
                    break
                # Represent (wc/p) u^(-1)/(q/p) on the fixed grid.
                num += (w*c//p)*pow(u, -1, q)*(grid*p//q)
            if num is None:
                break
        out.append(None if num is None else num % grid)
    return out


def sieve():
    x, y = table(3, 3), table(5, 2)
    period = len(x)*len(y)
    forced = []
    skipped = 0
    for j in range(period):
        a, b = x[j % len(x)], y[j % len(y)]
        # Independent enumeration by exact reduced two-clock forcing.
        holes = any((16*j+l) % m == 0 for m in (81, 125)
                    for l in (9, 12, 13, 14, 17, 20, 21, 22))
        check(holes == (a is None or b is None), 'depth cutoff')
        if holes:
            skipped += 1
            continue
        theta = primary(16*forcing(2*j+2)+forcing(2*j+3))[0]
        check(theta == F((5*a+9*b) % 45, 45), 'combined versus local projection')
        if theta:
            forced.append(j)
    gaps = [v-u for u, v in zip(forced, forced[1:]+[forced[0]+period])]
    matching = []
    for j in forced:
        if j+1 < period and (not matching or j > matching[-1]+1):
            matching.append(j)
    check((period, len(forced), max(gaps), len(matching)) ==
          (30375, 17973, 7, 11445), 'sieve certificate')
    return set(forced), dict(period=period, skipped=skipped, forced=len(forced),
                             gaps=dict(sorted(Counter(gaps).items())),
                             disjoint=len(matching), first_edges=matching[:8])


def word(d, i, k):
    z = 0
    for j in range(i, k):
        z = 256*z+d[j]
    return z


def bridge(d, i, k):
    return word(d, i, k) == 256**(k-i)-1


def failures(d, edges, h):
    """Minimum failures with the same label on shared vertices."""
    labels = range(1, 2*h)
    cost = {v: 0 for v in labels}
    for i, k in edges:
        new = dict.fromkeys(labels, min(cost.values())+1)
        w = h*word(d, i, k)
        for u in labels:
            v = 256**(k-i)*u-w
            if v in labels:
                new[v] = min(new[v], cost[u])
        cost = new
    return min(cost.values())


def calibrate():
    # Both 85 and 170 separately admit an h=3 label, but not consecutively.
    edges = [(0, 1), (1, 2)]
    check(failures([85, 170], edges, 3) == 1, 'incompatible labels')
    for d in product((-1, 0, 85, 170, 255, 511), repeat=3):
        brute = min(sum(3*d[i] != 256*k[i]-k[i+1] for i in range(3))
                    for k in product(range(1, 6), repeat=4))
        check(failures(d, edges+[(2, 3)], 3) == brute, 'exhaustive label control')


def replay(forced, period, end=256):
    z, a, e = {}, {}, {}
    state = F(0)
    max3 = max5 = 0
    for n in range(1, 2*end+2):
        state = 16*state+forcing(n)
        t, u, q3, q5 = primary(state)
        check(3*q3 <= 8*n and 5*q5 <= 8*n, 'primary ceilings')
        check(t+F(15, (8*n+1)*(8*n+2)) < 1, 'tail margin')
        max3, max5 = max(max3, q3), max(max5, q5)
        if n % 2:
            j = n//2
            a[j], e[j], z[j] = t, u, int(state-t-u)
    d = {j: z[j+1]-256*z[j] for j in range(1, end)}
    interior = [j for j in a if j >= 96 and min(a[j], 1-a[j]) >= F(1, 12000)]
    for j in d:
        g = 16*forcing(2*j+2)+forcing(2*j+3)
        check(d[j] == g+256*(a[j]+e[j])-a[j+1]-e[j+1], 'signed lift')
        check(-1 <= d[j] <= 511, 'range')
        theta = (a[j+1]-256*a[j]) % 1
        check(theta == primary(g)[0], 'two-clock projection')
        if j % period in forced:
            check(min(theta, 1-theta) >= F(1, 45), 'separated residue')
            if j >= 96:
                check(j in interior or j+1 in interior, 'interior clock')
            if j+1 < end:
                check(d[j] >= 1 or d[j+1] >= 4, 'low escape')
                if j >= 96:
                    check(d[j] <= 509 or d[j+1] <= 506, 'high escape')
    edges = list(zip(interior, interior[1:]))
    lock = {j: 255 for j in d}
    zero = dict.fromkeys(d, 0)
    for i, k in edges:
        check(1 <= k-i <= 8, 'return gap')
        check(bridge(lock, i, k) and not bridge(zero, i, k), 'lock controls')
        lock[i] += 1
        check(not bridge(lock, i, k), 'one-unit mutation')
        lock[i] -= 1
        check(bridge(d, i, k) == (z[k]+1 == 256**(k-i)*(z[i]+1)),
              'bridge telescope')
    costs = {}
    for h in (1, 3, 15, 255):
        check(failures(lock, edges, h) == 0, 'shifted lock')
        costs[h] = failures(d, edges, h)
    check(costs[1] == sum(not bridge(d, i, k) for i, k in edges),
          'one-label cost')
    return dict(first=1, last=end-1, maximum_Q3=max3, maximum_Q5=max5,
                D_min=min(d.values()), D_max=max(d.values()),
                first_currents=[d[j] for j in range(1, 9)],
                interior_edges=len(edges), sample_interval=[96, end], E_h=costs,
                literal_bridges=sum(bridge(d, i, k) for i, k in edges))


if __name__ == '__main__':
    calibrate()
    f, certificate = sieve()
    sample = replay(f, certificate['period'])
    print(json.dumps(dict(sieve=certificate, sample=sample, checks=checks),
                     sort_keys=True, indent=2))
