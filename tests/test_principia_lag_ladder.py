"""Reproduce the lag-ladder research receipt and hostile families."""
from pathlib import Path
import json
import os
import subprocess
import sys
import unittest


class LagLadderReceipt(unittest.TestCase):
    def test_replay(self):
        root=Path(__file__).resolve().parents[1]
        packet=root/"research/2026-12-19/principia_elliptica_spectralis"
        env=dict(os.environ)
        env["PYTHONPATH"]=str(root)+os.pathsep+env.get("PYTHONPATH","")
        data=subprocess.check_output([sys.executable,str(packet/"lag_probe.py")],
                                     cwd=root,env=env,text=True)
        self.assertEqual(data,(packet/"LAG_RECEIPT.json").read_text())
        r=json.loads(data)
        self.assertEqual(r["status"],"PASS")
        self.assertEqual([v["r"] for v in r["refractory"]],[2,1])
        self.assertEqual(sum(v["injected_repeat_exclusion_checks"] for v in r["refractory"]),60)
        self.assertEqual([v["L"] for v in r["monotone_dyadic"]],[1,2,4,8])
        self.assertEqual([v["exact_forcing_constraints"] for v in r["exact_prefix"]],[2,6])
        self.assertEqual(len(r["positive_definite"]),18)
        self.assertEqual(r["selected_ladders"]["transport_coordinate_checks"],48)


if __name__=="__main__":
    unittest.main()
