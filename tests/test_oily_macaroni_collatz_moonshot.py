"""OPERATION OILY-MACARONI (Collatz moonshot) — focused exact regression tests.

Stdlib only.  These replay finite instances of the packet's theorems and
re-verify the committed exact certificates' arithmetic; they do not, and
cannot, test the universal statements (see the packet manuscripts).
"""
import importlib.util
import json
import os
import random
import unittest
from fractions import Fraction

_PKT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "research", "2026-12-11", "oily_macaroni_collatz_moonshot")
_spec = importlib.util.spec_from_file_location("om_core_oily_macaroni", os.path.join(_PKT, "om_core.py"))
c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(c)


class TestCriticality(unittest.TestCase):
    """OM-B3: 3x+1 is the first-moment-critical member of the zx+1 family."""

    def test_affine_identity_and_partition_function(self):
        for z in (1, 3, 5):
            for m in range(0, 8):
                total = 0
                for r in range(1 << m):
                    w = c.parity_word(r, m, z)
                    s = sum(w)
                    self.assertEqual((1 << m) * c.orbit(r, m, z)[-1], z**s * r + c.P_word(w, z))
                    total += z**s
                self.assertEqual(total, (1 + z) ** m)

    def test_pair_sum_conservation_only_for_three(self):
        for k in range(-50, 51):
            self.assertEqual(c.T(2 * k - 1) + c.T(2 * k), 4 * k - 1)
            self.assertEqual(c.T(2 * k - 1, 5) + c.T(2 * k, 5) - (4 * k - 1), 2 * k - 1)

    def test_block_sum_rule(self):
        for m in range(1, 8):
            base = sum(c.orbit(r, m)[-1] for r in range(1 << m))
            for t in (1, 2, 7):
                self.assertEqual(sum(c.orbit(r + (t << m), m)[-1] for r in range(1 << m)), base + 4**m * t)


class TestSelectedOrbit(unittest.TestCase):
    """OM-S1/S2/S3/S5."""

    def test_lce_is_two_adic_valuation_with_exact_transport(self):
        rng = random.Random(11)
        for z in (3, 5):
            for _ in range(400):
                x = rng.randrange(-10**8, 10**8)
                y = x + (rng.randrange(1, 10**5) << rng.randrange(0, 30))
                L = c.lce(x, y, 100, z)
                self.assertEqual(L, c.v2(x - y))
                ox, oy = c.orbit(x, L, z), c.orbit(y, L, z)
                s = sum(v & 1 for v in ox[:L])
                self.assertEqual((ox[L] - oy[L]) << L, z**s * (x - y))

    def test_early_windows_are_distinct(self):
        for x in (27, 703, 837799, 2**61 - 1):
            tau = len(c.path_to_root(x))
            for n in (8, 20, 64):
                cnt, good = c.early_distinct_windows(x, n, tau + 2)
                self.assertTrue(good)
                self.assertGreaterEqual(cnt, 1)

    def test_shadowing_bound_and_sharpness(self):
        for n in range(1, 25):
            self.assertEqual(c.orbit(1 + 4**n * 3, 2 * n)[-1], 1 + 3**n * 3)
            x = 8**n - 5
            self.assertEqual(c.parity_word(x, 3 * n), (1, 1, 0) * n)
            self.assertNotEqual(c.parity_word(x, 3 * n + 3), (1, 1, 0) * (n + 1))
        w = (1, 1, 0)
        for x in range(1, 3000):
            for r in (1, 2, 3):
                if c.parity_word(x, 3 * r) == w * r:
                    e = (8 - 9) * x - c.P_word(w, 3)
                    self.assertEqual(e % (1 << (3 * r)), 0)
                    self.assertGreaterEqual(abs(e), 1 << (3 * r))

    def test_finite_place_rails(self):
        for M in (1, 6, 96, 1001):
            e = c.v2(M)
            K = 12
            x = (1 << (K + e)) * (M >> e) * 3 - 1
            orb = c.orbit(x, K)
            for j in range(1, K + 1):
                self.assertEqual(orb[j] % M, (-1) % M)
                self.assertGreater(orb[j], orb[j - 1])


class TestGreen(unittest.TestCase):
    """OM-G: variance-rail replay, stratified bound, closed form."""

    def test_variance_rail_and_levels(self):
        for n in range(2, 20):
            V = (4**n - 1) // 3
            self.assertEqual(c.green(V, 2), 4 + Fraction(2, V) - Fraction(5, V * V))
        for s in range(1, 8):
            self.assertEqual(c.gamma_level(s, 2), Fraction(24, 5) * Fraction(9, 4) ** (s - 1) - Fraction(4, 5))

    def test_stratified_bound(self):
        for x in range(3, 1500):
            s = c.odd_step_count(x)
            if s == 0:
                self.assertLess(c.green(x, 2), Fraction(4, 3))
                continue
            cap = Fraction(1)
            for j in range(1, s + 1):
                cap *= Fraction(6 * j + 4, 6 * j + 3) ** 2
            self.assertLessEqual(c.green(x, 2), cap * c.gamma_level(s, 2))


