from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-17/principia_rigiditatis_adjunctae/probe.py"
spec=spec_from_file_location("native_adjoint_probe",P)
probe=module_from_spec(spec)
spec.loader.exec_module(probe)

class NativeAdjointRigidity(unittest.TestCase):
    def test_local_loop_energy_and_reflection(self):
        r=probe.loop_controls()
        self.assertEqual(r["exact_quadratic_field_cases"],64)
        self.assertEqual(r["unit_circle_cases"],40)

    def test_authentic_sources_and_mutations(self):
        r=probe.source_controls()
        self.assertEqual(r["primes"],54)
        self.assertEqual(r["fake_6_log_coefficient"],"1")
        self.assertEqual(r["matched_non_euler_35_log_coefficient"],"1")

    def test_aperture_norm_chains_and_signed_countermode(self):
        r=probe.aperture_controls()
        self.assertEqual(r["rational_apertures"],8)
        self.assertGreater(r["independent_determinants"],50)

    def test_small_aperture_completed_bound(self):
        r=probe.arch_bound()
        self.assertEqual(r["completed_form_lower_coefficient"],"2/5")

if __name__=="__main__":
    unittest.main()
