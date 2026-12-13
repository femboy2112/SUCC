"""PRINCIPIA ANULI — focused exact regression tests (stdlib only)."""
import importlib.util
import os
import unittest
from fractions import Fraction

_PKT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "research", "2026-12-11", "principia_anuli")
_spec = importlib.util.spec_from_file_location("anuli_core_pkt", os.path.join(_PKT, "anuli_core.py"))
c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(c)

A_EXACT = [1, 2, 2, 6, 6, 14, 18, 34, 34, 30, 14, 38, 42, 114, 178, 282, 362]


class TestTreeCoherence(unittest.TestCase):
    """AN-03 / AN-04."""

    @classmethod
    def setUpClass(cls):
        cls.Y = c.portrait_tables(16)

    def test_exact_bias_sums(self):
        self.assertEqual([c.bias_sum(y) for y in self.Y], A_EXACT)

    def test_diagonal_covariance_and_budget(self):
        n = 9
        N = 1 << n
        alpha = [c.journal(x, n) for x in range(N)]
        self.assertEqual(sorted(alpha), list(range(N)))
        for i in range(n):
            for j in range(n):
                n11 = sum(1 for x in range(N) if (x >> i) & 1 and (alpha[x] >> j) & 1)
                if i != j:
                    self.assertEqual(4 * n11, N)
                else:
                    self.assertEqual((4 * n11 - N) << j, N * A_EXACT[j])
        for sgn in (1, -1):
            vals = [x + sgn * alpha[x] for x in range(N)]
            var = Fraction(sum(v * v for v in vals), N) - Fraction(sum(vals), N) ** 2
            self.assertEqual(var, sum(Fraction(4**j + sgn * (1 << j) * A_EXACT[j], 2) for j in range(n)))
        self.assertTrue(all((x - alpha[x]) % 4 == 0 for x in range(N)))

    def test_ternary_recursion(self):
        for j in range(10):
            e = (2 - (1 << j)) % 3
            self.assertEqual(c.bias_sum(self.Y[j + 1]), 2 * (c.bias_sum(self.Y[j]) - c.class_sums(self.Y[j], 3)[e]))
            for i in range(3):
                self.assertEqual(c.class_sums(self.Y[j + 1], 3**i),
                                 c.ternary_recursion_rhs(c.class_sums(self.Y[j], 3**i), c.class_sums(self.Y[j], 3 ** (i + 1)), j, i))

    def test_sign_rule(self):
        for y in range(1, 120):
            for j in range(y.bit_length(), 11):
                p, m = y, -y
                for _ in range(j):
                    p, m = c.T(p), c.T(m)
                self.assertEqual(p & 1, self.Y[j][y] & 1)
                self.assertEqual(m & 1, 1 ^ (self.Y[j][(-y) % (1 << j)] & 1))


class TestMirror(unittest.TestCase):
    """AN-02 (iii): two bits survive the mirror exactly at even apertures."""

    def test_dichotomy(self):
        for d in (2, 3, 4, 5, 8, 9):
            self.assertEqual(len(c.common_weyl_elements(d)), 1 if d % 2 else 4)
            for a in range(d):
                for b in range(d):
                    tot = Fraction(0)
                    for cc in range(d):
                        for e in range(d):
                            terms = c.bell_overlap_terms(a, b, cc, e, d)
                            if d % 2:
                                self.assertEqual(len(terms), 1)
                                m2 = 1
                            else:
                                m2 = 4 if (terms and (terms[0] - terms[1]) % d == 0) else 0
                                self.assertEqual(m2 == 4, (a - cc) % 2 == 0 and (b + e) % 2 == 0)
                            tot += Fraction(m2, d * d)
                    self.assertEqual(tot, 1)


class TestHorizonAndNormality(unittest.TestCase):
    """AN-06 / AN-07."""

    def test_pi_digits_and_early_repeat(self):
        digs = c.pi_digits(3000)
        self.assertEqual("".join(map(str, digs[:20])), "14159265358979323846")
        self.assertEqual("".join("%x" % v for v in c.pi_digits(12, 16)), "243f6a8885a3")
        m, i, j = c.longest_early_repeat(digs)
        self.assertEqual(digs[i : i + m], digs[j : j + m])
        self.assertLess(m, 12)

    def test_dyadic_independence_controls(self):
        for b, L in ((2, 2), (3, 1), (4, 1)):
            self.assertEqual(c.block_product_defect(c.de_bruijn(b, 2 * L), L)[0], 0)
        self.assertGreater(c.block_product_defect([0, 1] * 16, 1)[0], 0)
        tape = []
        for a in range(3):
            for d_ in range(3):
                tape += [a, d_, (-a - d_) % 3]
        self.assertGreater(c.block_product_defect(tape, 2)[0], 0)

    def test_ring_shadow_is_rationed(self):
        for n in range(1, 16):
            x = 8**n - 5
            self.assertEqual(c.journal(x, 3 * n), c.journal(-5, 3 * n))
            self.assertNotEqual(c.journal(x, 3 * n + 3), c.journal(-5, 3 * n + 3))


if __name__ == "__main__":
    unittest.main()
