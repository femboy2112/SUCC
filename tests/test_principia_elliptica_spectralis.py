"""Replay the exact elliptic-solenoid research receipt."""
import json
from pathlib import Path
import os
import subprocess
import sys
import unittest


class EllipticSolenoidReceipt(unittest.TestCase):
    def test_signed_shear_receipt(self):
        root = Path(__file__).resolve().parents[1]
        packet = root / "research/2026-12-19/principia_elliptica_spectralis"
        env = dict(os.environ)
        env["PYTHONPATH"] = str(root) + os.pathsep + env.get("PYTHONPATH", "")
        actual = subprocess.check_output([sys.executable, str(packet/"shear_probe.py")],
                                         cwd=root, env=env, text=True)
        self.assertEqual(actual, (packet/"SHEAR_RECEIPT.json").read_text())
        result = json.loads(actual)
        self.assertEqual(result["strict_orientation_pairs"], 130816)
        self.assertEqual(len(result["matched_angle_rational_controls"]), 6)

    def test_replay(self):
        root = Path(__file__).resolve().parents[1]
        packet = root / "research/2026-12-19/principia_elliptica_spectralis"
        env = dict(os.environ)
        env["PYTHONPATH"] = str(root) + os.pathsep + env.get("PYTHONPATH", "")
        actual = subprocess.check_output([sys.executable, str(packet/"probe.py")],
                                         cwd=root, env=env, text=True)
        expected = (packet/"RECEIPT.json").read_text()
        self.assertEqual(actual, expected)
        result = json.loads(actual)
        self.assertEqual(result["status"], "PASS")
        self.assertTrue(result["solenoid_carry_checks"]["binary_carry_mutation_rejected"])
        self.assertEqual(result["solenoid_carry_checks"]["depths"][-1]["single_seam_orbit"], 16)
        self.assertEqual(result["solenoid_carry_checks"]["depths"][-1]["joint_seams_orbit"], 256)


if __name__ == "__main__":
    unittest.main()
