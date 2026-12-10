"""Exact finite controls for PRIMES.md. Python 3.10+."""
from collections import Counter
from fractions import Fraction
import json
from math import isqrt

b = 16
checks = Counter()


def check(value, label):
    if not value:
        raise ArithmeticError(label)
    checks[label] += 1


def hats(points, den, m):
    """Integer masses with total weight den times the number of points."""
    out = [0]*m
    for x in points:
        j, t = divmod(x*m, den)
        out[j % m] += den-t
        out[(j+1) % m] += t
    return out


def interpolate(fine):
    n = len(fine)//b
    out = [0]*n
    for a, count in enumerate(fine):
        j, i = divmod(a, b)
        out[j] += (b-i)*count
        out[(j+1) % n] += i*count
    check(all(v % b == 0 for v in out), "integer interpolation")
    return [v//b for v in out]


def variation(x):
    return sum(abs(a-c) for a, c in zip(x, x[1:]+x[:1]))


def visible(x):
    return sum(variation(x[i::b]) for i in range(b) if i != 8)


def windows(s, u, mutate=0):
    n = len(s)
    return [[sum(s[(j+i-u+t+mutate) % n] for t in range(1, b+1))
             for j in range(0, n, b)] for i in range(b)]


def check_windows(s):
    m = len(s)//b
    q = windows(s, 0)
    mean = [sum(col) for col in zip(*q)]
    r = interpolate(s)
    check(mean == [b*v for v in r[1:]+r[:1]], "triangular mean")
    even = [sum((8-abs(a))*s[(b*j+a) % len(s)] for a in range(-7, 8))
            for j in range(m)]
    odd = [sum((8-abs(a))*s[b*j+8+a] for a in range(-7, 8))
           for j in range(m)]
    for u in (0, 1, 8, 15):
        q = windows(s, u)
        if u in (0, 8):
            diff = [sum(col[:8])-sum(col[8:]) for col in zip(*q)]
            row = even if u == 8 else odd
            check(diff == [x-y for x, y in zip(row, row[1:]+row[:1])],
                  "binary window identity")
        for i in range(b):
            # Read conditional histograms directly at three U values.
            for U in (0, 3, m-1):
                direct = [0]*m
                for a, count in enumerate(s):
                    V = ((a-1-b*U-i+u) % len(s))//b
                    direct[(U+V) % m] += count
                check(direct == q[i], "conditional window")
        gap = sum(abs(x-y) for row, nxt in zip(q, q[1:])
                  for x, y in zip(row, nxt))
        check(gap == sum(variation(s[i::b]) for i in range(b) if (i+u) % b),
              "missing row")


def shift_controls():
    m = 16
    atom = hats([0], 1, b*m)
    flat = hats(range(b*m), b*m, b*m)
    asymmetric = hats([1, 2, 17, 33], 97, b*m)
    for x in (flat, atom, asymmetric):
        check_windows(x)
    unshifted = windows(atom, 0)
    shifted = windows(atom, 8)
    check(all(q[-1] == 1 for q in unshifted), "atom blind at zero")
    check(all(q[0] == 1 for q in shifted[:8]) and
          all(q[-1] == 1 for q in shifted[8:]), "atom split at half")
    check(all(len({tuple(q) for q in windows(flat, u)}) == 1 for u in range(b)),
          "uniform null")
    for label, q in (("omitted carry", windows(asymmetric, 1, -1)),
                     ("wrong offset sign", windows(asymmetric, -1))):
        check(q != windows(asymmetric, 1), label)
    return dict(atom_zero_bin=[q.index(1) for q in unshifted],
                atom_half_bin=[q.index(1) for q in shifted])


def stationary():
    m = b**3
    den = b**5-1
    points = [12345*b**k % den for k in range(5)]
    x = hats(points, den, b*m)
    r = hats(points, den, m)
    p = hats(points, den, m//b)
    check(interpolate(x) == r and interpolate(r) == p, "nested hats")
    check([sum(x[j::m]) for j in range(m)] == r, "stationary fold")
    check(visible(p) <= visible(r) <= visible(x), "variation folding")
    check(variation(p[8::b])*2 <= 4*visible(x)+sum(x), "two step remainder")
    # PD-7 uses just two subbins on each grid.
    bitrows = []
    for n in (b, b**2, b**3):
        law = hats(points, den, 2*n)
        bitrows.append((law[::2], law[1::2]))
    for (even, odd), (ef, of) in zip(bitrows, bitrows[1:]):
        check(variation(even) <= variation(ef), "binary fold")
        weights = [b-abs(a) for a in range(-15, 16, 2)]
        check(max(weights) == 15 and sum(weights) == 128, "odd contraction")
        for j, y in enumerate(odd):
            v = sum((16-abs(a))*ef[16*j+8+a//2] for a in range(-14, 15, 2))
            v += sum(w*of[16*j+i] for i, w in enumerate(weights))
            check(v == 16*y, "odd row interpolation")
    check(variation(bitrows[0][1])*256 <=
          256*72*variation(bitrows[2][0])+450*sum(x), "binary remainder")
    # Collect powers of a formal Mth root of unity. Equality coefficient by
    # coefficient checks the transform identity for every frequency at once.
    left, right = Counter(), Counter()
    for a, mass in enumerate(x):
        if not mass:
            continue
        j, i = divmod(a, b)
        left[j] += (b-i)*mass
        left[(j+1) % m] += i*mass
        right[(b*j+i) % m] += b*mass
    check(left == right, "row Fourier polynomial")
    check(left != Counter({(-j) % m: v for j, v in right.items()}),
          "reversed Fourier sign")
    # Follow both signs of the contracting inverse branch.
    paths = {}
    for h in (-1, 1):
        t = h*(m//b)
        path = [t]
        while t % b == 0:
            v = (t-(8*m if t > 0 else -8*m))//b
            check((b*v-t) % m == 0 and 15*m <= 32*abs(v) <= 16*m,
                  "inverse branch")
            path.append(v)
            t = v
        paths[h] = path
    return dict(denominator=den, points=points, frequencies=paths)


def old_prime(B=128):
    """Replay the zero-seeded rational state before the completion tail."""
    N = 2*B+1
    R = Fraction(0)
    for n in range(1, N+1):
        R = b*R+sum(Fraction(c, 8*n-a)
                    for a, c in ((7, 60), (4, -30), (3, -15), (2, -15)))
        if n == B:
            early = R.denominator
    A, q = R.numerator, R.denominator
    E = q
    for a in (3, 5):
        while E % a == 0:
            E //= a
    Q = q//E
    p = next(k for k in range(B+1, 8*B) if early % k == q % k == 0
             and q % (k*k) and all(k % i for i in range(2, isqrt(k)+1))
             and all(pow(b, j, k) != 1 for j in range(1, B) if j**4 < B))
    D = Q*p
    c = A*pow(q//D, -1, D) % D
    z = (A-c*(q//D))//q
    w = (z+c*pow(D, -1, b**B)) % b**B
    good, bad = 0, 0
    for t in range(1, B+1):
        X = Fraction(c*pow(b, -t, D) % D, D)
        F = Fraction(w % b**t, b**t)
        check((R/b**t-X-F) % 1 < Fraction(1, b**t), "old prime carry")
        good += int((16*F+Fraction(1, 2)) % 16) != int(16*F)
        bad += (R/b**t-X+F) % 1 >= Fraction(1, b**t)
    check(0 < good < B and bad > 0, "nontrivial shift and mutation")
    return dict(B=B, p=p, Q=Q, shifted_cells=good, wrong_sign_failures=bad)


if __name__ == "__main__":
    print(json.dumps(dict(controls=shift_controls(), invariant=stationary(),
                          literal=old_prime(), checks=checks),
                     sort_keys=True, indent=2))
