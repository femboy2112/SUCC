"""Discovery wrapper for root-centered affine signal gates."""
import importlib.util
from pathlib import Path
import unittest

from tests._ascensio_packet_imports import packet_imports
PACKET=Path(__file__).resolve().parents[1]/'research/2026-12-27/principia_signi_affinis'

class AffineSignalTests(unittest.TestCase):
    def test_packet(self):
        with packet_imports(PACKET):
            spec=importlib.util.spec_from_file_location("affine_signal_probe",PACKET/"probe.py")
            module=importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            self.assertTrue(module.run()["status"].startswith("PASS"))
