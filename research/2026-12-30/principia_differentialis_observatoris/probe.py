#!/usr/bin/env python3
"""Exact, standalone controls for PRINCIPIA DIFFERENTIALIS OBSERVATORIS.

Run with Python 3. No external data, dependencies, or learned policies.
All arithmetic uses integers or Fraction. Test receipts are finite only.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
import json


def rank(rows, n):
    a = [list(map(F, r)) for r in rows]
    if any(len(r) != n for r in a):
        raise ValueError("incompatible carrier")
    k = 0
    for j in range(n):
        p = next((i for i in range(k, len(a)) if a[i][j]), None)
        if p is None:
            continue
        a[k], a[p] = a[p], a[k]
        v = a[k][j]
        a[k] = [x / v for x in a[k]]
        for i in range(len(a)):
            if i != k:
                v = a[i][j]
                a[i] = [x - v*y for x, y in zip(a[i], a[k])]
        k += 1
    return k


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def rival_mass(worlds, frames, target):
    # Unordered target-disagreeing pairs, each with equal unit weight.
    return sum(
        target(x) != target(y) and all(f(x) == f(y) for f in frames)
        for x, y in combinations(worlds, 2)
    )


def carry_delta(x, y, m):
    qx, rx = divmod(x, m)
    qy, ry = divmod(y, m)
    return qy-qx, ry-rx


def crt23(a, b, u, v):
    """Canonical lift for mod 2**u and mod 3**v, with depth >= 1."""
    m, n = 2**u, 3**v
    return (a + m * ((b-a)*pow(m, -1, n) % n)) % (m*n)


def odd_step(x):
    t = 3*x+1
    a = (t & -t).bit_length()-1
    return t >> a, a


def word(x, k):
    w = []
    for _ in range(k):
        x, a = odd_step(x)
        w.append(a)
    return x, tuple(w)


def affine_word(w):
    c, s = 0, 0
    for a in w:
        c = 3*c+2**s
        s += a
    return 3**len(w), c, 2**s


def forces(n):
    return (F(4, 8*n-7), F(-2, 8*n-4), F(-1, 8*n-3), F(-1, 8*n-2))


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def run():
    result = {}
    # Smooth linear exact rank and orthogonality controls.
    a, b, c = [(1, 0, 0)], [(0, 1, 0)], [(1, 1, 0)]
    require(rank(a+b, 3) == 2 and dot(a[0], b[0]) == 0, "orthogonal")
    require(rank(a+a, 3) == 1, "duplicate")
    require(rank(a+c, 3) == 2 and dot(a[0], c[0]) != 0, "oblique")
    require(rank(a+b+[(0, 0, 1)], 3) == 3, "completion")
    result["ranks"] = {"orthogonal": 2, "duplicate": 1, "oblique": 2,
                       "full": 3}

    # XOR: complementary measurements versus redundant relabeling.
    worlds = list(product(range(2), repeat=2))
    fx, fy = lambda w: w[0], lambda w: w[1]
    target = lambda w: w[0]^w[1]
    masses = [rival_mass(worlds, fs, target) for fs in
              ([], [fx], [fy], [fx, fy], [fx, lambda w: 1-fx(w)])]
    require(masses == [4, 2, 2, 0, 2], "XOR and duplicate controls")
    # Two different occurrences yielding identical endpoint differential.
    require((3-1) == (8-6) and (1, 3) != (6, 8), "anchor needed")
    # Mixed difference of f(x,y)=xy; neither axis at origin sees it.
    require(1*1-1*0-0*1+0*0 == 1, "mixed difference")
    result["xor_rival_mass"] = masses

    # Fresh depth pairs, negative differences, quotient and seam mutations.
    checked = seam = 0
    for u, v in [(1, 1), (2, 3), (4, 2), (5, 4)]:
        m = 2**u * 3**v
        for x in range(-2*m, 2*m+1, max(1, m//61)):
            for h in (-m-1, -1, 0, 1, m-1, m, m+1):
                y = x+h
                dq, dr = carry_delta(x, y, m)
                require(m*dq+dr == h, "unwrapped difference")
                r = crt23(x % (2**u), x % (3**v), u, v)
                require(r == x % m, "CRT reconstruction")
                # Recover signed difference from joined residues PLUS quotient.
                ry = crt23(y % (2**u), y % (3**v), u, v)
                require(m*dq+ry-r == h, "CRT carry recovery")
                seam += int((ry-r) != h)
                checked += 1
    require(seam > 0 and carry_delta(5, 6, 6) == (1, -5), "seam")
    require((0 % 2, 0 % 3) == (6 % 2, 6 % 3), "period collision")
    result["crt"] = {"cases": checked, "quotient_essential": seam}

    # Same-word affine transport: perturb seed by +/- 2**(sum+1).
    # Independent route: exact odd iteration on both seeds.
    checked = 0
    for k in (1, 2, 4, 7):
        for x in range(1, 500, 2):
            tx, w = word(x, k)
            a, c, d = affine_word(w)
            require(d*tx == a*x+c, "word affine lift")
            for h in (-2*d, 2*d, 10*d):
                y = x+h
                if y <= 0:
                    continue
                ty, wy = word(y, k)
                require(wy == w and d*(ty-tx) == a*h, "word differential")
                checked += 1
    tx, ax = odd_step(1)
    ty, ay = odd_step(3)
    require(ax != ay and F(ty-tx) != F(3*(3-1), 2**ax),
            "branch crossing defeats frozen derivative")
    require(2**ay*(ty-tx) == 3*(3-1)+(2**ax-2**ay)*tx, "branch correction")
    result["collatz"] = {"same_word_edges": checked, "branch_mutant": [ax, ay]}

    # Native zero-origin BBP four-lane histories, exact chronological edge.
    # Second implementation by explicit weighted segment sum.
    lanes = [F(0)]*4
    tape = [tuple(lanes)]
    for n in range(1, 65):
        r = forces(n)
        nxt = [16*u+f for u, f in zip(lanes, r)]
        require(all(v-u == 15*u+f for u, v, f in zip(lanes, nxt, r)),
                "lane differential")
        lanes = nxt
        tape.append(tuple(lanes))
    count = 0
    for i in (0, 1, 7, 17, 31):
        for j in (i+1, i+3, 64):
            h = j-i
            seg = [sum((16**(j-n)*forces(n)[z] for n in range(i+1, j+1)), F(0))
                   for z in range(4)]
            require(all(tape[j][z]-16**h*tape[i][z] == seg[z] for z in range(4)),
                    "signed block replay")
            count += 1
    require(sum(tape[1]) != 0 and sum(tape[1][:-1]) != sum(tape[1]),
            "dropped lane detectable")
    result["bbp"] = {"ticks": 64, "segment_controls": count}

    # Compatible finite character ratios are represented by integer labels;
    # no numerical phase approximations. Distinct chars can have same kernel.
    checked = 0
    for d in (15, 35, 99):
        for a in range(d):
            for b in range(d):
                q = d//gcd(d, a, b)
                actual = [h for h in range(d) if (a*h)%d == (b*h)%d == 0]
                require(actual == list(range(0, d, q)), "annihilator")
                checked += 1
    require(all((h%15 == 0) == (2*h%15 == 0) for h in range(15)),
            "distinct orthogonal characters same kernel")
    result["characters"] = {"kernel_cases": checked}
    # Exact space/frame square; changing both axes gives a mixed term.
    phi = lambda t, x: t*x
    x, y, t, s = 3, 8, 2, 5
    temporal = phi(t, y)-phi(t, x)
    frame = phi(s, y)-phi(t, y)
    mix = phi(s, y)-phi(s, x)-phi(t, y)+phi(t, x)
    require(phi(s, y)-phi(t, x) == temporal+frame and mix == 15, "transport")
    result["frame_square"] = {"state_increment": temporal, "frame_increment": frame,
                               "mixed": mix}
    return result


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
