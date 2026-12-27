from pathlib import Path
import importlib.util
import unittest
from fractions import Fraction
from itertools import product

PATH = Path(__file__).resolve().parents[1] / "research/2026-12-24/principia_dualitatis_diagonalis/probe.py"
SPEC = importlib.util.spec_from_file_location("diagonal_witness_probe", PATH)
P = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(P)


class TestDiagonalWitness(unittest.TestCase):
    def test_exhaustion_and_holdout(self):
        result = P.run()
        self.assertEqual(result["finite_exhaustive"]["3x2"]["encoders"], 3**8)
        self.assertEqual(result["holdout_count"], 400)
        self.assertTrue(result["mutation_rejected"])

    def test_nonrealization_not_collision(self):
        result = P.profile_diagonal(((0,),), (0,), 1)
        self.assertEqual(result["status"], "unrealized")

    def test_receipt_fiber_mutation(self):
        words = tuple(product(range(2), repeat=2))
        addresses = (0, 0, 1, 1)
        r = P.profile_diagonal(words, addresses, 2)
        self.assertTrue(P.verify_receipt(words, addresses, 2, 2, r))
        r["fibers"] = ((), r["fibers"][1])
        self.assertFalse(P.verify_receipt(words, addresses, 2, 2, r))

    def test_section_reversal_and_drift(self):
        words = tuple(product(range(2), repeat=2))
        addresses = (1, 0, 0, 0)
        self.assertEqual(P.paired_receipt(words, addresses, ((0,0), (0,0)), 2)["status"], "drift")
        self.assertEqual(P.paired_receipt(words, addresses, ((0,1), (0,0)), 2)["status"], "collision")
        omitted, carries = P.section_bijection(words, addresses)
        self.assertEqual(tuple(c[1] for c in carries), omitted)

    def test_variance_sharp_and_vanishing_mass(self):
        words = ((0,), (1,))
        for epsilon in (Fraction(1,2), Fraction(1,100), Fraction(1,10**12)):
            self.assertEqual(P.variance_ledger(words, (0,0), 0, (epsilon,1-epsilon)),
                             epsilon*(1-epsilon))

    def test_singleton_alphabet_refused(self):
        with self.assertRaises(ValueError):
            P.profile_diagonal(((0,),), (0,), 1, 1)

    def test_signed_vacancy_and_mixed_fiber(self):
        words = tuple(product(range(2), repeat=2))
        r = P.boolean_seam(words, (0,0,0,0), 2)
        self.assertEqual(r["signed"], (1,-1))
        self.assertEqual((r["kernel_rank"], r["cokernel_rank"]), (3,1))
        r = P.boolean_seam(((0,0), (0,1)), (0,0), 2)
        self.assertEqual(r["signed"], (0,-1))
        self.assertEqual((r["kernel_rank"], r["cokernel_rank"]), (1,1))

    def test_empty_profile_boolean(self):
        words = tuple(product(range(2), repeat=2))
        r = P.profile_diagonal(words, (0,0,0,0), 2)
        self.assertEqual(r["profiles"][1], ())
        self.assertEqual(r["target"][1], 1)
        self.assertTrue(P.verify_receipt(words, (0,0,0,0), 2, 2, r))


if __name__ == "__main__":
    unittest.main()
