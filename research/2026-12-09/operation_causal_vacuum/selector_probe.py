#!/usr/bin/env python3
"""Exact finite receipts for the widened SELECTOR packets and grid controls."""

from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path
import json
import random
import runpy
import sys

OLD_PROBE = Path(__file__).resolve().parents[2] / "2026-12-08/principia_selector/probe.py"
original = runpy.run_path(str(OLD_PROBE))
b = original["b"]
C = original["C"]
g = original["r"]
source = original["source"]
primes = original["primes"]

# (prime class mod 4, last active multiplier, next multiplier, folded sum)
BANDS = (
    ((1, 1, 4, 60), (3, 4, 7, Fraction(-95, 2))),
    (
        (1, 1, 4, 60),
        (1, 6, 9, 47),
        (3, 2, 3, -30),
        (3, 4, 7, Fraction(-95, 2)),
        (3, 7, 10, Fraction(-325, 7)),
    ),
)
LANES = ((7, 60), (4, -30), (3, -15), (2, -15))
FOLDED = {
    1: {1: 60, 4: Fraction(-15, 2), 5: -3, 6: Fraction(-5, 2)},
    3: {2: -30, 3: -10, 4: Fraction(-15, 2), 7: Fraction(15, 14)},
}


def mod_fraction(value, p):
    value = Fraction(value)
    return value.numerator * pow(value.denominator, -1, p) % p


def valuation(value, p):
    assert value != 0
    result = 0
    while value % p == 0:
        value //= p
        result += 1
    return result


def packet(prime_list, start, stop, bands):
    return {
        p: weight
        for residue, last, following, weight in bands
        for p in prime_list
        if p % 4 == residue and last * p <= 8 * start - 7
        and following * p > 8 * stop - 10
    }


