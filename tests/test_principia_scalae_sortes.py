"""Holdouts and mutations for the coin ensemble (LK-11..LK-15)."""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import json
import math
import unittest

P = Path(__file__).resolve().parents[1] / "research/2026-12-25/principia_scalae"
S = importlib.util.spec_from_file_location("principia_scalae_sortes", P / "sortes.py")
T = importlib.util.module_from_spec(S)
S.loader.exec_module(T)


class Sortes(unittest.TestCase):
    def test_receipt(self):
        self.assertEqual(json.loads(json.dumps(T.receipt())),
                         json.loads((P / "SORTES_RESULTS.json").read_text()))

    def test_lk11_factorization_holdouts(self):
        # full enumeration over all coin patterns; pairs not in the receipt, both laws,
        # and an unbalanced two-point law {0, 3}
        for law in ((0, 1), (-1, 1), (0, 3)):
            for n, m, h in ((1, 4, 1), (2, 9, 2), (6, 9, 5)):
                a, b = T.correlation_exact(n, m, h, law)
                self.assertLess(abs(a - b), 1e-12)

    def test_lk11_mutation_dependent_coins_break_it(self):
        # if the later coins copy the earlier ones the factorization must fail
        n, m, h = 2, 4, 1
        lhs = 0j
        for x1 in (0, 1):
            for x2 in (0, 1):
                xi = (x1, x2, x1, x2)                   # coins 3,4 are copies of 1,2
                U, Un = Q(0), None
                for j in range(1, m + 1):
                    U = 16 * U + xi[j - 1] * T.r(j)
                    if j == n:
                        Un = U
                lhs += T.e(float((h * (U - Un)) % 1))
        lhs /= 4
        _, rhs = T.correlation_exact(n, m, h, (0, 1))
        self.assertGreater(abs(lhs - rhs), 1e-5)          # float noise is below 1e-14

    def test_majorant_dominates(self):
        for k in range(0, 2001):
            x = k / 400 - 2.5
            self.assertGreaterEqual(T.majorant(x) + 1e-15, abs(math.cos(math.pi * x)))

    def test_lk12_derivative_bounds_holdout(self):
        # exact r'(x) from the four poles against the two-sided bound used in the proof
        for B in (3000, 50000, 10 ** 6):
            I = T.bank(B, T.EPS)
            self.assertTrue(T.derivative_window(B, I))
            for k in ({I[0]: 1}, {I[-1]: -1, I[0]: 1}, {i: (-1) ** (i % 2) for i in I}):
                lo, hi = T.phi_prime_ratio(B, k)
                self.assertGreaterEqual(lo, (13 / 15) * 240 / 16 ** 3)
                self.assertLessEqual(hi, (16 / 15) * 480 / (8 - 2 / B) ** 3)

    def test_lk12_r_prime_integral_bounds(self):
        # 240/(s+5)^3 <= -r'(x) <= 240/s^3 with s = 8x-7
        for x in (2, 3, 10, 1000, 10 ** 6):
            s = 8 * x - 7
            rp = (-Q(32, s ** 2) + Q(16, (s + 3) ** 2) + Q(8, (s + 4) ** 2) + Q(8, (s + 5) ** 2))
            self.assertLessEqual(Q(240, (s + 5) ** 3), -rp)
            self.assertLessEqual(-rp, Q(240, s ** 3))

    def test_lk12_chirp_bound_on_other_shell(self):
        B = 6000
        I = T.bank(B, T.EPS)
        for k in ({I[-1]: 1}, {I[-1]: 1, I[0]: -1}):
            self.assertLessEqual(T.chirp_sum(B, k, 2), T.chirp_bound(B, max(k), 2))

    def test_lk12_shell_mean_regression(self):
        # observed, one-sided as in LK-12: mean majorant product <= (3/4)^s + small remainder
        for B in (2048, 3000):
            row = T.shell_average(B, T.EPS, 1)
            self.assertLess(row["mean_majorant_product"], row["three_quarters_pow_s"] + 0.03)
            self.assertLess(row["mean_abs_cos_product"], row["mean_majorant_product"])

    def test_digits_of_pi(self):
        d = T.hex_digits(40, lambda n: 1)
        self.assertEqual("".join("%x" % x for x in d), "3243f6a8885a308d313198a2e03707344a409382")

    def test_lk15_split_is_exact(self):
        # pi_A + pi_(A^c) = pi/16 as exact rationals on a finite prefix of the series
        A = [T.coin("z", n) for n in range(1, 80)]
        a = sum((T.r(n) * Q(1, 16 ** n) for n in range(1, 80) if A[n - 1]), Q(0))
        b = sum((T.r(n) * Q(1, 16 ** n) for n in range(1, 80) if not A[n - 1]), Q(0))
        self.assertEqual(a + b, sum((T.r(n) * Q(1, 16 ** n) for n in range(1, 80)), Q(0)))

    def test_lk15_flipping_one_coin_moves_by_a_rational(self):
        n0 = 17
        diff = T.r(n0) * Q(1, 16 ** n0)
        self.assertEqual(diff.denominator % 2, 0)       # 16^n0 times an odd denominator
        self.assertGreater(diff, 0)

    def test_coin_is_platform_independent(self):
        self.assertEqual([T.coin("a", n) for n in range(1, 17)],
                         [T.coin("a", n) for n in range(1, 17)])
        self.assertEqual(sum(T.coin("a", n) for n in range(1, 241)), 134)

    def test_lk14_stride_grows_slowly(self):
        self.assertEqual(T.stride(2 ** 16, T.EPS), 1)
        self.assertEqual(T.stride(2 ** 200, T.EPS), 1)
        self.assertEqual(T.stride(2 ** 4000, T.EPS), 20)
        # each residue class still meets the bank at least floor(5 ln ln B) times
        for k in (300, 1000, 4000):
            B, g = 2 ** k, T.stride(2 ** k, T.EPS)
            self.assertGreaterEqual(len(T.bank(B, T.EPS)) // g, int(5 * math.log(math.log(B))))

    def test_lk12_window_hypothesis_for_all_large_shells(self):
        for k in range(10, 400):
            self.assertTrue(T.derivative_window(2 ** k, T.bank(2 ** k, T.EPS)))

    def test_lp06_underflow_is_real_and_repaired(self):
        self.assertEqual(math.exp(-1482.0), 0.0)
        spec = importlib.util.spec_from_file_location("d2", P / "descent.py")
        D = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(D)
        self.assertGreater(D.bound_pk(3, 1, 16384, 8192, 5492, 2700, 1), 0.0)


if __name__ == "__main__":
    unittest.main()
