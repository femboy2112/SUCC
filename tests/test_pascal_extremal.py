"""Carry-preserving Pascal extremality and actual no-descent merger."""
import importlib.util
from pathlib import Path
import unittest

from tests._ascensio_packet_imports import packet_imports

PACKET=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_reticuli_pascaliani"

class PascalExtremalTests(unittest.TestCase):
    def test_exact_packet(self):
        with packet_imports(PACKET, "extremal_pascal"):
            spec=importlib.util.spec_from_file_location("pascal_extremal_probe",PACKET/"probe.py")
            module=importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            r=module.run_probe()
            self.assertTrue(r["status"].startswith("PASS"))
            self.assertEqual(r["decisive"]["minimum"],2809)
            self.assertEqual(r["decisive"]["displacement"],6)
