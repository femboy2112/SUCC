"""Exact finite checks of the short-return curvature argument in MATHEMATICAL_AUDIT.md."""

from fractions import Fraction as Q
from math import lcm


def force(n):
    return (Q(4, 8*n-7) - Q(2, 8*n-4) - Q(1, 8*n-3) - Q(1, 8*n-2))


def dist(x):
    u = x % 1
    return min(u, 1-u)


def largest_arc_count(points, radius):
    """Choose the leftmost observed point of a maximal closed circular arc."""
    points = sorted(x % 1 for x in points)
    doubled = points + [1 + x for x in points]
    right = best = 0
    for left, x in enumerate(points):
        while right < left + len(points) and doubled[right] - x <= 2 * radius:
            right += 1
        best = max(best, right-left)
    return best


def inspect(B, ds):
    states, cofactors = [Q(0)], [Q(0)]
    H = 1
    r = [Q(0)] + [force(n) for n in range(1, 2*B)]
    for n in range(1, 2*B):
        H = lcm(H, 3, 2*n-1)
        if n == B:
            shell_H = H
        x = (16 * states[-1] + r[n]) % 1
        states.append(x)
        cofactors.append(Q(int(H*x), H))

    L = 0
    while 16 ** (L+1) <= B:
        L += 1
    slope_checks = lock_returns = 0
    for d in ds:
        eps = Q(d, B**3 * (L+1)**2)
        assert Q(1, shell_H) < eps
        ns = range(B, 2*B-d)
        raw = [(states[n+d]-states[n]) % 1 for n in ns]
        cof = [(cofactors[n+d]-cofactors[n]) % 1 for n in ns]
        assert all(dist(x-y) < Q(1, shell_H) for x, y in zip(raw, cof))

        for s in range(1, L+1):
            bs = 16**s
            # Compare the weighted literal drive with an independent state difference.
            drift = [sum(16**(s-j) * (r[n+j]-r[n+j+d]) for j in range(1, s+1))
                     for n in range(B, 2*B-d-s)]
            assert all((raw[i+s] - bs*raw[i] + g) % 1 == 0
                       for i, g in enumerate(drift))
            assert all(0 < g < Q(bs*d, 30*B**3) for g in drift)
            assert all(g1-g2 >= Q(bs*d, 256*B**4) for g1, g2 in zip(drift, drift[1:]))
            slope_checks += len(drift)-1

            # A rational changed seed can produce a genuine return at this width.
            # A common recentered lift at distance i is shifted by 16**i times shift.
            theta = drift[0] / (bs-1)
            shift = theta - raw[0]
            changed = [(y + (16**i)*shift) % 1 for i, y in enumerate(raw)]
            hits = [dist(y-theta) <= eps for y in changed]
            assert changed[0] == changed[s] == theta % 1
            returns = [i for i, g in enumerate(drift) if hits[i] and hits[i+s]]
            assert 0 in returns
            assert all(dist(drift[i]-(bs-1)*theta) <= (bs+1)*eps for i in returns)
            assert len(returns) <= 1 + 544*eps*B**4/d
            lock_returns += 1

        # Compute true worst centers, including wrap and tied points.
        assert largest_arc_count([Q(99, 100), Q(0), Q(1, 100), Q(1, 100)], Q(1, 100)) == 4
        print(f"B={B} lag={d} clocks={len(ns)} max_arc_raw={largest_arc_count(raw, eps)} "
              f"max_arc_cofactor={largest_arc_count(cof, eps)}")
    return slope_checks, lock_returns


def inspect_shared_alias():
    # Realize the first gap with a changed seed and keep the true lag drive.
    B = 65537
    d = 23
    delta = Q(d, B**3)
    width = delta / 5
    drives = [force(B+j) - force(B+j+d) for j in (1, 2)]
    g = drives[0] / 15
    theta = Q(7, 15) + g
    y = theta
    accumulated = Q(0)
    numerators = []
    for s, drive in enumerate(drives, start=1):
        bs = 16**s
        assert bs**2 <= B
        y = (16*y - drive) % 1
        accumulated = 16*accumulated + drive
        assert dist(y-theta) <= width
        assert 0 <= g-accumulated/(bs-1) <= delta/B
        p = ((bs-1)*theta - accumulated + Q(1, 2)).__floor__()
        assert abs((bs-1)*theta - accumulated - p) <= (bs+1)*width
        assert Q(p, bs-1) == Q(7, 15)
        numerators.append(p)
    assert numerators == [7, 119]
    print("B=65537 lag=23 short_returns=2 unique_reduced_alias=7/15")


if __name__ == "__main__":
    checks = [inspect(B, (1, 5, B//2)) for B in (64, 257)]
    inspect_shared_alias()
    print("PASS", sum(c for c, _ in checks), "exact drift spacings,",
          sum(k for _, k in checks), "designed rational-seed returns")
