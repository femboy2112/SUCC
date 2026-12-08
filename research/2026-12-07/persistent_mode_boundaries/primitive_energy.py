"""Recompute exact algebraic controls and a finite numerical consistency check.

Run with Python 3 and no third-party packages. Stdout is a deterministic receipt.
"""
import cmath
from collections import Counter
from fractions import Fraction
import json
import math


RADIX = 16
LANES = ((1, 4), (4, -2), (5, -1), (6, -1))


def row(index):
    return sum(Fraction(weight, 8 * index + lane) for lane, weight in LANES)


def reduced_row(index):
    denominator = math.prod(8 * index + lane for lane, _ in LANES)
    return Fraction(960 * index**2 + 1208 * index + 376, denominator)


def order(base, modulus):
    residue = base % modulus
    exponent = 1
    while residue != 1:
        residue = (residue * base) % modulus
        exponent += 1
    return exponent


def arithmetic_control():
    orders = {q: order(RADIX, q) for q in (37, 43, 73)}
    assert orders == {37: 9, 43: 7, 73: 9}
    stride = math.lcm(*orders.values())
    assert (RADIX**stride - 1) % (37 * 43 * 73) == 0
    assert (RADIX**(stride - 1) - 1) % (37 * 43 * 73) != 0
    return {"orders": orders, "common_stride": stride, "stride_minus_one_rejected": True}


def gram_control():
    pair_count = 0
    rejected = 0
    for modulus in (17, 31, 37, 43, 73, 89):
        for stride in (1, 2, 7):
            for sample in (5, 9, 16):
                orbit = [pow(RADIX, n, modulus) for n in range(sample + 8 * stride)]
                for j in range(4):
                    for d in range(1, 5):
                        pair_count += 1
                        pair = Counter((orbit[n + (j + d) * stride] -
                                        orbit[n + j * stride]) % modulus for n in range(sample))
                        k = pow(RADIX, d * stride, modulus) - 1
                        shifted = Counter((k * orbit[n + j * stride]) % modulus
                                          for n in range(sample))
                        assert pair == shifted
                        unshifted = Counter((k * orbit[n]) % modulus for n in range(sample))
                        assert sum(abs(pair[a] - unshifted[a]) for a in pair | unshifted) <= 2 * j * stride
                        wrong = Counter(((k + 2) * orbit[n + j * stride]) % modulus
                                        for n in range(sample))
                        rejected += pair != wrong
    assert rejected > 0
    return {"group_ring_pair_identities": pair_count, "plus_instead_of_minus_rejections": rejected}


def raw_delayed_tail():
    cutoff = 261
    terms = [row(n) for n in range(cutoff + 1)]
    assert all(value == reduced_row(n) for n, value in enumerate(terms))
    assert all(0 < terms[n] <= Fraction(1, n**2) for n in range(1, cutoff + 1))
    partial_pi = sum(value / RADIX**n for n, value in enumerate(terms))
    raw = []
    state = Fraction(0)
    for value in terms:
        state = RADIX * state + value
        raw.append(state)
    validated = 0
    wrong_count = 0
    for start in (16, 32, 64):
        for n in range(start, 2 * start, max(1, start // 8)):
            for delay in (1, 2, 7, 9, 63, 126):
                end = n + delay
                estimated = (RADIX**delay - 1) * RADIX**n * partial_pi
                radius = Fraction(1, RADIX**(cutoff - end) * 15 * (cutoff + 1)**2)
                exact_register = raw[end] - raw[n]
                expected_bound = Fraction(2, 15 * start**2)
                assert abs(estimated - exact_register) + radius < expected_bound
                wrong_register = (RADIX**delay - 1) * raw[n]
                wrong_count += abs(estimated - wrong_register) - radius > expected_bound
                validated += 1
    assert wrong_count > 0
    return {"independent_four_tap_reductions": len(terms), "delayed_transfer_intervals": validated,
            "same_clock_frequency_raw_transfer_rejections": wrong_count}


def independent_ladder():
    checked = 0
    for exponent in range(1, 41):
        residues = Counter(pow(3, exponent, 15) * j % 15 for j in range(5))
        assert residues == Counter(range(0, 15, 3))
        checked += 1
    assert Counter(range(5)) != Counter(range(0, 15, 3))
    return {"zero_fifth_root_cycles": checked, "unit_frequency_geometric_sum_nonzero": True}


def moving_resolution():
    # Exact rational orbit addresses vs their ordinary floating-point phasors.
    # Positive pass margins are consistency checks, not interval-certified estimates.
    cases = 0
    smallest_margin = math.inf
    for block in (256, 1024, 4096):
        length = 2 if block < 4096 else 3
        cells = RADIX**length
        half = cells // 2
        for denominator in (1, 5, 15, 31, 43, 73, 257):
            orbit = Counter(pow(RADIX, n, denominator) for n in range(block, 2 * block))
            roots = [cmath.exp(2j * math.pi * n / denominator) for n in range(denominator)]
            def coefficient(k):
                return sum(mass * roots[k * residue % denominator] for residue, mass in orbit.items()) / block
            primitive = sum(2 * abs(coefficient(k))**2 for k in range(1, half) if k % RADIX)
            for frequency in (1, 2, 15):
                aligned = length * abs(coefficient(frequency))
                cost = length * (length - 1) / block + 2 * math.pi * frequency / (RADIX - 1)
                deficit = max(0.0, aligned - cost)**2 / (2 * length)
                rhs = math.sqrt(1 + (length + 1) * primitive) + math.sqrt(2 * half) * 2 * length / block
                margin = rhs - math.sqrt(2) * math.exp(deficit / 2) / math.pi
                assert margin > 0
                smallest_margin = min(smallest_margin, margin)
                cases += 1
    return {"completed_rational_control_cases_float": cases,
            "smallest_margin_rounded_down_millionths": math.floor(smallest_margin * 1_000_000)}


def main():
    print(json.dumps({"arithmetic": arithmetic_control(), "finite_gram": gram_control(),
                      "literal_bbp": raw_delayed_tail(), "other_radix": independent_ladder(),
                      "energy": moving_resolution()}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
