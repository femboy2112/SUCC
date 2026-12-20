"""Exact native analytic counterbalance regression; not a normality proof."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


class AnalyticBalanceReceipt(unittest.TestCase):
    def test_replay(self):
        root=Path(__file__).resolve().parents[1]
        packet=root/"research/2026-12-20/principia_bilancis_analyticae"
        env=dict(os.environ)
        env["PYTHONPATH"]=str(root)+os.pathsep+env.get("PYTHONPATH","")
        out=subprocess.check_output([sys.executable,str(packet/"probe.py")],
                                    cwd=root,env=env,text=True)
        self.assertEqual(out,(packet/"RECEIPT.json").read_text())
        r=json.loads(out)
        self.assertEqual(r["status"],"PASS")
        self.assertEqual(r["steady_clock_checks"],6112)
        self.assertEqual(r["coefficient_checks"],2048)
        self.assertEqual(r["derivative_checks"],2368)
        self.assertEqual(r["signed_analytic_pairs"],30)
        self.assertEqual(r["lag_coefficient_checks"],560)
        self.assertEqual(r["lag_derivative_checks"],1504)
        self.assertEqual(len(r["lag_stationary_cells"]),32)
        self.assertEqual(sum(c["modular_checks"] for c in r["lag_stationary_cells"]),55808)
        self.assertTrue(any(c["lag"]%2 and c["surviving"]<c["cells"] for c in r["lag_stationary_cells"]))
        self.assertEqual(len(r["profiles"]),15)
        self.assertEqual(sum(c["nonzero_pairs"] for c in r["profiles"]),
                         sum(c["q"]//16 for c in r["profiles"]))
        self.assertTrue(all(c["coherent_lags"]==8 for c in r["profiles"]))
        self.assertTrue(r["linear_clock_rejected"])
        self.assertEqual(r["constant_payload_dense_energy"],"1")
        self.assertFalse(r["asymptotic_zero_atom_proved"])


if __name__=="__main__":
    unittest.main()
