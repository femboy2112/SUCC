"""Exact replay of the additive triternion research packet."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


class TriternionReceipt(unittest.TestCase):
    def test_replay(self):
        root = Path(__file__).resolve().parents[1]
        packet = root / "research/2026-12-20/principia_triternionis"
        env = dict(os.environ)
        env["PYTHONPATH"] = str(root) + os.pathsep + env.get("PYTHONPATH", "")
        raw = subprocess.check_output([sys.executable, str(packet / "probe.py")],
                                      cwd=root, env=env, text=True)
        self.assertEqual(raw, (packet / "RECEIPT.json").read_text())
        r = json.loads(raw)
        self.assertEqual(r["status"], "PASS")
        self.assertEqual(r["algebra"]["associativity_checks"], 2*27**3)
        self.assertEqual(r["algebra"]["singular_rejections"], 15)
        self.assertEqual(r["source"]["permutation_checks"], 720)
        self.assertEqual(r["source"]["orientation_pair_checks"], 32640)
        self.assertTrue(all(x["cross_seam_identity"] for x in r["source"]["shell_diagnostics"]))
        self.assertTrue(all(x["finite_coefficient_separation_certified"]
                            for x in r["matched_radial_controls"][:4]))


if __name__ == "__main__":
    unittest.main()
