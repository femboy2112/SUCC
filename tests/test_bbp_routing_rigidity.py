"""Exact native routing and stationary controls."""
import importlib.util
from pathlib import Path
from fractions import Fraction as Q
import unittest
P=Path(__file__).resolve().parents[1]/"research/2026-12-16/principia_routing_rigidity/probe.py"
s=importlib.util.spec_from_file_location("routing_probe",P);p=importlib.util.module_from_spec(s);s.loader.exec_module(p)
class RoutingRigidity(unittest.TestCase):
    def test_pq_null(self):
        self.assertEqual(p.independent(127),127)
    def test_integer_pair_hodge(self):
        D,x,v,H,k,c,g,r=p.native(38)
        out=p.rank_hodge([Q(t,D) for t in v[8:16]],(H,k,c,8))
        self.assertGreater(out["both_oriented"],0)
    def test_tie_and_flip_controls(self):
        for xs in ([Q(0)]*3+[Q(1,16)],[Q(0),Q(2,17),Q(11,17),Q(16,17)],[Q(1,3)]*4):
            p.rank_hodge(xs)
    def test_atomic_classification_controls(self):
        d=p.atomic_controls()
        self.assertEqual(d["cycles"],30)
        self.assertGreater(Q(d["fixed_point_mixture"]),0)
    def test_entropy_stationary_controls(self):
        d=p.nonatomic_controls()
        self.assertEqual(d[0]["rank_mismatch"],"0")
        self.assertTrue(all(Q(x["rank_mismatch"])>0 for x in d[1:]))
    def test_exact_lock(self):
        D,x,v,H,k,c,g,r=p.native(50)
        a=p.lock(r,16)
        self.assertGreater(a["rank_energy"][0],80_000_000_000)
        self.assertLess(a["rank_time_mismatch"][1],100_000)
    def test_reference_covariance(self):
        r=p.reference_controls();self.assertEqual(r['piecewise_controls'],6)
        self.assertTrue(all(x['V'][0]>0 for x in r['reference']))
    def test_native_summary(self):
        D,x,v,H,k,c,g,r=p.native(50)
        a=p.summary(x,D,16)
        self.assertGreater(a["rank_time_mismatch"][0],0)
if __name__=="__main__":unittest.main()
