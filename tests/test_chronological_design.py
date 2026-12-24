"""Exact schedule, moment, enclosure and scope checks for SCG-04 to SCG-06."""
from fractions import Fraction as Q
from importlib import import_module
from itertools import combinations, count, permutations
from math import prod
import unittest

PACKET = "research.2026-12-24.sparse_chronological_gamma."
D = import_module(PACKET + "design")
C = import_module(PACKET + "certificate")
E = import_module(PACKET + "enclosure")


def direct_sum(points):
    return sum(1/prod(abs(x-y) for y in points if y != x) for x in points)


def independent_survivors(horizon, bound):
    """Check all feasible scales without the optimizer's binary searches.

    Fixed k=g=B=1. The relaxed interior test uses a quadratic discriminant.
    Evaluate the last discrete choice by the original four barycentric terms.
    """
    target = bound / (30 * 3**30)
    low = Q(0) if horizon is None else Q(1, 8*horizon+1)
    feasible, pairs, triples, designs = 0, [], [], []
    for first in count():
        high = Q(1, 8*first+1)
        length = high-low
        if length <= 0 or 32 > target*length**3:
            break
        for h in range(1, 8*first//13 - 6):
            numerator = (8*first+1)*(h+4)*(h+5)*(h+6)
            denominator = h**3*(8*first+1-13*(h+7))
            if numerator >= 2*denominator:
                continue
            feasible += 1
            if 32*denominator > target*length**3*(2*denominator-numerator):
                continue
            pairs.append((first, h))
            allowed = target*Q(2*denominator-numerator, denominator)
            for second in count(first+1):
                x = Q(1, 8*second+1)
                if x <= low:
                    break
                a = high-x
                p = allowed*a*length
                linear = p*(length-a)-2
                if linear <= 0 or linear**2 < 8*p*a:
                    if 4*a >= length:
                        break
                    continue
                triples.append((first, h, second))
                for third in count(second+1):
                    y = Q(1, 8*third+1)
                    if y <= low:
                        break
                    if direct_sum((high, x, y, low)) <= allowed:
                        designs.append((first, second, third, h))
                    if (a+y-low)**2 <= a*length:
                        break
    return first, feasible, pairs, triples, designs


class ChronologicalDesign(unittest.TestCase):
    def test_optimum_same_horizon(self):
        result = D.optimal_four(1, 1, 1, 465)
        self.assertEqual(result.indices, (296, 326, 407, 465))
        self.assertEqual(result.scale, 42)
        self.assertEqual(result.defect_bound, Q(1224218, 1336671))
        self.assertEqual(independent_survivors(465, result.k4),
                         (372, 4091, [(296, 42)], [(296, 42, 326)], [(296, 326, 407, 42)]))
        baseline = C.wasserstein_constants(1, 1, 1, 2, 64, range(462, 466))[4]
        self.assertTrue(194723 < baseline/result.k4 < 194724)
        # The original prefix definition looks order-dependent. K4 is not.
        for order in permutations(result.indices):
            self.assertEqual(C.wasserstein_constants(1, 1, 1, 2, 42, order)[4], result.k4)

    def test_global_infimum_and_precision_boundary(self):
        result = D.limiting_four(1, 1, 1)
        self.assertEqual((result.prefix, result.scale), ((353, 471, 1412), 47))
        self.assertEqual(independent_survivors(None, result.k4_infimum),
                         (606, 27737, [(353, 47)], [(353, 47, 471)], [(353, 471, 1412, 47)]))
        constants = [C.wasserstein_constants(1, 1, 1, 2, 47, result.prefix+(last,))[4]
                     for last in (1413, 10000, 10**12)]
        self.assertTrue(constants[0] > constants[1] > constants[2] > result.k4_infimum)
        self.assertLess(constants[2]/result.k4_infimum-1, Q(2, 10**9))
        long = D.optimal_four(1, 1, 1, 10**12)
        self.assertEqual(long.indices, result.prefix + (10**12,))
        self.assertEqual(long.k4, constants[2])
        factor = D.native_factor(1, 1, 1, 4)
        self.assertEqual(result.k4_infimum * factor, Q(15132472218642905724658500, 1214804521201))
        self.assertTrue(Q(2378, 10**17) < Q(2, 3)**3/(result.k4_infimum*factor) < Q(2379, 10**17))
        # Unknown union size, stated pairwise tolerance. Avoid fractional powers.
        constants = C.wasserstein_constants(1, 1, 1, 2, 47, result.prefix+(10000,))
        for m, old in constants.items():
            self.assertLess(old*D.native_factor(1, 1, 1, m)/10**14, (Q(39, 25)/(m-1))**(m-1))

    def test_no_feasible_schedule_and_small_windows(self):
        with self.assertRaisesRegex(ValueError, "sufficient gate"):
            D.optimal_four(1, 1, 1, 267)
        self.assertEqual(D.optimal_four(1, 1, 1, 268).indices, (265, 266, 267, 268))
        # Every integer interior pair, independently of scale or contraction.
        for first, last in [(0, 3), (0, 30), (11, 42), (300, 312), (10000, 10023)]:
            direct = min((direct_sum([Q(1, 8*n+1) for n in (first, i, j, last)]), i, j)
                         for i, j in combinations(range(first+1, last), 2))
            self.assertEqual(D._interiors(first, last), direct)
        for bad in (True, 0, -1, 1.0):
            with self.assertRaises(ValueError):
                D.optimal_four(1, 1, 1, bad)

    def test_moments_and_vertical_bound(self):
        self.assertEqual(D.reciprocal_bound(1), 6)
        self.assertEqual(D.reciprocal_bound(4), 184)
        self.assertLess(10**15 * D.native_factor(1, 1, 1, 4), 1)
        for k, g in [(1, 1), (2, 3)]:
            for order in range(4):
                r = order+2
                den = num = 0
                for j in range(g):
                    x = 8*j
                    for d, w in ((3, 2), (4, 1), (5, 1)):
                        v = w*16**(g-1-j)
                        den += v*d*8*k*r*(r-1)
                        num += v*((x+d+8*k)**r - (x+8*k)**r - (x+d)**r + x**r)
                self.assertEqual(E.rectangle_moment(k, g, order), Q(num, den))

    def test_rational_defect_enclosures(self):
        for k, g, band, h, indices, leading in (
                (2, 3, 4, 64, range(1370, 1374), 23492639052979722097),
                (1, 1, 1, 42, (296, 326, 407, 465), 35707083479605809105)):
            nodes = [-band, Q(1, 10), Q(100001, 10**6), band]
            lo, hi = E.defect_interval(k, g, h, indices, nodes)
            self.assertTrue(leading < lo*10**20 <= hi*10**20 < leading+1)
            self.assertLess(hi-lo, Q(1, 10**44))
            self.assertLess(hi, C.certify(k, g, band, 2, h, indices))
        for nodes in ([0, 0, 1, 2], [0, 0.1, 1, 2]):
            with self.assertRaises(ValueError):
                E.defect_interval(1, 1, 42, indices, nodes)
        with self.assertRaisesRegex(ValueError, "log expansion"):
            E.defect_interval(1, 1, 42, range(4), [0, 1, 2, 3])

    def test_readout_and_support_wall(self):
        ns = (296, 326, 407, 465)
        first, reflected = [(-1, 1)], [(1, 1)]
        args = (1, 1, 1, 42, ns)
        bound = D.separation_floor(*args, first, reflected, readout="complex")
        self.assertEqual(bound, Q(20129087, 24784771559373))
        self.assertEqual(D.separation_floor(*args, first, first, readout="complex"), 0)
        for readout in ("magnitude", "real", None):
            with self.assertRaisesRegex(ValueError, "complex"):
                D.separation_floor(*args, first, reflected, readout=readout)
        # Half the probability left for an unspecified continuous component.
        with self.assertRaisesRegex(ValueError, "entire probability"):
            D.separation_floor(*args, [(0, Q(1, 2))], reflected, readout="complex")
        for invalid in ([(2, 1)], [(0, -1), (1, 2)], [(0, 1.0)],
                        [(0, Q(1, 2)), (0, Q(1, 2))], [(j, Q(1, 3)) for j in (-1, 0, 1)]):
            with self.assertRaises(ValueError):
                D.separation_floor(*args, invalid, first, readout="complex")
        with self.assertRaisesRegex(ValueError, "contraction"):
            D.separation_floor(1, 1, 1, 1, ns, first, reflected, readout="complex")
