"""Round VIII whole-clock Gram/atomic spectrum finite replay."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


class CoherentAnalyticReceipt(unittest.TestCase):
    def test_replay(self):
        root=Path(__file__).resolve().parents[1]
        packet=root/"research/2026-12-20/principia_cohaerentiae_analyticae"
        env=dict(os.environ)
        env["PYTHONPATH"]=str(root)+os.pathsep+env.get("PYTHONPATH","")
        out=subprocess.check_output([sys.executable,str(packet/"probe.py")],
                                    cwd=root,env=env,text=True)
        self.assertEqual(out,(packet/"RECEIPT.json").read_text())
        r=json.loads(out)
        self.assertEqual(r["status"],"PASS")
        self.assertEqual(len(r["gram_cases"]),5)
        cells=[c for g in r["gram_cases"] for p in g["pairs"] for c in p["cells"]]
        self.assertEqual(len(cells),324)
        self.assertTrue(any(c["valid"] and c["norm_cap"]<10**8 for c in cells))
        self.assertTrue(any(not c["valid"] for c in cells))
        self.assertEqual(r["gram_cases"][-1]["M"],48)
        self.assertTrue(all(c["valid"] for p in r["gram_cases"][-1]["pairs"] for c in p["cells"]))
        self.assertEqual(sum(x["primary_checks"] for x in r["prefix_banks"]),192)
        self.assertEqual(r["current_prime_periodicity_failures"],213)
        self.assertEqual(r["aligned_root_checks"],24)
        self.assertEqual(r["changed_seed_checks"],9)
        self.assertEqual([x["q"] for x in r["dense_controls"]],[32,128,512])
        self.assertEqual([x["N"] for x in r["moving_cover"]],[23,47,89])
        self.assertTrue(all(x["time_classes"]==x["N"] and x["pair_classes"]==x["N"]*(x["N"]+1)//2 and x["remaining_pair_collisions"][-1]==0 for x in r["moving_cover"]))
        self.assertTrue(r["alias_mutation_rejected"])
        self.assertFalse(r["asymptotic_zero_atom_proved"])


if __name__=="__main__":
    unittest.main()