def freeze_checks(D, A, start, stop, weights):
    P = prod(weights)
    Q = D // P
    assert gcd(P, Q) == 1
    offset = 0
    for p, weight in weights.items():
        assert D % p == 0 and D % p**2 != 0
        # Compute the primary history independently from the raw lane addresses.
        history = [
            (n, Fraction(coefficient, (8 * n - a) // p))
            for n in range(1, stop)
            for a, coefficient in LANES
            if (8 * n - a) % p == 0
        ]
        assert history and max(n for n, _ in history) <= start
        folded = sum(
            mod_fraction(coefficient, p) * pow(b, 1 - n, p)
            for n, coefficient in history
        ) % p
        assert folded == mod_fraction(weight, p) and folded != 0
        p_residue = folded * pow(b, start - 1, p) % p
        offset += p_residue * (P // p)
        for n in range(start, stop):
            assert A[n] * pow(D // p, -1, p) % p == folded * pow(b, n - 1, p) % p
    for n in range(start, stop):
        companion = A[n] * pow(P, -1, Q) % Q
        assert (A[n] - companion * P - offset * pow(b, n - start, P) * Q) % D == 0
    return len(weights) * (stop - start)


def all_large_primary_checks(B, D, A, prime_list):
    large = [p for p in prime_list if p > isqrt(16 * B) and D % p == 0]
    large_D = prod(large)
    small_D = D // large_D
    lifted = [0] * (2 * B)
    for p in large:
        assert D % (p * p) != 0
        total = 0
        folded = FOLDED[p % 4]
        inverse = pow(D // p, -1, p)
        for n in range(1, 2 * B):
            for pole, coefficient in LANES:
                k, remainder = divmod(8 * n - pole, p)
                if remainder != 0:
                    continue
                r, offset = divmod(k - 1, 8)
                k0 = offset + 1
                formula = Fraction(folded[k0] * k0, k * b**r)
                actual = mod_fraction(Fraction(coefficient, k), p) * pow(b, 1 - n, p) % p
                assert mod_fraction(formula, p) == actual
                total = (total + actual) % p
            primary = total * pow(b, n - 1, p) % p
            assert A[n] * inverse % p == primary
            lifted[n] += primary * (D // p)
    assert all((value - primary) % large_D == 0 for value, primary in zip(A, lifted))
    return {"large_primary_checks": len(large) * (2 * B - 1), "small_D_bits": small_D.bit_length()}


def lag_data(D, A, start, L, d):
    lam = (b * b - 1) * D
    m = L - d
    raw_gaps = [(A[start + i + d] - A[start + i]) % D for i in range(m)]
    digits = [b * gap // D for gap in raw_gaps]
    signed = [2 * digit + 1 - b for digit in digits]
    u = [
        lam + 6 * (b * k * gap - digit * (digit + 1) * D)
        for k, gap, digit in zip(signed, raw_gaps, digits)
    ]
    return raw_gaps, digits, signed, u


def check_lag_values(D, A, start, L, weights, extra_primes):
    P = prod(weights)
    assert P > 2 * b**L
    lam = (b * b - 1) * D
    denominator = 2 * L * lam**2
    assert all(denominator % p for p in extra_primes)
    counts = {"negative": 0, "positive": 0, "zero": 0, "extra_prime_hits": 0}
    all_spline_values = set()
    for d in range(1, L):
        m = L - d
        raw_gaps, digits, signed, u = lag_data(D, A, start, L, d)
        S = sum(u)
        W = sum(k * b**i for i, k in enumerate(signed))
        H = (b**d - 1) * W
        assert 0 < abs(H) < b**L and W % 2 == 1
        assert (W + b**m - 1) // 2 == sum(digit * b**i for i, digit in enumerate(digits))
        # Includes the distinct-spline-values corollary on selected pairs.
        assert all_spline_values.isdisjoint(u) and len(set(u)) == len(u)
        all_spline_values.update(u)
        if L <= 16:
            for gap, value in zip(raw_gaps, u):
                assert Fraction(value, lam) == original["Kp"](Fraction(gap, D)) / C
        numerators = [denominator + S * value for value in u]
        assert all(value > 0 for value in numerators)

        reconstruction = 0
        for p, weight in weights.items():
            multiplier = 6 * b * (D // p) * mod_fraction(weight, p) * pow(b, start - 1, p)
            assert multiplier % p != 0
            H_residue = S * pow(multiplier, -1, p) % p
            assert H_residue == H % p
            p_cofactor = P // p
            reconstruction += H_residue * p_cofactor * pow(p_cofactor, -1, p)
            vo = valuation(S, p)
            resonant = pow(b, d, p) == 1
            positive = 0
            for i, (k, value, numerator) in enumerate(zip(signed, u, numerators)):
                assert (value - multiplier * (pow(b, d, p) - 1) * k * pow(b, i, p)) % p == 0
                exponent = valuation(numerator, p) - 2
                if value == 0:
                    assert exponent == 0
                else:
                    vu = valuation(value, p)
                    if vo + vu < 2:
                        assert exponent == vo + vu - 2
                    elif vo + vu > 2:
                        assert exponent == 0
                    else:
                        unit_sum = denominator // p**2 + (S // p**vo) * (value // p**vu)
                        assert exponent == valuation(unit_sum, p)
                if exponent > 0:
                    positive += 1
                    if not resonant:
                        assert vo == 2
                label = "positive" if exponent > 0 else "negative" if exponent < 0 else "zero"
                counts[label] += 1
            if positive and not resonant:
                t = next(order for order in range(1, p) if pow(b, order, p) == 1)
                assert positive <= b * (1 + (m - 1) // t)

        centered = (reconstruction + P // 2) % P - P // 2
        assert centered == H
        for p in extra_primes:
            for value, numerator in zip(u[:3], numerators[:3]):
                if numerator % p == 0:
                    assert (S * value) % p != 0
                    counts["extra_prime_hits"] += 1
    counts["decoded_lags"] = L - 1
    counts["distinct_spline_values"] = len(all_spline_values)
    return counts


def seeded(A, D, Q, t):
    return [(value + (D // Q) * t * pow(b, n, D)) % D for n, value in enumerate(A)]


def log_lower(D, A, start, L):
    squared = sum(sum(lag_data(D, A, start, L, d)[3])**2 for d in range(1, L))
    return Fraction(squared, 4 * L * ((b * b - 1) * D)**2)


def nearest_integer(value):
    return (value + Fraction(1, 2)) // 1


def word_seed(D, A, Q, start, L, d, word):
    """Invert the prescribed lag digits, then hit one branch by the seed grid."""
    m = L - d
    raw_gaps = lag_data(D, A, start, L, d)[0]
    shifts = [
        Fraction(raw_gaps[i + 1] - b * raw_gaps[i], D) % 1
        for i in range(m - 1)
    ] + [0]
    # Tuple gives a terminal-coordinate interval and an affine map for x_i.
    segments = [(Fraction(0), Fraction(1), Fraction(1), Fraction(0))]
    for j, shift in zip(reversed(word), reversed(shifts)):
        previous = []
        for lo, hi, slope, intercept in segments:
            crossing = (shift - intercept) / slope
            split = [lo, crossing, hi] if lo < crossing < hi else [lo, hi]
            for left, right in zip(split, split[1:]):
                value = (left + right) * slope / 2 + intercept - shift
                previous.append((left, right, slope / b, (j + intercept - shift - value // 1) / b))
        segments = previous
    assert len(segments) <= m + 1
    grid_modulus = Q // gcd(Q, b**d - 1)
    shift_zero = Fraction(raw_gaps[0], D)
    for left, right, slope, intercept in segments:
        x_lo = left * slope + intercept
        x_hi = right * slope + intercept
        if x_hi - x_lo <= Fraction(1, grid_modulus):
            continue
        w = ((x_lo - shift_zero) * grid_modulus) // 1 + 1
        assert x_lo < shift_zero + Fraction(w, grid_modulus) < x_hi
        coefficient = b**start * (b**d - 1)
        t = w * pow(coefficient // gcd(Q, coefficient), -1, grid_modulus) % grid_modulus
        assert lag_data(D, seeded(A, D, Q, t), start, L, d)[1] == word
        return
    raise AssertionError("mesh too coarse for this word fixture")


def seed_controls(B, D, A, all_weights):
    F = prod(all_weights)
    Q = D // F
    while Q % 3 == 0:
        Q //= 3
    L = B // 2
    assert Q > b**(2 * B)
    last = 2 * B + 16
    truncated_lock = -sum(g(n) / b**n for n in range(1, last + 1))
    lock_error = Fraction(77, (b - 1) * (last + 1)**2 * b**last)
    locked = seeded(A, D, Q, nearest_integer(Q * truncated_lock))
    for n in range(B, 2 * B):
        centered = (locked[n] + D // 2) % D - D // 2
        radius = Fraction(77, (b - 1) * (n + 1)**2) + b**n * (Fraction(1, 2 * Q) + lock_error)
        assert abs(Fraction(centered, D)) <= radius
    starts = (B, B + L)
    large = [log_lower(D, locked, start, L) for start in starts]
    assert all(value > Fraction(L**2, 24) for value in large)

    # Deterministic finite search for a same-denominator diffuse fixture.
    prng = random.Random(B)
    candidate_bounds = []
    for _ in range(8):
        candidate = seeded(A, D, Q, prng.randrange(Q))
        assert all((candidate[n] - A[n]) % (D // Q) == 0 for n in range(2 * B))
        candidate_bounds.append([log_lower(D, candidate, start, L) for start in starts])
    small = min(candidate_bounds, key=sum)
    small_total = sum(small)
    assert small_total < min(large)
    for start in starts:
        for d in (1, L // 2, L - 1):
            m = L - d
            for word in ([0] * m, [b - 1] * m, [((3 * i) + 5) % b for i in range(m)]):
                word_seed(D, A, Q, start, L, d, word)
    assert all((locked[n] - A[n]) % (D // Q) == 0 for n in range(2 * B))
    return {
        "complement_bits": Q.bit_length(),
        "locked_lower_floors": [value // 1 for value in large],
        "diffuse_upper_ceilings": [-((-2 * value) // 1) for value in small],
        "word_controls": 18,
    }


def run(B):
    assert B >= 32 and B & (B - 1) == 0
    D, A = source(B)
    L = B // 2
    prime_list = primes(16 * B + 101)
    for p in prime_list:
        if p > isqrt(16 * B):
            expected = any(
                (p if p % 4 == 1 else 2 * p) <= 16 * B - 8 - a
                and ((p if p % 4 == 1 else 2 * p) + a) % 8 == 0
                for a, _ in LANES
            )
            assert (D % p == 0) == expected
    extra_primes = [p for p in prime_list if (2 * L * 255 * D) % p != 0]
    union = set()
    blocks = []
    for start, bands in zip((B, B + L), BANDS):
        weights = packet(prime_list, start, start + L, bands)
        union.update(weights)
        checked = freeze_checks(D, A, start, start + L, weights)
        blocks.append({
            "packet_primes": len(weights),
            "packet_bits": prod(weights).bit_length(),
            "primary_clock_checks": checked,
            **check_lag_values(D, A, start, L, weights, extra_primes),
        })
    return {
        "B": B,
        "D_bits": D.bit_length(),
        **all_large_primary_checks(B, D, A, prime_list),
        "blocks": blocks,
        **seed_controls(B, D, A, union),
    }


if __name__ == "__main__":
    shells = [int(argument) for argument in sys.argv[1:]] or [32, 64, 128]
    print(json.dumps([run(B) for B in shells], indent=2))
