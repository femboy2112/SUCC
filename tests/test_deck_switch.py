"""Finite witnesses and adversarial changes of the BBP source for ASC-F5."""
import unittest
from fractions import Fraction as Q
from itertools import combinations
from math import factorial

from observational_succ.ascensio_frontiers import deck_block_error
from observational_succ.bbp_natural_carrier import orbit_prefix
from observational_succ.deck_switch import deck_permutation, switch_certificate


def valuation(n):
    return (n & -n).bit_length() - 1 if n else float("inf")


class NestedLift(unittest.TestCase):
    def test_first_meeting_and_antipodes(self):
        for k in range(4, 10):
            n = 1 << k
            lo = deck_permutation(k)
            hi = deck_permutation(k + 1)
            self.assertEqual(set(hi), set(range(1, 2*n + 1)))
            for j in range(n):
                self.assertEqual((hi[j] - lo[j]) % n, 0)
                self.assertEqual(abs(hi[j] - hi[j+n]), n)
                a, b, c = j+1, j+1+n, j+1
                for _ in range(n):
                    a, b, c = hi[a-1], hi[b-1], lo[c-1]
                    if a > n:
                        self.assertEqual(b, c)
                        break
                else:
                    self.fail("a full binary cycle must switch halves")

    def test_variance_via_correlations(self):
        for k in range(4, 7):
            cert = switch_certificate(k, 3)
            self.assertEqual(cert.lower_cost, deck_block_error(k))
            self.assertEqual(cert.full_cost, deck_block_error(k+1))
            self.assertLessEqual(cert.discrepancy, cert.upper_bound)
            self.assertLessEqual(cert.no_switch, cert.second_moment)
            # Independent time order by sorting the original lifted clock.
            m = 2 << k
            states = orbit_prefix(m+1)[1:]
            ring = sorted(states, key=lambda s: s.numerator * pow(s.denominator, -1, m) % m)
            signs = [1 if s.time <= m//2 else -1 for s in ring]
            corr = [sum(a*b for a, b in zip(signs, signs[j:]+signs[:j]))
                    for j in range(4)]
            self.assertEqual(cert.second_moment,
                             Q(4*m + 2*sum((4-j)*corr[j] for j in range(1, 4)), 16*m))
            self.assertEqual(cert.no_switch,
                             Q(sum(len({signs[(i+j) % m] for j in range(4)}) == 1
                                   for i in range(m)), m))
            self.assertGreater(cert.lower_cost, Q(1, 4))

    def test_gauge_and_linear_clock_controls(self):
        k = 6
        n = 1 << k
        states = orbit_prefix(n+1)[1:]
        gauge = [s.numerator * pow(s.denominator, -1, 16) % 16 for s in states]
        # Omitting the real turn solves the translation square perfectly.
        for i, j in enumerate(deck_permutation(k)):
            self.assertEqual((gauge[j-1] - gauge[i]) % 16, 1)
        self.assertEqual(sum((gauge[(i+1) % n] - 16*gauge[i]) % 16 != 0
                             for i in range(n)), 15*n//16)
        # Replacing F by id keeps every projection bijective but loses switching.
        self.assertEqual(sum(all((i+j) % (2*n) < n for j in range(4))
                             for i in range(n)), n-3)
        self.assertNotEqual(switch_certificate(k, 3).no_switch, Q(n-3, n))

    def test_unique_dominant_derivative(self):
        # Signed frequencies allow exact moment cancellation. Recompute term
        # valuations by factorials, independently of the digit-sum formula.
        for size in range(1, 5):
            for nodes in combinations(range(7), size):
                for weights in ((1, -1, 3, -3), (1, -3, 3, -1)):
                    moments = [sum(c*x**j for x, c in zip(nodes, weights)) for j in range(70)]
                    d = 3*6
                    w = [valuation(m) + j + j.bit_count() for j, m in enumerate(moments)]
                    ell = w.index(min(w))
                    self.assertLessEqual(w[ell], d)
                    n = (1 << (8*d).bit_length()) - 2 - ell
                    vals = [valuation(m) + n+j + valuation(factorial(n+j+1)//factorial(j))
                            for j, m in enumerate(moments)]
                    self.assertEqual(vals.count(min(vals)), 1)
                    self.assertEqual(vals.index(min(vals)), ell)
                    self.assertLessEqual(min(vals), 34*d)

    def test_bad_inputs(self):
        for args in ((3, 1), (True, 2), (6, 0), (6, 1.5)):
            with self.assertRaises(ValueError):
                switch_certificate(*args)
