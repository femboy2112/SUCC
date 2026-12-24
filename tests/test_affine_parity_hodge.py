"""HP-01–06: gate closure, graph torsion, bouquet stress, affine braiding."""
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import sys
import unittest

PACKET=Path(__file__).resolve().parents[1]/"research/2026-12-16/principia_hodge_paritatis"
spec=importlib.util.spec_from_file_location("parity_hodge_test",PACKET/"probe.py")
H=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=H
spec.loader.exec_module(H)

class ParityHodge(unittest.TestCase):
    def test_real_hodge_does_not_pay_integer_torsion(self):
        w=(1,0,0)
        n,e=H.bouquet([w]);D,b=H.incidence(n,e)
        stress,x=H.hodge(D,b)
        self.assertEqual(stress,0)
        self.assertEqual(x,[Q(1,5),Q(4,5),Q(2,5)])
        self.assertEqual(H.local_gcd(H.tree_reduce(n,e)[1]),5)

    def test_bouquet_stress_commutator_and_valuation(self):
        w,v=(1,0),(0,1)
        n,e=H.bouquet([w,v]);D,b=H.incidence(n,e)
        stress,x=H.hodge(D,b)
        self.assertEqual(stress,Q(1,18))
        self.assertEqual(H.bouquet_formula([w,v]),(stress,x[0]))
        delta=H.comm(H.word_map(w),H.word_map(v))[1]
        self.assertEqual(H.v_p(delta,2),-4)
        self.assertEqual(H.bouquet_formula([w,(1,0,1,0)])[0],0)

    def test_braid_gate_and_full_twist(self):
        w=(1,0);g=tuple(H.T[b] for b in reversed(w));x=Q(1)
        braided=H.full_twist(g)
        self.assertEqual(H.compose(g),H.compose(braided))
        self.assertEqual(H.iterate_factors(braided,x),([Q(1),Q(7,3)],Q(1)))
        self.assertEqual(H.hurwitz(*H.T)[1],(Q(1,2),-Q(1,6)))
        for i in range(-8,9):
            self.assertNotEqual(H.apply(H.hurwitz(*H.T)[1],Q(i)).denominator,1)

    def test_strong_graph_finite_witness(self):
        n,e=H.bouquet([(1,0),(0,1)])
        roots=[H.orbit(w)[0] for w in H.directed_words(n,e)]
        self.assertGreater(len(set(roots)),1)
        D,_=H.incidence(n,e)
        self.assertEqual(H.rank_mod(D,2),n)
        self.assertEqual(H.rank_mod(D,3),n)

    def test_exact_replay_receipt(self):
        truth=json.loads((PACKET/"probe.json").read_text())
        self.assertEqual(H.word_and_braid(),truth["affine_braid"])
        self.assertEqual(H.graph_checks(),truth["graph_hodge"])

if __name__=="__main__":unittest.main()
