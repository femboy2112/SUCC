"""Probes for the chronological sampling theorem. Numeric checks are diagnostics."""

from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from math import comb, factorial, prod
from pathlib import Path
import unittest

import mpmath

ROOT = Path(__file__).resolve().parents[1] / "research/2026-12-24"


def load(rel):
    spec = spec_from_file_location("sparse_probe", ROOT / rel)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


C = load("sparse_chronological_gamma/certificate.py")
T = load("principia_consensus_tomographiae/tomography.py")


class SparseGamma(unittest.TestCase):
    def test_schedule_and_independent_exact_majorants(self):
        for k, g, band, s in [(1, 1, 1, 1), (2, 3, 4, 2), (5, 2, 7, 4)]:
            h, first = C.schedule(k, g, band, s)
            ns = [first + j*j for j in range(2*s)]
            q = C.certify(k, g, band, s, h, ns)
            self.assertTrue(0 < q < 1)
            self.assertEqual(q, C.certify(k, g, band, s, h, reversed(ns)))
            u = Q(8*g + 8*k - 3, 8*first + 1)
            for i in range(2*s):
                self.assertGreaterEqual(T.rate_moment(k, g, i), (4*k)**i)
                p = sum(a*(band+h)**j for j, a in enumerate(T.rising_coeffs(i)))
                tighter = Q(p, h**i) / (1-u)**(3+band+i+h) - 1
                self.assertLessEqual(tighter, q)
            bounds = C.wasserstein_constants(k, g, band, s, h, ns)
            self.assertEqual(set(bounds), set(range(2, 2*s+1)))
            self.assertTrue(all(type(x) is Q and x > 0 for x in bounds.values()))

    def test_fail_closed(self):
        for ns in [(1,), (1, 1), (False, 5), (-1, 2), (0, 1), (2.0, 3)]:
            with self.assertRaises(ValueError):
                C.certify(1, 1, 1, 1, 64, ns)
        # Even arbitrarily late indices cannot fix a poor scaling bound.
        with self.assertRaisesRegex(ValueError, "contraction"):
            C.certify(1, 1, 1, 1, 1, [10**8, 10**9])
        with self.assertRaises(ValueError):
            C.schedule(True, 1, 1, 1)

    def test_binomial_rival_sharpness(self):
        for s in range(1, 7):
            r = 2*s-1
            diff = [Q((-1)**j * comb(r, j), 2**(r-1)) for j in range(r+1)]
            self.assertEqual(sum(x for x in diff if x > 0), 1)
            self.assertEqual(sum(abs(sum(diff[:j])) for j in range(1, r+1)), 1)
            for degree in range(r+1):
                expected = 0 if degree < r else -Q(factorial(r), 2**(r-1))
                self.assertEqual(sum(w*j**degree for j, w in enumerate(diff)), expected)

    def test_normalized_matrix_on_native_response(self):
        # Direct rectangle antiderivative. Include adjacent indices and
        # nearly coincident nodes to exercise both divided differences.
        mp = mpmath.mp.clone()
        mp.dps = 115
        for k, g, band, nodes in [(1, 1, 1, ["-1", "1"]),
                                   (2, 3, 4, ["-4", "0.1", "0.100001", "4"])]:
            m = len(nodes)
            h, first = C.schedule(k, g, band, m//2)
            ns = list(range(first, first+m))
            q = C.certify(k, g, band, m//2, h, ns)
            z = [mp.mpf(1)/(8*n+1) for n in ns]
            x = [mp.j*mp.mpf(node) for node in nodes]
            a = mp.matrix([[T.rectangle_factor(n, k, g, t.imag, mp) for t in x] for n in ns])
            def coeff(pts, i, j):
                return 1/prod(pts[j]-y for y in pts[:i+1] if y != pts[j]) if j <= i else 0
            r = mp.matrix(m)
            t = mp.matrix(m)
            for i in range(m):
                moment = T.rate_moment(k, g, i)
                for j in range(i+1):
                    r[i, j] = (coeff(z, i, j)*(-1)**i*factorial(i)*moment.denominator
                               / (h**i*moment.numerator))
                    t[j, i] = h**i*coeff(x, i, j)
            defect = mp.mnorm(r*a*t-mp.eye(m), mp.inf)
            self.assertLess(defect, mp.mpf(q.numerator)/q.denominator)
            self.assertGreater(defect, mp.mpf("1e-6"))
