"""Exact holdout probes of the partial Pascal aperture and Oily bridge."""
import importlib.util
import unittest
import json
from pathlib import Path
from math import comb, lcm, prod, isqrt
from fractions import Fraction as Q

P=Path(__file__).resolve().parents[1]/"research/2026-12-23/principia_trianguli_pascaliani"
S=importlib.util.spec_from_file_location("pascaliani",P/"probe.py")
D=importlib.util.module_from_spec(S);S.loader.exec_module(D)

class Pascal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tab=D.rows(321)
        cls.d,cls.cl,cls.marks=D.compile_apertures(cls.tab)
    def test_direct_binomial_holdout(self):
        for n in (97,129,227,321):
            self.assertEqual(self.tab[n],[comb(n,k) for k in range(n+1)])
    def test_prime_depth_and_alias(self):
        self.assertEqual(self.d[6][2],3)
        self.assertEqual(self.d[6][5],1)
        self.assertEqual(self.d[243][242],3)
        self.assertEqual(self.d[243][81],3)
        self.assertEqual(self.d[243][80],9)
    def test_birth_tensor(self):
        for n in (60,128,189,257,321):
            self.assertEqual(prod(self.d[n][k-1]//self.d[n][k] for k in range(1,n+1)),n)
            self.assertEqual(self.d[n][-1],1)
    def test_fixed_rectangle(self):
        for X in (19,127,221,321):
            self.assertEqual(D.fixed_rectangle(self.d,X,X//2),self.cl[X]//self.cl[X//2])
            self.assertEqual(D.fixed_rectangle(self.d,X,X),1)
    def test_adjacent_aperture_pair(self):
        for r in (1,2,5,8):
            for X in (83,191,321):
                a=D.aperture_product(self.d,X,r)
                b=D.aperture_product(self.d,X,r+1)
                self.assertEqual(b,a*self.cl[X//(r+1)])
    def test_partial_aperture_power_mutant(self):
        for n in (35,77,143,257):
            self.assertGreaterEqual(self.d[n][isqrt(n)],self.d[n][n-1])
        self.assertGreater(self.d[77][isqrt(77)],self.d[77][76])
    def test_carry_counts_holdout(self):
        for n,k in ((81,27),(127,63),(243,81),(321,107)):
            for p in (2,3,5,7,11,13,17):
                self.assertEqual(len(D.carry_positions(n,k,p)),D.vp(comb(n,k),p))
    def test_oily_swapped_moments(self):
        for m,k in ((5,17),(11,13),(24,7),(41,23)):
            self.assertEqual(D.oily_moment(m,k),D.oily_polynomial(m,k))
            self.assertEqual(D.oily_moment(m,k)/m**k,D.oily_moment(k,m)/k**m)
            self.assertEqual(D.oily_moment(m,k)/m**k,Q(1,comb(m+k,k)))
    def test_native_four_poles(self):
        for n,b in ((2,11),(15,3),(19,13)):
            lanes,a=D.oily_lanes(n,b)
            self.assertEqual(sum(map(sum,lanes)),a)
            self.assertTrue(all(sum(v)>0 for v in lanes))
    def test_parity_counts_are_multiplier_blind(self):
        for z in (3,5,7):
            self.assertEqual(D.parity_nodes(10,z),self.tab[10])
    def test_energy_inverse_holdout(self):
        logs=D.CO.prefix_logs(self.marks)
        for X in (3,37,191,321):
            a=D.aperture_energy(logs,X,1);b=D.aperture_energy(logs,X,2)
            self.assertEqual(a,D.CO.window_energy(logs,X))
            self.assertLessEqual(Q(29,100)**2*a[1],b[0])
            self.assertLessEqual(b[1],Q(171,100)**2*a[0])
    def test_origin(self):
        logs=D.CO.prefix_logs(self.marks)
        for r in (1,2,3,4):
            self.assertEqual(D.aperture_energy(logs,2,r),(D.CO.SCALE,D.CO.SCALE))
    def test_signed_inverse_and_independent_boxes(self):
        for X in (29,103,321):
            self.assertEqual(D.invert_two(self.d,X),self.cl[X])
        logs=D.CO.prefix_logs(self.marks)
        for r in (2,4):
            a=D.aperture_energy(logs,53,r);b=D.aperture_boxes(logs,53,r,20)
            self.assertTrue(b[0]<=a[0]<=a[1]<=b[1])
    def test_receipt_replay(self):
        self.assertEqual(json.loads(json.dumps(D.receipt())),json.loads((P/"RESULTS.json").read_text()))
if __name__=="__main__":unittest.main()
