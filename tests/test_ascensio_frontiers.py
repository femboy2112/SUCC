"""Exact controls for the selected arithmetic transport estimates."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb
from unittest import TestCase

from observational_succ.ascensio_frontiers import (
    _histogram, _inverse_costs, _terminal_counts, binary_deck_lags,
    deck_block_error, lag_coverage_cap, lag_profile, reciprocal_cap,
)
from observational_succ.bbp_natural_carrier import orbit_prefix


class FrontierTests(TestCase):
    def test_reciprocal_certificate(self):
        for floor, billionths, ratio in ((70, 149043106, Q(1051, 1000)),
                                         (75, 121105696, Q(1042, 1000))):
            bound = reciprocal_cap(floor)
            self.assertLess(billionths-1, bound*10**9)
            self.assertLess(bound*10**9, billionths)
            self.assertLess((1-bound/96)**-32, ratio)
            self.assertEqual([(j, a) for j in range(1, 13)
                              for a in range(1, 24)
                              if 1/ratio < Q(2**a, 3**j) < ratio],
                             [(12, 19)])

    def test_inverse_support_and_terminal_counts(self):
        # Forward enumeration, independent of the residue inverse recursion.
        expected = [21]*729

        def visit(depth, cost, carry):
            if depth == 5:
                for z in (1, 2):
                    y = (243*z+carry)*pow(2, -cost, 729) % 729
                    expected[y] = min(expected[y], cost)
                return
            for a in range(1, 21-cost-(4-depth)):
                visit(depth+1, cost+a, 3*carry+(1 << cost))

        visit(0, 0, 0)
        self.assertEqual(_inverse_costs(), expected)
        for p, count in enumerate(_terminal_counts(), 200):
            if p in (200, 201, 211, 400, 701, 899):
                expected_count = sum(comb(p-1, k-1) for k in range(1, p+1)
                                     if 32*(1 << p) < 8*243*3**k)
                self.assertEqual(count, expected_count)

    def test_packed_against_literal_parity_paths(self):
        # Artificial small widths exercise both the first and second charges.
        for p, low, floor in ((9, False, 20), (9, True, 20),
                              (18, True, 27), (18, False, 29)):
            total = Counter()
            for suffix in product((0, 1), repeat=p-1):
                cost, power = 0, 3
                for j, bit in enumerate(suffix, 2):
                    power *= 3 if bit else 1
                    if ((4374 if low else 5832)*2**(p-j)+1)*power <= 2**floor:
                        break
                    if j == p or j == p-14:
                        weight = 5 if j == p else 1
                        cost += weight*2**j*((3+2*bit) if low else 2)//(2*power)
                else:
                    if cost < 304:
                        total[cost] += 1
            self.assertEqual(_histogram(p, low, floor),
                             sum(n << (c*p) for c, n in total.items()))

    def test_deck_fibres_and_cost(self):
        for k in range(1, 15):
            lags = binary_deck_lags(k)
            counts = Counter(lags)
            self.assertEqual(Counter(counts.values()), lag_profile(k))
            for m in (0, 1, 5, len(counts)):
                self.assertEqual(sum(v for _, v in counts.most_common(m)),
                                 lag_coverage_cap(k, m))
            if k > 1:
                self.assertEqual(tuple(v % (1 << (k-1)) for v in lags[:len(lags)//2]),
                                 previous)
            previous = lags

    def test_original_zero_and_false_lift(self):
        k = 4
        states = orbit_prefix(1 << k)
        values = [s.numerator*pow(s.denominator, -1, 16) % 16 for s in states]
        lags = binary_deck_lags(k)
        self.assertEqual(lags, (1, 13)*8)
        self.assertEqual([(values[(n+h) % 16]-values[n]) % 16
                          for n, h in enumerate(lags)], [1]*16)
        self.assertEqual(states[1].rational, Q(47, 15))
        self.assertNotEqual(states[1].rational % 16, 1)

    def test_paired_gamma_talisman_cost(self):
        from observational_succ.ascensio_observers import gamma
        from observational_succ.duck_bbp_fourier import bbp_force

        for k in range(4, 8):
            n = 1 << k
            raw = gamma((bbp_force(i) for i in range(1, n+1)), 1, 16)
            # Independent inverse table on 1..n and direct real comparison.
            binary = [x.numerator*pow(x.denominator, -1, n) % n for x in raw]
            inverse = {v: x for v, x in zip(binary, raw)}
            error = sum(abs(((inverse[(v+1) % n]-x-1)/16 + Q(1, 2)) % 1 - Q(1, 2))
                        for v, x in zip(binary, raw)) / n
            self.assertEqual(deck_block_error(k), error)
            self.assertLess(Q(1, 4), error)
            self.assertLess(error, Q(27, 100))

        # The narrow empirical band already fails at the next bit.
        self.assertGreater(deck_block_error(8), Q(27, 100))

    def test_reject_bad_parameters(self):
        for f, args in ((deck_block_error, (3,)), (binary_deck_lags, (0,)), (lag_profile, (False,)),
                        (lag_coverage_cap, (4, -1)), (reciprocal_cap, (69,))):
            with self.assertRaises(ValueError):
                f(*args)