class TestInverseTree(unittest.TestCase):
    """OM-T: exact certificates, OM-T2 replay, Hardy constants, committed receipts."""

    def test_small_level_certificates_verify_exactly(self):
        for k, p, q in ((2, 43, 100), (3, 3, 5), (4, 17, 25), (5, 73, 100)):
            U, facts = c.make_tree_certificate(k, p, q)
            self.assertGreaterEqual(facts["min_live_U"], 1)
            bad = list(U)
            live = next(r for r in range(len(bad)) if r % 3 and bad[r] > 2)
            bad[live] = 1 << 36                      # hostile mutation must be rejected
            bad[(2 * live) % 3**k] = 1
            with self.assertRaises(AssertionError):
                c.verify_tree_certificate(k, p, q, bad, 36, 25)

    def test_flux_theorem_against_brute_force(self):
        k, p, q = 5, 73, 100
        U, _ = c.make_tree_certificate(k, p, q)
        for y in (4, 5, 7, 10, 85, 341):
            for X in (y, 5 * y, 400 * y):
                tree, frontier = {y}, [y]
                while frontier:
                    nxt = []
                    for v in frontier:
                        for ch in [2 * v] + ([(2 * v - 1) // 3] if (v % 3 == 2 and v >= 5) else []):
                            if 3 <= ch <= X and ch not in tree:
                                tree.add(ch)
                                nxt.append(ch)
                    frontier = nxt
                cnt = sum(1 for v in tree if 2 * v > X)
                self.assertGreater(cnt**q * (1 << (36 * q)) * y**p, U[y % 3**k] ** q * X**p)

    def test_hardy_constants_positive(self):
        U, _ = c.make_tree_certificate(3, 1, 4)
        h, kappa, Delta, lam = c.hardy_constants(3, 1, 4, U, 36, 25)
        self.assertGreater(h, Fraction(8, 1000))
        self.assertLessEqual(kappa, 1)
        self.assertGreater(lam, 0)

    def test_committed_receipts_arithmetic(self):
        rec_dir = os.path.join(_PKT, "receipts")
        seen = 0
        for name in sorted(os.listdir(rec_dir)):
            if not name.startswith("inverse_tree_k"):
                continue
            with open(os.path.join(rec_dir, name)) as fh:
                d = json.load(fh)
            p, q = d["a"]
            self.assertTrue(d["verified_exact_int64"])
            self.assertEqual(d["W2"], c.dyadic_lower_power(1, 2, p, q, d["B"]))
            self.assertEqual(d["W3"], c.dyadic_lower_power(3, 2, p, q, d["B"]))
            self.assertLessEqual(d["S"] + d["B"] + 1, 62)
            self.assertGreaterEqual(d["min_live_U"], 1)
            self.assertGreater(d["min_slack_units_2^-(S+B)"], 0)
            self.assertEqual(d["classes"], 3 ** d["k"])
            seen += 1
        self.assertGreaterEqual(seen, 5)

    def test_committed_chain_covers_interval(self):
        with open(os.path.join(_PKT, "receipts", "inverse_tree_chain.json")) as fh:
            d = json.load(fh)
        cover = 0
        for nd in d["nodes"]:
            p, q = nd["a0"]
            W2 = c.dyadic_lower_power(1, 2, p, q, d["B"])
            W3 = c.dyadic_lower_power(3, 2, p, q, d["B"])
            Plo, Phi, den = nd["interval"]
            self.assertEqual((Plo, Phi), c.validity_interval(W2, W3, d["B"], nd["R1"][0], nd["R1"][1], den))
            self.assertLessEqual(Plo, cover)
            self.assertGreater(Phi, cover)
            self.assertGreater(Fraction(*nd["R_total"]), Fraction(*nd["R1"]))
            cover = Phi
        self.assertGreaterEqual(Fraction(cover, 2000), Fraction(21, 25))
        # regenerate and re-verify the first node end to end with the stdlib path
        nd = d["nodes"][0]
        p, q = nd["a0"]
        u, _, _ = c.tree_power_iteration(nd["k"], p / q)
        U = c.quantize(u, d["S"])
        self.assertTrue(c.verify_tree_certificate_margin(nd["k"], p, q, U, d["S"], d["B"], *nd["R_total"]))


class TestControls(unittest.TestCase):
    """Hostile controls: the structures survive where the conjecture analogue fails."""

    def test_five_x_plus_one_cycles_and_certificate(self):
        for cyc in ([1, 3, 8, 4, 2], [13, 33, 83, 208, 104, 52, 26], [17, 43, 108, 54, 27, 68, 34]):
            for i, v in enumerate(cyc):
                self.assertEqual(c.T(v, 5), cyc[(i + 1) % len(cyc)])
        U, facts = c.make_tree_certificate(2, 1, 4, z=5)
        self.assertGreaterEqual(facts["min_live_U"], 1)

    def test_negative_cycles(self):
        for cyc in ([-1], [-5, -7, -10], [-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34]):
            for i, v in enumerate(cyc):
                self.assertEqual(c.T(v), cyc[(i + 1) % len(cyc)])


if __name__ == "__main__":
    unittest.main()
