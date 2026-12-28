"""Native continuum address disintegration and fixed-source spectral controls."""
import importlib.util
from pathlib import Path
import sys
import unittest

PACKET=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_mensurae_continuae"

class ContinuumMeasurementTests(unittest.TestCase):
    def test_exact_and_diagnostic_packet(self):
        sys.path.insert(0,str(PACKET))
        try:
            spec=importlib.util.spec_from_file_location("continuum_measurement_probe",PACKET/"probe.py")
            module=importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            r=module.run_probe(max_depth=9)
            self.assertEqual(r["shortened_words"],2047)
            self.assertEqual(r["signed_source_lifts"],6141)
            self.assertEqual(r["pascal"][-1]["minimum"],27)
            self.assertTrue(r["status"].startswith("PASS"))
        finally:
            sys.path.remove(str(PACKET))
