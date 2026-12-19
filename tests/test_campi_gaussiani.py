import importlib.util
from pathlib import Path
import unittest
from fractions import Fraction as F

ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location("gcf_certificate", ROOT/"research/2026-12-17/principia_campi_gaussiani/certificate.py")
GCF=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(GCF)

class GaussianCarrierTests(unittest.TestCase):
    def test_exact_factor_moments(self):
        self.assertEqual(GCF.factor_and_moments()["signed_moments"],[0,-112])
    def test_positive_mixture_and_intervals(self):
        self.assertEqual(GCF.check_resolvent()["partial_blocks_exact"],128)
    def test_radial_equivalence_and_mutations(self):
        self.assertEqual(GCF.check_radial()["mutant_dimensions"],[2,4,6])
    def test_holdout_shift(self):
        # Independent, off-grid rational shift, more than the receipt's eight x.
        x=F(11,31)
        lo,hi=GCF.bracket(x,kmax=20)
        self.assertGreaterEqual(lo,1/(x+F(7,2))**2)
        self.assertLessEqual(hi,1/(x+1)**2)
        for k in (0,1,19,37):
            self.assertEqual(GCF.block_direct(x,k),GCF.block_mixture(x,k))

if __name__=="__main__":
    unittest.main()
