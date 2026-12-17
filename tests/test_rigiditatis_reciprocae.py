import importlib.util
from pathlib import Path
import json
import unittest

DIR=Path(__file__).resolve().parents[1]/"research"/"2026-12-17"/"principia_rigiditatis_reciprocae"
spec=importlib.util.spec_from_file_location("reciprocal_probe",DIR/"probe.py")
p=importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)

class ReciprocalTests(unittest.TestCase):
    def test_wave(self): self.assertEqual(p.test_wave_maps(),2105)
    def test_reflection(self):
        r=p.test_reflection()
        self.assertEqual(r["reflection_cases"],730)
        self.assertGreater(r["no_birth_sign_flips"],0)
        self.assertGreater(r["birth_mixed_modes"],0)
    def test_compression(self):
        self.assertEqual(p.test_compression()["compression_entries"],2373)
    def test_trace(self):
        r=p.test_trace()
        self.assertEqual(r["green_cell_checks"],11324)
        self.assertEqual(r["even_nyquist_checks"],75)
    def test_literal_and_lock(self):
        r=p.test_bbp()
        self.assertEqual(r["clock_checks"],80)
        self.assertEqual(r["authentic_prefix"],8)
    def test_nonidentifiability(self): self.assertEqual(p.test_nonidentifiability(),2)
    def test_receipt(self):
        self.assertEqual(p.receipt(),json.loads((DIR/"probe.json").read_text()))

if __name__=="__main__": unittest.main()
