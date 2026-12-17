from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-17/principia_triadis_adjoint/probe.py"
spec=spec_from_file_location("three_frame_probe",P)
probe=module_from_spec(spec)
spec.loader.exec_module(probe)

class ThreeFrameAdjointRigidity(unittest.TestCase):
    def test_exact_gram_and_offaxis_counterexample(self):
        r=probe.gram_controls()
        self.assertEqual(r["exact_gram_cases"],25)
        self.assertGreater(r["strict_block_cases"],0)
        self.assertEqual(r["offaxis_control"]["amplitude"],"0")

    def test_activation_and_motion_cross_term(self):
        r=probe.motion_activation_controls()
        self.assertEqual(len(r["moving_apertures"]),8)
        self.assertEqual(r["retained_return_norm_squared"],"1")
        self.assertEqual(r["compressed_return_norm_squared"],"81/625")

    def test_source_and_matched_non_euler(self):
        r=probe.source_controls()
        self.assertEqual(r["fake6_increment"],1)
        self.assertEqual(r["deleted5_increment"],-1)
        self.assertEqual(r["non_euler35_increment"],1)
        self.assertEqual(r["even_Hermite_degrees_checked"],9)

if __name__=="__main__":
    unittest.main()
