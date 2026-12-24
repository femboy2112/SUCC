"""Replay Round III without reliance on floating-point phasor estimates."""
from pathlib import Path
import json
import os
import subprocess
import sys
import unittest


class RadialAngularReceipt(unittest.TestCase):
    def test_replay_and_negative_control(self):
        root=Path(__file__).resolve().parents[1]
        packet=root/"research/2026-12-19/principia_elliptica_spectralis"
        env=dict(os.environ)
        env["PYTHONPATH"]=str(root)+os.pathsep+env.get("PYTHONPATH","")
        actual=subprocess.check_output([sys.executable,str(packet/"radial_probe.py")],
                                       cwd=root,env=env,text=True)
        self.assertEqual(actual,(packet/"RADIAL_RECEIPT.json").read_text())
        result=json.loads(actual)
        self.assertEqual(result["status"],"PASS")
        self.assertEqual(result["cone"]["pointwise_checks"],256)
        self.assertEqual(len(result["radial"]["fixed_compilers"]),6)
        self.assertEqual(len(result["radial"]["critical_depth_rows"]),4)
        self.assertEqual(result["spectral"]["markers"],512)
        self.assertEqual(result["spectral"]["marker_pairs"],130333)
        self.assertEqual(result["spectral"]["prefixes"][-1]["full_period_mean_square"],"1/512")
        self.assertTrue(result["spectral"]["M1_negative_control"]["all_fixed_h_resonant_by_proof"])


if __name__=="__main__":
    unittest.main()
