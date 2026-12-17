from pathlib import Path
import importlib.util
import unittest

ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location("wbt_certificate",ROOT/"research/2026-12-17/principia_transportus_weil_bbp/certificate.py")
WBT=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WBT)

class TransportTests(unittest.TestCase):
    def test_fresh_actual_P_Q(self):
        for b in (7,13,31,64):
            row=WBT.check_fresh(b)
            self.assertGreaterEqual(row["joint_fresh"],row["P_fresh"])
            self.assertLessEqual(row["joint_max_block"],row["P_max_block"])
    def test_holdout(self):
        row=WBT.check_fresh(47)
        self.assertGreater(row["component_checks"],100)
    def test_null_primitive(self):
        self.assertEqual(WBT.check_null(),101)
    def test_cyclotomic_norm(self):
        self.assertEqual(WBT.check_cyclotomic(),237)
    def test_zero_seed_hostile(self):
        row=WBT.check_early_mutation()
        self.assertGreater(row["odd_component_invariance_checks"],0)
        self.assertGreater(row["small_phase_checks"],0)

if __name__=="__main__":
    unittest.main()
