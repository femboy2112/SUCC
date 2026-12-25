#!/usr/bin/env python3
"""PRINCIPIA SCALAE, second part -- explicit conductor descent (LK-08..LK-10).

LK-08 is a finite inequality with every constant explicit. The analytic upper bound concerns
    max_{L <= X} |sum_{t<L} e(a b^t / p^e)| / X          (a a unit mod p)
including sizes far beyond direct summation. The legacy float API evaluates the
analytic inequality in log space with an empirical safety margin; it is a
diagnostic, not a rigorous outward interval computation. Use
bound_exact for an exact (conservative) rational certificate with integer X.
The float API never rounds a positive analytic bound down to zero.

    python research/2026-12-25/principia_scalae/descent.py            # print receipt
    python research/2026-12-25/principia_scalae/descent.py --write    # rewrite DESCENT_RESULTS.json
"""
from __future__ import annotations

import cmath
import json
import math
import sys
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
UP = 1 + 1e-6          # upward rounding; all exponents in the receipt are below 3e7


def vp(n: int, p: int) -> int:
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def log_add(a: float, b: float) -> float:
    m = max(a, b)
    return m + math.log(math.exp(a - m) + math.exp(b - m))


def _log_bound(p: int, c: int, e: int, x: float, g: int, log_h: float, kappa: int, r: int) -> float | None:
    """Core of LK-08: natural log of the bound, with H given through log H and
    kappa = floor(log_p(H-1)).  None when hypothesis (C_r) fails."""
    lp = math.log(p)
    m_lo = e - r * (c + g + kappa)
    m_hi = e - r * (c + g)
    if m_lo < c or g < 0 or r < 0:
        return None
    # (C_r):  p^(c - m_lo/2) + p^(m_hi/2) (2 + (m_hi - c) log p) / X  <=  1/H
    lhs = log_add((c - m_lo / 2) * lp,
                  (m_hi / 2 - x) * lp + math.log(2 + (m_hi - c) * lp))
    if lhs > -log_h - 1e-6:
        return None
    if r == 0:
        return lhs + math.log(UP)
    rho = 1 + math.exp(log_h + (g - x) * lp)          # >= 1 + (H-1) p^g / X
    w = 2.0 ** -r
    return (1 - w) * math.log(2 * rho) - w * log_h + math.log(UP)


def _bound(*args) -> float | None:
    lb = _log_bound(*args)
    if lb is None:
        return None
    # Exponentiating a perfectly finite negative log can underflow to zero.
    # Keep a positive, upward-rounded diagnostic even in the subnormal range.
    try:
        value = math.exp(lb)
    except OverflowError:
        return math.inf
    return math.nextafter(value, math.inf)


