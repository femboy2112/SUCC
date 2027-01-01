"""Anchored spectral lift exhaustion and exact chronological refinement."""
import importlib.util
from pathlib import Path
import sys
import unittest
PACKET=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_exhaustionis_spectralis"
class SpectralExhaustionTests(unittest.TestCase):
    def test_exact_exhaustion(self):
        sys.path.insert(0,str(PACKET))
        try:
            spec=importlib.util.spec_from_file_location("spectral_exhaustion_probe",PACKET/"probe.py")
            module=importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            r=module.run_probe(max_depth=8)
            self.assertEqual(r["rows"][-1]["cells"],173)
            self.assertEqual(r["rows"][-1]["minimum"],27)
            self.assertTrue(r["status"].startswith("PASS"))
        finally:
            sys.path.remove(str(PACKET))
