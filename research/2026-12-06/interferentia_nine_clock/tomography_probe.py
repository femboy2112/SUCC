"""Verify the nine-clock difference sets and inversion on actual BBP windows."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations
import json

import mpmath as mp


PRIMES = (19, 37, 73, 109)
PAIRS = tuple(permutations(range(9), 2))


def bins(prime):
    result = defaultdict(list)
    for i, j in PAIRS:
        result[(pow(16, i, prime) - pow(16, j, prime)) % prime].append((i, j))
    return result


def designs():
    assert 16**6 + 16**3 + 1 == 3*19*37*73*109
    profiles = {}
    for p in PRIMES:
        assert all(p % d for d in range(2, int(p**0.5)+1))
        assert pow(16, 9, p) == 1 and pow(16, 3, p) != 1
        table = bins(p)
        profiles[p] = dict(sorted(Counter(len(table[r]) for r in range(1, p)).items()))
    assert profiles == {19: {4: 18}, 37: {2: 36}, 73: {1: 72}, 109: {0: 54, 1: 36, 2: 18}}
    for pairs in bins(37).values():
        lags = sorted((i-j) % 9 for i, j in pairs)
        assert lags[1] == lags[0] + 4
        deltas = [16**i - 16**j for i, j in pairs]
        assert (deltas[0] - deltas[1]) % 9 in (3, 6)
        assert (deltas[0] - deltas[1]) % 3 == 0
    graph = defaultdict(set)
    for i, j in PAIRS:
        delta = 16**i - 16**j
        u, v = (19, delta % 19), (37, delta % 37)
        graph[u].add(v)
        graph[v].add(u)
    pending = [next(iter(graph))]
    seen = set()
    while pending:
        node = pending.pop()
        if node not in seen:
            seen.add(node)
            pending.extend(graph[node] - seen)
    assert len(seen) == len(graph) == 54
    return profiles


def original_states(last):
    states = [Fraction()]
    for n in range(1, last+1):
        r = (Fraction(4, 8*n-7) - Fraction(2, 8*n-4)
             - Fraction(1, 8*n-3) - Fraction(1, 8*n-2))
        states.append(16*states[-1] + r)
    return states


def phase(rational):
    x = rational % 1
    return mp.expjpi(2 * mp.mpf(x.numerator) / x.denominator)


def check_window(clocks, selected, h):
    # Evaluate each physical seed change through its exact effect on the raw states.
    def scan(t, l):
        seed = (Fraction(t, 37) + Fraction(l, 9)) / h
        total = sum(phase(h*(selected[n] + 16**n * seed)) for n in clocks)
        return abs(total)**2

    samples = [[scan(t, l) for t in range(37)] for l in (0, 1)]
    missing_error = abs(samples[0][0] - (sum(samples[1]) - sum(samples[0][1:])))
    assert missing_error < mp.mpf('1e-42')
    groups = [sum(phase(h*selected[n]) for n in clocks if n % 9 == j) for j in range(9)]
    table = bins(37)
    max_error = missing_error
    for r in range(1, 37):
        pairs = sorted(table[r], key=lambda ij: (ij[0]-ij[1]) % 9)
        tags = [phase(Fraction(2*(i-j), 3)) for i, j in pairs]
        assert abs(abs(tags[0]-tags[1])-mp.sqrt(3)) < mp.mpf('1e-46')
        x, y = [sum(value * phase(Fraction(-r*t, 37)) for t, value in enumerate(row))/37
                for row in samples]
        recovered = ((y-tags[1]*x)/(tags[0]-tags[1]), (tags[0]*x-y)/(tags[0]-tags[1]))
        for estimate, (i, j) in zip(recovered, pairs):
            error = abs(estimate - groups[i]*mp.conj(groups[j]))
            assert error < mp.mpf('1e-42')
            max_error = max(max_error, error)
    return max_error


if __name__ == '__main__':
    mp.mp.dps = 55
    states = original_states(40)
    cases = [(range(10, 19), 1), (range(4, 32), -2), (range(1, 39, 2), 333)]
    errors = [check_window(clocks, states, h) for clocks, h in cases]
    errors.append(check_window(range(3, 28), [Fraction() for _ in states], 1))
    print(json.dumps({'difference_multiplicities': designs(), 'unshifted_19_37_rank': 53,
                      'seed_shift_mod_3_fails_all_bins': 36, 'mod_9_separates_all_bins': 36,
                      'windows_checked': 4, 'complex_correlations_checked': 72*len(errors),
                      'largest_observed_absolute_error': mp.nstr(max(errors), 6)}, indent=2))
