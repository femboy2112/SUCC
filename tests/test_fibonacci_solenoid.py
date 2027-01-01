"""Eisenstein winding, co-terminal relay and necessary finite innovation."""
import importlib.util
from pathlib import Path
import unittest

from tests._ascensio_packet_imports import packet_imports
PACKET=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_solenoidis_fibonacciani"
class FibonacciSolenoidTests(unittest.TestCase):
    def test_exact_packet(self):
        with packet_imports(PACKET, "extremal_pascal", "fibonacci_solenoid"):
            spec=importlib.util.spec_from_file_location("fibonacci_solenoid_probe",PACKET/"probe.py")
            module=importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            r=module.run_probe()
            self.assertTrue(r["status"].startswith("PASS"))
            self.assertEqual(r["resonant"]["comparison"]["exact_innovation"],2)
            self.assertEqual(r["lifted"]["comparison"]["exact_innovation"],4)
