from fractions import Fraction as F
import importlib.util
from pathlib import Path
import unittest

P=Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_recuperationis/probe.py'
S=importlib.util.spec_from_file_location('recuperationis_probe',P);R=importlib.util.module_from_spec(S);S.loader.exec_module(R)

class RecuperationisTests(unittest.TestCase):
    def test_initial(self):
        a,b,c=R.event_risk(0);self.assertEqual(a,F(1,2));self.assertEqual(b,F(1,8));self.assertAlmostEqual(c,R.log(2))
    def test_record_monotone(self):
        old=R.event_risk(0)
        for n in range(1,17):
            new=R.event_risk(n)
            self.assertGreaterEqual(old[0],new[0]);self.assertGreaterEqual(old[1],new[1]);self.assertGreaterEqual(old[2]+1e-12,new[2])
            self.assertGreaterEqual(old[2]-new[2]+1e-12,4*float(old[1]-new[1]));old=new
    def test_independent_direct_erasure_oracle(self):
        for q in (F(0),F(1,2),F(1)):
            a=R.direct_erasure(5,q);b=R.mix_counts(R.binomial(5,q))
            self.assertEqual(a[:2],b[:2]);self.assertAlmostEqual(a[2],b[2])
    def test_clock_endpoints(self):
        self.assertEqual(R.clock_risk(8,F(1),F(1)),R.event_risk(8))
        self.assertEqual(R.clock_risk(8,F(1),F(0)),R.event_risk(0))
    def test_clock_risk(self):
        q=R.clock_risk(12,F(1,2),F(1,2));a=R.clock_risk(12,F(1,2),F(1))
        self.assertGreater(q[0],a[0]);self.assertGreater(q[1],a[1]);self.assertGreater(q[2],a[2])
    def test_tails(self):
        for t in (0,8,16,24):
            a,b,c=R.bound(t,F(1,2),F(1,2),4);self.assertLessEqual(a,b);self.assertTrue(0<=c<=1)
    def test_ancillary_duration(self):
        a=R.duration_case((F(1,3),F(1,3)));self.assertEqual(a['duration_green_gain_exact'],'0');self.assertAlmostEqual(a['duration_information_nats'],0)
    def test_informative_duration(self):
        a=R.duration_case((F(1,4),F(3,4)));self.assertGreater(a['duration_green_gain'],0);self.assertGreater(a['duration_information_nats'],0)
    def test_permanent_ambiguity(self):
        self.assertEqual(R.event_risk(12,(F(2,5),F(2,5)))[:2],R.event_risk(0)[:2])
        self.assertEqual(R.one_shot(F(1,2))[:2],(F(1,4),F(1,16)))
    def test_freshness(self):
        for k in range(17):self.assertEqual(R.freshness(F(1,10),k),R.direct_transition(F(1,10),k))
        self.assertGreater(R.freshness(F(1,10),16),F(2,5))
    def test_poset(self):
        self.assertEqual(R.poset_control(),{'A_then_B':6,'B_then_A':5})
    def test_held_out_sensor(self):
        sensor=(F(1,3),F(3,5));a=R.direct_erasure(6,F(2,3),sensor);b=R.mix_counts(R.binomial(6,F(2,3)),sensor)
        self.assertEqual(a[:2],b[:2]);self.assertAlmostEqual(a[2],b[2])
        self.assertLess(R.event_risk(12,sensor)[0],R.event_risk(0,sensor)[0])
    def test_rational_commit(self):
        a=F(2**1200+3,2**1000+7); self.assertEqual(R.rational_receipt(a),R.rational_receipt(a));self.assertNotEqual(R.rational_receipt(a),R.rational_receipt(a+1))
    def test_invalid_clock(self):
        with self.assertRaises(ValueError): R.clock_risk(4,F(2),F(1))

if __name__=='__main__':unittest.main()
