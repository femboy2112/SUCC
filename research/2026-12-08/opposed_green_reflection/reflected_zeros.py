"""Independent rational integer checks and floating Fourier brackets for the unweighted BBP sum."""
from fractions import Fraction as Q
from math import atan2, comb, cos, fsum, pi, sin, sqrt
import json

LANES = ((1, 4), (4, -2), (5, -1), (6, -1))


def bernoulli_numbers(n):
    values = [Q(1)]
    for k in range(1, n + 1):
        values.append(-sum(comb(k + 1, j) * x for j, x in enumerate(values)) / (k + 1))
    return values


def hurwitz_integer(m, bernoulli):
    n = m + 1
    weighted = sum(w * sum(comb(n, j) * bernoulli[j] * Q(d, 8) ** (n - j)
                           for j in range(n + 1)) for d, w in LANES)
    return -Q(8 ** m, n) * weighted


def shifted_integer(m, bernoulli):
    def c_power(j):
        return sum(w * (8 - d) ** j for d, w in LANES)
    residue = Q((-1) ** m * c_power(m + 1), 8 * (m + 1))
    total = residue
    for j in range(1, m + 1):
        degree = m - j
        coeff = (-1) ** j * comb(m, j) * 8 ** degree * c_power(j)
        zeta = -Q(1, 2) if degree == 0 else -bernoulli[degree + 1] / (degree + 1)
        total += coeff * zeta
        if degree == 1:
            assert coeff == (-1) ** (m - 1) * 8 * m * c_power(m - 1)
            assert zeta == -Q(1, 12)
        elif degree > 0 and degree % 2 == 0:
            assert zeta == 0
    assert total != total - residue
    return total


def fourier_at(n, terms):
    table = [
        sum(w * cos(n * pi / 2 - 2 * pi * a * d / 8) for d, w in LANES)
        for a in range(8)
    ]
    return fsum(table[k % 8] * k ** -n for k in range(1, terms + 1))


def main():
    bernoulli = bernoulli_numbers(62)
    for m in range(61):
        value = hurwitz_integer(m, bernoulli)
        assert value == shifted_integer(m, bernoulli)
        assert ((-1) ** ((m + 1) // 2)) * value > 0

    terms = 8192
    # Integer micro-unit brackets preselected from a separate Hurwitz evaluation.
    # Each sign must survive the analytic tail bound plus a floating-point margin.
    micro_brackets = [(1, -2467794, -2467793), (2, -4443811, -4443810),
                      (3, -6438592, -6438591), (5, -10437090, -10437089),
                      (10, -20436994, -20436993)]
    for j, lo, hi in micro_brackets:
        signed = []
        for point in (lo, hi):
            n = 1 - point / 10 ** 6
            value = fourier_at(n, terms)
            tail = 8 * terms ** (1 - n) / (n - 1)
            assert abs(value) > tail + 1e-10
            signed.append(value)
        assert signed[0] * signed[1] < 0
    c1 = complex(2 + 5 / sqrt(2), 1 + 5 / sqrt(2))
    c2 = complex(-1, 3)
    print(json.dumps({
        "integer_grades_checked_by_both_rational_methods": 61,
        "sample_unweighted_values": [str(hurwitz_integer(m, bernoulli)) for m in range(8)],
        "phase_offset_rounded": round(2 * atan2(c1.imag, c1.real) / pi, 10),
        "first_displacement_coefficient_rounded": round(2 * (c2 * c1.conjugate()).imag / (pi * abs(c1) ** 2), 10),
        "fourier_cutoff": terms,
        "micro_unit_root_brackets_j_left_right": micro_brackets,
    }, indent=2))


if __name__ == "__main__":
    main()
