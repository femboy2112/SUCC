"""Certified intervals for the selected signed overlap in IF-4."""

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from json import dumps
from math import ceil, comb, factorial, floor, lcm, prod

from interferentia_probe import (
    local_charge, multiplicative_order, primes_through, residue, source_prefix,
    valuation,
)

TURN_SCALE = 2**40
COMPONENT_SCALE = 2**44
RECEIPT_SCALE = 10**9
EPSILON = Fraction(1, 2**36)


def arctan_bounds(denominator, terms=22):
    base = Fraction(1, denominator)
    partial = sum((-1)**j * base**(2*j + 1) / (2*j + 1) for j in range(terms))
    next_term = (-1)**terms * base**(2*terms + 1) / (2*terms + 1)
    return min(partial, partial + next_term), max(partial, partial + next_term)


fifth_low, fifth_high = arctan_bounds(5)
other_low, other_high = arctan_bounds(239)
pi_low = 16 * fifth_low - 4 * other_high
pi_high = 16 * fifth_high - 4 * other_low
PI_CENTER = Fraction(floor(pi_low * 2**50), 2**50)
assert 0 < pi_high - PI_CENTER < Fraction(1, 2**49)
assert pi_high < 4
assert Fraction(8, TURN_SCALE) + Fraction(1, 2**49) + (
    Fraction(4**42, factorial(42)) + Fraction(4**43, factorial(43))
) + Fraction(1, COMPONENT_SCALE) < EPSILON

COSINE = [Fraction((-1)**j, factorial(2*j)) for j in range(21)]
SINE_OVER_X = [Fraction((-1)**j, factorial(2*j + 1)) for j in range(21)]


def polynomial(coefficients, argument):
    value = Fraction(0)
    for coefficient in reversed(coefficients):
        value = coefficient + argument * value
    return value


@lru_cache(maxsize=16384)
def fixed_components(turn):
    argument = 2 * PI_CENTER * Fraction(turn, TURN_SCALE)
    squared = argument**2
    real = polynomial(COSINE, squared)
    imag = argument * polynomial(SINE_OVER_X, squared)
    return floor(COMPONENT_SCALE * real), floor(COMPONENT_SCALE * imag)


def components(phase):
    index = floor(TURN_SCALE * (phase % 1))
    if index >= TURN_SCALE // 2:
        index -= TURN_SCALE
    return fixed_components(index)


def interval(center, error):
    return [floor(RECEIPT_SCALE * (center - error)),
            ceil(RECEIPT_SCALE * (center + error))]


def rectangle(center, error):
    return [interval(value, error) for value in center]


def clock_banks(past, sample, widths):
    banks = {}
    for width in widths:
        modulus = 2**width
        groups = defaultdict(list)
        for i, t in enumerate(sample):
            n = len(past) - 1 - t
            groups[residue(past[n], modulus)].append(i)
        assert len(groups) == modulus
        assert all(sample[j] - sample[i] == modulus
                   for group in groups.values() for i, j in zip(group, group[1:]))
        banks[width] = list(groups.values())
    return banks


def mean(values):
    return tuple(Fraction(sum(group), len(values)*COMPONENT_SCALE)
                 for group in zip(*values))


def projected(chirp, complement, groups):
    real = imag = norm = Fraction(0)
    for group in groups:
        ar, ai = (sum(chirp[i][axis] for i in group) for axis in (0, 1))
        fr, fi = (sum(complement[i][axis] for i in group) for axis in (0, 1))
        real += Fraction(ar*fr - ai*fi, len(group))
        imag += Fraction(ar*fi + ai*fr, len(group))
        norm += Fraction(fr**2 + fi**2, len(group))
    denominator = len(chirp) * COMPONENT_SCALE**2
    return (real / denominator, imag / denominator), 1 - norm / denominator


