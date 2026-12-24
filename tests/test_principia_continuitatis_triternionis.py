"""Exact replay for the operation/geometry/fractional-order donor."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


class ContinuumTriternionReceipt(unittest.TestCase):
    def test_replay(self):
        root=Path(__file__).resolve().parents[1]
        packet=root/"research/2026-12-20/principia_continuitatis_triternionis"
        env=dict(os.environ)
        env["PYTHONPATH"]=str(root)+os.pathsep+env.get("PYTHONPATH","")
        out=subprocess.check_output([sys.executable,str(packet/"probe.py")],
                                    cwd=root,env=env,text=True)
        self.assertEqual(out,(packet/"RECEIPT.json").read_text())
        r=json.loads(out)
        self.assertEqual(r["status"],"PASS")
        self.assertEqual(r["quaternion"]["local_formal_products"],729)
        self.assertEqual(r["lattice"]["commutator_arithmetic_checks"],289)
        self.assertTrue(all(x["coset_count"]==x["N"]**4 for x in r["lattice"]["weighted_lattice"]))
        self.assertEqual(r["fractional"]["sum_only_orders_beyond_contrast_boundary"],14)
        self.assertEqual(r["fractional"]["source_fractional_forcing_seams"],70)
        self.assertEqual(r["discrete_half"]["K"],256)
        self.assertEqual(len(r["discrete_half"]["checks"]),4)
        self.assertTrue(all(record["sum_order_minus_5over2_1e8"][0]>0 and record["contrast_order_minus_3over2_1e8"][0]>0
                            for m in r["relative_orders"] for record in m["tail_relative_readings"]))
        self.assertTrue(all(a[0]>0 for m in r["fractional"]["matched_angle_radial_controls"]
                            for a in m["positive_contrast_radial_gaps_at_s4_1e8"]))


if __name__=="__main__":
    unittest.main()
