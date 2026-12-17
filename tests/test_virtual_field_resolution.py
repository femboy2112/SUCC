from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-17/principia_campi_virtualis/probe.py"
spec=spec_from_file_location("virtual_field_resolution",P)
probe=module_from_spec(spec)
spec.loader.exec_module(probe)

class VirtualFieldResolution(unittest.TestCase):
    def test_finite_native_amplitude(self):
        d=probe.finite_checks()
        self.assertEqual(d["source_cases"],2926)
        self.assertEqual(d["autocorr_cases"],2926)
        self.assertEqual(d["wrong_orientation_mismatches"],2923)
    def test_fixed_point_and_oriented_green(self):
        d=probe.fixed_checks()
        self.assertEqual(d["transfer_cases"],3900)
        self.assertEqual(d["projection_cases"],3900)
        self.assertEqual(d["ramp_green_autocorr_cases"],150)
        self.assertEqual(d["single_branch_transfer_mutant_mismatches"],1200)
    def test_two_native_reshapes(self):
        d=probe.reshape_checks()
        self.assertEqual(d["two_reshape_cases"],3432)
        self.assertEqual(d["cross_correlation_cases"],6864)
        self.assertEqual(d["wrong_old_index_cases"],2830)
    def test_successive_arithmetic_resolutions(self):
        d=probe.resolution_checks()
        self.assertEqual(d["successive_resolution_cases"],6020)
        self.assertEqual(d["orthogonal_band_cases"],30)
        self.assertEqual(d["norm_cases"],22)
        self.assertEqual(d["detail_kernel_cases"],66)
    def test_shifted_seam_action_and_history(self):
        d=probe.mismatch_checks()
        self.assertEqual(d["exact_mismatch_cases"],768)
        self.assertEqual(d["locked_cases"],192)
        self.assertEqual(d["shifted_cases"],576)
        self.assertEqual(d["restored_endpoint_excess_action"],"5/72")
    def test_native_finite_phase_compiler(self):
        d=probe.finite_phase_checks()
        self.assertEqual(d["finite_compiler_cases"],980)
        self.assertEqual(d["exact_source_difference_cases"],94080)
        self.assertEqual(d["false_lock_mutant_failures"],586)
    def test_alias_null_bucket(self):
        d=probe.alias_checks()
        self.assertEqual(d["restriction_kernel_cases"],1890)
        self.assertEqual(d["zero_bucket_cases"],180)
        self.assertEqual(d["drop_null_bucket_mutant_mismatches"],1890)

if __name__=="__main__":
    unittest.main()
