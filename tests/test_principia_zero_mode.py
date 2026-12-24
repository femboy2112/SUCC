"""Reproduce the exact source/zero-mode certificate and mutations."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

class ZeroModeReceipt(unittest.TestCase):
    def test_replay(self):
        root=Path(__file__).resolve().parents[1]
        packet=root/"research/2026-12-19/principia_elliptica_spectralis"
        env=dict(os.environ)
        env["PYTHONPATH"]=str(root)+os.pathsep+env.get("PYTHONPATH","")
        output=subprocess.check_output([sys.executable,str(packet/"zero_mode_probe.py")],
                                       cwd=root,env=env,text=True)
        self.assertEqual(output,(packet/"ZERO_MODE_RECEIPT.json").read_text())
        r=json.loads(output)
        self.assertEqual(r["status"],"PASS")
        self.assertEqual(r["digit_boundary_checks"],2112)
        self.assertEqual(r["cross_lane_digit_checks"],1056)
        self.assertEqual(len(r["actual"]),12)
        self.assertTrue(all(x["orthogonality_identity_exact"] for x in r["actual"]))
        self.assertEqual(r["controls"]["uniform"]["carry_action_per_step_1e8"],[0,0])
        self.assertEqual(r["controls"]["dyadic"]["predictable_signed_energy_1e8"],[10**8]*2)
        self.assertEqual(r["controls"]["alternating"]["predictable_signed_energy_1e8"],[0,0])
        self.assertEqual(r["refinement"][-1]["selected_1e8"],[10**8]*2)
        self.assertEqual(r["refinement"][-1]["selected_classes"],256)
        for x in r["records"].values():
            self.assertEqual(len(x["digits"]),528)
            self.assertEqual(len(x["boundary"]),529)
            self.assertEqual(len(x["carry"]),528)

if __name__=="__main__":
    unittest.main()
