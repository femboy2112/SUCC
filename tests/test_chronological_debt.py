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


class GappedDebt(TestCase):
    def check_schedule(self, clocks, width):
        from scripts.chronological_debt import gap_certificate
        cert = gap_certificate(iter(clocks), width)
        covered = {n+d for n in clocks for d in range(1, width+1)}
        self.assertEqual(cert.components, sum(j-1 not in covered for j in covered))
        self.assertFalse(covered.intersection(cert.high_digits))
        n = len(clocks)
        if n == 1:
            self.assertEqual((cert.lower, cert.upper), (0, 0))
        else:
            scale = Q(cert.components, n*16**width)
            self.assertGreaterEqual(cert.lower, Q(35, 96)*scale)
            self.assertLess(cert.upper, Q(32, 15)*scale)

        def observe(digits):
            seed = sum((Q(d, 16**i) for i, d in digits.items()), Q())
            phases = [(seed*16**i) % 1 for i in clocks]
            words = tuple(int(16**width*x) for x in phases)
            # Exact rank formula for the Bernoulli energy, independent
            # of the component count and high/low-pair proof.
            errors = [x-Q(i, n) for i, x in enumerate(sorted(phases))]
            center = sum(errors)/n
            return words, Q(1, 6*n*n) + 2*sum((x-center)**2 for x in errors)/n

        zero, high = observe({}), observe(dict.fromkeys(cert.high_digits, 15))
        self.assertEqual(zero[0], high[0])
        self.assertLessEqual(cert.lower, zero[1]-high[1])
        self.assertLessEqual(zero[1]-high[1], cert.upper)
        # Nonzero matched report, two unrelated fillings of its gaps.
        other = {i: (3*i + 5) % 16 for i in covered}
        left = observe(other)
        right = observe({**other, **{i: (7*i + 1) % 16
                                    for i in range(1, max(covered)+4) if i not in covered}})
        self.assertEqual(left[0], right[0])
        self.assertLessEqual(abs(left[1]-right[1]), cert.upper)

    def test_singletons_one_digit_gaps_and_unequal_components(self):
        from itertools import combinations
        for n in range(1, 8):
            for clocks in combinations(range(8), n):
                for width in (1, 2, 3):
                    self.check_schedule(clocks, width)
        self.check_schedule([0, *range(4, 105), 108], 3)
        self.check_schedule([8, 9, 44, 63, 70, 71, 72], 6)

    def test_sparse_certificate_and_invalid_schedules(self):
        from scripts.chronological_debt import gap_certificate
        self.assertEqual(gap_certificate([0, 10**20, 10**20+1], 2).high_digits, (3,))
        for clocks in ([], [1, 1], [2, 1], [-1], [True], [0.0]):
            with self.assertRaises(ValueError):
                gap_certificate(clocks, 1)
        with self.assertRaises(ValueError):
            gap_certificate([0, 1], 0)


class PooledReports(TestCase):
    def test_weighted_average_over_all_free_bits(self):
        from scripts.chronological_debt import coverage_certificate
        clocks = [(4, Q(2, 7)), (0, 2), (1, 3), (6, 5)]
        total = sum(w for a, w in clocks)
        for mask in range(128):
            observed = {i+1 for i in range(7) if mask & (1 << i)}
            result = coverage_certificate(clocks, [(i-1, 1) for i in observed])
            free = set(result.first_free)
            self.assertFalse(free & observed)
            for a, pos in zip(sorted(a for a, w in clocks), result.first_free):
                self.assertTrue(pos > a and set(range(a+1, pos)) <= observed)
            # All zero report. Direct pair sums for every independent choice
            # of 0 or 8 at the DISTINCT free positions, including shared tails.
            losses = []
            for bits in product((0, 8), repeat=len(free)):
                seed = sum(Q(b, 16**f) for b, f in zip(bits, sorted(free)))
                points = [((seed*16**a) % 1, w/total) for a, w in clocks]
                loss = sum(p*q*abs(x-y)*(1-abs(x-y))
                           for x, p in points for y, q in points)
                losses.append(loss)
            self.assertLessEqual(result.lower, sum(losses)/len(losses))
            self.assertLessEqual(max(losses), result.upper)

    def test_pooling_unequal_windows_and_precision(self):
        from scripts.chronological_debt import coverage_certificate as cert
        for n in (16, 80):
            clocks = [(i, 1) for i in range(n)]
            a = [(i, 1) for i in range(0, n, 2)]
            b = [(i, 1) for i in range(1, n, 2)]
            for alone in (a, b):
                self.assertGreater(cert(clocks, alone).lower, Q(1, 20))
            both = cert(clocks, a+b)
            self.assertLess(both.upper, Q(2, 15*n))
            self.assertEqual(both, cert(clocks, [(0, 3), (2, n-2), (4, 1)]))
            self.assertEqual(both, cert(clocks, b+a+b))
        long = cert([(0, 1), (9, 1)], [(0, 10**20)], depth_cap=8)
        self.assertEqual(long.first_free, (10**20+1,)*2)
        self.assertEqual((long.lower, long.upper), (0, Q(1, 16**8)))
        self.assertEqual(cert([(0, 2)], []).upper, 0)
        for bad in ([], [(1, 0)], [(0, 1.0)], [(0, True)], [(0, 1), (0, 2)]):
            with self.assertRaises(ValueError):
                cert(bad, [])
        with self.assertRaises(ValueError):
            cert([(0, 1)], [(0, 0)])
