"""ST5-10. Exhaustive finite measures and independent Machin calibration."""
from fractions import Fraction as Q
from itertools import product
import json
from fold import pole


def machin(a, n=72):
    terms = [Q((-1)**i, (2*i+1)*a**(2*i+1)) for i in range(n+1)]
    return sorted((sum(terms[:-1]), sum(terms)))


def compare(n, address, t):
    # ST3 cut from rational hit and miss masses, without completed digits.
    from fold import area
    count = 0
    for j in (0, 1):
        l = (address+j+t)*4/16**n
        left, right = Q(0), Q(1)
        for k in range(100):
            left += area(Q(1), k, True)
            right -= area(Q(1), k, False)
            if l <= left or l >= right:
                count += l <= left
                break
        else:
            raise AssertionError("unresolved")
    return count


def selected():
    a, b = machin(5)
    c, d = machin(239)
    lo, hi = a-d/4, b-c/4
    U = Q(0)
    checks = 0
    for n in range(1, 26):
        U = 16*U+pole(n)
        lo, hi = 16*lo, 16*hi
        assert U < lo <= hi < U+Q(1, (8*n+1)**2)
        for t in (Q(0), Q(1, 7), Q(7, 8), U % 1, (U+Q(1, (8*n+1)**2)) % 1):
            assert (lo-t)//1 == (hi-t)//1
            assert compare(n, U//1, t) == 1+(lo-t)//1-U//1
            checks += 1
    return checks


def bins(x, m):
    # Integral of (t - x - 1/2 + 1_{t<x}) on each bin.
    def prim(t):
        return t*t/2-t*(x+Q(1, 2))+min(t, x)
    return [prim(Q(i+1, m))-prim(Q(i, m)) for i in range(m)]


def law(x, m):
    a = bins(x, m)
    return {(j, f, k): (1+f*k*m*a[j])/(4*m)
            for j, f, k in product(range(m), (-1, 1), (-1, 1))}


def norm(a):
    return len(a)*sum(t*t for t in a)


def projection(a, b):
    m = len(a)
    assert m % b == 0
    return [v-sum(a[(j+h*(m//b)) % m] for h in range(b))/b
            for j, v in enumerate(a)]


def exhaustive():
    xs = [Q(0), Q(1, 3), Q(5, 8)]
    m = 4
    laws = [law(x, m) for x in xs]
    for l in laws:
        for u in range(3):
            margin = {}
            for key, p in l.items():
                pair = key[:u]+key[u+1:]
                margin[pair] = margin.get(pair, 0)+p
            assert set(margin.values()) == {Q(1, len(margin))}
    a = [bins(x, m) for x in xs]
    k = len(xs)
    avg = [sum(c)/k for c in zip(*a)]
    expected = norm(avg)-sum(map(norm, a))/k**2
    got = Q(0)
    for records in product(*[l.items() for l in laws]):
        bins0 = [0]*m
        weight = Q(1)
        for (j, f, sign), p in records:
            weight *= p
            bins0[j] += f*sign
        got += weight*(sum(i*i for i in bins0)-k)*m/k**2
    assert got == expected
    assert got + Q(m, k) > Q(1, 4)
    assert norm(bins(Q(0), 16)) > 0
    assert norm([sum(row)/16 for row in zip(*[bins(Q(i, 16), 16)
                                               for i in range(16)])]) == 0
    # At aligned edges exact integration of the missing linear slope variance.
    def B2(t):
        x = t % 1
        return x*x-x+Q(1, 6)
    for b in (2, 3, 16):
        m = 48
        avg = [sum(c)/k for c in zip(*(bins(x, m) for x in xs))]
        full = sum(B2(x-y) for x in xs for y in xs)/(2*k*k)
        prim = sum(B2(x-y)-B2(b*(x-y))/b**2 for x in xs for y in xs)/(2*k*k)
        assert full-norm(avg) == Q(1, 12*m*m)
        assert norm(projection(avg, b)) == prim
    # A collision-free record at m=k^2 misses a positive constant-source signal.
    counts = [0]*(k*k)
    for j, s in enumerate((-1, 1, -1)):
        counts[j] += s
    assert sum(c*c for c in counts)-k == 0 and norm(bins(Q(0), k*k)) > 0
    return dict(joint_atoms=16**3, observed=str(got), predicted=str(expected),
                retaining_diagonal=str(got+Q(4, k)), primitive_bases=[2, 3, 16])

def arcs():
    tests = lost = 0
    for i in range(16):
        for j in (0, 1, 2, 5, 11, 15):
            q, T = Q(i, 16), Q(j, 16)
            vals = []
            for k in range(16):
                t = Q(2*k+1, 32)
                d = int(t < q+T)+int(1+t < q+T)
                lost += d != int(t < q+T)
                vals.append(d-int(t < q))
            assert set(vals) <= {0, 1}
            assert Q(sum(abs(a-b) for a in vals for b in vals), 512) == T*(1-T)
            tests += 1
    assert lost > 0
    return dict(arcs=tests, one_cell_misses=lost)


if __name__ == "__main__":
    print(json.dumps(dict(**arcs(), **exhaustive(), rank_checks=selected()),
                     indent=2, sort_keys=True))
