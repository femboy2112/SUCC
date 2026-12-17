"""PRINCIPIA TRANSPORTUS INTERFERENTIAE: exact rank/current and sweep."""
import importlib.util
import unittest
from pathlib import Path
from fractions import Fraction as Q

P=Path(__file__).resolve().parents[1]/"research/2026-12-16/principia_stress_transport/probe.py"
spec=importlib.util.spec_from_file_location("bbp_stress_transport",P)
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)

class StressTransportTests(unittest.TestCase):
    def test_rank_current_controls(self):
        self.assertEqual(p.controls(),135)
    def test_independent_source(self):
        self.assertEqual(p.independent_small(97),97)
    def test_exact_sweep(self):
        for B in (5,8,16):
            D,x,v,H,q,r=p.arithmetic(3*B+1)
            h=H[-1];w=[a//(D//h) for a in v]
            S,G,J=p.sweep(w,h,B,check=True)
            self.assertLessEqual(8*S,16*G/B**2-B)
    def test_refractory_and_rank_flux(self):
        a=p.direct_transport(8,"raw",1)
        b=p.direct_transport(16,"cofactor",1)
        self.assertGreater(a["minimum_refractory"],0)
        self.assertGreater(b["minimum_refractory"],0)
    def test_new_birth_and_mask(self):
        D,x,v,H,q,r=p.arithmetic(3*31+1)
        a=p.birth_checks(31,D,x,full=True)
        b=p.birth_checks(31,D,x,m=16*257*269,full=True)
        self.assertEqual(a["max_tie"],1)
        self.assertGreater(a["exact_pair_den_checks"],0)
        self.assertGreater(b["exact_pair_den_checks"],0)
    def test_exact_wrong_origin(self):
        x=p.summaries(16)
        self.assertGreater(float(x["wrong_origin_stress_per_depth"]),0.16)
    def test_radix_routing(self):
        for xs in ([Q(0),Q(1,16),Q(7,11),Q(7,11)], [Q(1,7),Q(2,7),Q(4,7)]):
            N=len(xs);a=[(16*x).__floor__() for x in xs];y=[p.frac(16*x) for x in xs]
            d,J,F=p.ranks(xs);e,K,G=p.ranks(y)
            def rank(z,x):return sum(Q(1) if t<x else Q(1,2) if t==x else Q(0) for t in z)
            c=[A-p.mean(a)+Q(15,2)-(16*rank(xs,x)-rank(y,Y))/N for x,Y,A in zip(xs,y,a)]
            self.assertEqual(e,[16*x-z for x,z in zip(d,c)])
            self.assertEqual(J-K/256,p.mean([x*z for x,z in zip(d,c)])/4-p.mean([z*z for z in c])/128+F-G/256)
    def test_tie_floor(self):
        d,J,F=p.ranks([Q(0),Q(0),Q(1,2)])
        self.assertEqual(F,Q(9,162))
        self.assertEqual(J,2*p.mean([a*a for a in d])+F)

if __name__=="__main__":unittest.main()
