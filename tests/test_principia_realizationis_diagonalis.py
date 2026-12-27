import importlib.util
from pathlib import Path
from fractions import Fraction
import unittest

PATH=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_realizationis_diagonalis/probe.py"
SPEC=importlib.util.spec_from_file_location("realization_probe",PATH)
P=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(P)


class TestRealizationDiagonals(unittest.TestCase):
    def test_full_probe(self):
        r=P.run()
        self.assertEqual(r["profile_cases"],99)
        self.assertEqual(r["native_holdouts"],60)
        self.assertEqual(r["native_residue_checks"],510)
        self.assertGreater(r["marked_bond_checks"],0)
        self.assertEqual(r["boolean_combinations"],128**2*3)

    def test_delayed_discriminator(self):
        h=lambda a:a>=4
        self.assertEqual(P.profile(5,h)[0],(0,1))
        self.assertEqual(P.profile(16,h)[0],(0,0))
        self.assertEqual(P.pair(4)["common_address"],15)
        self.assertEqual(P.pair(4)["plus_bit_length"],16)

    def test_virtual_vs_real_cut(self):
        self.assertEqual(P.ordinal_prefix([1]*8),[2**k-1 for k in range(9)])
        self.assertEqual(P.exact_candidates(3,2,11),(3,7,11))
        self.assertEqual(P.exact_candidates(3,4,11),(3,))
        self.assertEqual(P.exact_candidates(13,4,11),())

    def test_marked_successor_seam(self):
        self.assertEqual(P.successor((7,None),3,10),(0,None))
        self.assertEqual(P.marked(0,3,10),(0,0))
        self.assertNotEqual(P.successor((7,None),3,10),P.marked(0,3,10))

    def test_finite_patch_not_periodic(self):
        a=(0,frozenset({3}))
        self.assertTrue(P.predicate(a,2,3))
        self.assertFalse(P.predicate(a,2,7))
        self.assertEqual(a[0],0)

    def test_negative_neighbor(self):
        for k in (1,4,15,29):
            y=P.mod_q(Fraction(-1,21),k)
            self.assertEqual(P.inverse_lift(y,k)[-1],2**k-1)
        self.assertIsNone(P.rational_realization(Fraction(-1,21)))

    def test_rational_cut_not_digit_program(self):
        self.assertEqual(P.rational_realization(Fraction()),0)
        self.assertIsNone(P.rational_realization(Fraction(1,3)))
        self.assertEqual(P.rational_realization(Fraction(47,15)),1)


if __name__=="__main__":
    unittest.main()