def bound_exact(p: int, c: int, e: int, X: int, g: int, H: int, r: int) -> Q | None:
    """Exact conservative LK-08 upper bound using only integer/rational arithmetic.

    Same prime/base hypotheses as LK-08 (caller supplies the correct p,c).
    X is a positive integer. None means this sufficient certificate failed,
    not that the analytic condition or cancellation is false.
    Overestimate sqrt(p**m) by p**ceil(m/2), log(p) by bit_length(p),
    and the fractional root of H by a power of 2. No float conversion.
    """
    if any(type(v) is not int for v in (p,c,e,X,g,H,r)):
        raise TypeError("integer arguments required")
    if p < 3 or p % 2 == 0 or c < 1 or e < c or X < 1 or g < 0 or H < 2 or r < 0:
        return None
    kappa = 0
    while p ** (kappa + 1) <= H - 1:
        kappa += 1
    lo = e - r * (c + g + kappa)
    hi = e - r * (c + g)
    if lo < c:
        return None
    def power(k):
        return Q(p**k) if k >= 0 else Q(1,p**(-k))
    lhs = power(c-lo//2)+power((hi+1)//2)*(2+(hi-c)*p.bit_length())/X
    if H*lhs > 1:
        return None
    if r == 0:
        return lhs
    rho = 1 + Q((H-1)*p**g,X)
    floor_log2_h = H.bit_length()-1
    return 2*rho / (1 << (floor_log2_h >> r))


def bound_for(p: int, c: int, e: int, x: float, g: int, H: int, r: int) -> float | None:
    """LK-08.  p odd prime, b = 1 mod p, c = v_p(b-1), modulus p^e, X = p^x (x real),
    common shift d = p^g, averaging length H >= 2, depth r >= 0.  Returns a floating diagnostic of the analytic bound for every prefix, or None.
    Use bound_exact for a proof-level rational enclosure."""
    if H < 2:
        return None
    kappa = 0
    while p ** (kappa + 1) <= H - 1:
        kappa += 1
    return _bound(p, c, e, x, g, math.log(H), kappa, r)


def bound_pk(p: int, c: int, e: int, x: float, g: int, k: int, r: int) -> float | None:
    """LK-08 at H = p^k (k >= 1), where kappa = k - 1; usable at any size."""
    if k < 1:
        return None
    return _bound(p, c, e, x, g, k * math.log(p), k - 1, r)


def certificate_scan(p: int, c: int, e: int, x: float, r_max: int = 4, h_cap: int = 4000):
    """Exhaustive search over (g, H, r) for small instances."""
    best = (1.0, None)
    for r in range(r_max + 1):
        for g in range(int(x) + 2):
            for H in range(2, h_cap + 1):
                b = bound_for(p, c, e, x, g, H, r)
                if b is None:
                    break                      # feasibility is an initial segment in H
                if b < best[0]:
                    best = (b, (g, H, r))
            if r == 0:
                break
    return best


def certificate_tower(p: int, c: int, e: int, x: float, r_span: int = 6):
    """Search over H = p^k with g = x - k - off: for fixed (r, off) the feasible k form an
    initial segment (m_lo is constant, m_hi grows with k), so the largest one is found by
    bisection.  Usable at any size.  Returns (natural log of the bound, (g, k, r))."""
    best = (0.0, None)
    xi = int(math.floor(x))
    r0 = max(0, (e - 2 * xi) // (xi + c + 1) - 1)
    for r in range(r0, r0 + r_span + 1):
        for off in (0, 1, 2):
            lo, hi = 0, xi - off
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if bound_pk(p, c, e, x, xi - mid - off, mid, r) is None:
                    hi = mid - 1
                else:
                    lo = mid
            if lo >= 1:
                b = _log_bound(p, c, e, x, xi - lo - off, lo * math.log(p), lo - 1, r)
                if b < best[0]:
                    best = (b, (xi - lo - off, lo, r))
    return best


def max_prefix_ratio(a: int, b: int, m: int, X: int) -> float:
    s, x, top = 0j, a % m, 0.0
    for _ in range(X):
        s += cmath.exp(2j * math.pi * x / m)
        x = x * b % m
        top = max(top, abs(s))
    return top / X


def depth_one_ratio(a: int, b: int, p: int, e: int, X: int, g: int, H: int) -> float:
    """max over shifts 1 <= s < H of |sum_t z_{t+sd} conj z_t| / X on the full window."""
    m, d, top = p ** e, p ** g, 0.0
    for s in range(1, H):
        mult = (pow(b, s * d, m) - 1) % m
        top = max(top, abs(sum(cmath.exp(2j * math.pi * (a * mult * pow(b, t, m) % m) / m)
                               for t in range(max(0, X - s * d)))))
    return top / X


# ------------------------------------------------------------------ receipts
SMALL = [(3, 16, 1, 16, 8), (3, 16, 1, 20, 10), (3, 16, 1, 24, 12),
         (5, 16, 1, 12, 6), (5, 16, 1, 16, 8), (3, 10, 2, 20, 10), (7, 8, 1, 12, 6)]


def lk08_small() -> list[dict]:
    rows = []
    for p, b, c, e, x in SMALL:
        assert (b - 1) % p == 0 and vp(b - 1, p) == c
        X = p ** x
        bd, par = certificate_scan(p, c, e, x)
        act = max(max_prefix_ratio(a, b, p ** e, X) for a in (1, 2))
        assert act <= bd
        rows.append({"p": p, "b": b, "e": e, "x": x, "actual_max_prefix": round(act, 6),
                     "certified": round(bd, 6), "g_H_r": list(par) if par else None})
    return rows


def lk08_valuations() -> dict:
    """Exact: v_p(b^(s p^g) - 1) = c + g + v_p(s), and the reduced modulus after one difference."""
    ok, cases = True, 0
    for p, b, c in ((3, 16, 1), (5, 16, 1), (3, 10, 2), (7, 8, 1), (3, 64, 2)):
        for g in range(0, 4):
            for s in range(1, 40):
                ok &= vp(b ** (s * p ** g) - 1, p) == c + g + vp(s, p)
                cases += 1
    for p, b, c in ((3, 16, 1), (5, 16, 1), (3, 10, 2)):
        for m in range(c, 9):
            t, y = 1, b % p ** m
            while y != 1:
                y, t = y * b % p ** m, t + 1
            ok &= t == p ** (m - c)
            cases += 1
    return {"all_exact": ok, "cases": cases}


def lk08_large() -> list[dict]:
    """Certified bounds for the order-m ternary constants at sizes beyond direct summation."""
    rows = []
    for m in (2, 3, 4, 5):
        for j in (8, 16, 32, 64, 128, 256, 1024):
            lb, par = certificate_tower(3, 1, 2 * j * m, 2 * j)
            rows.append({"m": m, "j": j, "log3_Q": 2 * j * m, "log3_X": 2 * j,
                         "log10_certified": round(lb / math.log(10), 3),
                         "g_k_r": list(par) if par else None})
    return rows


def order_schedule(j: int) -> int:
    """m_j = 1 + floor(log2(j)/2): unbounded, with m_j 2^m_j = o(j)."""
    return 1 + (j.bit_length() - 1) // 2


def lk09_analytic(j: int, v: int = 0):
    """The explicit parameter choice in the proof of LK-09; returns (m, k, log bound) or None."""
    m = order_schedule(j)
    x = 2 * j
    k = int(math.floor((x - 2 * math.log(4.4 * x * (m + 1), 3)) / (m + 1)))
    if k < 1 or k > (x - v) / 2 - 2:
        return None
    lb = _log_bound(3, 1, 2 * j * m - v, x, x - k, k * math.log(3), k - 1, m - 1)
    assert lb is not None, (j, v)              # the proof says (C_r) holds for this choice
    assert lb <= math.log(4) - k * 2.0 ** -(m - 1) * math.log(3) + 1e-6
    return m, k, lb


def lk09_rows() -> list[dict]:
    rows = []
    for j in (10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6):
        an = lk09_analytic(j)
        lb, _ = certificate_tower(3, 1, 2 * j * order_schedule(j), 2 * j)
        rows.append({"j": j, "m_j": order_schedule(j),
                     "lambda_j": round(1 / order_schedule(j), 6),
                     "analytic_k": an[1] if an else None,
                     "log10_analytic_bound": round(an[2] / math.log(10), 3) if an else None,
                     "log10_searched_bound": round(lb / math.log(10), 3)})
    return rows


def r_bbp(n: int) -> Q:
    return Q(4, 8 * n - 7) - Q(2, 8 * n - 4) - Q(1, 8 * n - 3) - Q(1, 8 * n - 2)


def lk10_breadth() -> list[dict]:
    """Depth and lag-removable shares of log den(U_n) for the literal source."""
    rows, U, n = [], Q(0), 0
    for target in (120, 240, 480):
        while n < target:
            n += 1
            U = 16 * U + r_bbp(n)
        D, f, q = U.denominator, {}, 3
        while D > 1:
            while D % q == 0:
                f[q] = f.get(q, 0) + 1
                D //= q
            q += 2
        assert all(p ** a <= 8 * n for p, a in f.items())      # D_n | lcm(1..8n)
        logD = sum(a * math.log(p) for p, a in f.items())

        def removable(d: int) -> float:
            return sum(min(a, vp((pow(16, d, p ** a) - 1) % p ** a or p ** a, p)) * math.log(p)
                       for p, a in f.items())

        deep = sum(a * math.log(p) for p, a in f.items() if a >= 2)
        short = max((removable(d), d) for d in range(1, int(4 * math.log(n)) + 1))
        long_ = max((removable(d), d) for d in range(1, 4 * n + 1))
        assert all(removable(d) <= d * math.log(16) + 1e-9 for d in (1, 2, 3, 15, 420))
        rows.append({"n": n, "log_den_over_n": round(logD / n, 4), "primes": len(f),
                     "max_exponent": max(f.values()),
                     "powerful_share": round(deep / logD, 4),
                     "sqrt_bound_share": round(math.sqrt(8 * n) * math.log(8 * n) / logD, 4),
                     "best_short_lag": short[1], "short_lag_share": round(short[0] / logD, 4),
                     "best_lag_up_to_4n": long_[1], "long_lag_share": round(long_[0] / logD, 4)})
    return rows


def receipt() -> dict:
    return {"packet": "principia_scalae/descent",
            "LK-08_small_instances": lk08_small(),
            "LK-08_exact_valuations_and_orders": lk08_valuations(),
            "LK-08_depth_one": {"case": [3, 16, 16, 8, 6, 3],
                                "max_correlation_over_X": round(depth_one_ratio(1, 16, 3, 16, 3 ** 8, 6, 3), 6),
                                "hypothesis_bound_1_over_H": round(1 / 3, 6)},
            "LK-08_certified_large": lk08_large(),
            "LK-09_unbounded_order": lk09_rows(),
            "LK-10_breadth": lk10_breadth()}


if __name__ == "__main__":
    text = json.dumps(receipt(), indent=1, sort_keys=True) + "\n"
    if "--write" in sys.argv:
        (HERE / "DESCENT_RESULTS.json").write_text(text)
    sys.stdout.write(text)
