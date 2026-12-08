"""Decode the BBP cutoff from two binary scale positions and replay its real phase."""
import json
from fractions import Fraction
from math import lcm
from decimal_clock import TAPS, states


def valuation_two_integer(value):
    return (value & -value).bit_length() - 1


def observed_depth(value):
    if value == 0:
        return None
    return valuation_two_integer(value.denominator) - valuation_two_integer(abs(value.numerator))


def cutoff_from_depths(previous, current):
    """None denotes the zero prefix. Reject pairs absent from the specified orbit."""
    if current is None:
        raise ValueError("a positive physical cutoff has a nonzero current prefix")
    scale = current if previous is None else max(current, previous + 4)
    if scale < 0 or scale % 4:
        raise ValueError("inconsistent binary scale positions")
    n = 1 + scale // 4
    expected_previous = None if n == 1 else 4*(n-2) - valuation_two_integer(n-1)
    if previous != expected_previous or current != scale - valuation_two_integer(n):
        raise ValueError("pair does not occur on the physical source")
    return n


def decimal_replay(n):
    """Read the phase via two finite modular replays at a certified decimal cut."""
    envelope = lcm(*range(1, 8*n + 1))
    height = 4*envelope*((16**n - 1)//15)
    digits, modulus = 0, 1
    while modulus <= height:
        digits += 1
        modulus *= 10
    two, five = 2**digits, 5**digits
    binary = quinary = 0
    for j in range(n):
        force = sum(weight*(envelope//(8*j + t)) for t, weight in TAPS)
        binary = (16*binary + force) % two
        quinary = (16*quinary + force) % five
    numerator = binary + two*((quinary - binary)*pow(two, -1, five) % five)
    assert 0 <= numerator <= height < modulus
    return Fraction(numerator % envelope, envelope), digits


def run():
    phases = []
    decimal_depths = [None]
    depths = [None]
    for n, u in enumerate(states(160)):
        if n == 0:
            continue
        prefix = u / 16**(n-1)
        depth = observed_depth(prefix)
        denominator, pole = prefix.denominator, 0
        while denominator % 5 == 0:
            denominator //= 5
            pole += 1
        decimal_depth = max(depth, pole)
        high = decimal_depth if n == 1 else max(decimal_depth, decimal_depths[-1] + 4)
        assert 1 + high//4 == n
        decimal_depths.append(decimal_depth)
        decoded = cutoff_from_depths(depths[-1], depth)
        phase, digits = decimal_replay(decoded)
        assert decoded == n and phase == u % 1
        phases.append(phase)
        depths.append(depth)
        if n == 43:
            sample = dict(depths=[depths[42], depth], decimal_places=digits,
                          fractional_digits=(10**20*phase)//1)
    collisions = [n for n in range(2, 161) if depths[n] == depths[n-1]]
    assert collisions == list(range(16, 161, 32))
    assert all(phases[n-1] != phases[n-2] for n in collisions)
    words = list(zip(depths[1:-1], depths[2:]))
    separation = min(max(abs(a-c), abs(b-d)) for i,(a,b) in enumerate(words)
                     for c,d in words[i+1:])
    assert separation == 5
    rejected = 0
    for pair in ((None, 56), (56, 51), (57, 56)):
        try:
            cutoff_from_depths(*pair)
        except ValueError:
            rejected += 1
    assert rejected == 3
    return dict(literal_binary_to_decimal_to_real_replays=len(phases),
                distinct_phase_single_scale_collisions=collisions,
                invalid_pairs_rejected=rejected, decimal_scale_decodes=len(phases),
                minimum_observed_pair_separation=separation, clock_43=sample)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
