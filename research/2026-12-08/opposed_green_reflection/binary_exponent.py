"""Exact checks for the exponent clock and reciprocal correction in the four BBP lanes."""

from fractions import Fraction
from math import comb, factorial
import json


def exponent_moment(n, degree):
    # Direct integral Taylor coefficients of y^(8n)G(y) via its rational germ.
    coeff = []
    for k in range(degree + 1):
        term = -comb(8 * n + 1, k - 1) if 1 <= k <= 8 * n + 2 else 0
        for lag, weight in ((1, 2), (3, 2), (4, 1)):
            if k >= lag:
                term += weight * coeff[k - lag]
        coeff.append(term)
    stirling = [1]
    for _ in range(degree):
        stirling = [0] + [stirling[j - 1] + (j * stirling[j] if j < len(stirling) else 0)
                           for j in range(1, len(stirling) + 1)]
    return sum(value * factorial(j) * stirling[j] for j, value in enumerate(coeff))


def moment_register(n, m, k, odd_only=False):
    mod = 2 ** k
    result = 0
    for j in range((k + 3) // 4):
        a = 8 * (n - j)
        term = -4 * pow(a - 7, m, mod) + pow(a - 3, m, mod)
        if not odd_only:
            term += 2 * pow(a - 4, m, mod) + pow(a - 2, m, mod)
        result += 16 ** j * term
    return result % mod


def even_correction(n, k):
    mod = 2 ** k
    result = 0
    for j in range((k + 3) // 4):
        x = n - j
        result += 16 ** j * (3 * x - 1) * pow((2 * x - 1) * (4 * x - 1), -1, mod)
    return result % mod


def direct_states(last):
    states = [Fraction(0)]
    for n in range(1, last + 1):
        kick = sum(Fraction(w, 8 * n - c) for c, w in ((7, 4), (4, -2), (3, -1), (2, -1)))
        states.append(16 * states[-1] + kick)
    return states


def residue(q, k):
    return q.numerator * pow(q.denominator, -1, 2 ** k) % (2 ** k)


def valuation(x):
    if not x:
        raise ValueError("zero has no finite valuation")
    return (abs(x) & -abs(x)).bit_length() - 1


def check_period(n, k):
    period = 2 ** max(0, k - 2)
    values = [moment_register(n, m, k) for m in range(k + 2 * period)]
    cycle = values[k:k + period]
    assert cycle == values[k + period:]
    assert len(set(cycle)) == period
    assert values[k - 1] != values[k - 1 + period]
    for m in range(k, k + period):
        assert values[m] == moment_register(n, m, k, odd_only=True)


def main():
    for n in range(8):
        for m in range(33):
            assert exponent_moment(n, m) % (2 ** 60) == moment_register(n, m, 60)
        for k in range(1, 11):
            check_period(n, k)
        for h in range(3, 17):
            k = h + 5
            diff = moment_register(n, 2 ** h - 1, k) - moment_register(n, -1, k, True)
            assert valuation(diff) == h + 2

    beta = 0
    beta_residues = {}
    for k in range(1, 65):
        if even_correction(beta, k):
            beta += 2 ** (k - 1)
        assert even_correction(beta, k) == 0
        if k in (4, 8, 16, 32, 64):
            beta_residues[k] = beta

    states = direct_states(75)
    for n, u in enumerate(states):
        odd = moment_register(n, -1, 64, True)
        assert (odd + even_correction(n, 64)) % (2 ** 64) == residue(-u, 64)
        for offset in range(1, 24):
            if n + offset >= len(states):
                break
            full = residue(u - states[n + offset], 64)
            odd_gap = moment_register(n + offset, -1, 64, True) - odd
            assert valuation(full) == valuation(offset)
            assert valuation(odd_gap) == 3 + valuation(offset)
            assert valuation(full - odd_gap) == valuation(offset)
    assert even_correction(0, 64) != 0
    for k in range(1, 12):
        vals = [even_correction(n, k) for n in range(2 ** k)]
        assert sorted(vals) == list(range(2 ** k))
    print(json.dumps({
        "integer_moment_vs_germ_exact_comparisons": 8 * 33,
        "modulus_bits_for_germ_check": 60,
        "period_and_preperiod_checks": 80,
        "finite_reciprocal_transport_checks": 8 * 14,
        "original_reciprocal_states_replayed_at_64_bits": len(states),
        "strict_lag_valuations_checked": sum(min(23, len(states) - 1 - n) for n in range(len(states))),
        "even_correction_permutations_checked_through_bits": 11,
        "unique_exact_agreement_clock_modulo_two_to_k": beta_residues,
    }, indent=2))


if __name__ == "__main__":
    main()
