"""Exact regeneration motifs, dual cylinders and self-indexed root suffixes."""
import importlib.util
from pathlib import Path
import unittest

from tests._ascensio_packet_imports import packet_imports
PACKET=Path(__file__).resolve().parents[1]/'research/2026-12-27/principia_regenerationis_bipolaris'
class BipolarRegenerationTests(unittest.TestCase):
    def test_packet(self):
        with packet_imports(PACKET):
            spec=importlib.util.spec_from_file_location("bipolar_regeneration_probe",PACKET/"probe.py")
            module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            self.assertTrue(module.run()["status"].startswith("PASS"))
