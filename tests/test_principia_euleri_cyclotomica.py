from pathlib import Path
from fractions import Fraction as Q
from math import prod
from itertools import product
import importlib.util
import unittest
p=Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_euleri_cyclotomica/probe.py'
s=importlib.util.spec_from_file_location('eul_probe',p);R=importlib.util.module_from_spec(s);s.loader.exec_module(R)
class Euleri(unittest.TestCase):
    def test_cyclotomic(self):
        for n in (1,2,3,4,6,12,21):
            self.assertEqual(prod(R.cyclo_value(d) for d in R.divisors(n)),16**n-1)
    def test_lte(self):
        for p in (2,3,5,7,11,17):
            for k in (1,2,3,8,12,27):
                self.assertEqual(R.lag_valuation(p,k,45,2,3),R.vp(45*16**6*(16**k-1),p))
    def test_order(self):
        for p,s in ((3,4),(5,3),(7,2),(17,2)):
            q=p**s;t=R.order_depth(p,s)
            self.assertEqual(pow(16,t,q),1)
            self.assertTrue(all(pow(16,d,q)!=1 for d in R.divisors(t)[:-1]))
    def test_actual_atoms(self):
        for p,s in ((3,3),(5,3),(7,1),(11,2)):
            a=R.atom(p,s);self.assertEqual(R.vp(a['numerator'],p),0)
            self.assertEqual(a['q'],p**s)
    def test_completed_shell(self):
        for a in [(3,1),(3,2),(5,1)]:
            c=R.shell_certificate(*a)
            self.assertEqual(c['period_bound']%c['minimal_completed_period'],0)
            self.assertIn([c['period_bound'],1,'1'],c['lag_residual_denominators'])
    def test_crt_product(self):
        c=R.chart([],[(3,3),(5,3)])
        self.assertEqual((c['M'],c['L'],c['fold_modulus']),(16,225,15))
        self.assertEqual(len({R.coords(c,i) for i in range(c['L'])}),225)
    def test_folds(self):
        c=R.chart([],[(3,3),(5,3)])
        for d,active in [(1,[3,5]),(3,[5]),(5,[3]),(15,[])]:
            self.assertEqual(R.pure_lag(c,d)[0],active)
    def test_declared_old_bank(self):
        c=R.chart([(3,1)],[(3,4),(5,3)])
        self.assertEqual((c['M'],c['L'],c['fold_modulus']),(144,75,5))
    def test_overlap_rejected(self):
        with self.assertRaises(ValueError):R.chart([(3,1)],[(3,1)])
    def test_same_prime_rejected(self):
        with self.assertRaises(ValueError):R.chart([],[(3,2),(3,3)])
    def test_fold_pair_count(self):
        for K in (2,7,16,31):
            for D in (1,3,5,15):
                count=sum((j-i)%D==0 for j in range(K) for i in range(j))
                self.assertEqual(R.folded_pairs(K,D),Q(count,K*(K-1)//2))
                self.assertLessEqual(R.folded_pairs(K,D),Q(1,D))
    def test_interaction(self):
        v={(i,j):Q((-1)**(i+j)) for i,j in product(range(2),repeat=2)}
        self.assertEqual(R.interaction(v,(2,2),(0,1)),v)
    def test_additive_interaction_null(self):
        v={(i,j):Q(i+2*j) for i,j in product(range(3),range(5))}
        self.assertTrue(all(x==0 for x in R.interaction(v,(3,5),(0,1)).values()))
    def test_incomplete_grid_rejected(self):
        with self.assertRaises(ValueError):R.interaction({(0,0):Q(1)},(2,2),(0,))
    def test_native_holdout(self):
        c=R.native_case([],[(3,3),(5,2)],[1,3])
        self.assertTrue(c['lags'][0]['pure_vacuum_exact_zero'])
        self.assertFalse(c['lags'][1]['pure_vacuum_exact_zero'])
    def test_inherited_precision(self): R.C.calibrate()
    def test_coherent_counterexample(self):
        c=R.chart([],[(3,3),(5,2)])
        active,X,his=R.pure_lag(c,1)
        self.assertTrue(active)
        for i,x in enumerate(X):
            W=R.value(c,R.coords(c,i+1))-R.value(c,x)
            self.assertEqual((W-W)%1,0)
if __name__=='__main__':unittest.main()
