"""Holdouts, mutations and receipt replay for PRINCIPIA SCALAE (LK-01..LK-07)."""
from fractions import Fraction as Q
from math import gcd, log, sqrt
from pathlib import Path
import importlib.util
import json
import unittest

P = Path(__file__).resolve().parents[1] / "research/2026-12-25/principia_scalae"
S = importlib.util.spec_from_file_location("principia_scalae_probe", P / "probe.py")
L = importlib.util.module_from_spec(S)
S.loader.exec_module(L)


class Ladder(unittest.TestCase):
    def test_receipt(self):
        self.assertEqual(json.loads(json.dumps(L.receipt())),
                         json.loads((P / "RESULTS.json").read_text()))

    def test_order_against_brute_force(self):
        for b in (2, 3, 7, 16):
            for m in range(1, 200):
                if gcd(b, m) != 1:
                    continue
                t, x = 1, b % m
                while m > 1 and x != 1:
                    x, t = x * b % m, t + 1
                self.assertEqual(L.order(b, m), t)

    def test_lk01_holdout_bases(self):
        r = L.lk01_exhaustive(bases=(3, 7), max_mod=50)
        self.assertLessEqual(r["max_complete_over_sqrt_m"], 1.000001)
        self.assertLessEqual(r["max_incomplete_over_bound"], 1.0)

    def test_lk01_unit_hypothesis_is_needed(self):
        # a = 19 is not a unit modulo 57: the complete sum has modulus 9 > sqrt(57).
        tau = L.order(2, 57)
        self.assertEqual(tau, 18)
        self.assertGreater(abs(L.orbit_sum(19, 2, 57, tau)), sqrt(57) + 1)
        # after reduction to modulus 3 the stated bound holds again
        self.assertLessEqual(abs(L.orbit_sum(1, 2, 3, tau)),
                             L.korobov_bound(3, L.order(2, 3), tau) + 1e-9)

    def test_lk01_reduced_order_inequality(self):
        # tau(D/g) >= tau(D)/g for g | D: the step that makes fixed h harmless in LK-03
        for b in (2, 16):
            for D in range(1, 400):
                if gcd(b, D) != 1:
                    continue
                for g in (d for d in range(1, D + 1) if D % d == 0):
                    self.assertGreaterEqual(L.order(b, D // g) * g, L.order(b, D))

    def test_lk02_block_decomposition_other_source(self):
        # a non-tower bank: denominators 7, 11, 13 at irregular ticks, signed numerators
        src = L.KickSource(16, [(3, Q(-2, 7)), (10, Q(5, 11)), (31, Q(1, 13)), (90, Q(3, 7))])
        alpha = sum((c * Q(1, 16 ** n) for n, c in src.kicks), Q(0))
        for n in range(3, 90):
            self.assertEqual((src.rational_phase(n) + src.tail(n)) % 1, (alpha * 16 ** n) % 1)
        self.assertEqual([D for _, _, D in src.states], [7, 77, 1001, 1001])

    def test_lk03_bound_on_non_tower_bank(self):
        src = L.KickSource(2, [(2, Q(1, 3)), (9, Q(1, 5)), (40, Q(1, 7)), (300, Q(1, 11))])
        for h in (1, 2, 3, 5, 6, 35):
            s, bd = src.weyl_block_sums(h, 1500)
            self.assertLessEqual(abs(s), bd + 1e-7)

    def test_lk03_two_towers_order(self):
        for i in range(1, 5):
            for j in range(1, 6):
                D = 9 ** i * 5 ** j
                self.assertEqual(L.order(16, D) * 15, D)

    def test_lk04_three_adic_binomial_expansion(self):
        # 16^t = sum_j C(t,j) 15^j: the polynomial form used in the S2 pointer
        from math import comb
        for t in range(0, 60):
            self.assertEqual(pow(16, t, 3 ** 8), sum(comb(t, j) * 15 ** j for j in range(t + 1)) % 3 ** 8)

    def test_lk04_ternary_orders_and_exact_laps(self):
        for k in range(1, 9):
            D = 9 ** k
            self.assertEqual(L.order(16, D), 3 ** (2 * k - 1))
            self.assertEqual((9 ** (k + 1) - 9 ** k) // 8, D)   # block length = three laps
        # orbit of 16 modulo 81 is exactly the coset 1 + 3Z
        self.assertEqual(sorted({pow(16, t, 81) for t in range(27)}),
                         [x for x in range(81) if x % 3 == 1])

    def test_lk04_resonant_harmonic_does_not_vanish(self):
        # h = 3^(2k-1) is the first harmonic a full lap cannot kill
        self.assertAlmostEqual(abs(L.orbit_sum(27, 16, 81, 27)), 27.0, places=6)
        self.assertLess(abs(L.orbit_sum(9, 16, 81, 27)), 1e-6)

    def test_lk04_mutation_wrong_kick_time(self):
        good = L.ternary_lane(3)
        bad = L.KickSource(16, [(n + (1 if i == 1 else 0), c) for i, (n, c) in enumerate(good.kicks)])
        self.assertNotEqual(good.states, bad.states)

    def test_lk05_four_lane_tower_breaks(self):
        rows = L.lk05_four_lane(3)["rows"]
        self.assertTrue(all(r["sqrtD_over_tau"] > 1 for r in rows))
        self.assertTrue(all(r["gap_to_next"] < r["sqrtD_times_2_plus_logD"] for r in rows))
        self.assertEqual(rows[0]["D_k"], "819")

    def test_lk06_unit_gap_bound_is_vacuous(self):
        # with one tick per block the LK-01 bound is at least 2 sqrt(m) >= 2 > 1 = trivial bound
        for m in (1, 3, 9, 819):
            self.assertGreaterEqual(L.korobov_bound(m, L.order(16, m), 1), 2.0)
        U = Q(0)
        for n in range(1, 61):
            U = 16 * U + L.r_bbp(n)
        self.assertEqual(U.denominator % 2, 1)
        self.assertGreater(log(U.denominator) / 60, 5.0)

    def test_lk07_force_only_is_seed_blind(self):
        self.assertTrue(L.lk07_force_only(120)["innovation_identical_for_all_seeds"])


if __name__ == "__main__":
    unittest.main()
