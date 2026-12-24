from pathlib import Path
from fractions import Fraction as Q
from math import prod
import importlib.util
import unittest

p=Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_bernoulli_euler/probe.py'
s=importlib.util.spec_from_file_location('bern_probe',p);R=importlib.util.module_from_spec(s);s.loader.exec_module(R)
class BernoulliEuler(unittest.TestCase):
    def test_bernoulli_period(self):
        self.assertEqual(R.B2(Q(1,3)),R.B2(Q(4,3)))
        self.assertEqual(R.B2(Q(1,2)),-Q(1,12))
    def test_fast_against_pairwise(self):
        for y in ([Q(0),Q(1,2)], [Q(1,7),Q(3,5),Q(-2,9),Q(8,3)], [Q(i,17) for i in range(17)]):
            self.assertEqual(R.green(y),R.direct_green(y))
    def test_empty(self):
        with self.assertRaises(ValueError):R.green([])
    def test_grid_scaling(self):
        for m in (1,3,9,25,225):
            self.assertEqual(R.green([Q(i,m) for i in range(m)]),Q(1,6*m*m))
    def test_independent_product(self):
        self.assertEqual(R.controls()['product']['center_transverse'],'0')
    def test_coherent(self):
        c=R.controls()['coherent'];self.assertEqual(c['center_green'],'1/6')
        self.assertEqual(c['center_transverse'],'112/675')
    def test_reinforce(self):
        self.assertEqual(R.controls()['reinforce']['center_transverse'],'0')
    def test_trace_split_bound(self):
        b=R.budget([Q(0),Q(1,7),Q(3,17)],[Q(0)]*3,5)
        self.assertGreaterEqual(Q(b['center_transverse']),0)
    def test_interval(self):
        y=[Q(1,3),Q(4,7),Q(0)];e=[Q(1,100)]*3
        lo,hi=R.green_interval(y,e)
        exact=R.green([x+t for x,t in zip(y,[Q(1,110),Q(-1,120),Q(1,120)])])
        self.assertTrue(lo<=exact<=hi)
    def test_jordan_identity(self):
        for n in (1,3,5,15,81,225):
            self.assertEqual(sum(R.jordan2(d) for d in R.E.divisors(n)),n*n)
    def test_fold_mean_euler(self):
        for D in (1,5,15,81,225):
            for K in (2,7,16,31):
                self.assertLessEqual(R.fold_mean(K,D),R.euler_bound(D))
    def test_euler_factor_product(self):
        for D in (3,5,15,81,225):
            x=prod((Q(1,p**s)*(1+Q(1,p)-Q(1,p**(s+1))) for p,s,_ in R.E.U.powers(D)),start=Q(1))
            self.assertEqual(x,R.euler_bound(D))
    def test_sqrt(self):
        for x in (Q(),Q(1,6),Q(9,4)):
            self.assertGreaterEqual(R.sqrt_upper(x)**2,x)
    def test_conditional_cost_null(self):
        coords=[(i,j) for i in range(3) for j in range(2)]
        r=[Q(j,5) for i,j in coords]
        self.assertEqual(R.conditional_cost(r,coords,(0,),[Q()]*len(r))[0],0)
    def test_native_holdout(self):
        c=R.native_case([],[(3,2),(5,2)],3,15)
        self.assertEqual(len(c['pairs']),3)
        self.assertEqual(len(c['raw_n_coords_floor_error']),c['L']+c['K']-1)
        self.assertTrue(all(Q(x['transverse'][0])>=0 for x in c['pairs']))
    def test_calibration(self):R.E.C.calibrate()
if __name__=='__main__':unittest.main()
