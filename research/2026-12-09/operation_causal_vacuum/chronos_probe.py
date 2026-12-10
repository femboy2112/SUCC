"""Exact finite checks for CH-01 through CH-04, with no external digit input."""

from collections import Counter
from fractions import Fraction
from json import dumps
from math import isqrt

RADIX = 16
DIAGONAL = Fraction(85, 512)
LIPSCHITZ = Fraction(15, 16)
WINDOWS = {
    1: ((1, 4), (4, 5), (5, 6), (6, 9), (9, 12)),
    3: ((2, 3), (3, 4), (4, 7), (7, 10), (12, 15)),
}


def forcing(n):
    return 15 * (
        Fraction(4, 8 * n - 7)
        - Fraction(2, 8 * n - 4)
        - Fraction(1, 8 * n - 3)
        - Fraction(1, 8 * n - 2)
    )


def bernoulli(t):
    t %= 1
    return t * t - t + Fraction(1, 6)


def kernel(t):
    return bernoulli(t) - bernoulli(RADIX * t) / RADIX**2


def clock_distance(t):
    t %= 1
    return min(t, 1 - t)


def lag_coefficients(phases):
    count = len(phases)
    return [DIAGONAL] + [
        sum(kernel(phases[i + d] - phases[i]) for i in range(count - d)) / count
        for d in range(1, count)
    ]


def check_purity(phases, forces, shell, widths):
    coeffs = lag_coefficients(phases)
    purity = DIAGONAL**2 + 2 * sum(value**2 for value in coeffs[1:])
    max_purity = DIAGONAL**2 * Fraction(2 * shell**2 + 1, 3 * shell)
    weighted_distances = sum(
        (shell - (j - i)) * clock_distance(phases[j] - phases[i])
        for i in range(shell) for j in range(i + 1, shell)
    )
    assert max_purity - purity >= (
        2 * DIAGONAL * weighted_distances / (RADIX * shell**2)
    )
    gamma = max(forces[shell + 1 : 2 * shell + 1])
    assert gamma <= Fraction(225, (8 * shell + 1) * (8 * shell + 2))
    for width in widths:
        joint = Counter()
        marginal = Counter()
        for phase in phases:
            y = RADIX * phase
            digit = y.numerator // y.denominator
            z = (y - digit) * RADIX**width
            history = z.numerator // z.denominator
            joint[digit, history] += 1
            marginal[history] += 1
        balance = Fraction(
            sum(abs(RADIX * joint[digit, word] - count)
                for word, count in marginal.items() for digit in range(RADIX)),
            2 * shell * RADIX,
        )
        short = DIAGONAL / width + sum(
            Fraction(2 * (width - d), width**2) * abs(coeffs[d])
            for d in range(1, width)
        )
        assert purity / shell <= DIAGONAL * (1 + Fraction(width - 1, shell)) * short
        assert short <= (
            DIAGONAL / width
            + 2 * DIAGONAL * balance
            + LIPSCHITZ / ((RADIX - 1)**2 * width**2)
            + DIAGONAL * Fraction(width**2 - 1, 3 * width * shell)
            + 2 * LIPSCHITZ * RADIX**(width + 1) * gamma / ((RADIX - 1)**3 * width**2)
        )


