"""Discovery wrapper for finite chronological spectral rigidity probes."""
import importlib.util
from pathlib import Path
import sys
import unittest

PACKET=Path(__file__).resolve().parents[1]/'research/2026-12-27/principia_rigiditatis_spectralis'

class SpectralRigidityTests(unittest.TestCase):
    def test_packet(self):
        sys.path.insert(0,str(PACKET))
        try:
            spec=importlib.util.spec_from_file_location("spectral_rigidity_probe",PACKET/"probe.py")
            module=importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            self.assertTrue(module.run()["status"].startswith("PASS"))
        finally:
            sys.path.remove(str(PACKET))
