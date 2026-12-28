"""Eisenstein winding, co-terminal relay and necessary finite innovation."""
import importlib.util
from pathlib import Path
import sys
import unittest
PACKET=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_solenoidis_fibonacciani"
class FibonacciSolenoidTests(unittest.TestCase):
    def test_exact_packet(self):
        sys.path.insert(0,str(PACKET))
        try:
            spec=importlib.util.spec_from_file_location("fibonacci_solenoid_probe",PACKET/"probe.py")
            module=importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            r=module.run_probe()
            self.assertTrue(r["status"].startswith("PASS"))
            self.assertEqual(r["resonant"]["comparison"]["exact_innovation"],2)
            self.assertEqual(r["lifted"]["comparison"]["exact_innovation"],4)
        finally:
            sys.path.remove(str(PACKET))
