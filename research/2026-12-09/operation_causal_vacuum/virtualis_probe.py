"""Exact replay of the terminal Abel correction and the same-forcing aliases."""

import json
from fractions import Fraction
from math import isqrt, lcm, prod

B_RADIX = 16
LIPSCHITZ = 1 + Fraction(1, B_RADIX)
CAPACITY = Fraction(1, 6) * (1 - Fraction(1, B_RADIX**2))


def force(clock):
    return 15 * (
        Fraction(4, 8 * clock - 7)
        - Fraction(2, 8 * clock - 4)
        - Fraction(1, 8 * clock - 3)
        - Fraction(1, 8 * clock - 2)
    )


def source(last_clock):
    forces = [Fraction(0)] + [force(clock) for clock in range(1, last_clock + 1)]
    states = [Fraction(0)]
    for injection in forces[1:]:
        states.append(B_RADIX * states[-1] + injection)
    return forces, states


def prime_powers(denominator, limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p :: p] = b"\x00" * (1 + (limit - p * p) // p)
    powers = {}
    for p in range(3, limit + 1):
        if not sieve[p] or denominator % p:
            continue
        power = p
        while denominator % (p * power) == 0:
            power *= p
        powers[p] = power
    assert prod(powers.values()) == denominator
    return powers


def rational_residue(rational, modulus):
    return rational.numerator * pow(rational.denominator, -1, modulus) % modulus


def terminal_word(forces, clock):
    injections = forces[1 : clock + 1]
    denominator = lcm(*(term.denominator for term in injections))
    primary_powers = prime_powers(denominator, 8 * clock)
    charges = []
    for p, modulus in primary_powers.items():
        scaled_residue = sum(
            pow(B_RADIX, clock - index, modulus)
            * term.numerator
            * (denominator // term.denominator)
            for index, term in enumerate(injections, 1)
            if term.denominator % p == 0
        ) % modulus
        charge = scaled_residue * pow(denominator // modulus, -1, modulus) % modulus
        charges.append((charge, modulus))
    binary_modulus = B_RADIX**clock
    binary = 0
    for injection in injections:
        binary = (B_RADIX * binary + rational_residue(injection, binary_modulus)) % binary_modulus
    word = (binary - sum(charge * pow(modulus, -1, binary_modulus) for charge, modulus in charges)) % binary_modulus
    return word, charges


def distance(x, y):
    forward = (x - y) % 1
    return min(forward, 1 - forward)


def green(x):
    x %= 1
    return x * x - x + Fraction(1, 6)


def primitive(x):
    return green(x) - green(B_RADIX * x) / B_RADIX**2


def energy(phases, weights):
    """Green energy via ordered pairs and the two moments of the prior atoms."""
    mass = first = second = difference = Fraction(0)
    for x, weight in sorted(zip(phases, weights)):
        difference += weight * (mass * (x * x - x) + first * (1 - 2 * x) + second)
        mass += weight
        first += weight * x
        second += weight * x * x
    assert mass == 1
    return Fraction(1, 6) + 2 * difference


def primitive_energy(phases, weights):
    return energy(phases, weights) - energy([B_RADIX * x % 1 for x in phases], weights) / B_RADIX**2


def ceiling_log_radix(value):
    power = 1
    depth = 0
    while power < value:
        depth += 1
        power *= B_RADIX
    return depth


def abel_checks(scale, horizon):
    longer_horizon = horizon + 3 * scale
    forces, states = source(longer_horizon)
    word, charges = terminal_word(forces, horizon)
    lift_sum = sum(Fraction(charge, modulus) for charge, modulus in charges)
    lift = lift_sum // 1
    assert lift_sum % 1 == states[horizon] % 1
    assert (states[horizon] // 1 - word - lift) % (B_RADIX**horizon) == 0
    bound_lift = 1 + len(charges)
    q = 1 - Fraction(1, scale)
    bound_headroom = ceiling_log_radix(2 * bound_lift)
    bound = q**horizon / 2 * (
        1 + (1 - q) * q**-bound_headroom * (bound_headroom + 1 / (B_RADIX * q - 1))
    )
    correction = Fraction(0)
    proxy = [Fraction(0)] * horizon
    for clock in range(horizon - 1, -1, -1):
        correction = (correction + forces[clock + 1]) / B_RADIX
        proxy[clock] = (Fraction(word, B_RADIX ** (horizon - clock)) - correction) % 1
        displacement = Fraction(lift, B_RADIX ** (horizon - clock)) + (states[horizon] % 1) / B_RADIX ** (horizon - clock)
        assert (states[clock] - proxy[clock] - displacement) % 1 == 0
        assert distance(states[clock], proxy[clock]) <= min(Fraction(1, 2), Fraction(bound_lift, B_RADIX ** (horizon - clock)))
    actual = [rational % 1 for rational in states[:longer_horizon]]
    weights = [(1 - q) * q**clock for clock in range(longer_horizon)]
    coupling_cost = sum(weights[i] * distance(actual[i], proxy[i]) for i in range(horizon)) + q**horizon / 2
    assert coupling_cost <= bound
    selected = primitive_energy(actual + [Fraction(0)], weights + [q**longer_horizon])
    recovered = primitive_energy(proxy + [Fraction(0)], weights[:horizon] + [q**horizon])
    assert abs(selected - recovered) <= 2 * LIPSCHITZ * bound
    diagonal_checks = sorted({0, 1, horizon // 2, horizon - 6, horizon - 1})
    for degree in diagonal_checks:
        difference = abs(sum(
            primitive(actual[i] - actual[degree - i]) - primitive(proxy[i] - proxy[degree - i])
            for i in range(degree + 1)
        ))
        coefficient_bound = 2 * LIPSCHITZ * bound_lift / (1 - Fraction(1, B_RADIX)) / B_RADIX ** (horizon - degree)
        assert difference <= coefficient_bound
    unit = 10**15
    enclosure = 2 * LIPSCHITZ * bound * unit
    return {
        "scale": scale,
        "terminal_clock": horizon,
        "longer_direct_replay_clock": longer_horizon,
        "lift": lift,
        "odd_prime_coordinates": len(charges),
        "phase_identities": horizon,
        "anti_diagonal_bounds": len(diagonal_checks),
        "enclosure_radius_rounded_up_in_units_of_1e-15": -(-enclosure.numerator // enclosure.denominator),
    }


def alias_checks(scale):
    horizon = 2 * scale - 1
    forces, states = source(horizon)
    denominator = lcm(*(term.denominator for term in forces))
    powers = prime_powers(denominator, 8 * horizon)
    complement = prod(power for p, power in powers.items() if p <= 3 * scale)
    retained = [power for p, power in powers.items() if p > 3 * scale]
    retained_frozen_primes = sum(4 * scale < p <= 8 * scale - 7 and p % 4 == 1 for p in powers)
    exact_target_start = states[horizon] / B_RADIX ** (horizon - scale)
    periodic_digits = int("0123456789abcdef", B_RADIX)
    target_word = Fraction(periodic_digits, B_RADIX**16 - 1)
    inverse = pow(B_RADIX, -scale - 2, complement)
    real_tracking = Fraction(B_RADIX ** (scale - 1), 2 * complement)
    worst_tail = Fraction(30, (8 * scale + 1)**2)
    assert real_tracking + worst_tail < Fraction(1, 17)
    energy_rows = []
    for target in [Fraction(0), target_word]:
        nearest = round(complement * (target - exact_target_start))
        seed = Fraction(B_RADIX**2 * (nearest * inverse % complement), complement)
        altered = [seed]
        for injection in forces[1:]:
            altered.append(B_RADIX * altered[-1] + injection)
        assert lcm(*(state.denominator for state in altered)) == denominator
        for clock, changed in enumerate(altered):
            delta = changed - states[clock]
            assert rational_residue(delta, B_RADIX ** (clock + 2)) == 0
            scaled = delta * denominator
            assert scaled.denominator == 1
            assert all(scaled.numerator % modulus == 0 for modulus in retained)
        # The exactly known finite completion is R_N projected backwards.
        # Its distance from the raw states comes only from the finite positive tail.
        finite_targets = [B_RADIX**index * target % 1 for index in range(scale)]
        raw = [value % 1 for value in altered[scale:]]
        for index, (value, desired) in enumerate(zip(raw, finite_targets)):
            completed = altered[horizon] / B_RADIX ** (scale - 1 - index)
            assert distance(completed, desired) <= real_tracking
            assert distance(value, desired) <= real_tracking + worst_tail
        weights = [Fraction(1, scale)] * scale
        value = primitive_energy(raw, weights)
        expected = primitive_energy(finite_targets, weights)
        assert abs(value - expected) <= 2 * LIPSCHITZ * (real_tracking + worst_tail)
        energy_rows.append(value)
    assert energy_rows[0] >= CAPACITY - 2 * LIPSCHITZ * (real_tracking + worst_tail)
    assert energy_rows[0] - energy_rows[1] > Fraction(1, 10)
    return {
        "scale": scale,
        "retained_odd_prime_coordinates": len(retained),
        "retained_frozen_primes": retained_frozen_primes,
        "complement_bit_length": complement.bit_length(),
        "extra_binary_radix_digits": 2,
        "prime_register_checks_across_both_histories": 2 * (horizon + 1) * len(retained),
        "nontrivial_energy_separation_certified": "greater than 1/10",
    }


def threshold_checks():
    tolerance = Fraction(1, 33)
    shift = Fraction(7, 11)
    count = 0
    for complement in [263, 265]:
        midpoint = shift + Fraction(1, 2 * complement)
        nearest = min(distance(midpoint, shift + Fraction(i, complement)) for i in range(complement))
        assert nearest == Fraction(1, 2 * complement)
        direct_coverage = any(
            max(distance(midpoint, shift + Fraction(i, complement)),
                distance(B_RADIX * midpoint, B_RADIX * (shift + Fraction(i, complement)))) <= tolerance
            for i in range(complement)
        )
        assert direct_coverage == (complement >= B_RADIX / (2 * tolerance))
        count += complement
    return count


def high_winding_checks(scale):
    horizon = 2 * scale - 1
    forces, states = source(horizon)
    horizon_state = states[horizon]
    denominator = lcm(*(term.denominator for term in forces))
    powers = prime_powers(denominator, 8 * horizon)
    retained = prod(p for p in powers if 4 * scale < p <= 8 * scale - 7 and p % 4 == 1)
    assert all(power == p for p, power in powers.items() if retained % p == 0)
    complement = denominator // retained
    high = horizon_state // B_RADIX**scale
    left = (high * B_RADIX**scale - horizon_state) / B_RADIX**horizon
    right = left + Fraction(1, B_RADIX ** (horizon - scale))
    step = Fraction(B_RADIX**2, complement)
    assert step < right - left
    finite_start = horizon_state / B_RADIX ** (horizon - scale)
    targets = [Fraction(0), Fraction(1, 3), Fraction(11, 17)]
    for target in targets:
        offset = target - finite_start
        lower_grid_index = B_RADIX**scale * left - offset
        first_integer = -(-lower_grid_index.numerator // lower_grid_index.denominator)
        exact_seed = (offset + first_integer) / B_RADIX**scale
        before = (exact_seed // step) * step
        seed = before if before >= left else before + step
        assert left <= seed < right
        terminal = horizon_state + B_RADIX**horizon * seed
        assert terminal // B_RADIX**scale == high
        assert rational_residue(terminal - horizon_state, B_RADIX ** (horizon + 2)) == 0
        scaled_delta = (terminal - horizon_state) * denominator
        assert scaled_delta.denominator == 1 and scaled_delta.numerator % retained == 0
        for index in range(scale):
            phase = terminal / B_RADIX ** (scale - 1 - index)
            assert distance(phase, B_RADIX**index * target) <= B_RADIX**horizon * step
    return {"scale": scale, "retained_frozen_primes": sum(retained % p == 0 for p in powers), "targets_checked": len(targets)}


def main():
    receipt = {
        "abel": [abel_checks(scale, horizon) for scale, horizon in [(7, 55), (17, 160), (31, 365)]],
        "same_forcing_controls": [alias_checks(scale) for scale in [17, 32, 64, 96]],
        "high_winding_controls": [high_winding_checks(scale) for scale in [17, 64]],
        "threshold_grid_sites_checked": threshold_checks(),
    }
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
