"""A second evaluation via direct pair sums and the unwrapped four-pole split."""
from fractions import Fraction as Q
from itertools import product
from unittest import TestCase
from unittest.mock import patch

from scripts.chronological_debt import energy_interval, source_prefix, word_trace


def pairs(prefix, n, width, t):
    # At t=1 wrap the right endpoint, giving the same periodic limit.
    seed = (prefix+t) / 16**(n+width-1)
    phases = [(seed * 16**i) % 1 for i in range(n)]
    distances = [(x-y) % 1 for x in phases for y in phases]
    return Q(1, 6) - sum(d*(1-d) for d in distances)/(n*n)


class ChronologicalDebt(TestCase):
    def test_clock_origin_and_partial_information(self):
        self.assertEqual(source_prefix(16), 0x3243f6a8885a308d)
        for start, n, width in ((0, 8, 1), (8, 8, 3), (17, 32, 4)):
            length = n + width - 1
            p = source_prefix(length, start=start)
            stop = start + length + 7
            u = Q()
            for j in range(1, stop+1):
                s = 8*j-7
                u = 16*u + Q(4, s) - Q(2, s+3) - Q(1, s+4) - Q(1, s+5)
            # Positive tail bounded by (8*stop + 1)^-2.
            for value in (u, u + Q(1, (8*stop + 1)**2)):
                self.assertEqual((value // 16**7) % 16**length, p)
            # Mutation 1/16 alters the lift but aliases every tick after 0.
            shifted = (u + 16**(stop-1)) // 16**7 % 16**length
            self.assertEqual(p == shifted, start > 0)
        with patch("scripts.chronological_debt.source_tail_budget", return_value=16**8):
            with self.assertRaisesRegex(ValueError, "unresolved"):
                source_prefix(4)

    def test_sharpness_and_independent_pair_evaluation(self):
        for digits in product((0, 1, 15), repeat=4):
            p = sum(d*16**i for i, d in enumerate(digits))
            for width in (1, 2, 4):
                n = 5 - width
                bounds = energy_interval(word_trace(p, n, width), width)
                lo, hi = [v for v, _ in bounds]
                for energy, t in bounds:
                    self.assertTrue(0 <= t <= 1)
                    self.assertEqual(energy, pairs(p, n, width, t))
                for k in range(9):
                    self.assertTrue(lo <= pairs(p, n, width, Q(k, 8)) <= hi)
                self.assertLess(hi-lo, Q(2, 15*n*16**(width-1)))

    def test_same_histogram_and_disjoint_energies(self):
        a, b = (0, 1, 8), (1, 0, 8)
        self.assertEqual(sorted(a), sorted(b))
        high = energy_interval(a, 1)[1][0]
        low = energy_interval(b, 1)[0][0]
        self.assertEqual(high, Q(23417, 589824))
        self.assertEqual(low, Q(241, 4914))
        self.assertLess(high, low)

    def test_collision_lock_and_rate(self):
        self.assertEqual(energy_interval([3]*4, 1)[1], (Q(1, 6), Q(1, 5)))
        for n in (2, 6, 11):
            for width in (1, 3):
                (lo, _), (hi, _) = energy_interval([0]*n, width)
                self.assertEqual(hi, Q(1, 6))
                self.assertGreaterEqual(hi-lo, Q(2*(n-1), n*n*16**width)*Q(15, 16)**2)

    def test_inconsistent_trace_rejected(self):
        for bad in ((), (1, 32), (-1,), (256,), (True,), (1.25,)):
            with self.assertRaises(ValueError):
                energy_interval(bad, 2)
        with self.assertRaises(ValueError):
            word_trace(0x100, 1, 2)
