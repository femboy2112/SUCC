"""Round VI exact receipt regression; no asymptotic normality inference."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


class PrimeBinaryInvariantReceipt(unittest.TestCase):
    def test_replay(self):
        root=Path(__file__).resolve().parents[1]
        packet=root/"research/2026-12-20/principia_coercivitatis_invariantis_prime_binary"
        env=dict(os.environ)
        env["PYTHONPATH"]=str(root)+os.pathsep+env.get("PYTHONPATH","")
        out=subprocess.check_output([sys.executable,str(packet/"probe.py")],
                                    cwd=root,env=env,text=True)
        self.assertEqual(out,(packet/"RECEIPT.json").read_text())
        r=json.loads(out)
        self.assertEqual(r["status"],"PASS")
        self.assertEqual(r["history_times"],640)
        self.assertEqual(r["binary_checks"],9491)
        self.assertEqual(r["crt_component_checks"],13060)
        self.assertEqual(r["signed_filter_terms"],360)
        self.assertEqual(r["holdout_checks"],72)
        self.assertEqual(r["rational_origin_checks"],20)
        self.assertEqual(len(r["isolated_native_pairs"]),15)
        self.assertEqual(r["no_isolation_pairs"],31)
        self.assertTrue(any(x["n"]==11 and x["m"]==10 and x["orbit"]==3
                            for x in r["isolated_native_pairs"]))
        self.assertFalse(r["asymptotic_zero_atom_proved"])


if __name__=="__main__":
    unittest.main()
