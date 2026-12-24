"""CD-08. Direct ordered sums, adversarial placements and price ledgers."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from random import Random
from unittest import TestCase

from scripts.chronological_debt import _outside_pair, estimate_green, green_plan


def direct(digits, n):
    # Use integer phase differences in the full ordered double sum.
    den = 16**len(digits)
    seed = sum(d*16**i for i, d in enumerate(reversed(digits)))
    phases = [(seed * 16**i) % den for i in range(n)]
    loss = sum(abs(x-y)*(den-abs(x-y)) for x in phases for y in phases)
    return Q(1, 6) - Q(loss, (n*den)**2)


class PriceTests(TestCase):
    def test_unrank_excludes_only_prefix_square(self):
        for n in range(1, 15):
            for length in range(n):
                pairs = {_outside_pair(n, length, k) for k in range(n*n-length*length)}
                self.assertEqual(pairs, set(product(range(n), repeat=2)) -
                                 set(product(range(length), repeat=2)))

    def test_hard_charge_and_each_prefix_frontier(self):
        for n, priced in product((1, 2, 17, 64, 101), (False, True)):
            unit = n if priced else 1
            total = sum(range(1, n+1)) if priced else n
            prices = [j if priced else 1 for j in range(1, n+10)]
            for budget in range(sum(prices)+1):
                size, cap = green_plan(n, budget, positional=priced)
                if budget >= total:
                    self.assertLessEqual(sum(prices[:size]), budget)
                    self.assertGreater(sum(prices[:size])+ (size+1 if priced else 1), budget)
                    self.assertEqual(cap, 0)
                else:
                    self.assertLessEqual(sum(prices[:size])+2*unit*cap, budget)
                    self.assertLessEqual(cap, n)
                    if 2*budget <= total:
                        self.assertEqual(size, 0)
                    else:
                        k = (total-budget+unit-1)//unit
                        self.assertLessEqual(n-size, 4*k)
                        self.assertGreaterEqual(8*(1+cap), k)
            # Very large addresses test the integer inverse, without querying.
            t = 10**50
            last = t*(t+1)//2 if priced else t
            self.assertEqual(green_plan(n, last-1, positional=priced), (t-1, 0))

    def test_ordered_prefix_sum_at_and_beyond_threshold(self):
        for digits in product((0, 7, 15), repeat=5):
            for n in (1, 3, 5):
                for priced in (False, True):
                    result = estimate_green(n, 15 if priced else 5, lambda j: digits[j-1],
                                            lambda _: self.fail("no coin needed"),
                                            positional=priced)
                    self.assertTrue(result.complete)
                    self.assertEqual(result.probes, 5)
                    self.assertEqual(result.value, direct(digits, n))

    def test_meter_abort_and_realized_prefix_weight(self):
        for priced, abort in product((False, True), repeat=2):
            n = 128
            # Missing 16 units at the maximum in-prefix price.
            budget = (n*(n+1)//2 if priced else n) - 16*(n if priced else 1)
            prefix, cap = green_plan(n, budget, positional=priced)
            self.assertEqual(prefix, 64)
            reads = []
            digits = [7 if i%2 else 3 for i in range(n+cap)]

            def read(j):
                reads.append(j)
                return digits[j-1]

            # Select pair (0,64) each time. Constant coin 3 causes
            # first-level ties only, so force an infinite tie separately.
            def draw(bound):
                return 0 if bound != 16 else (3 if abort else 14)

            if abort:
                digits[:] = [3]*len(digits)
            out = estimate_green(n, budget, read, draw, positional=priced)
            self.assertEqual(reads[:prefix], list(range(1, prefix+1)))
            self.assertEqual(out.probes, len(reads))
            self.assertEqual(out.spent, sum(reads) if priced else len(reads))
            self.assertLessEqual(out.spent, budget)
            self.assertEqual(out.complete, not abort)
            self.assertEqual(out.value, direct(digits[:prefix], prefix)/4 + Q(3, 4*6))
            if abort:
                self.assertEqual(out.probes, prefix + 2*(cap//2))

    def test_charged_nonzero_event(self):
        # Four missing unit-cost digits. At N=32, prefix 16, one trial.
        # Choose pair (0,16) with leading digits 1 and 9 and coins 4 and 13.
        digits = [1]*16 + [9]
        tape = iter((0, 4, 13))
        result = estimate_green(32, 28, lambda j: digits[j-1], lambda _: next(tape))
        self.assertTrue(result.complete)
        self.assertEqual(result.value, direct(digits[:16], 16)/4 - Q(1, 4))
        self.assertEqual(result.probes, 18)

    def test_sparse_and_deep_bit_slopes_with_real_shared_tails(self):
        # Saturate the leading-bit count, then try deep hidden positions.
        rng = Random(661)
        for n in (64, 65):
            for marker in (False, True):
                digits = [0]*(n+32)
                for j in rng.sample(range(n-1), n//8 if marker else 3*n//16):
                    digits[j] = 8
                if marker:
                    digits[n-1] = 4
                    digits[n:] = [8*rng.randrange(2) for _ in range(32)]
                for j in range(n+32 if marker else n):
                    if digits[j]:
                        continue
                    delta = direct(digits, n) - direct(digits[:j]+[8]+digits[j+1:], n)
                    self.assertGreaterEqual(delta, Q(1, 10*n) if j < n else
                                            Q(1, 20*n*16**(j-n+1)))

    def test_posterior_spread_without_independent_phase_noise(self):
        for r in (1, 2, 7, 31, 63, 64, 65, 129, 500):
            stop = max(64, r)//8
            weights = [comb(r, k)*63**(r-k) for k in range(min(stop, r)+1)]
            spread = sum(a*b*abs(i-j) for i, a in enumerate(weights)
                         for j, b in enumerate(weights))
            self.assertGreaterEqual((512*spread)**2, r*64**(4*r))

    def test_invalid_tariffs_and_unavailable_digits(self):
        for n, b, positional in ((0, 0, False), (3, -1, True), (1, 3, 1), (True, 2, False)):
            with self.assertRaises(ValueError):
                green_plan(n, b, positional=positional)
        for bad in (None, True, -1, 16):
            with self.assertRaises(ValueError):
                estimate_green(2, 3, lambda _: bad, lambda _: 0)
