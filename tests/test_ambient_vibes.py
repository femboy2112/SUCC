from fractions import Fraction as F
import importlib.util
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
    s=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(s);sys.modules[name]=m;s.loader.exec_module(m);return m
V=load('ambient_vibes_probe',ROOT/'research/2026-12-23/ambient_vibes/probe.py')
R=load('relationis_vibes_check',ROOT/'research/2026-12-22/principia_relationis/probe.py')

class VibesTests(unittest.TestCase):
    def test_distance_matrix(self):
        self.assertEqual(V.K,((0,F(3,8),F(1,2)),(F(3,8),0,F(3,8)),(F(1,2),F(3,8),0)))
    def test_green_native(self):
        p=(F(1,5),F(1,2),F(3,10));q=(F(2,5),F(1,5),F(2,5))
        self.assertEqual(V.green(p,q),R.green(dict(zip(V.PHASES,p)),dict(zip(V.PHASES,q))))
    def test_risk_variance_decomposition(self):
        p=(F(1,2),F(0),F(1,2)); h=(F(1),F(0),F(0))
        self.assertEqual(V.risk(p),F(1,4))
        self.assertEqual(V.green(p,h),F(1,8))
        self.assertEqual(V.uncertainty(p),F(1,8))
        self.assertEqual(V.risk(p),V.green(p,h)+V.uncertainty(p))
    def test_pure_states(self):
        for i in range(3):
            p=tuple(F(j==i) for j in range(3))
            self.assertEqual(V.uncertainty(p),0)
            self.assertEqual(V.risk(p),V.K[i][0])
    def test_independent_latent_path_oracle(self):
        for x in [('normal','warning','severe'),('normal',None,'severe'),('warning','warning','normal')]:
            series,mass=V.trace(x); expected,z=V.brute_joint(x)
            self.assertEqual(series[-1],expected);self.assertEqual(mass,z)
    def test_missing_is_prediction_not_zero_risk(self):
        z,_=V.trace(('normal',None)); self.assertEqual(z[-1],V.predict(z[0],V.NOMINAL))
    def test_freshness_and_attestation_fail_closed(self):
        p=(F(1),F(0),F(0))
        self.assertEqual(V.age_status(p,0),'HEALTHY')
        for age in (None,-1,4):self.assertEqual(V.age_status(p,age),'UNKNOWN')
        self.assertEqual(V.age_status(p,0,False),'UNKNOWN')
        self.assertEqual(V.age_status(None,0),'UNKNOWN')
    def test_nominal_history_improves_proper_scores(self):
        r=V.exhaustive(5,V.NOMINAL);m=r['forecast_metrics']
        self.assertGreater(r['true_posterior_green_gain'],0)
        for k in m['history']:self.assertLess(m['history'][k],m['snapshot'][k])
    def test_deterioration_and_gap(self):
        r=V.cases();self.assertEqual(r['normal'][-1]['verdict'],'HEALTHY')
        self.assertEqual(r['deterioration'][-1]['verdict'],'CRITICAL')
        self.assertEqual(r['silent_gap'][-1]['verdict'],'UNKNOWN')
        self.assertEqual(r['invalid_attestation'][0]['verdict'],'UNKNOWN')
    def test_stuck_sensor_nonidentifiability(self):
        r=V.cases();self.assertEqual(r['normal'],r['stuck_normal_ground_truth_critical'])
        self.assertEqual(V.trace(('normal',)*6,V.STUCK)[0][-1],(0,0,1))
        hold=V.exhaustive(6,V.STUCK)
        self.assertGreater(hold['forecast_metrics']['history']['brier'],1)
        self.assertGreater(hold['forecast_metrics']['history']['log_nats'],hold['forecast_metrics']['snapshot']['log_nats'])
    def test_evidence_update_separate_from_health(self):
        gap=V.cases()['silent_gap']
        for row in gap[-4:]:
            self.assertEqual(row['update_green_exact'],'0')
            self.assertEqual(row['update_kl_nats'],0)
        self.assertNotEqual(gap[-1]['normalized_risk'],gap[-5]['normalized_risk'])
    def test_large_rational_receipt_reproducible(self):
        a=F(2**1200+3,2**1000+7)
        v=V.rational_receipt(a)
        self.assertEqual(v,V.rational_receipt(a))
        self.assertNotEqual(v,V.rational_receipt(a+1))
        self.assertEqual(V.rational_receipt(F(1,3)),'1/3')
    def test_same_target_held_out_law(self):
        z=V.exhaustive(5,V.SHIFTED);self.assertGreater(z['true_posterior_information_gain_nats'],0)
        self.assertEqual(z['mass_exact'],'1')

if __name__=='__main__':unittest.main()