def check_pairs(states, primes, shell):
    checks = 0
    for m in range(shell + 1, 2 * shell):
        packet = [
            (p, (p + (7 if p % 8 == 1 else 3)) // 8)
            if p % 4 == 1 else (p, (p + 1) // 4)
            for p in primes
            if (p % 4 == 1 and 2 * m < p <= 8 * m - 7)
            or (p % 4 == 3 and 8 * m < 3 * p <= 12 * m - 3)
        ]
        for n in range(shell, m):
            denominator = (states[m] - states[n]).denominator
            for p, birth in packet:
                survives = n < birth or pow(RADIX, m - n, p) != 1
                assert (denominator % p == 0) == survives
                checks += 1
    return checks


def check_passive_pair_primes(states, forces, primes, shell):
    checks = 0
    for m in range(shell + 1, 2 * shell):
        for d in range(1, min(5, m - shell) + 1):
            n = m - d
            denominator = (states[m] - states[n]).denominator
            for p in primes:
                if p * p <= 8 * m or states[m].denominator % p:
                    continue
                if any(forces[j].denominator % p == 0 for j in range(n + 1, m + 1)):
                    continue
                assert (denominator % p == 0) == (pow(RADIX, d, p) != 1)
                checks += 1
    return checks


def check_multiple_pulse_windows(states, primes, shell):
    newborn_checks = shared_checks = 0
    for m in range(shell + 1, 2 * shell):
        endpoint_primes = [
            p for p in primes if p * p > 8 * m and states[m].denominator % p == 0
        ]
        for n in range(shell, m):
            difference = (states[m] - states[n]).denominator
            for p in endpoint_primes:
                prime_class = p % 4
                birth_scale = 8 if prime_class == 1 else 4
                if birth_scale * n < p <= birth_scale * m:
                    assert difference % p == 0
                    newborn_checks += 1
                if any(8 * m < l * p and k * p <= 8 * n for k, l in WINDOWS[prime_class]):
                    assert (difference % p == 0) == (pow(RADIX, m - n, p) != 1)
                    shared_checks += 1
    return newborn_checks, shared_checks


def check_local_squares(states, forces, primes, shell, widths):
    checks = blocks = 0
    for width in widths:
        if width % 2:
            continue
        for start in sorted({shell, shell + 1, shell + shell // 2, 2 * shell - width}):
            m = start + width - 1
            block = states[start : m + 1]
            signed = 0
            kernel_sum = Fraction(0)
            for i, first in enumerate(block):
                for j in range(i + 1, width):
                    delta = (block[j] - first) % 1
                    digit = (RADIX * delta.numerator) // delta.denominator
                    signed += (2 * digit + 1 - RADIX) * (RADIX**j - RADIX**i)
                    kernel_sum += kernel(delta)
            assert signed % 2 == 1
            assert abs(signed) <= (width - 1) * (RADIX**width - 1)
            excess = 2 * kernel_sum / width**2
            local_energy = DIAGONAL / width + excess
            assert local_energy >= 0
            for p in primes:
                if p <= max(17, width) or p * p <= 8 * m:
                    continue
                if block[-1].denominator % p:
                    continue
                if any(forces[n].denominator % p == 0 for n in range(start + 1, m + 1)):
                    continue
                for rational in (local_energy, excess):
                    assert (rational.denominator % p == 0) == (signed % p != 0)
                    checks += 1
            blocks += 1
    return blocks, checks


def run(shell):
    widths = (1, 2, 4, 6, 8)
    forces = [Fraction(0)] + [forcing(n) for n in range(1, 2 * shell + 1)]
    states = [Fraction(0)]
    for kick in forces[1:]:
        states.append(RADIX * states[-1] + kick)
    phase_block = [value % 1 for value in states[shell : 2 * shell]]
    primes = [
        p for p in range(17, 16 * shell + 1, 2)
        if all(p % q for q in range(2, isqrt(p) + 1))
    ]
    check_purity(phase_block, forces, shell, widths)
    pair_checks = check_pairs(states, primes, shell)
    passive_checks = check_passive_pair_primes(states, forces, primes, shell)
    newborn_checks, shared_checks = check_multiple_pulse_windows(states, primes, shell)
    blocks, local_checks = check_local_squares(states, forces, primes, shell, widths)
    return {
        "shell": shell,
        "short_history_checks": len(widths),
        "weighted_purity_defect_checks": 1,
        "full_pair_prime_checks": pair_checks,
        "passive_short_pair_prime_checks": passive_checks,
        "newborn_pair_prime_checks": newborn_checks,
        "shared_window_pair_prime_checks": shared_checks,
        "even_local_squares": blocks,
        "local_denominator_prime_checks": local_checks,
    }


if __name__ == "__main__":
    print(dumps([run(shell) for shell in (16, 31, 48, 67)], indent=2))
