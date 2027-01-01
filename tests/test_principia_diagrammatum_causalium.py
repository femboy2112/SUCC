import importlib.util,sys,unittest
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import factorial,prod
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
HERE=ROOT/"research/2026-12-27/principia_diagrammatum_causalium"
spec=importlib.util.spec_from_file_location("dg_test",HERE/"diagrams.py")
D=importlib.util.module_from_spec(spec);sys.modules[spec.name]=D;spec.loader.exec_module(D)


class DiagramTests(unittest.TestCase):
    def test_free_and_discharge(self):
        s=D.history(7,(1,1,2,3,4),True)
        self.assertEqual(s["states"],[7,11,17,13,5,1])
        self.assertEqual(s["d"],[0,0,F(8,27),F(32,27),F(1792,243)])
        self.assertEqual(s["W"][-1],F(4096,243))
        self.assertEqual(s["compiled"]["B"],sum(e["E"]*3**(4-i) for i,e in enumerate(s["edges"])))
        self.assertGreater(s["d"][-1],3*s["gamma"][-2])
        self.assertEqual(D.history(7,[])["states"],[7])

    def test_cocycle_and_order(self):
        a=D.compile_word((1,2))["affine"];b=D.compile_word((2,1))["affine"]
        c=D.vertex(3)
        self.assertEqual(a.a,b.a);self.assertNotEqual(a.b,b.b)
        self.assertEqual(a.then(b).reserve(),a.reserve().then(b.reserve()))
        self.assertEqual(a.reserve().then(b.reserve()).then(c.reserve()),
                         a.reserve().then(b.reserve().then(c.reserve())))
        self.assertNotEqual(a.reserve().then(b.reserve()),b.reserve().then(a.reserve()))

    def test_gate_mutation_and_ternary(self):
        for w in [(1,2),(2,1),(4,1,2),(3,2,5),(1,)*8]:
            f=D.compile_word(w)
            for q in (0,13,101):
                x=f["residue"]+q*f["modulus"]
                xs=D.read_word(x,w)
                self.assertEqual(xs[-1]%f["Q"],f["output_ternary"])
            with self.assertRaises(ValueError):D.read_word(f["residue"]+2,w)
        with self.assertRaises(ValueError):D.history(7,(1,2,1,3,4))
        self.assertEqual(D.history(7,(1,1))["total"],0)

    def test_native_history(self):
        for h in (1,7,31,10087):
            s=D.native_history(h,4,True)
            self.assertEqual(s["states"][-1],s["macro"]["history"]["end"])
            self.assertEqual(s["A"][-1],s["macro"]["history"]["ordinary_product"])
            self.assertEqual(sum(e["d"] for e in s["edges"]),s["W"][-1]-s["W"][0])
            self.assertEqual(s["macro"]["q_final"],0)

    def test_multileg_independent_enumeration(self):
        s=D.history(7,(1,1,2,3,4))
        m=4;terms=[F(8),*s["d"]];explicit=F(0)
        for r in product(range(m+1),repeat=len(terms)):
            if sum(r)==m:
                explicit+=F(factorial(m),prod(factorial(k) for k in r))*prod(a**k for a,k in zip(terms,r))
        self.assertEqual(explicit,D.interaction_diagrams(s,m)[m])
        J=D.jet_polynomial(s["word"],m)
        self.assertEqual(sum(v*8**l for l,v in enumerate(J[m])),2**m)

    def test_loop_and_repetition_rigidity(self):
        ghost=D.loop((1,3))
        self.assertEqual(ghost["fixed"],F(5,7))
        self.assertFalse(ghost["integer_cycle"]);self.assertTrue(ghost["positive"])
        self.assertEqual(ghost["orbit"],[F(5,7),F(11,7),F(5,7)])
        self.assertEqual(D.loop((1,))["fixed"],-1)
        self.assertTrue(D.loop((2,))["integer_cycle"])
        for w in ((1,3),(2,),(1,1),(2,1,4)):
            rs=w*3;f=D.compile_word(rs);x=f["residue"]
            self.assertEqual(D.read_word(x,rs),D.history(x,rs)["states"])
            c=D.loop(w,x)["repeat_ceiling"]
            self.assertTrue(c is None or c>=3)
            if c is not None:
                with self.assertRaises(ValueError):D.read_word(x,w*(c+1))

    def test_temporal_resolvent(self):
        s=D.history(7,D.actual_ranks(7,25))
        p=D.periodic_tail(s,5,1)
        self.assertEqual(p["radius_power"],F(3,4))
        self.assertTrue(p["root"])
        self.assertEqual([D.series_coefficient(p,i) for i in range(26)],s["gamma"])
        with self.assertRaises(ValueError):D.periodic_tail(s,0,1)
        for j in range(1,len(s["gamma"])):
            self.assertEqual(s["gamma"][j]-F(2,3)*s["gamma"][j-1],s["d"][j-1])

    def test_hostile_incoming_vertex(self):
        k=64;x=(2**k-1)//3;s=D.history(x,(k,),True)
        self.assertEqual(s["states"][-1],1)
        self.assertGreater(s["total"],2**50*63)
        self.assertEqual(D.deep_vertex_census(s,64,0)["incoming"],s["total"])
        self.assertEqual(D.deep_vertex_census(s,64,0)["outgoing"],0)
        # Low receiver must be included in retrospective rank record.
        self.assertEqual(D.tail_vertex_bound(s,2)["record_rank"],64)
        self.assertEqual(D.tail_vertex_bound(s,2)["high_rank_charge"],0)

    def test_svg_reproducible(self):
        for name,payload in (("diagrams.svg",D.svg_example(D.history(7,(1,1,2,3,4)))),
                             ("loops.svg",D.svg_loops())):
            self.assertEqual((HERE/name).read_text(),payload)
            self.assertTrue(ET.fromstring(payload).tag.endswith("svg"))

if __name__=="__main__":unittest.main()
