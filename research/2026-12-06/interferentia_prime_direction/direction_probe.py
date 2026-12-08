"""Exact controls for chronology in the four-tap zero-seeded BBP prefix."""
import json
from fractions import Fraction
from math import gcd


TAPS = (4, 0, 0, -2, -1, -1, 0, 0)
CASES = ((37, 1), (37, 37), (73, 1))


def octave(n):
    return sum((Fraction(tap, 8 * (n - 1) + j)
                for j, tap in enumerate(TAPS, 1) if tap), Fraction())


def top_prefixes(p, phase, exponent):
    running = 0
    values = []
    for multiplier in range(1, p):
        octave_index, tap_index = divmod(phase * multiplier - 1, 8)
        term = TAPS[tap_index] * pow(16, exponent * octave_index, p)
        running = (running + term * pow(multiplier, -1, p)) % p
        values.append(running)
    return values


def valuation_integer(x, p):
    assert x
    depth = 0
    while x % p == 0:
        x //= p
        depth += 1
    return depth


def valuation(x, p):
    return valuation_integer(x.numerator, p) - valuation_integer(x.denominator, p)


def envelope(address, p):
    largest = 1
    while p * largest <= address:
        largest *= p
    return largest


def mod_rational(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def replay():
    expected = [
        [[], [], []], [[], [], []], [[], [], [36]],
        [[], [5, 14, 15, 16, 22, 23, 24], []],
        [[], [], [9, 10, 11]], [[28], [], []],
        [[], [22, 23, 24], [29]], [[], [], []],
        [[25, 26, 27], [25, 26, 27], [30, 31, 32]],
    ]
    root_table = []
    values = {}
    for exponent in range(9):
        row = []
        for p, phase in CASES:
            vals = top_prefixes(p, phase, exponent)
            values[p, phase, exponent] = vals
            row.append([index for index, value in enumerate(vals, 1) if value == 0])
        root_table.append(row)
    assert root_table == expected
    assert [len(set(values[p, phase, 1])) for p, phase in CASES] == [16, 14, 32]
    primitive_joint = [e for e, row in enumerate(root_table) if gcd(e, 9) == 1 and all(row)]
    assert primitive_joint == [8]

    limit = 750
    forward = reverse_forces = Fraction(0)
    forces = []
    checked = 0
    witnesses = {}
    for n in range(1, limit + 1):
        force = octave(n)
        forces.append(force)
        forward = 16 * forward + force
        reverse_forces += 16 ** (n - 1) * force
        for p in (37, 73):
            power = envelope(8 * n, p)
            phase = power % 72
            multiplier = 8 * n // power
            for value, e in ((reverse_forces, 1), (forward / 16 ** (n - 1), 8)):
                assert mod_rational(power * value, p) == values[p, phase, e][multiplier - 1]
                checked += 1
        if n in (116, 119, 274):
            witnesses[n] = {p: [valuation(forward, p), valuation(reverse_forces, p)]
                            for p in (37, 73)}
        if n in (1, 2, 5, 10, 116, 119, 274, limit):
            shuffled = list(zip(reversed(range(n)), forces))
            assert sum((16 ** j * f for j, f in reversed(shuffled)), Fraction()) == forward
            state, recovered = Fraction(0), forward
            for earlier_force in reversed(forces):
                state = 16 * state + earlier_force
                recovered = (recovered - earlier_force) / 16
            assert state == reverse_forces and recovered == 0
    assert witnesses[116][37] == [0, -1]
    assert witnesses[119][37] == [1, -1]
    assert witnesses[274][73] == [0, -1]
    for p in (37, 73):
        modulus = p * p
        force = envelope(8 * 274, p) * octave(274)
        shift = mod_rational(force, modulus)
        assert len({(16 * x + shift) % modulus for x in range(modulus)}) == modulus
    return dict(top_prefix_case_order=CASES, nine_radix_exponents_root_fibers=root_table,
                primitive_exponents_with_all_three_root_fibers=primitive_joint,
                reversed_forcing_modular_comparisons=checked // 2,
                physical_forward_modular_comparisons=checked // 2,
                full_reverse_weighted_reordering_and_inverse_replays=8,
                valuations_forward_and_reversed=witnesses)


if __name__ == '__main__':
    print(json.dumps(replay(), indent=2))
