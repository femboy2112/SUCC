"""Exact finite checks for FRONTIER. No pi digits or simulated random streams."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from math import gcd


def drive(n):
    s = 8*n + 1
    return 4*F(1, s) - 2*F(1, s+3) - F(1, s+4) - F(1, s+5)


def overlap(x, y, u, v):
    """Circular overlap ending at x,y with lengths u,v."""
    d = (x-y) % 1
    return sum(max(0, min(t, 0) - max(t-u, -v)) for t in (d-1, d))


def project(x, y, u, v):
    return overlap(x, y, u, v) - sum(
        overlap(x, y+F(i, 16), u, v) for i in range(16)
    ) / F(16)


def green(t):
    def beta(s):
        x = s % 1
        return x*x - x + F(1, 6)
    return (beta(t) - beta(16*t)/256)/2


def order(ell, d):
    if d == 0:
        return 1
    while d % 3 == 0:
        ell -= 1
        d //= 3
    return 3**max(0, ell-1)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions to replay.")
    assert drive(0) % 1 == F(2, 15)
    for k in range(128):
        s = 8*k + 1
        assert drive(k) == sum(F(a, s*(s+b)) for a, b in ((6, 3), (4, 4), (5, 5)))
        assert drive(k).denominator % 2
    out = {"raw_initial": str(drive(0) % 1), "grid": [], "projection_pairs": 0}
    for ell in range(1, 8):
        q = 3**ell
        sizes = [order(ell, d) for d in range(1, q+1)]
        assert sizes == [q//gcd(q, pow(16, d, q)-1) for d in range(1, q+1)]
        mass = sum(F(1, a) for a in sizes)
        assert mass == 2*ell+1
        out["grid"].append([q, mass.numerator])
    B = 32
    # Rational finite completions stop before clock 2B. The seed cancels
    # that finite sum up to an explicitly odd-grid rounding error.
    T = [F(0)]*(2*B+1)
    for n in reversed(range(2*B)):
        T[n] = (drive(n) + T[n+1])/16
        assert 0 < T[n] <= F(1, (8*n+1)**2)
    q0 = 3**(6*B)
    bad = -F(T[0]*q0 // 1, q0)
    means = []
    r = F(B, B+1)
    for alpha, q in product((0, bad), (3, 9, 27)):
        ells = {3: 1, 9: 2, 27: 3}
        sums = []
        for j in range(q):
            z = [(16**n * (T[0]+alpha+F(j, q))) % 1 for n in range(B+1)]
            total = 0
            for n in range(5):
                for m in range(n+1):
                    u, v = T[n], T[m]
                    val = project(z[n], z[m], u, v)
                    d = z[n]-z[m]
                    assert val == green(d) + green(d-u+v) - green(d-u) - green(d+v)
                    total += val * (1 if n == m else 2) * r**(n+m)
                    out["projection_pairs"] += 1
            sums.append(total)
        assert min(sums) >= 0
        means.append(str(sum(sums)/q))
        if alpha == bad:
            for n, m in ((q+1, q), (B, q), (B, B-3), (B, B-1)):
                u, v = T[n], T[m]
                x, y = (T[0]+alpha)*16**n, (T[0]+alpha)*16**m
                mean = sum(project(x+F(j*16**n, q), y+F(j*16**m, q), u, v)
                           for j in range(q))/q
                a = order(ells[q], n-m)
                assert mean == F(15, 16)*overlap(x, y, u, v)/a
                assert mean >= F(1, 1000*n*n*a)
    assert len(set(means)) >= 4
    # Changing the causal wiring changes the overlap. The shared mark
    # cancels in every relative phase modulo 3. Independent marks do not.
    n, m = 10, 7
    x, y = (T[0]+bad)*16**n, (T[0]+bad)*16**m
    M = [[project(x + F(i, 3), y + F(j, 3), T[n], T[m])
          for j in range(3)] for i in range(3)]
    common = sum(M[i][i] for i in range(3))/3
    fresh = sum(map(sum, M))/9
    assert common == 3*fresh > 0
    out["shared_over_fresh_mark"] = str(common/fresh)
    out["six_means_sha256"] = sha256("\n".join(means).encode()).hexdigest()
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
