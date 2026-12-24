"""Exact research receipts; no universal convergence inferred."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


ROOT=Path(__file__).resolve().parents[1]
PACKET=ROOT/"research/2026-12-21/principia_coalescentiae_ellipticae"


class EllipticCoalescenceReceipt(unittest.TestCase):
    def test_stall_replay(self):
        raw=subprocess.check_output([sys.executable,str(PACKET/"stall_probe.py")],cwd=ROOT)
        self.assertEqual(raw,(PACKET/"STALL_RECEIPT.json").read_bytes())
        r=json.loads(raw)
        self.assertEqual(r["stall_blocks"],79509)
        self.assertEqual(r["two_tick_loops"],73571)
        self.assertEqual(r["strict_budget_capture_witnesses"],51)

    def test_byte_replay(self):
        env=dict(os.environ)
        env["PYTHONPATH"]=str(ROOT)+os.pathsep+env.get("PYTHONPATH","")
        raw=subprocess.check_output([sys.executable,str(PACKET/"probe.py")],
                                    cwd=ROOT,env=env)
        self.assertEqual(raw,(PACKET/"RECEIPT.json").read_bytes())
        r=json.loads(raw)
        self.assertEqual(r["status"],"PASS")
        self.assertEqual(len(r["formal_function_jet_pairs"]),56)
        self.assertIn([3,3,0,[9,2]],r["formal_function_jet_pairs"])
        self.assertIn([3,1,19,[81,1]],r["formal_function_jet_pairs"])
        self.assertEqual(r["words"]["distinct_word_signatures"],2046)
        self.assertEqual(r["words"]["one_bit_mutations"],258)
        self.assertEqual(r["shadow"]["states"],9999)
        self.assertEqual(r["shadow"]["odd_reference_rows"],5000)
        self.assertEqual(r["signed_mismatch_ticks"],12201)
        self.assertEqual(len(r["hostile_joint_closure"]),18)
        self.assertEqual(r["bbp"]["source_steps"],128)
        self.assertEqual(r["ternary_rail"]["holdout_same_prefix_extra_gates"],2061)
        self.assertEqual(r["ternary_rail"]["reset_checks"],150)
        for row in r["ternary_rail"]["native_control_witnesses"]:
            n,j,u,depth,sx,L,S,y,z,R,upper,scale=row
            self.assertEqual((u,depth,sx,L,S,y,z,R,upper,scale),
                             (2308,8,244,13,4,2,23,14835,203251,8192))
            self.assertLess(upper,n*scale)
            self.assertGreaterEqual(sx,n)


if __name__=="__main__":
    unittest.main()
