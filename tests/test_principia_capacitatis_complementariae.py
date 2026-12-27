"""Independent geometry and native CRT calibration controls."""
import importlib.util
import math
import unittest
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parents[1]/"research"/"2026-12-24"/"principia_capacitatis_complementariae"
sp=importlib.util.spec_from_file_location("pc_probe",HERE/"probe.py")
pc=importlib.util.module_from_spec(sp)
sp.loader.exec_module(pc)


class ComplementaryCapacity(unittest.TestCase):
    def test_independent_polygon_bounds_and_nesting(self):
        last=pc.circle(0)["circumference"]
        self.assertLess(last[0]**2,32+F(1,10**4))
        self.assertGreater(last[0]**2,32-F(1,10**4))
        self.assertEqual(last[1],8)
        for n in (1,2,3,8,17,65,129):
            d=pc.circle(n)
            lo,hi=d["circumference"]
            self.assertLess(hi-lo,F(5,4**n))
            self.assertLessEqual(last[0],lo)
            self.assertLessEqual(hi,last[1])
            last=[lo,hi]
        # Different construction, independently enclosed series; BBP identity dependency.
        a,z=pc.tail_interval(0,130)
        lo,hi=pc.normalize(129)
        self.assertLessEqual(lo,a)
        self.assertLessEqual(z,hi)

    def test_true_and_fixed_wrong_raw_one_turn(self):
        lo,hi=pc.normalize(96)
        a,upper=pc.tail_interval(0,24)
        self.assertLess(a,lo)
        self.assertLess(hi,upper)
        for s in (F(1,17),-F(1,17),F(1),F(-1)):
            self.assertTrue(a+s>hi or upper+s<lo)
        # Distinct raw integer winding, identical unit-circle phase.
        self.assertEqual((a+1)%1,a%1)
        self.assertNotEqual(a+1,a)

    def test_native_protected_complement_holdout(self):
        for J in (73,193,511):
            d=pc.decode(J)
            self.assertEqual(d["shift_range"],[0,0])
            self.assertEqual(d["selected"],d["direct_audit"])
            self.assertGreater(d["M"],1)
            self.assertLess(d["screen"][1]-d["screen"][0],F(1,d["M"]))
            self.assertTrue(all(not d["screen"][0]<=x<=d["screen"][1] for x in d["rejected"]))

    def test_exact_lattice_capacity_and_seams(self):
        for Q in (3,17,101):
            for l,h in ((F(-2,17),F(1,9)),(F(1,5),F(1,5)),(F(-1),F(1))):
                base=F(2,7)
                lo,hi=pc.lattice_interval(l,h,base,Q)
                actual=[j for j in range(-2*Q,2*Q+1) if l<=base+F(j,Q)<=h]
                self.assertEqual(actual,list(range(lo,hi+1)))
                self.assertLessEqual(len(actual),1+pc.cs.floor(Q*(h-l)))

    def test_hostile_same_envelope_and_holdout(self):
        for B,k in ((512,1),(768,2)):
            d=pc.nearzero(B,k)
            self.assertGreater(d["certain_suffix_pairs"],0)
            self.assertLess(d["lock_bound"],d["radius"])
            self.assertLess(d["amplified_entry"],F(1,B*B))
            self.assertLess(-d["seed"],d["entry_margin"])
            self.assertEqual(math.gcd(int(d["Q"]),2*math.prod(d["active"])),1)
            # All those controls are varying wrong seeds; do not mutate true history.
            self.assertNotEqual(d["seed"],0)
            self.assertTrue(d["source_entry"][0]+d["seed"]<=d["geometry"]["normalized"][0])
            self.assertTrue(d["geometry"]["normalized"][1]<=d["source_entry"][1]+d["seed"])

    def test_strong_tracking_log_charge_bound(self):
        # Dense / sparse / clustered source clouds plus wrapped near-seam shifts.
        B=128; M=pc.cs.power_floor(B)[1]; Q=16*M
        r=F(1,M); C=3; shift=F(C,B)
        def distance(x,y):
            d=(x-y)%1
            return min(d,1-d)
        def rank_product(xs):
            return math.prod(1+sum(distance(x,z)<=r for z in xs[:j]) for j,x in enumerate(xs))
        for xs in ([F(i,B) for i in range(B)],
                   [F(0)]*B,[F((i*i+3*i)%B,B) for i in range(B)]):
            ys=[(x+(-1)**i*shift)%1 for i,x in enumerate(xs)]
            self.assertTrue(all(distance(x,y)<=shift for x,y in zip(xs,ys)))
            # The exact product inequality uses e<3 and a finite neighborhood.
            N=min(Q,2*pc.cs.ceil(Q*(r+2*shift))+3)
            cap=3*(F(Q,B)+N)
            u,v=rank_product(xs),rank_product(ys)
            self.assertLessEqual(F(max(u,v),min(u,v)),cap**B)


if __name__=="__main__":
    unittest.main()
