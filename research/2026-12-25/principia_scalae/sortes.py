#!/usr/bin/env python3
"""PRINCIPIA SCALAE III -- SORTES: the coin ensemble around the BBP source (LK-11..LK-15).

Each term r(n) 16^-n of the four-pole series is kept or altered by an independent fair
coin.  Exact parts use fractions.Fraction and big integers; trigonometric sums are double
precision and are finite observations or numerical checks of proved inequalities.
Coins come from SHA-256 of (label, n): deterministic on every platform, no RNG state.

    python research/2026-12-25/principia_scalae/sortes.py            # print receipt
    python research/2026-12-25/principia_scalae/sortes.py --write    # rewrite SORTES_RESULTS.json
"""
from __future__ import annotations

import cmath
import hashlib
import itertools
import json
import math
import sys
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAU = 2 * math.pi


def e(x: float) -> complex:
    return cmath.exp(1j * TAU * x)


def r(n: int) -> Q:
    return Q(4, 8 * n - 7) - Q(2, 8 * n - 4) - Q(1, 8 * n - 3) - Q(1, 8 * n - 2)


def coin(label: str, n: int) -> int:
    """Fair bit from SHA-256; identical on every platform."""
    return hashlib.sha256(f"{label}:{n}".encode()).digest()[0] & 1


# ------------------------------------------------------------ LK-11 factorization
def correlation_exact(n: int, m: int, h: int, law: tuple[int, int]) -> tuple[complex, complex]:
    """(E e(h(U_m-U_n)) by full enumeration, state factor times innovation product)."""
    u, v = law
    lhs, state = 0j, 0j
    for xi in itertools.product((u, v), repeat=m):
        U = Q(0)
        Un = None
        for j in range(1, m + 1):
            U = 16 * U + xi[j - 1] * r(j)
            if j == n:
                Un = U
        lhs += e(float((h * (U - Un)) % 1))
    for xi in itertools.product((u, v), repeat=n):
        U = Q(0)
        for j in range(1, n + 1):
            U = 16 * U + xi[j - 1] * r(j)
        state += e(float((h * (16 ** (m - n) - 1) * U) % 1))
    lhs /= 2 ** m
    state /= 2 ** n
    innov = 1 + 0j
    for j in range(n + 1, m + 1):
        c = float((h * 16 ** (m - j) * r(j)) % 1)
        innov *= (e(u * c) + e(v * c)) / 2
    return lhs, state * innov


# ------------------------------------------------------------ LK-12 the resonant bank
def bank(B: int, eps: float) -> list[int]:
    L = math.log(B, 16)
    return [i for i in range(int(math.ceil((2 + eps) * L)), int(math.floor((3 - eps) * L)) + 1)]


def theta(i: int, m: int) -> float:
    """16^i r(m-i) mod 1, exactly reduced before conversion."""
    q = r(m - i)
    return (pow(16, i, q.denominator) * q.numerator % q.denominator) / q.denominator


def majorant(x: float) -> float:
    """g(x) = 3/4 + cos(2 pi x)/4 >= |cos(pi x)|."""
    return 0.75 + 0.25 * math.cos(TAU * x)


def shell_average(B: int, eps: float, hd: int, sub: list[int] | None = None) -> dict:
    """Mean over m in [B,2B) of prod_i |cos(pi hd theta_i)| and of the majorant product."""
    I = bank(B, eps) if sub is None else sub
    a = b = 0.0
    for m in range(B, 2 * B):
        pa = pb = 1.0
        for i in I:
            t = hd * theta(i, m)
            pa *= abs(math.cos(math.pi * t))
            pb *= majorant(t)
        a += pa
        b += pb
    s = len(I)
    return {"B": B, "bank": [I[0], I[-1]] if I else [], "s": s,
            "mean_abs_cos_product": round(a / B, 6), "two_over_pi_pow_s": round((2 / math.pi) ** s, 6),
            "mean_majorant_product": round(b / B, 6), "three_quarters_pow_s": round(0.75 ** s, 6)}


