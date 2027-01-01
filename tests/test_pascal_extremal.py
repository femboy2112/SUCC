"""Carry-preserving Pascal extremality and actual no-descent merger."""
import importlib.util
from pathlib import Path
import sys
import unittest

PACKET=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_reticuli_pascaliani"

class PascalExtremalTests(unittest.TestCase):
    def test_exact_packet(self):
        sys.path.insert(0,str(PACKET))
        try:
            spec=importlib.util.spec_from_file_location("pascal_extremal_probe",PACKET/"probe.py")
            module=importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            r=module.run_probe()
            self.assertTrue(r["status"].startswith("PASS"))
            self.assertEqual(r["decisive"]["minimum"],2809)
            self.assertEqual(r["decisive"]["displacement"],6)
        finally:
            sys.path.remove(str(PACKET))
