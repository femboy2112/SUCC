"""PRINCIPIA VACUI COMPRESSI — focused regression tests (stdlib)."""
import importlib.util
import os
import unittest
from fractions import Fraction
from math import comb, exp, pi

_PKT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "research", "2026-12-11", "principia_vacui_compressi")
_spec = importlib.util.spec_from_file_location("vacui_core_pkt", os.path.join(_PKT, "vacui_core.py"))
c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(c)


class TestVacuum(unittest.TestCase):
    def test_ladder_ratio_is_central_binomial(self):
        for n in range(60):
            self.assertEqual(c.fock_origin_ratio(n), Fraction(comb(2 * n, n), 4**n))

    def test_wallis_enclosure_contains_pi(self):
        lo_pi, hi_pi = c.pi_enclosure()
        self.assertLess(hi_pi - lo_pi, Fraction(1, 10**50))
        for n in (1, 7, 300):
            lo, hi = c.wallis_enclosure(n)
            self.assertTrue(lo < lo_pi and hi_pi < hi)
            self.assertLess(hi - lo, Fraction(4, 2 * n))

    def test_squeeze_energy(self):
        for b in (Fraction(2), Fraction(16)):
            for n in range(8):
                self.assertEqual(c.squeeze_energy(b, n), c.squeeze_number(b, n) + Fraction(1, 2))
                self.assertEqual(b ** (2 * n), 4 * c.squeeze_energy(b, n) - b ** (-2 * n))

    def test_theta_identity_float(self):
        for sigma in (0.3, 0.9):
            for x in (0.1, 0.6):
                self.assertAlmostEqual(c.wrapped_density_images(x, 0.2, sigma), c.wrapped_density_fourier(x, 0.2, sigma), places=10)

    def test_vacuum_forgets_its_centre_float(self):
        sigma = 2**-0.5
        grid = [(i + 0.5) / 2000 for i in range(2000)]
        tv = sum(abs(c.wrapped_density_fourier(x, pi, sigma) - c.wrapped_density_fourier(x, 22 / 7, sigma)) for x in grid) / 4000
        self.assertLess(tv, 2 * exp(-pi**2))


if __name__ == "__main__":
    unittest.main()
