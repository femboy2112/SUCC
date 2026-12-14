"""Exact independent holdout: enumerate source residues rather than a word bank."""
from fractions import Fraction as F
from math import gcd
import json

def replay(x, m):
    s = 0
    w = []
    for _ in range(m):
        b = x % 2
        w.append(b)
        s += b
        x = (3*x+1)//2 if b else x//2
    return x, s, tuple(w)

def main():
    rows = []
    for m in (12, 13, 14):
        A = 1 << m
        count = {"m": m, "residues": A, "nonzero_words": 0, "integer_negative": 0,
                 "integer_positive": 0, "fractional": 0, "signed_replays": 0}
        seen = set()
        for x in range(A):
            y, s, w = replay(x, m)
            assert w not in seen
            seen.add(w)
            if not s:
                continue
            count["nonzero_words"] += 1
            B = 3**s
            c = A*y-B*x
            a = F(c, A-B)
            p, q = a.numerator, a.denominator
            assert gcd(q, 6) == 1 and (q*x-p) % A == 0
            if q == 1:
                assert replay(p, m)[0] == p
                count["integer_negative" if p < 0 else "integer_positive"] += 1
            else:
                count["fractional"] += 1
            # Construct the minimal positive coordinate of a sufficiently long repeated word.
            k, AA, BB = 1, A, B
            while min(AA, BB) <= abs(p):
                k, AA, BB = k+1, AA*A, BB*B
            j = (-p*pow(AA,-1,q)) % q if q > 1 else 1
            assert 1 <= j <= q and gcd(j,q) == 1
            alpha = F(j,q)
            gap = alpha*(1-alpha)/2
            assert gap.denominator == q*q and (gap == 0) == (q == 1)
            for v in (j, j+q, j-q if q > 1 else -q):
                u, v2 = F(p+AA*v,q), F(p+BB*v,q)
                assert u.denominator == v2.denominator == 1
                assert (u > 0) == (v > 0) and (v2 > 0) == (v > 0)
                z, ss, ww = replay(int(u),k*m)
                assert (z,ss,ww) == (int(v2),k*s,w*k)
                assert F(z-int(u),BB-AA) == F(v,q)
                count["signed_replays"] += 1
        rows.append(count)
    print(json.dumps(rows, indent=2))

if __name__ == "__main__":
    main()
