"""Exact finite diagrams and hostile models for AS-5."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from unittest import TestCase

from observational_succ.marked_affine import Affine23
from observational_succ.spectral_window import (
    SpectralWindow, chart_threshold, exceptional_count_bound,
)


def _chart(r):
    m = chart_threshold(r) + 1
    while gcd(m, 6) != 1:
        m += 1
    return SpectralWindow(r, m)


class SpectralWindowTests(TestCase):
    def test_slope_pairs_on_entire_box(self):
        for r in (1, 2, 7):
            chart = _chart(r)
            q = 6**(4*r)
            b = 2*r*q
            m = chart.modulus
            anchor = chart.anchor*6**(2*r) % m
            slopes = [2**i * 3**j for i, j in product(range(4*r+1), repeat=2)]
            self.assertEqual(len(set(slopes)), len(slopes))
            # For all pairs the distance from zero exceeds even the worst
            # possible translation discrepancy on these two grids.
            for a in slopes:
                for c in slopes:
                    if a != c:
                        delta = (a-c)*anchor % m
                        self.assertGreater(min(delta, m-delta), b*(a+c))
            self.assertLess(exceptional_count_bound(r), m)

    def test_local_action_and_boundary_support(self):
        for r in (1, 3):
            box = _chart(r)
            m = box.modulus
            move = Affine23(C=1)
            for i, j, sign in product((-r, r), (-r, r), (-1, 1)):
                k = sign*r*36**r
                g = Affine23(j, -i, Q(k, 6**r)*Q(2)**(-i))
                x = box.address(g)
                self.assertEqual((2**(i+r)*3**(j+r)*x + k - 6**r*box.anchor) % m, 0)
                # (g h)^(-1) x = h^(-1) (g^(-1) x). Check both orientations.
                for h in (move, Affine23(V=-1), Affine23(n=1)):
                    for step in (h, h.inverse()):
                        current, y = g, x
                        for _ in range(r):
                            current = step.then(current)
                            t = step.inverse().affine
                            z = t.slope*y + t.offset
                            y = z.numerator * pow(z.denominator, -1, m) % m
                            self.assertEqual(box.address(current), y)
            self.assertEqual(box.error_cap(Q(1, 2)), Q(1, r))

    def test_tent_and_obstruction(self):
        for t in (1, 2, 3, 6, 36, 2592):
            values = [max(0, t-abs(x)) for x in range(-t, t+1)]
            diff = sum((a-b)**2 for a, b in zip(values, values[1:]))
            self.assertEqual(Q(diff, sum(a*a for a in values)), Q(6, 2*t*t+1))
        # A translation invisible in the bank with a short signed group word.
        for m in (5, 143, 5**13, _chart(3).modulus):
            move, dilate = Affine23(C=1), Affine23(V=-1)
            result = Affine23()
            for digit in bin(m)[2:]:
                result = dilate.inverse().then(result).then(dilate)
                if digit == "1":
                    result = result.then(move)
            self.assertEqual(result, Affine23(C=m))
            self.assertEqual(result.affine.offset % m, 0)
            self.assertNotEqual(result.affine.offset, 0)

    def test_prime_power_quadrature(self):
        # Twice the Fourier integral, using character orthogonality.
        for p in (5, 7, 17, 1297):
            q, b = 6**4, 2*6**4
            m, scale = p, 1
            while m <= 4*b + q:
                m *= p
            for delta in range(1, q+1):
                scale = max(scale, gcd(delta, m))
            c = (2*b//scale + 1)*scale
            self.assertTrue(all(c % gcd(d, m) == 0 for d in range(1, q+1)))

            def integral(j, shift):
                return 2*(j % m == 0) - ((j-shift) % m == 0) - ((j+shift) % m == 0)

            for j in range(-2*b, 2*b+1):
                self.assertEqual(integral(j, c), 2*int(j == 0))
            self.assertEqual(integral(2*b, 2*b), -1)

    def test_reject_wrong_ring_or_box(self):
        for args in ((0, 7), (True, 13), (1, 5), (1, 6**22)):
            with self.assertRaises(ValueError):
                SpectralWindow(*args)
        for g in (Affine23(n=3), Affine23(C=Q(1, 8)), Affine23(C=10000)):
            with self.assertRaises(ValueError):
                _chart(1).address(g)
        with self.assertRaises(ValueError):
            _chart(1).error_cap(-1)
