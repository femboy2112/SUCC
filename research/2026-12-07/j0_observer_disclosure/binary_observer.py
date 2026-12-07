"""Check observer fibers by enumeration and independent exact minors."""
from fractions import Fraction
from itertools import combinations, product
from collections import Counter
import json

COLS = (4, 5, 6)


def row(k):
    return tuple(Fraction(4, 8*k+j) for j in COLS)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def residue(x, mod):
    x = Fraction(x)
    return (x.numerator * pow(x.denominator, -1, mod)) % mod


def order(x):
    if not x:
        return float("inf")
    x = Fraction(x)
    return ((abs(x.numerator) & -abs(x.numerator)).bit_length()
            - (x.denominator & -x.denominator).bit_length())


def det3(r, s, t):
    return sum(r[i]*(s[(i+1)%3]*t[(i+2)%3]-s[(i+2)%3]*t[(i+1)%3]) for i in range(3))


def run():
    value, slope = (1, 1, 1), (3, 4, 5)
    indices = (-19, -4, -1, 0, 1, 2, 5, 13, 37, 43, 73, 257, 1024)
    matrix = [row(k) for k in indices]
    assert all(order(det3(value, slope, r)) == 0 for r in matrix)
    pair_orders, triple_orders = [], []
    for a, b in combinations(matrix, 2):
        for i, j in combinations(range(3), 2):
            pair_orders.append(order(a[i]*b[j] - a[j]*b[i]))
    for a, b, c in combinations(matrix, 3):
        triple_orders.append(order(det3(a, b, c)))
    assert min(pair_orders) == 2 and min(triple_orders) == 8
    basis = tuple(row(k) for k in range(3))
    fiber_counts = []
    for K in range(1, 9):
        mod = 2**K
        raw = [tuple(residue(x, mod) for x in r) for r in basis]
        rest = [tuple(residue(x, mod) for x in r) for r in matrix]
        witnesses = []
        for b, c in product(range(mod), repeat=2):
            unit, y, z = raw[0]
            a = -(y*b+z*c)*pow(unit, -1, mod) % mod
            w = (a, b, c)
            if all(dot(r,w) % mod == 0 for r in raw):
                assert all(dot(r,w) % mod == 0 for r in rest)
                witnesses.append(w)
        assert len(witnesses) == 2**(min(2,K)+min(6,K))
        assert len({(dot(value,w)%mod, dot(slope,w)%mod) for w in witnesses}) == len(witnesses)
        fiber_counts.append(len(witnesses))
    K = 4
    mod = 2**K
    r = tuple(residue(x, mod) for x in row(43))
    hybrids = [tuple(dot(g,w)%mod for g in (value,slope,r)) for w in product(range(mod), repeat=3)]
    assert len(set(hybrids)) == mod**3
    for i, j in combinations(range(3), 2):
        coarser = Counter((v[i],v[j]) for v in hybrids)
        assert set(coarser.values()) == {mod}
    returns = 0
    for K in range(1, 12):
        mod = 2**K
        b_anchor = [sum(16**m * residue(row(-1-m)[j],mod) for m in range((K+3)//4))%mod
                    for j in range(3)]
        odd = dot(b_anchor, (1,-2,1))
        assert odd % 2
        n = 2**(K-1)
        raw = [0, 0, 0]
        for k in range(n):
            raw = [(16*x+residue(y,mod))%mod for x,y in zip(raw,row(k))]
        assert raw == b_anchor
        for a in (-2**K,-65,-16,-1,0,1,17,64,2**K):
            assert (a*odd % mod == 0) == (a % mod == 0)
        returns += 1
    return {"min_pair_and_triple_valuations": [min(pair_orders),min(triple_orders)],
            "determinants_checked": len(pair_orders)+len(triple_orders),
            "all_clock_alias_counts_K_1_to_8": fiber_counts,
            "hybrid_triples": len(hybrids), "finite_native_return_checks": returns}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
