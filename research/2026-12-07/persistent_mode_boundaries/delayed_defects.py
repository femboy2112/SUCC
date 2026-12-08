"""Exact finite word controls and floating entropy cross-checks for DELAYED_DEFECTS."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
import json
import math


def kernel(b, delta, first, last):
    return (1 - delta) * (first == last) + delta / b


def likelihood(b, m, delta, word):
    mass = Fraction(1, b ** min(m, len(word)))
    for i in range(len(word) - m):
        mass *= kernel(b, delta, word[i], word[i + m])
    return mass


def exact_cut_factor(b, m, delta, past, future):
    """Use separate chain labels for both windows, independently of the word recurrence."""
    word = past + future
    factor = Fraction(1)
    for phase in range(m):
        left = past[phase::m]
        right = [word[j] for j in range(len(past), len(word)) if j % m == phase]
        if left and right:
            factor *= b * kernel(b, delta, left[-1], right[0])
    return factor


def cut_checks():
    rows = []
    checked = mutants = 0
    for b, max_window in ((2, 4), (3, 3)):
        delta = Fraction(1, 5)
        d = sum(float(p) * math.log2(b * p) for p in
                (kernel(b, delta, 0, digit) for digit in range(b)))
        for m in (1, 2, 3, 4, 5):
            for length in range(1, max_window + 1):
                terms = []
                total = Fraction(0)
                for word in product(range(b), repeat=2 * length):
                    past, future = word[:length], word[length:]
                    joint = likelihood(b, m, delta, word)
                    independent = (likelihood(b, m, delta, past)
                                   * likelihood(b, m, delta, future))
                    ratio = joint / independent
                    assert ratio == exact_cut_factor(b, m, delta, past, future)
                    checked += 1
                    mutants += (ratio != 1)
                    terms.append(float(joint) * math.log2(ratio))
                    total += joint
                assert total == 1
                empirical_mi = math.fsum(terms)
                predicted_mi = d * min(m, max(0, 2 * length - m))
                error = abs(empirical_mi - predicted_mi)
                assert error < 3e-14
                rows.append(error)
    assert mutants > 0
    return {'exact_word_comparisons': checked, 'ignored_boundary_mutations_detected': mutants,
            'floating_entropy_checks': len(rows), 'max_entropy_error_bits': max(rows)}


def hex_checks():
    b, m, delta = 16, 2, Fraction(1, 64)
    next_by_last = defaultdict(Fraction)
    past_m = defaultdict(Fraction)
    partial_distance = Fraction(0)
    mutation_count = 0
    for word in product(range(b), repeat=m + 1):
        mass = likelihood(b, m, delta, word)
        past_m[word[:-1]] += mass
        next_by_last[word[-2:]] += mass
        partial_distance += mass * abs(word[0] - word[-1])
        mutated = Fraction(1, b ** m) * kernel(b, delta, word[1], word[-1])
        mutation_count += mutated != mass
    assert set(past_m.values()) == set(next_by_last.values()) == {Fraction(1, b*b)}
    assert partial_distance == delta * Fraction(b*b-1, 3*b)
    assert mutation_count > 0
    distance_bound = partial_distance / (b-1)
    return {'base': b, 'lag': m, 'delta': str(delta), 'word_probabilities': b ** (m + 1),
            'past_word_uniform_cells': len(past_m), 'one_digit_context_uniform_cells': len(next_by_last),
            'wrong_lag_mutations_detected': mutation_count,
            'expected_digit_difference': str(partial_distance), 'circle_distance_bound': str(distance_bound),
            'real_character_lower_bound': 1 - 2 * math.pi * float(distance_bound)}


if __name__ == '__main__':
    print(json.dumps({'exact_cut': cut_checks(), 'hexadecimal': hex_checks()}, indent=2))
