"""Independent exact controls for the lifted affine chronology."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod
from pathlib import Path
from runpy import run_path
import unittest

from observational_succ import cucc
from observational_succ.marked_affine import (
    Affine23, MarkedPath, Transport, converse, diagonal, odometer_split, substitute,
)
from observational_succ.tate_lattice_descent import RationalSChart, s_modulus_receipt

RESEARCH = Path(__file__).resolve().parents[1] / "research"
OILY = run_path(str(RESEARCH / "2026-12-11/oily_macaroni_collatz_moonshot/om_core.py"))
GANDALF = run_path(str(RESEARCH / "2026-12-13/principia_gandalf/verify_action.py"))


class MarkedAffineTests(unittest.TestCase):
    def test_signed_semidirect_law_and_native_oracle(self):
        x = RationalSChart((2, 3), Q(-7, 5), (Q(11, 4), Q(-2, 27)), "clock", 12)
        for w in product((-3, -1, 1, 2), repeat=3):
            g = Affine23.word(w)
            oracle = cucc.Affine(1, 0)
            for a in w:
                branch = cucc.branch(abs(a))
                oracle = (branch if a > 0 else branch.inverse()).after(oracle)
            self.assertEqual(g.affine, oracle)
            self.assertEqual(Affine23.word(converse(w)), g.inverse())
            self.assertEqual(prod(g.moduli), 1)
            self.assertEqual(s_modulus_receipt(oracle.slope, (2, 3))["local_haar_modulus"], 1)
            arrow = Transport(x, g)
            self.assertEqual(arrow.then(arrow.inverse()), Transport(x))
            self.assertEqual(arrow.inverse().then(arrow), Transport(arrow.end))
            a = Transport(x, Affine23.word(w[:1]))
            b = Transport(a.end, Affine23.word(w[1:2]))
            c = Transport(b.end, Affine23.word(w[2:]))
            self.assertEqual(a.then(b).then(c), arrow)
            self.assertEqual(a.then(b.then(c)), arrow)
            self.assertEqual(arrow.deck_shift, c.deck_shift + c.action.affine.slope *
                             (b.deck_shift + b.action.affine.slope * a.deck_shift))
            for h in (1, Q(-5, 6), Q(1, 36)):
                self.assertEqual(arrow.end.character_phase(h), x.character_phase(h*oracle.slope))
            self.assertTrue(arrow.end.equivalent(x.scale(oracle.slope)))

    def test_solenoid_pairing_alias_and_inverse_limit(self):
        for k in range(6):
            x = diagonal(Q(3, 11), "clock", 2)
            turn = x.character_phase(Q(1, 6**k))
            self.assertEqual(turn, Q(3*pow(6**k, -1, 11) % 11, 11))
            self.assertEqual(turn, (6*x.character_phase(Q(1, 6**(k+1)))) % 1)
            self.assertEqual(turn, x.diagonal_shift(Q(-41, 12)).character_phase(Q(1, 6**k)))
            y = RationalSChart((2, 3), 6**k, (0, 0), "clock", 2)
            self.assertEqual(y.character_phase(Q(1, 6**k)), 0)
            self.assertEqual(y.character_phase(Q(1, 6**(k+1))), Q(1, 6))

    def test_group_completion_kernel_detected_by_substitution(self):
        # D τ D^-1 τ^-2, written in chronological order.
        D, tau = (-2, 1), (-2, -1, 2, 1)
        relation = converse(tau)*2 + converse(D) + tau + D
        self.assertEqual(Affine23.word(relation), Affine23())
        self.assertEqual(Affine23.word(substitute(relation)), Affine23(0, 0, Q(1, 3)))
        p = MarkedPath(diagonal(1, "fixed", 3), relation)
        self.assertEqual(p.transport, Transport(p.start))
        self.assertNotEqual(p, MarkedPath(p.start))
        with self.assertRaises(ValueError):
            p.replay()

    def test_matching_requires_the_lift_and_the_right_mark(self):
        p = MarkedPath(diagonal(3, "seed", 4), (1,))
        y = diagonal(5, "seed", 4)
        self.assertTrue(p.matches((p.start, y)))
        self.assertFalse(p.matches((p.start, diagonal(5, "seed", 5))))
        q = MarkedPath(y, (4,))
        self.assertEqual(p.then(q).replay(), (p.start, y, diagonal(1, "seed", 4)))
        self.assertEqual(p.converse().transport, p.transport.inverse())
        self.assertEqual(p.then(p.converse()).labels, (1, -1))
        for t in (p.converse(), p.then(p.converse()), MarkedPath(p.start, substitute((1,))),
                  MarkedPath(diagonal(0, "seed", 4)), MarkedPath(diagonal(-1, "seed", 4)),
                  MarkedPath(RationalSChart((2, 3), 3, (3, 2), "seed", 4))):
            with self.assertRaises(ValueError):
                t.replay()
        z = diagonal(1, "seed", 4)
        self.assertTrue(y.equivalent(z))
        for other in (z, diagonal(5, "other", 4), diagonal(5, "seed", 5)):
            with self.assertRaises(ValueError):
                p.then(MarkedPath(other))
            with self.assertRaises(ValueError):
                p.transport.then(Transport(other))

    def test_pascal_convolution_all_cuts(self):
        for m in range(7):
            marks = {}
            for bits in product((0, 1), repeat=m):
                g = Affine23.parity(bits)
                self.assertEqual(g, Affine23(sum(bits), m, OILY["P_word"](bits, 3)))
                marks[g.n] = marks.get(g.n, 0) + 1
                for cut in range(m+1):
                    left, right = Affine23.parity(bits[:cut]), Affine23.parity(bits[cut:])
                    self.assertEqual(left.then(right), g)
                    self.assertEqual(g.C, 3**right.n * left.C + 2**cut * right.C)
            self.assertEqual(marks, {n: comb(m, n) for n in range(m+1)})

    def test_full_positive_codec_and_native_chronology(self):
        for n in range(5):
            for w in product((1, 2, 3), repeat=n):
                x = cucc.word_seed(w) + 5 * 2**(sum(w)+1)
                p = MarkedPath(diagonal(x, "seed", 3), w)
                g = p.transport.action
                bits = OILY["parity_word"](x, sum(w))
                self.assertEqual(bits, sum(((1,) + (0,)*(a-1) for a in w), ()))
                self.assertEqual(g, Affine23.parity(bits))
                self.assertEqual(p.replay()[-1], p.transport.end)
                self.assertEqual(p, MarkedPath.from_reports(*p.reports()))
                self.assertEqual(p.reports()[0][-1], 5)
                # Independent reconstruction of C from the binary and ternary addresses.
                (_, _, _, U, _), (_, _, _, W, _) = p.reports()
                self.assertEqual(g.C, (2*W+1)*2**g.V - (2*U+1)*3**n)
                h = Affine23.word(substitute(w))
                self.assertEqual(h.longitudes[0], g.longitudes[1])
                self.assertEqual((h.n, h.V), (g.V, g.V + g.n))
                self.assertEqual(89*g.n - 55*g.V, -(144*h.n - 89*h.V))
        x = Affine23.word((8, 16))
        y = Affine23.word((16, 8))
        self.assertEqual(x.longitudes, y.longitudes)
        self.assertEqual((x.C, y.C), (259, 65539))

    def test_impossible_joint_reports(self):
        a, b = MarkedPath(diagonal(3, "seed", 4), (1,)).reports()
        for bad in (("other", *b[1:]), (b[0], 3, *b[2:]), (*b[:3], 0, 0),
                    (*b[:4], 1), (*b[:2], 0, *b[3:]), (*b[:4], False)):
            with self.assertRaises(ValueError):
                MarkedPath.from_reports(a, bad)

    def test_odometer_gauge_and_oily_action(self):
        for m in (1, 2, 3, 6, 8, 9, 36):
            c = tuple(Q(i*i - 5*i, 6) for i in range(m))
            alpha, j = odometer_split(c)
            self.assertEqual(sum(j), 0)
            self.assertEqual(GANDALF["div"](j), tuple(v-alpha for v in c))
            self.assertEqual(odometer_split(c*6), (alpha, j*6))
            self.assertEqual(odometer_split(tuple(v+1 for v in c)), (alpha+1, j))
            if m > 1:
                d = GANDALF["dipole"](m, 1)
                zero, current = odometer_split(d)
                self.assertEqual(zero, 0)
                self.assertEqual(2*sum(x*x for x in current), Q(2*(m-1), m))
                self.assertEqual(current, GANDALF["current"](d))

    def test_normalizing_lifts_and_parity_involution(self):
        def swap(point):
            return point.diagonal_shift(1 if point.loc[0] % 2 == 0 else -1)

        points = tuple(diagonal(x, "lift", 0) for x in range(8))
        g = Affine23(2, 5, -3)
        for x in points:
            self.assertEqual(swap(swap(x)), x)
            self.assertTrue(x.equivalent(swap(x)))
            self.assertEqual(Transport(x.diagonal_shift(1), g).end,
                             Transport(x, g).end.diagonal_shift(g.affine.slope))
        y = tuple(swap(x).arch for x in points)
        self.assertEqual((y[1]-y[0], y[2]-y[1]), (-1, 3))

    def test_source_relative_denominator_cost(self):
        for x in (1, 3, 5, 27, 871):
            labels, _ = cucc.actual_word(x, 26)
            p = MarkedPath(diagonal(x, "cost", 0), labels)
            for start in (Q(-1), Q(2), Q(0), Q(7, 108)):
                end, D, E = p.primitive_cost(start)
                f = start
                for a in labels:
                    f = (3*f+1)/2**a
                self.assertEqual(f, end)
                self.assertLessEqual(2**sum(labels), 2**D * 3**E * abs(x-start))
                if x == 1 and start == 2:
                    self.assertEqual((D, E), (sum(labels), 0))
            with self.assertRaises(ValueError):
                p.primitive_cost(x)
        # Varying the seed can pay the entire bill in real height.
        p = MarkedPath(diagonal(2**21-1, "cost", 0), (1,)*20)
        self.assertEqual(p.primitive_cost(-1), (-1, 0, 0))

    def test_domain_guards(self):
        for word in ((True,), (0,), (1.0,), [1]):
            with self.assertRaises(ValueError):
                Affine23.word(word)
        for values in ((), (0,)*5, (0.5,), (Q(1, 5),)):
            with self.assertRaises(ValueError):
                odometer_split(values)
        with self.assertRaises(ValueError):
            Affine23(0, 0, Q(1, 7))
        with self.assertRaises(ValueError):
            Transport(RationalSChart((2,), 1, (1,)))
