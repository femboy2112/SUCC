"""Finite integer certificate for the first-hit tree. No input or dependencies.

Use only unit children for the lower bound. Include every child for the upper
bound. Build vectors by a residue envelope, then test on every actual lift,
without reusing the envelope or assuming any distribution on those lifts.
"""
from fractions import Fraction

MODULUS = 3**10


def envelope(w, pick):
    n = len(w)
    width = n // 3
    values = [pick(w[j], w[j + width], w[j + 2*width]) for j in range(width)]
    new = [w[(2*y) % n] for y in range(n)]
    for y in range(2, n, 3):
        new[y] += values[((2*y-1)//3) % width]
    return new


def certify(upper, factor):
    n = MODULUS
    w = [int(upper or j % 3 != 0) for j in range(n)]
    for _ in range(50):
        w = envelope(w, max if upper else min)
    slack = None
    for y in range(1, 3*n + 1):
        parent = w[y % n]
        if (parent > 0) != (upper or y % 3 != 0):
            raise ValueError("support", y)
        children = w[2*y % n]
        x, r = divmod(2*y-1, 3)
        if not r:
            children += w[x % n]
        gap = factor.numerator * parent - factor.denominator * children
        if not upper:
            gap = -gap
        if gap < 0:
            raise ValueError("bad lift", y, parent, children)
        if parent:
            slack = gap if slack is None else min(slack, gap)
    units = w[1::3] + w[2::3]
    print(f"factor={factor} lifts={3*n} least_slack={slack} "
          f"w1={w[1]} w5={w[5]} min_unit={min(units)} max={max(w)}")
    return w


if __name__ == "__main__":
    lo = certify(False, Fraction(133, 100))
    hi = certify(True, Fraction(267, 200))
    if (lo[5], max(lo), hi[1], min(hi[1::3]+hi[2::3])) != (
            1435243, 2919041, 2811436, 1341458):
        raise ValueError("constants differ from the manuscript")
    # A deliberately false inequality must fail at an actual lift.
    try:
        certify(True, Fraction(4, 3))
    except ValueError as exc:
        if exc.args[0] != "bad lift":
            raise
        print("Rejected tighter upper factor on this vector:", exc.args)
    else:
        raise ValueError("mutation survived")
