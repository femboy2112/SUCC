import importlib.util
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import unittest
D=Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_compensationis_triplicis"
s=importlib.util.spec_from_file_location("ct",D/"cofactor.py")
C=importlib.util.module_from_spec(s);s.loader.exec_module(C)

class Compensation(unittest.TestCase):
    def test_general_orbits(self):
        bank=(5,7,11,13,17)
        L,S=C.coset(bank)
        for p in bank:
            for a in range(1,S[p]+3):
                c=C.orbit_certificate(p,a,L,S[p])
                self.assertLessEqual(c["square_bound"],p**a)
        with self.assertRaises(ValueError): C.coset((5,9))
    def test_distinct_stride_survivor(self):
        B=2**200; primes=(5,7,11,13)
        exponents={p:C.val(C.int_power_floor(p,B,1,1),p) for p in primes}
        r=C.derivative_certificate(B,exponents)
        self.assertGreaterEqual(r["plan"]["H"],2)
        self.assertTrue(r["derivatives"])
        for a in r["derivatives"]:
            self.assertGreater(a[r["plan"]["survivor"]],r["plan"]["s"][r["plan"]["survivor"]])
    def test_literal_shallow(self):
        for p,k in ((2,3),(3,1),(5,1),(7,1)):
            self.assertEqual(C.shallow_certificate(p,k)["period"],C.shallow_period(p,k))
    def test_exact_bank_and_parent(self):
        rs=C.bank(12,36,{p:p**2 for p in (5,7,11,13,17)},{2:3,3:2,5:1,7:1})
        parent=C.CC.signed_lane_ports(12,36,{p:p**2 for p in C.CORE})
        for x,y in zip(rs,parent):
            self.assertEqual(x["raw"],y["raw"])
            self.assertEqual({p:x["deep"][p] for p in C.CORE},y["ports"])
            self.assertEqual(x["raw"],x["complement"]+sum(x["deep"].values())+sum(x["shallow"].values()))
        with self.assertRaises(ValueError): C.bank(1,3,{5:5},{5:1})
    def test_three_way_subsaturated_countermodel(self):
        data=[]
        for b in product(range(2),repeat=3):
            for y in ((0,),(1,)):
                for sign in (1,1,1,-1):
                    data.append((0,y,b,(F(sign*(-1)**sum(b)),F())))
        x=C.contrast(data,2)
        self.assertEqual(x["l1_discrepancy"],0)
        self.assertEqual(x["actual"],(F(1,2),0))
        self.assertEqual(x["reference"],x["actual"])
        self.assertEqual(x["triple_norm_squared"],F(1,4))
        for i in range(3):
            for b in product(range(2),repeat=2):
                self.assertEqual(sum(w[0] for R,y,bs,w in data if bs[:i]+bs[i+1:]==b),0)
    def test_pairwise_control(self):
        samples=[(0,(y,),b,(F((-1)**(b[0]+b[1]+y)),0)) for y in range(2) for b in product(range(2),repeat=3)]
        x=C.contrast(samples,2)
        self.assertEqual(x["actual"],(0,0))
        self.assertEqual(x["triple_norm_squared"],0)
    def test_unbalanced_control(self):
        x=C.contrast([(0,(),(0,0,0),(F(1),F()))],2)
        self.assertEqual(x["l1_discrepancy"],F(7,4))
        self.assertEqual(x["actual"],(1,0))
        self.assertEqual(x["reference"],(F(1,8),0))
    def test_periodic_restart(self):
        for clock in (12,24):
            r=C.periodic_restart(96,clock)
            self.assertTrue(r["predecessor_rejected"])
            self.assertGreater(r["primitive_lower"],0)
            self.assertLess(7*r["error"],r["primitive_lower"])
    def test_actual_cofactor(self):
        r=C.literal_probe(16,(),2,3)
        self.assertLess(r["receiver_error"],F(1,10**6))
        self.assertGreater(r["missing_weight"],0)
        self.assertEqual(r["literal"]["rows"],16)
        self.assertLessEqual(r["gamma_energy"],1)
        self.assertLessEqual(r["gamma"]["max_receiver_norm_squared"],(1+r["receiver_error"])**2)
if __name__=="__main__": unittest.main()
