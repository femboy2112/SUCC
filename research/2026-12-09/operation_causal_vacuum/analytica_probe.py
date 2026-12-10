"""Exact coefficient-denominator and anti-diagonal residue checks."""

from argparse import ArgumentParser
from fractions import Fraction
from json import dumps
from math import isqrt, lcm


BASE = 16


def forcing(clock):
    return 15 * (
        Fraction(4, 8 * clock - 7)
        - Fraction(2, 8 * clock - 4)
        - Fraction(1, 8 * clock - 3)
        - Fraction(1, 8 * clock - 2)
    )


def primes_through(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            for multiple in range(prime * prime, limit + 1, prime):
                sieve[multiple] = 0
    return [value for value in range(2, limit + 1) if sieve[value]]


def valuation(integer, prime):
    assert integer
    exponent = 0
    while integer % prime == 0:
        integer //= prime
        exponent += 1
    return exponent


def residue(value, prime):
    return value.numerator * pow(value.denominator, -1, prime) % prime


def bernoulli(x):
    phase = x % 1
    return phase * phase - phase + Fraction(1, 6)


def exact_coefficients(phases, denominator):
    primitive = []
    green = []
    for degree in range(len(phases)):
        primitive_num = 0
        green_num = 0
        for left in range(degree + 1):
            difference = (phases[left] - phases[degree - left]) % denominator
            digit = BASE * difference // denominator
            slope = 2 * digit + 1 - BASE
            primitive_num += (
                (BASE * BASE - 1) * denominator
                + 6 * (BASE * slope * difference - digit * (digit + 1) * denominator)
            )
            green_num += (
                6 * difference * difference
                - 6 * difference * denominator
                + denominator * denominator
            )
        primitive.append(Fraction(primitive_num, 6 * BASE * BASE * denominator))
        green.append(Fraction(green_num, 6 * denominator * denominator))
    return primitive, green


def check(limit):
    forcing_values = [forcing(clock) for clock in range(1, limit + 1)]
    denominator = lcm(*(value.denominator for value in forcing_values))
    assert denominator % 2 == 1
    grid_phases = [0]
    independent_phases = [Fraction(0)]
    for value in forcing_values:
        numerator = value.numerator * (denominator // value.denominator)
        grid_phases.append((BASE * grid_phases[-1] + numerator) % denominator)
        independent_phases.append((BASE * independent_phases[-1] + value) % 1)
        assert Fraction(grid_phases[-1], denominator) == independent_phases[-1]

    primitive, green = exact_coefficients(grid_phases, denominator)
    direct_degrees = min(32, limit) + 1
    for degree in range(direct_degrees):
        differences = [
            independent_phases[index] - independent_phases[degree - index]
            for index in range(degree + 1)
        ]
        direct_green = sum(map(bernoulli, differences))
        direct_primitive = direct_green - sum(
            bernoulli(BASE * value) for value in differences
        ) / (BASE * BASE)
        assert green[degree] == direct_green
        assert primitive[degree] == direct_primitive

    primitive_lcm = lcm(*(value.denominator for value in primitive))
    green_lcm = lcm(*(value.denominator for value in green))
    first_lane_checks = 0
    higher_power_checks = 0
    frozen_residue_checks = 0
    forced_nonzero_checks = 0
    for prime in primes_through(8 * limit):
        if prime <= 15:
            continue
        prime_power = prime
        exponent = 1
        while prime_power <= 8 * limit:
            address = prime_power if prime_power % 4 == 1 else 2 * prime_power
            first_clock = address // 8 + 1
            if first_clock <= limit:
                assert valuation(primitive[first_clock].denominator, prime) == exponent
                assert valuation(green[first_clock].denominator, prime) == 2 * exponent
                first_lane_checks += 1
                higher_power_checks += exponent > 1
            prime_power *= prime
            exponent += 1
        source_exponent = valuation(denominator, prime)
        assert valuation(primitive_lcm, prime) == source_exponent
        assert valuation(green_lcm, prime) == 2 * source_exponent

        if prime % 4 != 1:
            continue
        first_clock = prime // 8 + 1
        amplitude = 60 if prime % 8 == 1 else -15
        for degree in range(first_clock, min(2 * first_clock - 1, limit) + 1):
            signed_value = 0
            square_sum = 0
            for index in range(first_clock, degree + 1):
                value = (grid_phases[index] - grid_phases[degree - index]) % denominator
                digit = BASE * value // denominator
                signed_value += (2 * digit + 1 - BASE) * BASE ** (index - first_clock)
                square_sum += pow(BASE, 2 * (index - first_clock), prime)
            assert residue(prime * primitive[degree], prime) == (
                2 * amplitude * pow(BASE, -1, prime) * signed_value
            ) % prime
            assert residue(prime**2 * green[degree], prime) == (
                2 * amplitude * amplitude * square_sum
            ) % prime
            frozen_residue_checks += 2
            if BASE ** (degree - first_clock + 1) <= prime:
                assert valuation(primitive[degree].denominator, prime) == 1
                forced_nonzero_checks += 1

    return {
        "max_degree": limit,
        "exact_source_phase_replays": limit,
        "direct_fraction_kernel_checks": 2 * direct_degrees,
        "forced_nonzero_window_checks": forced_nonzero_checks,
        "fresh_prime_power_valuation_checks_per_series": first_lane_checks,
        "higher_prime_power_checks_per_series": higher_power_checks,
        "frozen_residue_checks": frozen_residue_checks,
        "coefficient_lcm_bit_lengths": {
            "forcing": denominator.bit_length(),
            "green": green_lcm.bit_length(),
            "primitive": primitive_lcm.bit_length(),
        },
    }


def main():
    parser = ArgumentParser()
    parser.add_argument("--limit", default=384, type=int)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    print(dumps(check(args.limit), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
