"""PRINCIPIA PORTARUM — focused exact regression tests (stdlib only)."""
import importlib.util
import os
import random
import unittest
from fractions import Fraction
from math import gcd

_PKT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "research", "2026-12-11", "principia_portarum")
_spec = importlib.util.spec_from_file_location("portarum_core_pkt", os.path.join(_PKT, "portarum_core.py"))
c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(c)


class TestMirrorAndRails(unittest.TestCase):
    def test_mirror_law_on_mixtures(self):
        rng = random.Random(1)
        for prog in (c.ADDER, c.DOUBLER, c.PARITY, c.TRIANGLE):
            basis = [(rng.choice(list(prog)), rng.randrange(6), rng.randrange(6)) for _ in range(4)]
            coeff = [Fraction(rng.randrange(1, 5), 3) for _ in basis]
            psi = {}
            for st, cf in zip(basis, coeff):
                psi[st] = psi.get(st, 0) + cf
            states = list(basis)
            for _ in range(20):
                states = [c.step(prog, st)[0] for st in states]
                psi = c.mirror_step(prog, psi)
                direct = {}
                for st, cf in zip(states, coeff):
                    direct[st] = direct.get(st, 0) + cf
                self.assertEqual(psi, direct)

    def test_rails_are_unilateral_shifts(self):
        for b in (2, 10, 16):
            for h in range(1, 300):
                r, k = c.rail_coordinates(h, b)
                self.assertEqual(r * b**k, h)
                self.assertEqual(c.rail_coordinates(c.koopman(h, b), b), (r, k + 1))
                self.assertEqual(c.koopman_adjoint(h, b) is None, k == 0)


class TestUniversalityIsNeutral(unittest.TestCase):
    def test_same_machine_opposite_tapes(self):
        self.assertEqual(set(c.run(c.RING, (0, 0, 0), 500)[1]), {0})
        tape = c.run(c.TRIANGLE, (0, 0, 0), 20000)[1]
        ones = [i for i, v in enumerate(tape) if v]
        self.assertTrue(all(ones[i + 1] - ones[i] == i + 2 for i in range(len(ones) - 1)))


class TestFiniteApertureBlindness(unittest.TestCase):
    def test_de_bruijn_blind_below_order(self):
        for b, n in ((2, 5), (3, 3), (4, 3)):
            seq = c.de_bruijn(b, n)
            for L in range(n):
                self.assertEqual(c.best_window_success(seq, L), Fraction(1, b))
            self.assertEqual(c.best_window_success(seq, n), 1)

    def test_false_friend_is_beaten_at_aperture_two(self):
        tape = []
        for a in range(3):
            for d_ in range(3):
                tape += [a, d_, (-a - d_) % 3]
        self.assertEqual(c.best_window_success(tape, 2), Fraction(17, 27))


class TestBBPRails(unittest.TestCase):
    def test_bbp_closed_rails_reproduce_pi(self):
        hexd = c.pi_hex_digits(60)
        self.assertEqual("".join("%x" % v for v in hexd[:12]), "243f6a8885a3")
        for n in (0, 1, 2, 17, 40):
            f = c.bbp_fraction(n)
            d = []
            for _ in range(8):
                f *= 16
                d.append(int(f))
                f -= int(f)
            self.assertEqual(d, hexd[n : n + 8])
        for k in range(20):
            self.assertEqual(c.bbp_term(k), Fraction(120 * k * k + 151 * k + 47,
                                                     512 * k**4 + 1024 * k**3 + 712 * k * k + 194 * k + 15))

    def test_decoupling_iff_coprime_orders(self):
        for mods in ((9, 13), (7, 31), (5, 17), (3, 5, 7), (11, 13, 17), (21, 25)):
            orders = [c.mult_order(16, q) for q in mods]
            L = 1
            for o in orders:
                L = L * o // gcd(L, o)
            prod = 1
            for o in orders:
                prod *= o
            self.assertEqual(c.joint_orbit_size(16, mods), L)
            self.assertEqual(L == prod, all(gcd(a, bq) == 1 for i, a in enumerate(orders) for bq in orders[:i]))

    def test_superposed_rails_discrepancy(self):
        self.assertEqual(c.rail_superposition_discrepancy(2), (30, Fraction(66932, 765765)))
        P, D = c.rail_superposition_discrepancy(5)
        self.assertEqual(P, 6930)
        self.assertLess(D * D * P, 1)


if __name__ == "__main__":
    unittest.main()
