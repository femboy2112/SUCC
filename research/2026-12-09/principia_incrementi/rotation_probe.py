"""Exact crossing cells, lock controls and a literal pooled chart. Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
from math import floor, isqrt
import json

half = F(1, 2)
checks = Counter()


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)
    checks[label] += 1


def samples(lo, hi, cuts):
    points = sorted({lo, hi} | {x for x in cuts if lo < x < hi})
    return points + [(x+y)/2 for x, y in zip(points, points[1:])]


def edges(t, sign):
    # The allowed unsigned crossing a lies strictly between these values.
    left = t-half if sign > 0 else half-t
    return left, left+1


def coverage(k, lo, hi):
    """Exhaust all open cells, edges and vertices in (phase, |crossing|).

    Relabeling masks reduces the phase to [0,1/k]. Inside this strip
    t = phase + h/k, with the right endpoint handled modulo one.
    For fixed sign, the a endpoints are parallel lines. Their order
    relative to lo,hi is unchanged between the phase cuts below. Also
    cut at zero and half-cell seams. Thus the list of strict hits is
    constant on each resulting stratum, including ties separately.
    """
    minimum = k
    strata = 0
    for sign in (1, -1):
        cuts = []
        for h in range(k):
            u = F(h, k)
            cuts.extend((half-u, 1-u))
            for y in (lo, hi):
                for j in (0, 1):
                    cuts.append(half+sign*(y-j)-u)
        for x in samples(F(0), F(1, k), cuts):
            phases = [(x+F(h, k)) % 1 for h in range(k)]
            endpoints = [v for t in phases for v in edges(t, sign)]
            for a in samples(lo, hi, endpoints):
                strata += 1
                hits = 0
                for t in phases:
                    left, right = edges(t, sign)
                    bit, total = floor(2*t), floor(sign*a-t+half)
                    if 0 < t < 1 and sign*(t-half) > 0 and left < a < right:
                        check((bit, total) == ((1, 0) if sign > 0 else (0, -1)),
                              "signed floor at strict hit")
                        hits += 1
                check(hits > 0, "crossing covered")
                minimum = min(minimum, hits)
    return dict(masks=k, buffer=[str(lo), str(hi)], strata=strata,
                minimum_strict_hits=minimum)


def mutation():
    # One-clock failure, not a lower bound for multi-clock decoders.
    x, a = F(499, 1000), F(89, 1000)
    check(F(3, 34) < a < F(24, 17), "interior mutation")
    for sign in (1, -1):
        target = (1, 0) if sign > 0 else (0, -1)
        for k in (11, 12, 13):
            phases = [(sign*x+F(h, k)) % 1 for h in range(k)]
            hits = sum((floor(2*t), floor(sign*a-t+half)) == target
                       for t in phases)
            check((hits == 0) == (k == 11), "eleven-mask mutation")
    return dict(positive_phase=str(x), magnitude=str(a), failed_masks=11)


def observe(X, Y, shift, M):
    u = M*((X+shift) % 1)
    v = M*((Y-shift) % 1)
    return floor(u), floor(2*u) % 2, floor(v+half) % M


def locks(M=16):
    # Every masked row on the zero lock has exactly one bit.
    # A single inserted crossing must collide in at least one mask.
    den = 26*M
    pts = [F(3*i+1, 3*den) for i in range(den)]
    hits = Counter()
    for h in range(13):
        shift = F(h, 13)
        rows = Counter(observe(x, -x, shift, M) for x in pts)
        check(len(rows) == 2*M and all(c == 13 and (u+v+bit) % M == 0
              for (u, bit, v), c in rows.items()), "exact zero lock")
        for sign in (1, -1):
            x = F(499, 1000*M)
            y = sign*F(89, 1000*M)-x
            u, bit, v = observe(x, y, shift, M)
            if rows[u, 1-bit, v]:
                hits[sign] += 1
    check(min(hits[1], hits[-1]) >= 1, "inserted crossings")
    return dict(M=M, clocks=den, positive_masks=hits[1], negative_masks=hits[-1])


def chart(B=32, M=16, p=131):
    """Selected zero-seed example. No assumption of asymptotic goodness."""
    N = 8*B+1
    R = F(0)
    for n in range(1, N+1):
        R = 16*R + sum(F(c, 8*n-k) for k, c in
                      ((7, 60), (4, -30), (3, -15), (2, -15)))
        if n == 4*B:
            old = R.denominator
    q = R.denominator
    check(all(p % j for j in range(2, isqrt(p)+1)) and
          4*B < p and p*p > 8*N and old % p == q % p == 0, "old prime")
    order = next(i for i in range(1, p) if pow(16, i, p) == 1)
    check(order*order > 4*B, "order threshold")
    D = p
    while q//D % 3 == 0:
        D *= 3
    while q//D % 5 == 0:
        D *= 5
    c = R.numerator*pow(q//D, -1, D) % D
    z = floor(R-F(c, D))
    modulus = 16**(7*B)
    w = (z+c*pow(D, -1, modulus)) % modulus
    rows = [Counter() for _ in range(13)]
    den = 26*M
    for t in range(1, 7*B+1):
        X = F(c*pow(16, -t, D) % D, D)
        Y = F(w % 16**t, 16**t)
        check((X+Y-(z+F(c, D))/16**t) % 1 == 0, "CRT sum")
        i, j = floor(den*X), floor(den*Y)
        for h, counts in enumerate(rows):
            value = observe(X, Y, F(h, 13), M)
            a, b = (i+2*M*h) % den, (j-2*M*h) % den
            check(value == (a//26, a//13 % 2, (b+13)//26 % M),
                  "direct versus 26M bins")
            counts[value] += 1
    mixed = [sum(bool(r[u, 0, v] and r[u, 1, v])
                 for u in range(M) for v in range(M)) for r in rows]
    check(min(mixed) > 0, "literal mixed rows")
    return dict(B=B, N=N, M=M, prime=p, order=order, D=D,
                clocks=7*B, mixed_rows_by_mask=mixed)


if __name__ == "__main__":
    # h/13 gives a permutation of the normalized grid for every M=16^ell.
    # h/(12M) directly gives the normalized twelve-point grid.
    check({16*h % 13 for h in range(13)} == set(range(13)), "permutation")
    cells = [coverage(13, F(1, 12), F(17, 12)),
             coverage(12, F(7, 80), F(113, 80))]
    print(json.dumps(dict(coverage=cells, mutation=mutation(), lock=locks(),
                          literal=chart(), checks=checks), sort_keys=True, indent=2))
