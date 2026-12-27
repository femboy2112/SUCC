import importlib.util
from pathlib import Path
import sys
import unittest
from fractions import Fraction as Q
from itertools import product
import random

P=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_reservae_causalis/reserve.py"
spec=importlib.util.spec_from_file_location("reserve_test",P)
R=importlib.util.module_from_spec(spec);sys.modules[spec.name]=R;spec.loader.exec_module(R)

class ReserveTests(unittest.TestCase):
    def test_exact_horizons(self):
        for m,k in product((3,5,13,1001,10**6),(1,2,7,20,39,100)):
            h=R.horizon(k,m);self.assertLessEqual(h,4*k)
            b=Q(4*m,3*m+1);g=Q(3*(m+1),2*(2*m+1));a=Q(2*m+1,m+1)
            self.assertTrue(b**h>2**(k-1) or g**h*a**(k-1)<1)
            self.assertLessEqual(b**(h-1),2**(k-1));self.assertGreaterEqual(g**(h-1)*a**(k-1),1)
    def test_finite_frontier_disjoint_and_complete(self):
        for m,k,X in ((3,1,1023),(3,5,1023),(3,12,1023),(13,6,4095),(1001,10,4095),(3,20,4095)):
            nodes=list(R.frontier(k,m,X))
            hits=set()
            for z in nodes:
                t,mod,lo,hi=R.direct_interval(z.word.labels,m,X)
                self.assertEqual((2*z.word.U+1,2*z.word.P,z.lo,z.hi),(t,mod,lo,hi))
                self.assertIsNotNone(hi)
                self.assertLessEqual(z.mark.n,R.horizon(k,m))
                for q in range(lo,hi+1):
                    x=t+mod*q
                    self.assertNotIn(x,hits);hits.add(x)
                    hit,w,_=R.literal(x,k,m);self.assertTrue(hit);self.assertEqual(w,z.word.labels)
            direct={x for x in range(m|1,X+1,2) if R.literal(x,k,m)[0]}
            self.assertEqual(hits,direct)
            self.assertEqual(sum(z.count(X) for z in nodes),len(hits))
    def test_minima(self):
        for k,x in ((1,3),(2,7),(3,15),(4,27),(10,27),(20,27),(21,703),(25,703),(26,10087),(28,10087),(29,35655),(39,35655)):
            z,_=R.minimum(k);self.assertEqual(z.first,x)
            self.assertTrue(R.literal(x,k)[0])
            self.assertFalse(any(R.literal(y,k)[0] for y in range(3,x,2)))
    def test_hostile_and_renewal(self):
        for k in (5,11,23,47):
            x,w,states=R.free_recharge(k)
            rr=R.renewal(states,w)
            self.assertEqual(rr[1][-1],k-1)
            self.assertEqual(rr[1][3],0)
            self.assertEqual(sum(2-a for a in w),k)
        z,_=R.minimum(20);r=R.authenticate(z)
        self.assertEqual(z.first,27);self.assertEqual(r["raw"]["d"][-1],100)
        self.assertEqual(r["raw"]["q"][2:], [0]*30)
        self.assertEqual(r["raw"]["d"][2],10)
        self.assertGreater(2**20,(27+1)**4)
    def test_native_ports_and_mutation(self):
        row=R.RT.source()
        for k in (2,4,8,20,21):
            z,_=R.minimum(k);p=R.authenticate(z,row=row)
            self.assertEqual(p["raw"]["d"][-1],5*k)
        # equal rank, different chronological carry and source; no rank-only alias.
        a,b=R.GT.mark((1,2)),R.GT.mark((2,1))
        self.assertEqual((a.V,a.n),(b.V,b.n));self.assertNotEqual(a.C,b.C)
        self.assertNotEqual(R.direct_interval((1,2))[0],R.direct_interval((2,1))[0])
        z,_=R.minimum(4)
        with self.assertRaises(AssertionError):R.authenticate(z,x=z.first+2,row=row)
    def test_uniform_carry(self):
        self.assertEqual(R.uniform_carry_constants()["all_harmonic_cap"],32768)
        self.assertEqual(R.finite_origin_lamp(10)["X"],1024)
    def test_density(self):
        last=Q(1)
        for k in range(1,8):
            d,_=R.asymptotic_density(k);f=R.density_by_frontier(k)
            self.assertEqual(d,f["density"]);self.assertLess(d,last);last=d
        for k in (10,40,100):
            d,_=R.asymptotic_density(k);self.assertGreater(d,0)
            self.assertLessEqual(d,3*k*Q(12500,13824)**k)
    def test_random_independent_interval(self):
        rng=random.Random(0xFA57A)
        for _ in range(300):
            x=rng.randrange(3,1<<20)|1;k=rng.randrange(1,25);m=rng.choice((3,13,1001))
            if x<m:continue
            hit,w,states=R.literal(x,k,m);z=R.root(m)
            for i,a in enumerate(w):
                z=R.extend(z,a)
                if states[i+1]<x:
                    self.assertTrue(z is None or not z.contains(x));break
                self.assertIsNotNone(z);self.assertTrue(z.contains(x))
                t,mod,lo,hi=R.direct_interval(w[:i+1],m)
                self.assertEqual((2*z.word.U+1,2*z.word.P,z.lo,z.hi),(t,mod,lo,hi))
            if hit:self.assertEqual(z.r,k)

if __name__=="__main__":unittest.main()
