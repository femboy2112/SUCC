"""Independent direct checks for the logarithmic-clock distribution theorem."""
import json
from collections import defaultdict
from fractions import Fraction
from math import fsum, log, log1p

P = (4, 0, 0, -2, -1, -1, 0, 0)
PRIMES = (37, 73)


def residue(q, p):
    return q.numerator * pow(q.denominator, -1, p) % p


def largest_power(p, n):
    value = 1
    while value * p <= 8 * n:
        value *= p
    return value


def kernel(l, p):
    return P[(l - 1) % 8] * pow(16, -((l - 1) // 8), p) % p


def make_table(p):
    row = [0]
    fibers = defaultdict(list)
    for m in range(1, p):
        row.append((row[-1] + kernel(m, p) * pow(m, -1, p)) % p)
        fibers[row[-1]].append(m)
    return row, fibers


def main():
    rows = {}
    masses = {}
    fibers_all = {}
    for p in PRIMES:
        assert pow(16, 9, p) == 1
        for l in range(1, 73):
            assert kernel(l * p, p) == kernel(l, p)
            assert kernel(l + 72, p) == kernel(l, p)

        row, fibers = make_table(p)
        rows[p] = row
        fibers_all[p] = fibers
        assert fibers[4] == [1, 2, 3]
        assert fibers[0] == ([25, 26, 27] if p == 37 else [30, 31, 32])
        assert sorted(m for fiber in fibers.values() for m in fiber) == list(range(1, p))
        masses[p] = {key: fsum(log1p(1 / m) for m in cell) / log(p)
                     for key, cell in fibers.items()}
        assert abs(sum(masses[p].values()) - 1) < 1e-14

    state = Fraction(0)
    losses = {p: 0 for p in PRIMES}
    failures_of_loss_as_impossible_anchor = {p: [] for p in PRIMES}
    nmax = 1600
    for n in range(1, nmax + 1):
        # Literal original recurrence. No prefiltered modular terms.
        state = 16 * state + sum(Fraction(w, 8 * (n - 1) + j)
                                 for j, w in enumerate(P, 1) if w)
        for p in PRIMES:
            power = largest_power(p, n)
            scaled = power * state
            computed = residue(scaled, p) * pow(16, 1 - n, p) % p
            assert computed == rows[p][8 * n // power]
            if computed == 0:
                losses[p] += 1
                unit = scaled
                while unit.numerator % p == 0:
                    unit /= p
                if residue(unit, p) * pow(16, 1 - n, p) % p == 4:
                    failures_of_loss_as_impossible_anchor[p].append(n)

    for p in PRIMES:
        assert losses[p] > 0
        for k in range(1, 12):
            scale = p ** k
            for cutoff in range(1, p):
                n = (cutoff * scale + 7) // 8
                assert 8 * n // largest_power(p, n) == cutoff
                if cutoff > 1:
                    assert 8 * (n - 1) // largest_power(p, n - 1) == cutoff - 1

    a, b = 37 ** 221, 73 ** 186
    lo = (max(a, b) + 7) // 8
    hi = (4 * min(a, b) - 1) // 8
    for index in [lo - 1, lo, (lo + hi) // 2, hi, hi + 1]:
        event = all(rows[p][8 * index // largest_power(p, index)] == 4 for p in PRIMES)
        assert event == (lo <= index <= hi)
    interval_fraction = Fraction(hi - lo + 1, hi)
    assert interval_fraction > Fraction(746, 1000)

    anchor = masses[37][4] * masses[73][4]
    allowed = (masses[37][4] + masses[37][0]) * (masses[73][4] + masses[73][0])
    assert len(fibers_all[37]) == 17 and len(fibers_all[73]) == 31
    assert kernel(37, 37) != P[(37 - 1) % 8] % 37  # Wrong unweighted tap map.
    print(json.dumps({
        "literal_state_residue_matches": 2 * nmax,
        "kernel_lift_residue_classes": 144,
        "mantissa_boundary_pairs": 11 * (36 + 72),
        "fiber_support_sizes": [len(fibers_all[p]) for p in PRIMES],
        "positive_joint_output_cells": len(fibers_all[37]) * len(fibers_all[73]),
        "value_4_mantissas": [fibers_all[p][4] for p in PRIMES],
        "depth_loss_mantissas": [fibers_all[p][0] for p in PRIMES],
        "observed_depth_losses_through_1600": losses,
        "first_lower_layer_anchor_at_each_prime_within_cutoff":
            [next(iter(failures_of_loss_as_impossible_anchor[p]), None) for p in PRIMES],
        "logarithmic_joint_anchor": anchor,
        "both_scales_lose_depth": masses[37][0] * masses[73][0],
        "logarithmic_allowed_upper_bound": allowed,
        "synchronized_interval_fraction_at_exponents_221_186": float(interval_fraction),
    }, indent=2))


if __name__ == "__main__":
    main()
