import unittest
import random
from fractions import Fraction as Q
from pathlib import Path
from dataclasses import replace
from itertools import product
import sys
import importlib.util
P=Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_orientationis_mixtae/orientation.py"
sp=importlib.util.spec_from_file_location("test_orientation",P)
O=importlib.util.module_from_spec(sp);sys.modules[sp.name]=O;sp.loader.exec_module(O)

class Mixed(unittest.TestCase):
    def test_gauss_and_mixed_energy(self):
        self.assertEqual(O.gauss_square(11)*O.gauss_square(13),-143)
        for d in range(143):
            e=O.mixed_report(d)
            for sign in (-1,1):
                self.assertEqual(O.direct_energy(d,sign),O.tensor_reduce({(0,0):e["energy_plus"]}))
            self.assertEqual(O.mixed_report(-d)["oriented"],-e["oriented"])
        self.assertEqual({O.mixed_report(d)["energy_plus"] for d in range(143)},{0,119,130,132})
    def test_prime_power_alias(self):
        for p in (11,13):
            for r in (1,2,3):
                for d in (-p**r,-p**(r-1),-60,-5,0,1,2,p**(r-1),p**r):
                    O.prime_direct(p,r,d)
        for r,s in product(range(1,5),repeat=2):
            self.assertEqual(O.mixed_report(2,r,s),O.mixed_report(-60,r,s))
        self.assertEqual(O.kick(1)["debt"],21)
        self.assertEqual(O.kick(6)["debt"],-149)
        # Both are authentic above-core turns, not merely formal words.
        for a in (1,6):
            m=O.GT.Mark.step(a);x=2*(m.P*30+O.GT.address(m)["U"])+1
            h=O.prefix_history(x,1);self.assertEqual(h["word"],(a,));self.assertTrue(h["above"])
    def test_fixed_depth_alias(self):
        for r,s in ((1,1),(2,1)):
            a,b=O.integer_alias(1,r,s)
            self.assertGreater(55-34*a,0);self.assertLess(55-34*b,0)
            self.assertNotEqual(4-2**a,4-2**b)
    def test_signed_commutator(self):
        for a in range(1,65):
            z=O.kick(a)
            self.assertEqual(z["P"],2**a)
            self.assertEqual(z["t"],Q(1,2**a)-Q(1,4))
            if a<24:O.perm_commutator(a)
            self.assertLessEqual(z["debt"],z["u2"])
            self.assertLessEqual(z["u2"],z["u1"])
        self.assertEqual(O.kick(1)["d"],1);self.assertEqual(O.kick(2)["d"],0)
    def test_aperture(self):
        r=O.RT.odd_source(1,1)
        a=O.mixed_index(2,60,1,1,r);b=O.mixed_index(-60,60,1,1,r)
        self.assertNotEqual(a["index"],b["index"])
        self.assertEqual(b["decoded"],-60)
        with self.assertRaises(ValueError):O.mixed_index(-60,72,1,1,r)
        with self.assertRaises(ValueError):O.mixed_index(-60,60,2,2,r)
        row=O.RT.source()
        for a in (1,2,3,6,20,128):
            self.assertEqual(O.kick_port(a,row)["a"],a)
        # Retain full event, reject carry mutation.
        h=O.prefix_history(27,8);e=h["event"]
        with self.assertRaises(ValueError):O.RT.marked_polar(replace(e,C=e.C+143),())
    def test_chronological(self):
        rng=random.Random(1128)
        for j in range(64):
            x=2*rng.randrange(1,2**20)+1;n=rng.randrange(1,24)
            h=O.prefix_history(x,n)
            self.assertEqual(h["event"].E,h["E"])
            self.assertEqual(h["event"].C,h["marks"][-1].C)
            self.assertEqual(O.gamma(h)["E"][-1],h["E"])
            if j<12:
                row=O.RT.source();p=O.RT.ports(h["word"],h["event"].q,row)
                self.assertEqual(p["C"],h["event"].C)
        for n in (3,8,16,32):
            h=O.all_ones(n)
            self.assertFalse(h["descent"]);self.assertFalse(h["certificate"])
    def test_gate_controls(self):
        h=O.prefix_history(13,3)
        self.assertTrue(h["certificate"]);self.assertTrue(h["core_certificate"])
        self.assertIn(1,h["states"])
        h=O.all_ones(8)
        self.assertFalse(h["certificate"]);self.assertFalse(h["core_certificate"])
        self.assertFalse(h["descent"])
        # A successful real descent need not be certified by this sufficient gate.
        h=O.prefix_history(3,2)
        self.assertTrue(h["descent"]);self.assertFalse(h["certificate"])
    def test_haar_and_finite_window(self):
        c=O.concentration();self.assertLess(c["weak"],1);self.assertLess(c["strong"],Q(987,1000))
        for n in (1,4,12,30,64):
            hist=O.geometric_class_distribution(n);bad=Q(sum(w for d,w in hist.items() if d>=0),4**n)
            self.assertLessEqual(bad,c["strong"]**n)
        # Exact enumeration of ALL residues in a bounded cylinder window,
        # independent direct odd-step loop instead of PP word builder.
        for n,D in ((2,7),(4,10),(6,12)):
            actual={};bad=0
            for x in range(1,2**(D+1),2):
                y=x;V=U=0;desc=x==1
                for _ in range(n):
                    z=3*y+1;a=(z&-z).bit_length()-1;y=z//2**a
                    V+=a;U+=55-34*min(a,3);desc|=y<x or y==1
                if V<=D:actual[U]=actual.get(U,0)+1
                if not desc:bad+=1
            self.assertEqual(actual,O.bounded_cylinder_counts(n,D))
            if n>=max(O.core_budget().values()):self.assertLessEqual(Q(bad,2**D),O.finite_window_bound(n,D))
        self.assertLessEqual(max(O.core_budget().values()),6)

if __name__=="__main__":unittest.main()
