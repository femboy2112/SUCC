"""Exact finite-lag coordinate checks with source atoms and different filter kernels."""
from collections import Counter
from math import gcd
import json


def bezout(a, b):
    if b == 0:
        return 1, 0
    u, v = bezout(b, a % b)
    return v, u - (a // b) * v


def check(a, b):
    da, db = 16**a - 1, 16**b - 1
    c = gcd(da, db)
    p, q = da // c, db // c
    m, n = bezout(p, q)
    denom = 31
    assert gcd(denom, c) == 1
    source = {0: 4, 1: 1, 16: 1, 8: 1, 4: 1, 2: 1}
    assert {16*k % denom: v for k, v in source.items()} == source
    predicted, observed = Counter(), Counter()
    for s, weight in source.items():
        for r in range(denom):
            first = (s+da*r) % denom
            second = (s+db*r) % denom
            t = (m*first+n*second) % denom
            z = (q*first-p*second) % denom
            assert z == (q-p)*s % denom
            assert ((p*t+n*z) % denom, (q*t-m*z) % denom) == (first, second)
            observed[t, z] += weight
            predicted[r, (q-p)*s % denom] += weight
    assert observed == predicted
    return dict(lags=[a, b], primitive_direction=[p, q], observed_source_multiplier=q-p,
                reconstructed_cases=denom*len(source), joint_cells=len(observed))


if __name__ == '__main__':
    print(json.dumps([check(a, b) for a, b in [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4)]], indent=2))
