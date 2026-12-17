from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-17/principia_numerorum_causalium/probe.py"
spec=spec_from_file_location("causal_cover_arithmetic",P)
probe=module_from_spec(spec)
spec.loader.exec_module(probe)

class CausalCoverArithmetic(unittest.TestCase):
    def test_winding_and_fiber_product(self):
        d=probe.cover_checks()
        self.assertEqual(d["degree_law_cases"],3211)
        self.assertEqual(d["fiber_product_cases"],256)
    def test_haar_adjoint_and_phase_transfer(self):
        d=probe.transport_checks()
        self.assertEqual(d["adjoint_cases"],31104)
        self.assertEqual(d["phase_transfer_cases"],24960)
    def test_finite_clock_and_primitive_projection(self):
        d=probe.finite_clock_checks()
        self.assertEqual(d["covariance_cases"],1572)
        self.assertEqual(d["primitive_projection_cases"],10096)
        self.assertEqual(d["primitive_root_cases"],1750)
        self.assertEqual(d["crt_phase_cases"],25776)
        self.assertEqual(d["biased_covariance"],"1/4")
        self.assertGreater(d["untwisted_crt_mutant_failures"],0)
    def test_minimal_unitary_dilation_and_torsion_no_go(self):
        d=probe.dilation_checks()
        self.assertEqual(d["minimal_overlap_cases"],6561)
        self.assertEqual(d["torsion_no_go_cases"],63)
        self.assertEqual(d["lifted_phase_cases"],10800)
    def test_localized_prime_erasure(self):
        d=probe.localization_checks()
        self.assertEqual(d["degree_product_cases"],8000)
        self.assertGreater(d["normal_form_cases"],1000)
        self.assertGreater(d["quotient_reduction_cases"],1000)
    def test_gibbs_aperture_and_mixed_phase(self):
        d=probe.gibbs_checks()
        self.assertEqual(d["cutoff_tv_cases"],2427)
        self.assertEqual(d["hostile_aperture_cases"],1236)
        self.assertEqual(d["weighted_phase_cases"],2025)
        self.assertGreater(probe.F(d["harmonic_even_phase_covariance"]),0)
if __name__=="__main__":
    unittest.main()
