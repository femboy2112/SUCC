"""Exact finite SCC replay, not a test of the open asymptotic."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


class SignedFractionalCarryReceipt(unittest.TestCase):
    def test_replay(self):
        root = Path(__file__).resolve().parents[1]
        packet = root / "research/2026-12-20/principia_coercivitatis_carry_fractionalis"
        env = dict(os.environ)
        env["PYTHONPATH"] = str(root) + os.pathsep + env.get("PYTHONPATH", "")
        out = subprocess.check_output([sys.executable, str(packet / "probe.py")],
                                      cwd=root, env=env, text=True)
        self.assertEqual(out, (packet / "RECEIPT.json").read_text())
        r = json.loads(out)
        self.assertEqual(r["status"], "PASS")
        self.assertEqual(r["chebyshev"]["temporal_identities"], 36)
        self.assertEqual(r["chebyshev"]["oriented_power_checks"], 50)
        self.assertTrue(r["chebyshev"]["sine_erasure_mutation_rejected"])
        self.assertEqual(r["coefficients"]["independent_signed_stencil_checks"], 257)
        self.assertTrue(r["coefficients"]["signed_kernel_mutation_rejected"])
        self.assertEqual(r["ramanujan_unit_enumerations"], 64)
        self.assertEqual([s["N"] for s in r["shells"]], [16,31,64,97])
        for s in r["shells"]:
            n = s["N"]
            self.assertEqual(s["pair_sum_classes"], n*(n+1)//2)
            self.assertEqual(s["pair_sum_classes"], s["exact_rational_pair_sum_classes"])
            self.assertGreater(s["endpoint_prefix_support_checks"], 0)
            self.assertTrue(s["coefficients16_boundary_control"])
            self.assertGreaterEqual(s["symbolic_top_expansion_registers"], 3)
        self.assertEqual(sum(s.get("exhaustive_four_time_comparisons",0)
                             for s in r["shells"]), 131940)
        for s in r["shadows"]:
            self.assertTrue(s["seed_nonzero"])
            self.assertGreater(s["shadow_moment_lower_1e8"][0], 2*10**8)
        self.assertEqual(r["retained_source"]["times"], 198)
        self.assertEqual(len(r["retained_source"]["lanes"]["sum"]["digits"]), 198)


if __name__ == "__main__":
    unittest.main()
