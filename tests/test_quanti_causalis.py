import importlib.util
from pathlib import Path
import json
import unittest

DIR=Path(__file__).resolve().parents[1]/"research"/"2026-12-17"/"principia_quanti_causalis"
spec=importlib.util.spec_from_file_location("quanti_probe",DIR/"probe.py")
p=importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)

class QuantiTests(unittest.TestCase):
    def test_weyl(self): self.assertGreater(p.test_weyl(),19000)
    def test_pullback(self): self.assertGreater(p.test_natural_refinement(),5000)
    def test_affine(self): self.assertEqual(p.test_affine(),(3440,3360))
    def test_green(self): self.assertEqual(p.test_green(),(2079,18))
    def test_prime_material(self): self.assertEqual(p.test_primes()["counterfeit_coeff_4"],2)
    def test_winding(self): self.assertEqual(p.test_winding(),95)
    def test_independent_green(self): self.assertEqual(p.independent_green(),104)
    def test_moments(self): self.assertEqual(p.exact_moment_controls()["states"],180)
    def test_receipt(self):
        self.assertEqual(p.receipt(),json.loads((DIR/"probe.json").read_text()))

if __name__=="__main__": unittest.main()