def derivative_window(B: int, I: list[int]) -> bool:
    """Hypothesis of LK-12: ((8x-2)/(8x-8 i_max-7))^3 <= 2 on the shell."""
    return ((8 * B - 2) / (8 * B - 8 * max(I) - 7)) ** 3 <= 2


def chirp_bound(B: int, i_star: int, hd: int) -> float:
    """Proved bound for |sum_{B<=m<2B} e(hd sum_i k_i 16^i r(m-i))| / B, top index i_star."""
    lam1 = hd * 16 ** i_star * (13 / 15) * 240 / (16 * B) ** 3
    lam2 = hd * 16 ** i_star * (16 / 15) * 480 / (8 * B - 2) ** 3
    return (3 / (2 * math.pi * lam1) + 2 * math.pi * lam2 * B) / B


def chirp_sum(B: int, k: dict[int, int], hd: int) -> float:
    s = 0j
    for m in range(B, 2 * B):
        s += e(hd * sum(c * theta(i, m) for i, c in k.items()))
    return abs(s) / B


def phi_prime_ratio(B: int, k: dict[int, int]) -> tuple[float, float]:
    """(min, max) over the shell of |Phi'(x)| / (16^i* / B^3) with Phi = sum k_i 16^i r(x-i);
    r'(x) is evaluated exactly from the four poles."""
    def rp(x: Q) -> Q:
        return (-32 / (8 * x - 7) ** 2 + 16 / (8 * x - 4) ** 2
                + 8 / (8 * x - 3) ** 2 + 8 / (8 * x - 2) ** 2)
    top = max(k)
    vals = []
    for x in (B, B + B // 3, B + 2 * B // 3, 2 * B):
        d = sum(c * 16 ** i * rp(Q(x - i)) for i, c in k.items())
        vals.append(abs(float(d * B ** 3 / 16 ** top)))
    return min(vals), max(vals)


# ------------------------------------------------------------ digits of a coin member
def hex_digits(N: int, keep) -> list[int]:
    """First N base-16 digits of sum_n keep(n) r(n) 16^-n, keep(n) in {-1,0,1}; exact."""
    P = N + 24
    total = 0
    for n in range(1, P + 1):
        c = keep(n)
        if c:
            q = r(n)
            total += c * (q.numerator * 16 ** (P - n) // q.denominator)
    total %= 16 ** P                      # fractional part (handles negative totals)
    s = total >> (4 * 24)                 # truncation error < P ulps of 16^-P: digits unaffected
    out = []
    for _ in range(N):
        out.append(s & 15)
        s >>= 4
    return out[::-1]


def digit_stats(d: list[int], hs=(1, 2, 3, 5)) -> dict:
    N = len(d)
    counts = [0] * 16
    for x in d:
        counts[x] += 1
    chi = sum((c - N / 16) ** 2 / (N / 16) for c in counts)
    pairs = [0] * 256
    for a, b in zip(d, d[1:]):
        pairs[16 * a + b] += 1
    chi2 = sum((c - (N - 1) / 256) ** 2 / ((N - 1) / 256) for c in pairs)
    xs = [sum(d[n + j] * 16.0 ** -(j + 1) for j in range(10)) for n in range(N - 10)]
    weyl = {str(h): round(abs(sum(e(h * x) for x in xs)) / len(xs), 5) for h in hs}
    return {"N": N, "chi2_digits_15dof": round(chi, 2), "chi2_pairs_255dof": round(chi2, 1),
            "weyl": weyl}


def member_weight(label: str, ticks=(120, 240)) -> list[dict]:
    """log den(U_n)/n and powerful share for a random sub-series: the regime of the member."""
    rows, U, n = [], Q(0), 0
    for target in ticks:
        while n < target:
            n += 1
            U = 16 * U + coin(label, n) * r(n)
        D, f, q = U.denominator, {}, 3
        while D > 1:
            while D % q == 0:
                f[q] = f.get(q, 0) + 1
                D //= q
            q += 2
        logD = sum(a * math.log(p) for p, a in f.items())
        deep = sum(a * math.log(p) for p, a in f.items() if a >= 2)
        rows.append({"n": n, "kept_ticks": sum(coin(label, j) for j in range(1, n + 1)),
                     "log_den_over_n": round(logD / n, 4), "primes": len(f),
                     "powerful_share": round(deep / logD, 4)})
    return rows


def stride(B: int, eps: float) -> int:
    """LK-14: coins only on multiples of g_B; each residue class sees >= 5 ln ln B bank ticks."""
    s = len(bank(B, eps))
    return max(1, int(s // max(1.0, 5 * math.log(math.log(B)))))


# ------------------------------------------------------------------- receipt
EPS = 0.086


def receipt() -> dict:
    fact = []
    for law, name in (((0, 1), "deletion"), ((-1, 1), "sign")):
        worst = 0.0
        for n, m, h in ((2, 5, 1), (3, 7, 1), (4, 9, 3), (1, 8, 2), (5, 10, 1)):
            a, b = correlation_exact(n, m, h, law)
            worst = max(worst, abs(a - b))
        fact.append({"law": name, "pairs": 5, "max_abs_difference": float(f"{worst:.1e}")})
    shells = [shell_average(B, EPS, 1) for B in (2 ** 10, 2 ** 12, 2 ** 14)]
    shells_sign = [shell_average(B, EPS, 2) for B in (2 ** 12, 2 ** 14)]
    chirps = []
    for B in (2 ** 12, 2 ** 14):
        I = bank(B, EPS)
        mid = I[len(I) // 2]
        for k in ({mid: 1}, {mid: 1, mid - 1: -1}, {I[-1]: 1, I[0]: 1, mid: -1}):
            assert derivative_window(B, I)
            lo, hi = phi_prime_ratio(B, k)
            top = max(k)
            assert lo >= (13 / 15) * 240 / 16 ** 3 and hi <= (16 / 15) * 480 / (8 - 2 / B) ** 3
            got, bd = chirp_sum(B, k, 1), chirp_bound(B, top, 1)
            assert got <= bd
            chirps.append({"B": B, "k": {str(i): c for i, c in sorted(k.items())},
                           "abs_mean": round(got, 5), "proved_bound": round(bd, 4)})
    N = 12000
    members = {"pi_all_kept": lambda n: 1}
    for lab in ("a", "b", "c"):
        members[f"random_subseries_{lab}"] = (lambda L: lambda n: coin(L, n))(lab)
    members["complement_of_a"] = lambda n: 1 - coin("a", n)
    members["random_signs_d"] = lambda n: 2 * coin("d", n) - 1
    members["coins_on_even_ticks_only"] = lambda n: 1 if n % 2 else coin("s", n)
    digits = {name: digit_stats(hex_digits(N, keep)) for name, keep in members.items()}
    split = hex_digits(60, lambda n: coin("a", n)), hex_digits(60, lambda n: 1 - coin("a", n))
    pi60 = hex_digits(60, lambda n: 1)
    tot = (int("".join("%x" % x for x in split[0]), 16) + int("".join("%x" % x for x in split[1]), 16))
    return {"packet": "principia_scalae/sortes", "eps": EPS,
            "LK-11_factorization": fact,
            "LK-12_shell_means_deletion": shells, "LK-12_shell_means_sign": shells_sign,
            "LK-12_chirp_sums": chirps,
            "LK-13_members_12000_hex_digits": digits,
            "LK-15_member_a_weight": member_weight("a"),
            "LK-13_pi_over_16_first_digits": "".join("%x" % x for x in pi60[:24]),
            "LK-15_split_sums_to_pi_over_16": abs(tot - int("".join("%x" % x for x in pi60), 16)) <= 1,
            "LK-14_theorem_stride_g_B_at_log2_B": {str(k): stride(2 ** k, EPS) for k in (16, 64, 250, 1000, 4000)}}


if __name__ == "__main__":
    text = json.dumps(receipt(), indent=1, sort_keys=True) + "\n"
    if "--write" in sys.argv:
        (HERE / "SORTES_RESULTS.json").write_text(text)
    sys.stdout.write(text)
