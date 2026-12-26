"""Holdouts and mutations for the explicit descent certificate (LK-08..LK-10)."""
from math import log
from pathlib import Path
import importlib.util
import json
import unittest

P = Path(__file__).resolve().parents[1] / "research/2026-12-25/principia_scalae"
S = importlib.util.spec_from_file_location("principia_scalae_descent", P / "descent.py")
D = importlib.util.module_from_spec(S)
S.loader.exec_module(D)


class Descent(unittest.TestCase):
    def test_receipt(self):
        self.assertEqual(json.loads(json.dumps(D.receipt())),
                         json.loads((P / "DESCENT_RESULTS.json").read_text()))

    def test_every_feasible_triple_is_a_valid_bound(self):
        # not only the optimum: every (g, H, r) accepted by (C_r) must dominate the true maximum
        cases = [(3, 16, 1, 16, 8), (5, 16, 1, 12, 6), (3, 10, 2, 16, 8), (7, 8, 1, 10, 5)]
        nontrivial = 0
        for p, b, c, e, x in cases:
            actual = max(D.max_prefix_ratio(a, b, p ** e, p ** x) for a in (1, p + 1, 2))
            for r in range(0, 4):
                for g in range(0, x + 1):
                    for H in range(2, 60):
                        bd = D.bound_for(p, c, e, x, g, H, r)
                        if bd is None:
                            break
                        self.assertLessEqual(actual, bd)
                        nontrivial += bd < 1
        self.assertGreater(nontrivial, 10)

    def test_shorter_windows_keep_the_bound(self):
        # the bound is relative to X, for every prefix L <= X; a non-power X is allowed
        p, b, c, e = 3, 16, 1, 20
        X = 50000
        x = log(X) / log(p)
        bd, par = D.certificate_scan(p, c, e, x)
        self.assertIsNotNone(par)
        self.assertLess(bd, 1)
        self.assertLessEqual(D.max_prefix_ratio(1, b, p ** e, X), bd)

    def test_depth_one_hypothesis(self):
        # (C_1) promises every one-step correlation is at most X/H
        for (p, b, c, e, x, g, H) in ((3, 16, 1, 16, 8, 6, 3), (5, 16, 1, 12, 6, 4, 4)):
            self.assertIsNotNone(D.bound_for(p, c, e, x, g, H, 1))
            self.assertLessEqual(D.depth_one_ratio(1, b, p, e, p ** x, g, H), 1 / H)

    def test_mutation_wrong_valuation_is_caught(self):
        # c must be v_p(b-1): with b = 10, p = 3 the true c is 2, and c = 1 misstates the order
        self.assertEqual(D.vp(10 - 1, 3), 2)
        t, y = 1, 10 % 3 ** 6
        while y != 1:
            y, t = y * 10 % 3 ** 6, t + 1
        self.assertEqual(t, 3 ** 4)
        self.assertNotEqual(t, 3 ** 5)

    def test_hypothesis_c_is_checked(self):
        # no certificate when the reduced modulus would drop below p^c, or when X is too short
        self.assertIsNone(D.bound_for(3, 1, 10, 8, 6, 3, 2))
        self.assertIsNone(D.bound_for(3, 1, 40, 4, 2, 3, 1))
        self.assertIsNone(D.bound_for(3, 1, 16, 8, 6, 1, 1))

    def test_lk09_analytic_choice_always_satisfies_c(self):
        # the proof's explicit (k, g, r) must pass (C_r) for every j and every harmonic defect v
        seen = 0
        for j in list(range(3, 1500)) + [10 ** 4, 10 ** 5, 10 ** 6]:
            for v in (0, 1, 2, 5):
                out = D.lk09_analytic(j, v)        # asserts internally
                if out is not None:
                    seen += 1
        self.assertGreater(seen, 5000)

    def test_lk09_schedule_is_unbounded_and_slow(self):
        self.assertEqual([D.order_schedule(j) for j in (1, 3, 4, 15, 16, 63, 64)], [1, 1, 2, 2, 3, 3, 4])
        for j in (10 ** 3, 10 ** 6, 10 ** 12):
            m = D.order_schedule(j)
            self.assertLess(m * 2 ** m, j)
        self.assertGreater(D.order_schedule(10 ** 12), D.order_schedule(10 ** 3))

    def test_lk09_bounds_decrease(self):
        rows = D.lk09_rows()
        vals = [r["log10_searched_bound"] for r in rows]
        self.assertEqual(vals, sorted(vals, reverse=True))
        self.assertLess(vals[-1], -100)
        self.assertEqual(rows[-1]["m_j"], 10)

    def test_lk10_shares(self):
        rows = D.lk10_breadth()
        for r in rows:
            self.assertLess(r["powerful_share"], r["sqrt_bound_share"])
            self.assertLess(r["long_lag_share"], 0.5)
        self.assertGreater(rows[0]["powerful_share"], rows[-1]["powerful_share"])
        self.assertGreater(rows[0]["short_lag_share"], rows[-1]["short_lag_share"])


if __name__ == "__main__":
    unittest.main()
