"""Exact finite replay; does not test the asymptotic conjecture FCR-X."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


class FractionalCausalReceipt(unittest.TestCase):
    def test_replay(self):
        root = Path(__file__).resolve().parents[1]
        packet = root / "research/2026-12-20/principia_rigiditatis_fractionalis_causalis"
        env = dict(os.environ)
        env["PYTHONPATH"] = str(root) + os.pathsep + env.get("PYTHONPATH", "")
        out = subprocess.check_output([sys.executable, str(packet / "probe.py")],
                                      cwd=root, env=env, text=True)
        self.assertEqual(out, (packet / "RECEIPT.json").read_text())
        r = json.loads(out)
        self.assertEqual(r["status"], "PASS")
        self.assertEqual(r["source"]["four_lane_digit_carry_boundary_replays"], 1088)
        self.assertEqual(r["source"]["lossless_tree_pair_restores"], 348)
        self.assertEqual(len(r["source"]["signed_projected_folds"]), 8)
        self.assertTrue(all(x["exact_innovation_identity"]
                            for x in r["source"]["signed_projected_folds"]))
        self.assertTrue(all(x["balanced_mean_exact_zero"] for x in r["controls"]))
        self.assertEqual(len(r["log_average_bounds"]), 8)
        self.assertTrue(all(x["pairwise_upper_1e8"][1] <= x["analytic_upper_1e8"][1]
                            for x in r["log_average_bounds"]))
        self.assertTrue(all(x["sum_relative_cost_over_gamma_half_1e8"][0] > 0
                            and x["contrast_relative_cost_over_gamma_half_1e8"][0] > 0
                            for x in r["relative_source"]))
        self.assertEqual(sum(len(x["relative_transport_checks"])
                             for x in r["relative_source"]), 9)


if __name__ == "__main__":
    unittest.main()
