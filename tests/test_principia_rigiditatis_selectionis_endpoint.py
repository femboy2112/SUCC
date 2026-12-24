"""Exact finite replay of endpoint selection donor; not a test of π normality."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


class EndpointSelectionReceipt(unittest.TestCase):
    def test_replay(self):
        root=Path(__file__).resolve().parents[1]
        packet=root/"research/2026-12-20/principia_rigiditatis_selectionis_endpoint"
        env=dict(os.environ)
        env["PYTHONPATH"]=str(root)+os.pathsep+env.get("PYTHONPATH","")
        out=subprocess.check_output([sys.executable,str(packet/"probe.py")],
                                    cwd=root,env=env,text=True)
        self.assertEqual(out,(packet/"RECEIPT.json").read_text())
        r=json.loads(out)
        self.assertEqual(r["status"],"PASS")
        self.assertEqual(r["source"]["full_source_times"],1200)
        self.assertEqual(r["source"]["selected_binary_integrality_checks"],2400)
        self.assertEqual(len(r["source"]["lanes"]["sum"]["digits"]),140)
        self.assertEqual(len(r["signed_words"]),36)
        self.assertTrue(any(not x["nonstationary_aperture"] for x in r["signed_words"]))
        self.assertTrue(any(x["normalized_bound_1e8"][1]<10**8 for x in r["signed_words"]))
        self.assertEqual(len(r["forecasts"]),6)
        self.assertEqual(sum(x["finite_derivative_holdout"] for x in r["forecasts"]),2)
        self.assertTrue(any(c["normalized_bound_1e8"][1]<10**7
                            for f in r["forecasts"] for c in f["gram"]))
        self.assertEqual(r["surgery"]["odd_primary_checks"],24960)
        self.assertEqual(r["surgery"]["even_force_equalities"],32)
        self.assertTrue(r["surgery"]["odd_mutation_rejected"])
        self.assertEqual(len(r["surgery"]["edits"]),4)
        self.assertEqual([x["witness_prime"] for x in r["rational_selectors"]],[7,13,23])
        self.assertTrue(all(x["force_failures"]==8 for x in r["rational_selectors"]))
        self.assertNotEqual(r["even_selector_control"]["next_defect"],"0")


if __name__=="__main__":
    unittest.main()
