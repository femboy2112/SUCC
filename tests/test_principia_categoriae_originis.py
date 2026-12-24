"""Adversarial checks for exact categorical certificates (not conjecture tests)."""
import importlib.util
import sys
import unittest
from pathlib import Path
from itertools import product

P = Path(__file__).resolve().parents[1] / "research/2026-12-21/principia_categoriae_originis/probe.py"
spec = importlib.util.spec_from_file_location("categoria_originis_probe", P)
p = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = p
spec.loader.exec_module(p)


class OriginCategoryTests(unittest.TestCase):
    def test_whole_chart_and_holdouts(self):
        wl = (1,0,0,0,1)
        wr = (1,1,0,0)
        L = p.chain(p.Line(32,5),wl)
        R = p.chain(p.Line(16,3),wr)
        self.assertEqual(L[-1],R[-1])
        for q in [0,1,17,379,2**64+1,10**90]:
            m = 16*q+3
            cert = p.meeting_certificate(2*m-1,m,wl,wr)
            self.assertEqual(p.boundary(cert),{2*m-1:-1,m:1})
            self.assertEqual(p.integer_word(m,4)[1],9*q+2)
        with self.assertRaises(ValueError):
            p.chain(p.Line(32,5),(0,0,0,0,1))
        with self.assertRaises(ValueError):
            p.chain(p.Line(1,5),(1,))
        with self.assertRaises(ValueError):
            p.chain(p.Line(2,0),(0,))

    def test_independent_word_polynomial(self):
        for depth in range(9):
            for n in range(2**depth,2**(depth+1)):
                w,v = p.integer_word(n,depth)
                a,b,d = p.independent_affine(w)
                self.assertEqual(a*n+b,d*v)
                self.assertEqual(p.chain(p.Line(2**depth,n),w)[-1],
                                 p.Line(a,v))

    def test_singleton_and_impossible_uniform_at_two(self):
        left = p.chain(p.Line(16,3),(1,1,0,0))[-1]
        self.assertEqual(left,p.Line(9,2))
        self.assertEqual(p.equality_fiber(left,p.Line(8,2)),("point",0))
        self.assertEqual(p.equality_fiber(left,p.Line(8,3)),("point",1))
        self.assertEqual(p.equality_fiber(left,p.Line(7,3)),("empty",None))
        self.assertEqual(p.equality_fiber(left,p.Line(9,3)),("empty",None))
        self.assertEqual(p.equality_fiber(left,left),("all",None))
        a,b=3,2
        a=p.t(a)
        for _ in range(80):
            self.assertNotEqual(a,b)
            a,b=p.t(a),p.t(b)
        # Explicit proof in OC-04 handles all lengths; this is a finite guard.
        with self.assertRaises(ValueError):
            p.meeting_certificate(3,2,(1,1,0),())

    def test_auxiliary_boundary_obstruction(self):
        for R in range(1,20):
            m=3*2**R
            self.assertEqual(p.integer_word(m,R)[0],(0,)*R)
            self.assertEqual(p.integer_word(2*m-1,R)[0],(1,)*R)
            a,b,d=p.independent_affine((1,)*R)
            self.assertEqual(-a+b,-d)

    def test_discovery_exact_and_not_coverage(self):
        rec=p.discover_cells(13)
        self.assertEqual(rec[3]["covered"],1)
        self.assertEqual(rec[-1]["covered"],1776)
        self.assertEqual(rec[-1]["modulus"],8192)
        for row in rec:
            for cell in row["examples"]:
                m=cell["residue"] or row["modulus"]
                for q in (7, 12345, 10**40+9):
                    z=m+q*row["modulus"]
                    x=p.integer_word(2*z-1,len(cell["left_word"]))
                    y=p.integer_word(z,len(cell["right_word"]))
                    self.assertEqual(x,(tuple(cell["left_word"]),y[1]))
                    self.assertEqual(y[0],tuple(cell["right_word"]))

    def test_origin_gauge(self):
        self.assertEqual(p.bbp_gauge(40)["distinct_fixed_readouts"],40)
        self.assertEqual(p.bbp_gauge(8)["mutated_final_state"],0)
        self.assertTrue(p.bbp_gauge(73)["denominator_odd"])

    def test_radix_and_transport_controls(self):
        for base,k in ((2,4),(3,3),(16,2),(5,2)):
            w=p.words_cycle(p.debruijn(base,k),base,k)
            M=base**k
            self.assertEqual(p.counts(w,M),(1,)*M)
            self.assertEqual(p.cyclic_defects(w,M),(0,)*M)
            self.assertEqual(p.verify_transport(w,M,p.match_by_labels(w,M))["omitted"],0)
            z=[0]*M
            self.assertNotEqual(p.cyclic_defects(z,M),(0,)*M)
            self.assertEqual(p.verify_transport(z,M,p.match_by_labels(z,M))["omitted"],M)
        # Missing labels, wrong shift and non-injection are independent failure modes.
        with self.assertRaises(ValueError):
            p.verify_transport([0,1,2],3,{0:0})
        with self.assertRaises(ValueError):
            p.verify_transport([0,0,1],2,{0:2,1:2})
        with self.assertRaises(ValueError):
            p.verify_transport([0,1],2,{2:0})

    def test_prefix_projection(self):
        b=3
        w3=p.words_cycle(p.debruijn(b,3),b,3)
        self.assertEqual(p.counts([w%b**2 for w in w3],b**2),(b,)*(b**2))
        for x in range(b**3):
            self.assertEqual(((x+1)%(b**3))%(b**2),(x+1)%(b**2))


if __name__=="__main__":
    unittest.main()
