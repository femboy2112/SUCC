import importlib.util
from pathlib import Path
import json
import unittest

DIR=Path(__file__).resolve().parents[1]/"research"/"2026-12-17"/"principia_tenacitatis"
spec=importlib.util.spec_from_file_location("tenacity_probe",DIR/"probe.py")
p=importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)

class TenacityTests(unittest.TestCase):
    def test_apertures(self):
        x=p.check_apertures()
        self.assertEqual(x["cyclic_words"],377)
        self.assertEqual(x["aperture_checks"],1759)
        self.assertEqual(x["periodic_cycle_I1"],15)
    def test_reconstruction(self): self.assertEqual(p.reconstruction(),8305)
    def test_spectral_bridge(self): self.assertEqual(p.spectral_bridge(),15)
    def test_actual_terminal(self): self.assertEqual(len(p.test_terminal()),5)
    def test_action(self): self.assertEqual(p.test_action()["action_contact_cases"],48)
    def test_receipt(self):
        self.assertEqual(p.receipt(),json.loads((DIR/"probe.json").read_text()))

if __name__=="__main__": unittest.main()