def joint_congruences(ports):
    common_order = lcm(*(multiplicative_order(p) for p in ports))
    checks = leading_checks = 0
    for degree in (3, 7):
        for step in (1, 3, 4, 10, 125):
            levels = {
                p: (valuation(modulus, p) + degree) // (degree + 1)
                for p, (modulus, _) in ports.items()
            }
            split = common_order * prod(
                p**max(0, levels[p] - valuation(16**common_order - 1, p)
                       - valuation(step, p))
                for p in ports
            )
            for r in sorted({0, split // 2, split - 1}):
                coefficients = {}
                for p, (modulus, charge) in ports.items():
                    increment = pow(16, -step*split, modulus) - 1
                    assert increment % p**levels[p] == 0
                    unit = charge * pow(16, -7-step*r, modulus) % modulus
                    coefficients[p] = (unit, increment)
                leading = sum(
                    Fraction(unit*increment**degree, factorial(degree)*ports[p][0])
                    for p, (unit, increment) in coefficients.items()
                )
                ternary_unit, ternary_increment = coefficients[3]
                ternary = Fraction(
                    ternary_unit * ternary_increment**degree,
                    factorial(degree)*ports[3][0],
                )
                exponent = valuation(ternary.denominator, 3)
                if exponent > valuation(factorial(degree), 3):
                    assert valuation(leading.denominator, 3) == exponent
                    leading_checks += 1
                for y in (0, 1, degree, degree + 1, 23):
                    for p, (modulus, charge) in ports.items():
                        unit, increment = coefficients[p]
                        value = unit * sum(comb(y, j)*increment**j for j in range(degree+1))
                        expected = charge * pow(16, -7-step*(r+split*y), modulus)
                        assert (value - expected) % modulus == 0
                        checks += 1
    return {"congruences": checks, "leading_3_valuation_checks": leading_checks}


def check_shell(shell):
    terminal_clock = 2*shell + 1
    past = source_prefix(terminal_clock)
    terminal = past[-1]
    radix_word = 16**shell
    charges = [local_charge(terminal, p) for p in primes_through(8*terminal_clock)
               if terminal.denominator % p == 0]
    assert prod(modulus for modulus, _ in charges) == terminal.denominator
    modulus_3, charge_3 = local_charge(terminal, 3)
    complement_word = (
        residue(terminal, radix_word)
        - sum(charge * pow(modulus, -1, radix_word) for modulus, charge in charges
              if modulus != modulus_3)
    ) % radix_word
    sample = list(range(1, shell + 1))
    banks = clock_banks(past, sample, [0, (shell.bit_length()-1)//4,
                                      (shell.bit_length()-1)//2])
    chirp = [Fraction(charge_3 * pow(16, -t, modulus_3) % modulus_3, modulus_3)
             for t in sample]
    complementary = [Fraction(complement_word % 16**t, 16**t) for t in sample]
    result = []
    for h in (1, 8, 15):
        left = [components(h*x) for x in chirp]
        right = [components(h*x) for x in complementary]
        pair = mean([components(h*(x+y)) for x, y in zip(chirp, complementary)])
        raw = mean([components(h*past[terminal_clock-t]) for t in sample])
        rows = []
        for width, groups in banks.items():
            paid, remaining_norm = projected(left, right, groups)
            residual = tuple(a-b for a, b in zip(pair, paid))
            rows.append({
                "binary_bits": width,
                "selected_paid_projection": rectangle(paid, 5*EPSILON),
                "selected_signed_residual": rectangle(residual, 6*EPSILON),
                "residual_complement_energy": interval(remaining_norm, 5*EPSILON),
            })
        result.append({"frequency": h, "clock_banks": rows,
                       "selected_chirp_complement_pairing": rectangle(pair, EPSILON),
                       "literal_raw_mean": rectangle(raw, EPSILON)})
    ports = {p: local_charge(terminal, p) for p in (3, 5, 7, 11)}
    ports = {p: data for p, data in ports.items() if data[0] > 1}
    return {"shell": shell, "ternary_modulus": modulus_3, "rows": result,
            "actual_fixed_port_checks": joint_congruences(ports)}


if __name__ == "__main__":
    print(dumps({"interval_units": RECEIPT_SCALE,
                 "complex_order": ["real", "imaginary"],
                 "large_conductor_fixtures": joint_congruences(
                     {3: (3**27, 2), 5: (5**13, 7), 7: (7**8, 9), 11: (11**5, 3)}
                 ),
                 "samples": [check_shell(shell) for shell in (127, 257, 769)]},
                indent=2))
