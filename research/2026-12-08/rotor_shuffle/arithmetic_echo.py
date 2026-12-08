"""Exact comb and prime-order controls for signed scalar echoes."""
import json
from fractions import Fraction
from math import cos, tau

from shuffle_windows import convergents


def order(base, modulus):
    value = base % modulus
    result = 1
    while value != 1:
        value = value * base % modulus
        result += 1
    return result


def valuation(n, prime):
    exponent = 0
    while n % prime == 0:
        n //= prime
        exponent += 1
    return exponent


def tent(x):
    phase = x % 1
    return 16 * max(0, 1 - 16 * min(phase, 1-phase)) - 1


def rational_echo(ordinary, shuffled, stride, horizon):
    # Both readings use integer residues at the original denominators.
    total = Fraction(0)
    direct = Fraction(0)
    for sign, states in [(1, ordinary), (-1, shuffled)]:
        for value in states:
            r, q = value.numerator % value.denominator, value.denominator
            multiplier = pow(16, stride, q)
            current = r
            for d in range(1, horizon):
                current = current * multiplier % q
                u = (current - r) % q
                # Linear digit count, including both sides of the cusp.
                count = max(0, q - 16*u) + max(0, q - 16*(q-u))
                weight = sign * (horizon-d)
                total += weight * (Fraction(16*count, q)-1)
                direct += weight * tent((16**(stride*d)-1) * value)
    assert total == direct
    return 2 * total / (len(ordinary) * horizon**2)


def run():
    radix = 16
    primes = [37, 73, 43]
    orders = [order(radix, prime) for prime in primes]
    assert orders == [9, 9, 7]
    for h in [1, 2, 4, 8, 15, 37]:
        for d in range(1, 65):
            tooth = h * (pow(radix, 63 * d) - 1)
            assert all(tooth % p == 0 for p in primes)
            assert valuation(tooth, 2) == valuation(h, 2)
            assert valuation(tooth, 3) == valuation(h, 3) + 3 + valuation(d, 3)

    # For uniform grid(Q) and an independent Haar innovation, rho is Haar.
    # Complete time orbits and exact congruence counting implement the two
    # sides separately. Each off-diagonal point pair contributes all its
    # temporal visits to the zero Fourier coefficient.
    checks = 0
    for q in [3, 5, 7, 13, 37, 43, 73, 91]:
        for step in [1, 2, 7, 9, 63]:
            period = order(pow(radix, step, q), q)
            for h in [1, 2, q]:
                temporal = sum(h * (pow(radix, step * d, q) - 1) % q == 0
                               for d in range(1, period + 1))
                residues = [h * pow(radix, step * d, q) % q for d in range(period)]
                conditional_norm = sum(residues.count(r)**2 for r in set(residues))
                value = Fraction(temporal, period)
                assert value == Fraction(conditional_norm, period**2)
                stationary_bias = int(h % q == 0)
                assert value >= stationary_bias**2
                checks += 1
    # These enormous indices act on the exact rational points before any
    # trigonometric approximation. A modular computation checks each phase.
    source = []
    finite_tents = []
    states = convergents(33)
    for B in [4, 8, 16]:
        ordinary, shuffled = [], []
        for j in range(B, 2*B):
            innovation = radix**(j+1) * (states[j+1] - states[j])
            x = 15 * radix**j * states[j] + innovation
            ordinary.append(16*x)
            shuffled.append(16*x + 10*innovation)
        for stride in [1, 7, 63]:
            for horizon in [2, 4]:
                value = rational_echo(ordinary, shuffled, stride, horizon)
                finite_tents.append([B, stride, horizon, value.numerator*10**8 // value.denominator])
        observed = []
        for d in [1, 2, 3]:
            k = radix**(63*d) - 1
            total = 0.0
            for j in range(B, 2*B):
                innovation = radix**(j+1) * (states[j+1] - states[j])
                x = 15 * radix**j * states[j] + innovation
                for sign, atom in [(1, 16*x), (-1, 16*x + 10*innovation)]:
                    phase = (k * atom) % 1
                    r, q = atom.numerator, atom.denominator
                    independent = Fraction(((pow(radix, 63*d, q) - 1)*r) % q, q)
                    assert phase == independent
                    total += sign * cos(tau * float(phase))
            observed.append(round(total/B, 8))
        source.append({"B": B, "real_signed_coefficients_rounded": observed})

    return {"finite_signed_tent_B_p_D_floor_1e8": finite_tents, "source_lags": [63, 126, 189], "source_samples_h_one": source,
            "radix": radix, "primes": primes, "orders": orders,
            "three_prime_modulus": 37 * 73 * 43, "combined_lag_step": 63,
            "binary_and_ternary_address_checks": 6 * 64,
            "exact_periodic_mean_ergodic_checks": checks}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
