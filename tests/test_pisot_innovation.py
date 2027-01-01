"""Independent exact PI certificate checks and hostile source controls."""
from pathlib import Path
from itertools import product
from dataclasses import replace
from fractions import Fraction as Q
import sys
import unittest

HERE=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_innovationis_pisotianae"
sys.path.insert(0,str(HERE))
import innovation as pi


class TestPisotInnovation(unittest.TestCase):
    def test_finite_certificate_and_mutations(self):
        for c in (pi.JOINT,pi.TERNARY):
            self.assertEqual(c.verify()["edges"],c.modulus**2)
            self.assertEqual(pi.bellman(c),c.potential)
            for r,a in product(range(c.modulus),range(1,c.modulus+1)):
                s,i,z=c.transition(r,a)
                self.assertEqual(c.transition(r,a+3*c.modulus),
                                 (s,i,z+3*c.modulus*c.valuation_weight))
            with self.assertRaises(ValueError):
                replace(c,target=c.target+1).verify()
        self.assertEqual((pi.JOINT.root,pi.TERNARY.root),(30,3))

    def test_rank_tape_and_full_signed_reconstruction(self):
        for n in range(1,5):
            for w in product(range(1,5),repeat=n):
                r=pi.compile_word(w);C=int(r["mark"].C)
                self.assertEqual(C,pi.pa.P_word(pi.pa.bits(w),3))
                self.assertEqual(pi.decode_defects(r["tape"]),(w,r["mark"]))
                self.assertGreaterEqual(612*r["joint"]["I"],387*n+r["E"])
                self.assertGreaterEqual(153*r["ternary"]["I"],81*n+r["E"])
                # Second independent rank residue computation directly in O.
                for i,d in enumerate(r["tape"]):
                    self.assertEqual(pi.pa.integer_class(d.rank,2)!=0,bool(r["joint"]["flags"][i]))
                    self.assertEqual(d.numerator,d.mark.C*d.scale)
        r=pi.compile_word((1,3,2))
        d=r["tape"][1]
        with self.assertRaises(ValueError):
            pi.decode_defects(r["tape"][:1]+(replace(d,numerator=d.numerator+1),)+r["tape"][2:])

    def test_depth_two_alias_with_same_unwrapped_total_rank(self):
        a=(1,38);b=(37,2)
        r=pi.actual(pi.pa.source_cylinder(a),a)
        s=pi.actual(pi.pa.source_cylinder(b),b)
        self.assertEqual((r["mark"].n,r["mark"].V),(s["mark"].n,s["mark"].V))
        self.assertEqual(r["joint"]["residues"],s["joint"]["residues"])
        self.assertEqual(r["ternary"]["residues"],s["ternary"]["residues"])
        self.assertEqual([pi.pa.integer_class(d.rank,2) for d in r["tape"]],
                         [pi.pa.integer_class(d.rank,2) for d in s["tape"]])
        self.assertEqual([int(r["mark"].C),int(s["mark"].C)],[5,3+2**37])
        self.assertNotEqual(r["tape"],s["tape"])
        self.assertEqual(pi.paid_flags(r,7),pi.paid_flags(s,7))
        self.assertNotEqual(pi.decode_defects(r["tape"]),pi.decode_defects(s["tape"]))

    def test_rank_optimality_and_lower_depth_control(self):
        # Two exact zero-slack cycles, then exact mixture at Fibonacci cap.
        for w,c,expected in [((1,1,1),pi.JOINT,2),((13,),pi.JOINT,0),
                             ((1,1,1),pi.TERNARY,2),((4,),pi.TERNARY,0)]:
            rr=pi.rank_receipt(w,c)
            self.assertEqual((rr["I"],rr["margin"],rr["residues"][-1]),(expected,0,0))
        j=pi.rank_receipt((1,)*129+(13,)*7,pi.JOINT)
        t=pi.rank_receipt((1,)*27+(4,)*7,pi.TERNARY)
        self.assertEqual((j["E"],j["n"],j["I"],j["margin"]),(0,136,86,0))
        self.assertEqual((t["E"],t["n"],t["I"],t["margin"]),(0,34,18,0))
        for n in (1,3,12,30):
            r=pi.actual(2**(n+1)-1,(1,)*n)
            self.assertEqual(min(r["source"]["states"]),r["source"]["states"][0])
            self.assertTrue(all(not any(pi.pa.ports(d.rank,1,1)) for d in r["tape"]))
        # Root is a real cycle; cannot apply distinct-departure budget to it.
        r=pi.actual(1,(2,)*5)
        self.assertEqual(r["source"]["states"],(1,)*6)
        with self.assertRaises(ValueError):pi.floor_debt(r)
        with self.assertRaises(ValueError):pi.injective_budget(r)

    def test_literal_no_descent_prefix_debt_and_norm(self):
        count=0;distinct=0
        for x in range(1,256,2):
            w=pi.literal_word(x,14)
            y=x;prefix=[]
            for a in w:
                y=(3*y+1)//2**a
                if y<x:break
                prefix.append(a)
            if not prefix:continue
            r=pi.actual(x,tuple(prefix),source_id=f"literal:{x}")
            rows=pi.norm_budget(r)
            self.assertEqual(len(rows),len(prefix))
            if x>=13:
                d=pi.floor_debt(r);self.assertGreater(d["strict_debt_margin"],0);count+=1
            if x>=5 and len(set(r["source"]["states"][:-1]))==len(prefix):
                pi.injective_budget(r);distinct+=1
        self.assertGreater(count,40);self.assertGreater(distinct,40)
        with self.assertRaises(ValueError):pi.norm_budget(pi.actual(13,(3,)))

    def test_admission_and_paid_growth(self):
        r=pi.actual(15,(1,1,1))
        self.assertEqual(pi.paid_flags(r,7)["flags"],r["ternary"]["flags"])
        with self.assertRaises(ValueError):pi.paid_flags(r,6)
        # Actual paid depth from exact norm (smaller than uniform ceiling);
        # all computations of the uniform deeper ceiling remain marked.
        for i,d in enumerate(r["tape"]):
            k=1
            while 3**k<=abs(d.rank.norm()):k+=1
            epoch=pi.first_birth(3,k)
            self.assertTrue(pi.mask_single(r,i,k,epoch)["rank_residue"])
            with self.assertRaises(ValueError):pi.mask_single(r,i,k,epoch-1)

    def test_quiet_rail_and_real_sharp_family(self):
        self.assertEqual(tuple(pi.silence_letter(k) for k in range(1,5)),(1,13,157,1237))
        for k in range(2,6):
            a=pi.silence_letter(k)
            self.assertEqual((a*a-7*a-6)%6**k,0)
            self.assertGreaterEqual(a*a-7*a-6,6**k)
        for high in (4,13):
            for v in (1,2,4):
                r=pi.sharp_family(high,v)
                self.assertGreaterEqual(r["terminal"],r["source"])
                self.assertEqual(3*r["u"]+v,r["n"])
                self.assertEqual(2*r["u"],r["I"])
        w=(13,)*6;x=pi.pa.source_cylinder(w)
        r=pi.actual(x,w)
        self.assertEqual(pi.quiet_runs(r,2),((0,6,13,42),))
        self.assertGreaterEqual(x,2**42)


if __name__=="__main__":
    unittest.main()
