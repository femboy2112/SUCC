"""Zero-independent regressions for the ordinal prime-clock energy."""
import importlib.util
import json
import unittest
from pathlib import Path
from fractions import Fraction as Q
from math import lcm

P=Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_completionis_ordinalis'
S=importlib.util.spec_from_file_location('ordinal_completion',P/'probe.py')
D=importlib.util.module_from_spec(S);S.loader.exec_module(D)

class Completion(unittest.TestCase):
    def test_lcm_paths_holdout(self):
        self.assertEqual(D.labels(1537),D.marks_by_lcm(1537))
        self.assertIsNone(D.labels(9)[6])
        self.assertEqual(D.labels(9)[9],(3,2))
    def test_labels_retain_depth(self):
        m=D.labels(73)
        for n,mark in enumerate(m):
            if mark:self.assertEqual(n,mark[0]**mark[1])
    def test_log_bounds_and_reversal(self):
        for n in (2,3,5,12,51,1009):
            a,b=D.log_interval_ratio(n)
            self.assertLess(a,b)
            self.assertLessEqual(b-a,1)
            u,v=D.log_interval_ratio(n*n)
            self.assertTrue(D.intersects((2*a,2*b),(u,v)))
    def test_exact_clock_lag_factorial_and_inverse(self):
        d=D.factorial_receipt(137)
        for j in range(1,8):
            self.assertEqual(d['inverse'][2**j],2**(j-1))
    def test_critical_energy_lag_holdouts(self):
        m=D.prefix_logs(D.labels(777))
        for x in (17,129,777):
            e=D.window_energy(m,x);v=D.window_energy(m,x,True)
            self.assertLessEqual(Q(29,100)**2*e[1],v[0])
            self.assertLessEqual(v[1],Q(171,100)**2*e[0])
    def test_independent_positive_boxes_holdout(self):
        m=D.prefix_logs(D.labels(38))
        for lag in (True,False):
            a=D.window_energy(m,38,lag);b=D.quadrature_enclosure(m,38,24,lag)
            self.assertTrue(b[0]<=a[0]<=a[1]<=b[1])
    def test_origin_and_fake_composite(self):
        m=D.labels(20);a=D.prefix_logs(m);b=D.prefix_logs(m,fake_at=6)
        self.assertEqual(a[:6],b[:6]);self.assertNotEqual(a[6],b[6])
        self.assertEqual(D.window_energy(a,2), (D.SCALE,D.SCALE))
        self.assertEqual(D.window_energy(a,2,True),(D.SCALE,D.SCALE))
    def test_power_complement(self):
        m=D.labels(567)
        a,b,c=[D.prefix_logs(m,mode) for mode in ('full','primitive','powers')]
        self.assertEqual(a,[(u+x,v+y) for (u,v),(x,y) in zip(b,c)])
    def test_odd_factorial_carry(self):
        r=D.factorial_receipt(15)['rows'][-1]
        self.assertGreater(int(r['lower_carry']),1)
        self.assertEqual(int(r['factorial_ratio']),int(r['lower_carry'])*int(r['ratio']))
    def test_receipt_replay(self):
        self.assertEqual(json.loads(json.dumps(D.receipt())),json.loads((P/'RESULTS.json').read_text()))
    def test_invalid_domains(self):
        with self.assertRaises(ValueError):D.labels(0)
        with self.assertRaises(ValueError):D.window_energy(D.prefix_logs(D.labels(3)),4)
        with self.assertRaises(ValueError):D.log_interval_ratio(1,2)

if __name__=='__main__':unittest.main()
