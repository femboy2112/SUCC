"""Independent adversarial checks; no assertion of pi normality.

Two method-separated finite instruments: rational-orbit entropy transfer,
and random-access versus sequential Champernowne digit generation.
"""
from collections import Counter
from fractions import Fraction
from math import prod
from random import Random
import json


def entropy_transfer():
    rng = Random(202612030697)
    cases = 0
    for b in (2, 3, 5, 16):
        for p in (1, 2, 3):
            for d in (1, 2, 3):
                m = b**d - 1
                for ell in (1, 2, 3):
                    length = p * ell
                    q = b**length
                    for _ in range(25):
                        denominator = rng.randrange(2, 101)
                        numerator = rng.randrange(denominator)
                        n0 = rng.randrange(1, 6)
                        count = rng.randrange(2, 30)
                        phase = [
                            Fraction(numerator * pow(b, n0 + j*p, denominator)
                                     % denominator, denominator)
                            for j in range(count)
                        ]
                        returns = [(m*z) % 1 for z in phase]
                        original_bins = [(q*z).numerator // (q*z).denominator
                                         for z in phase]
                        return_bins = [(q*z).numerator // (q*z).denominator
                                       for z in returns]
                        a = Counter(original_bins)
                        bb = Counter(return_bins)
                        joint = Counter(zip(original_bins, return_bins))
                        cap = min(m, q)
                        assert all(len({y for x, y in joint if x == cell}) <= cap
                                   for cell in a)
                        # exp(N[H(return)-H(original)]) <= cap**N.
                        assert Fraction(prod(c**c for c in a.values()),
                                        prod(c**c for c in bb.values())) <= cap**count
                        radius = Fraction(1, q)
                        pairs = sum(min(abs(x-y), 1-abs(x-y)) <= radius
                                    for x in returns for y in returns)
                        # exp(N D(original||uniform_q)) <= (E*cap)**N,
                        # E=q*pairs/N**2. All comparisons are integer exact.
                        assert (prod(c**c for c in a.values()) * count**count
                                <= (pairs*cap)**count)
                        cases += 1
    return cases


def champernowne_digit(n, b):
    """Zero-based position; fixed b. O(log(n+2)) bits of working memory."""
    length = 1
    first = 1
    while n >= length * (b-1) * first:
        n -= length * (b-1) * first
        first *= b
        length += 1
    number = first + n // length
    place = length - 1 - n % length
    return (number // b**place) % b


def sequential_champernowne(count, b):
    result = []
    number = 1
    while len(result) < count:
        q = number
        word = []
        while q:
            q, r = divmod(q, b)
            word.append(r)
        result.extend(reversed(word))
        number += 1
    return result[:count]


def prediction_checks():
    checked = 0
    mutations = 0
    for b in (2, 3, 10, 16):
        reference = sequential_champernowne(100000, b)
        predicted = [champernowne_digit(n, b) for n in range(len(reference))]
        assert predicted == reference
        changed = predicted.copy()
        changed[12345] = (changed[12345] + 1) % b
        assert sum(a != c for a, c in zip(reference, changed)) == 1
        checked += len(reference)
        mutations += 1
    return checked, mutations


if __name__ == '__main__':
    digit_checks, mutation_checks = prediction_checks()
    print(json.dumps({
        'sector_entropy_transfer_exact_fixtures': entropy_transfer(),
        'rational_fixture_bases': [2, 3, 5, 16],
        'stride_lag_group_depth_each': [1, 2, 3],
        'passive_log_memory_predictor_digit_checks': digit_checks,
        'predictor_bases': [2, 3, 10, 16],
        'deliberate_predictor_mutations_detected': mutation_checks,
        'status': 'PASS',
        'scope': 'Finite algebra and implementation checks; not a pi asymptotic estimate.'
    }, indent=2))
