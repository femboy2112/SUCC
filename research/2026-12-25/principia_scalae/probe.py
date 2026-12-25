#!/usr/bin/env python3
"""PRINCIPIA SCALAE -- exact probe for the laps-per-kick ladder (LK-01..LK-07).

Everything arithmetic is done in integers / fractions.Fraction.  Complex
exponential sums are evaluated in double precision and compared with the
proved bounds with an explicit slack; they are numerical checks of proved
inequalities and finite observations, never proofs.  No external digits of
pi, no random seeds.

    python research/2026-12-25/principia_scalae/probe.py            # print receipt
    python research/2026-12-25/principia_scalae/probe.py --write    # rewrite RESULTS.json
"""
from __future__ import annotations

import cmath
import json
import math
import sys
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAU = 2 * math.pi
SLACK = 1e-7


def e(x: float) -> complex:
    return cmath.exp(1j * TAU * x)


# ---------------------------------------------------------------- arithmetic
def order(b: int, m: int) -> int:
    """Multiplicative order of b modulo m (m >= 1, gcd(b, m) = 1); order 1 for m = 1."""
    if m == 1:
        return 1
    if gcd(b, m) != 1:
        raise ValueError("b must be a unit modulo m")
    lam = carmichael(m)
    t = lam
    for p in prime_factors(lam):
        while t % p == 0 and pow(b, t // p, m) == 1:
            t //= p
    return t


def prime_factors(n: int) -> list[int]:
    out, p = [], 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out.append(n)
    return out


def factorint(n: int) -> dict[int, int]:
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def carmichael(m: int) -> int:
    lam = 1
    for p, a in factorint(m).items():
        if p == 2:
            l = 1 if a == 1 else (2 if a == 2 else 2 ** (a - 2))
        else:
            l = (p - 1) * p ** (a - 1)
        lam = lam * l // gcd(lam, l)
    return lam


# ------------------------------------------------------------- LK-01 (Korobov)
def orbit_sum(a: int, b: int, m: int, length: int, c: int = 0, tau: int | None = None) -> complex:
    """sum_{t<length} e(a b^t / m + c t / tau)."""
    s, x = 0j, a % m
    for t in range(length):
        ph = x / m + ((c * t) / tau if tau else 0.0)
        s += e(ph)
        x = x * b % m
    return s


def korobov_bound(m: int, tau: int, length: int) -> float:
    """LK-01(c): sqrt(m) * (length/tau + 2 + log tau)."""
    return math.sqrt(m) * (length / tau + 2 + math.log(tau))


def lk01_exhaustive(bases=(2, 10, 16), max_mod=64) -> dict:
    """Exhaustive check of LK-01 (a),(b),(c) on all small moduli."""
    worst_a = worst_c = 0.0
    cases = 0
    for b in bases:
        for m in range(1, max_mod + 1):
            if gcd(b, m) != 1:
                continue
            tau = order(b, m)
            for a in range(1, m + 1):
                if gcd(a, m) != 1:
                    continue
                # (a),(b): complete twisted sums, all twists
                for c in range(tau):
                    v = abs(orbit_sum(a, b, m, tau, c, tau))
                    worst_a = max(worst_a, v / math.sqrt(m))
                    assert v <= math.sqrt(m) + SLACK, (b, m, a, c, v)
                # (c): incomplete sums of every length up to 2 tau + 1
                s, x = 0j, a % m
                for length in range(1, 2 * tau + 2):
                    s += e(x / m)
                    x = x * b % m
                    bd = korobov_bound(m, tau, length)
                    worst_c = max(worst_c, abs(s) / bd)
                    assert abs(s) <= bd + SLACK, (b, m, a, length)
                    cases += 1
    return {"bases": list(bases), "max_modulus": max_mod, "incomplete_cases": cases,
            "max_complete_over_sqrt_m": round(worst_a, 6),
            "max_incomplete_over_bound": round(worst_c, 6)}


# --------------------------------------------------------- kick sources (LK-02)
class KickSource:
    """alpha = sum_k c_k b^{-n_k}; exact block states V_k = b^{n_k} alpha_k mod 1 = u_k/D_k."""

    def __init__(self, b: int, kicks: list[tuple[int, Q]]):
        self.b = b
        self.kicks = sorted(kicks)
        assert all(n >= 1 for n, _ in self.kicks)
        assert all(gcd(c.denominator, b) == 1 for _, c in self.kicks)
        self.states = []          # (n_k, u_k, D_k)
        v, last = Q(0), None
        for n, c in self.kicks:
            if last is not None:
                v = v * b ** (n - last)
            v = (v + c) % 1
            last = n
            self.states.append((n, v.numerator, v.denominator))

    def bound_C(self) -> Q:
        return max(abs(c) for _, c in self.kicks)

    def rational_phase(self, n: int) -> Q:
        """Exact b^{t} u_k / D_k mod 1 for the block containing n (tail excluded)."""
        k = max(i for i, (nk, _, _) in enumerate(self.states) if nk <= n)
        nk, u, D = self.states[k]
        return Q(u * pow(self.b, n - nk, D) % D, D)

    def tail(self, n: int) -> Q:
        """Exact finite-truncation tail rho_n = sum_{j>k} c_j b^{n-n_j} over the stored kicks."""
        return sum((c * Q(1, self.b ** (nj - n)) for nj, c in self.kicks if nj > n), Q(0))

    def weyl_block_sums(self, h: int, N: int) -> tuple[complex, float]:
        """(rational-part Weyl sum over n_1 <= n < N, proved LK-03 bound for it)."""
        total, bound = 0j, 0.0
        for k, (nk, u, D) in enumerate(self.states):
            if nk >= N:
                break
            nxt = self.states[k + 1][0] if k + 1 < len(self.states) else N
            length = min(nxt, N) - nk
            g = gcd(h, D)
            m = D // g
            a = (h // g) * u % m if m > 1 else 0
            total += orbit_sum(a, self.b, m, length) if m > 1 else complex(length)
            bound += korobov_bound(m, order(self.b, m), length)
        return total, bound


def ternary_lane(K: int) -> KickSource:
    """Lane 0 of the four-pole BBP source at its ternary-power births 8n-7 = 9^j."""
    return KickSource(16, [((9 ** j + 7) // 8, Q(4, 9 ** j)) for j in range(1, K + 1)])


def r_bbp(n: int) -> Q:
    return Q(4, 8 * n - 7) - Q(2, 8 * n - 4) - Q(1, 8 * n - 3) - Q(1, 8 * n - 2)


def four_lane_thinned(K: int) -> KickSource:
    """All four signed BBP poles, kept only at the ticks n_j = (9^j+7)/8."""
    return KickSource(16, [((9 ** j + 7) // 8, r_bbp((9 ** j + 7) // 8)) for j in range(1, K + 1)])


def lk04_ternary(K: int = 6, hs=(1, 2, 3, 5, 9, 16, 27)) -> dict:
    src = ternary_lane(K + 1)
    rows = []
    for k, (nk, u, D) in enumerate(src.states[:K], start=1):
        assert nk == (9 ** k + 7) // 8 and D == 9 ** k and gcd(u, D) == 1
        tau = order(16, D)
        assert tau == 3 ** (2 * k - 1)
        # LK-04(b): a full block is exactly three laps of the coset u(1+3Z) mod 9^k
        assert src.states[k][0] - nk == 3 * tau == D
        for h in (1, 2, 5, 3 ** (2 * k - 2)):
            a = (h // gcd(h, D)) * u % (D // gcd(h, D))
            assert abs(orbit_sum(a, 16, D // gcd(h, D), tau)) < 1e-6 * tau
        rows.append({"k": k, "n_k": nk, "D_k": D, "tau_k": tau,
                     "full_block_laps": 3, "sqrtD_over_tau": round(math.sqrt(D) / tau, 6)})
    weyl = []
    for K0 in range(2, K + 1):
        N = src.states[K0][0]                       # N = n_{K0+1}: K0 complete blocks
        n1 = src.states[0][0]
        for h in hs:
            s, bd = src.weyl_block_sums(h, N)
            assert abs(s) <= bd + SLACK
            C = float(src.bound_C())
            full_bound = bd + 4 * math.pi * abs(h) * C * K0 + n1
            weyl.append({"blocks": K0, "N": N, "h": h,
                         "abs_W_rational": round(abs(s) / N, 6),
                         "proved_bound_W": round(full_bound / N, 6)})
    return {"blocks": rows, "weyl": weyl}


def lk02_tail_and_direct(K: int = 4, N: int = 400) -> dict:
    """Independent path: compare block decomposition with direct exact b^n alpha mod 1."""
    src = ternary_lane(K)
    alpha = sum((c * Q(1, 16 ** n) for n, c in src.kicks), Q(0))
    ok = True
    C = src.bound_C()
    for n in range(src.states[0][0], N):
        direct = (alpha * 16 ** n) % 1
        tail = src.tail(n)
        assert (src.rational_phase(n) + tail) % 1 == direct
        nxt = min(nk for nk, _ in src.kicks if nk > n)
        assert 0 <= tail <= 2 * C * Q(1, 16 ** (nxt - n))
        ok &= tail * 16 ** (nxt - n) <= 2 * C
    return {"ticks_checked": N - src.states[0][0], "block_plus_tail_equals_direct": True,
            "tail_within_2C_b_pow_minus_gap": ok, "bound_2C": str(2 * C)}


def lk03_order_control() -> dict:
    """Hypothesis (A) is needed: modulus 255 = 16^2-1 has order 2; the orbit never spreads."""
    m, b = 255, 16
    tau = order(b, m)
    length = 4000
    s = orbit_sum(1, b, m, length)
    return {"modulus": m, "order": tau, "length": length,
            "abs_sum_over_length": round(abs(s) / length, 6),
            "bound_over_length": round(korobov_bound(m, tau, length) / length, 6)}


def lk05_four_lane(K: int = 4) -> dict:
    """OBSERVED only: the tower breaks when all four lanes are kept at the ternary ticks."""
    src = four_lane_thinned(K)
    rows = []
    for k, (nk, u, D) in enumerate(src.states, start=1):
        tau = order(16, D)
        rows.append({"k": k, "n_k": nk, "D_k": str(D), "log_D": round(math.log(D), 6),
                     "tau_k": str(tau), "sqrtD_over_tau": float(f"{math.sqrt(D) / tau:.4e}"),
                     "gap_to_next": (9 ** (k + 1) - 9 ** k) // 8,
                     "sqrtD_times_2_plus_logD": float(f"{math.sqrt(D) * (2 + math.log(D)):.4e}")})
    return {"rows": rows, "hypothesis_A_trend": "sqrtD_over_tau increases on k<=4",
            "hypothesis_B": "gap is below sqrtD(2+logD) at every k<=4"}


def lk06_pi_placement(N: int = 240) -> dict:
    """Unit-gap placement of the literal zero-seeded four-pole source."""
    U, rows = Q(0), []
    for n in range(1, N + 1):
        U = 16 * U + r_bbp(n)
        if n in (30, 60, 120, 240):
            D = U.denominator
            assert D % 2 == 1
            rows.append({"n": n, "log_den_over_n": round(math.log(D) / n, 6),
                         "gap": 1, "sqrt_den_exceeds_gap": math.log(D) / 2 > 0})
    return {"rows": rows, "block_bound_per_tick_at_least": 1}


def lk07_force_only(N: int = 400) -> dict:
    """LK-07 calibration: a force-only innovation cannot see the seed.

    For any integer multiplier sequence M_n (here M_n = lcm of the four pole denominators
    through n, a stand-in for a conductor) and ANY seed s, the innovation
    e(M_n (U_n(s) - 16 U_{n-1}(s))) - 1 equals e(M_n r(n)) - 1.  We check the identity
    exactly for the zero seed, the alias seed 1/16 and the rational seeds 1/3 and -22/7."""
    seeds = [Q(0), Q(1, 16), Q(1, 3), Q(-22, 7)]
    states = list(seeds)
    M, same = 1, True
    for n in range(1, N + 1):
        for d in (8 * n - 7, 8 * n - 4, 8 * n - 3, 8 * n - 2):
            M = M * d // gcd(M, d)
        f = r_bbp(n)
        new = [16 * U + f for U in states]
        innov = {(M * (V - 16 * U)) % 1 for U, V in zip(states, new)}
        same &= innov == {(M * f) % 1}
        states = new
    return {"ticks": N, "seeds": [str(s) for s in seeds],
            "innovation_identical_for_all_seeds": same}


def receipt() -> dict:
    return {
        "packet": "principia_scalae",
        "LK-01": lk01_exhaustive(),
        "LK-02": lk02_tail_and_direct(),
        "LK-03_control_order": lk03_order_control(),
        "LK-04": lk04_ternary(),
        "LK-05_observed": lk05_four_lane(),
        "LK-06": lk06_pi_placement(),
        "LK-07": lk07_force_only(),
    }


if __name__ == "__main__":
    r = receipt()
    text = json.dumps(r, indent=1, sort_keys=True) + "\n"
    if "--write" in sys.argv:
        (HERE / "RESULTS.json").write_text(text)
    sys.stdout.write(text)
