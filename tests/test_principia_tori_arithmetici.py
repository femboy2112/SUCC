"""Exact native Tori Arithmetici tests, separate from inherited claims."""
import importlib.util
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import unittest

P = Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_tori_arithmetici'
S = importlib.util.spec_from_file_location('tori_probe',P/'probe.py')
T = importlib.util.module_from_spec(S)
S.loader.exec_module(T)

class ToriArithmetici(unittest.TestCase):
    def test_deck_reconstruct(self):
        for x in (2,6,35,77):
            for m in range(1,4*x):
                self.assertEqual(T.reconstruct(T.report(m,x),x),m)
        for a in (Q(1,33),Q(7,4),Q(125),Q(373,45)):
            j,v=T.radial_deck(a,5)
            self.assertLess(v,5)
            self.assertGreaterEqual(v,1)
            self.assertEqual(Q(5)**j*v,a)

    def test_mutated_carry(self):
        m=T.report(25,5)
        with self.assertRaises(ValueError):
            T.reconstruct((m[0],m[1],m[2]+1,m[3]),5)

    def test_unmarked_alias(self):
        for x in (2,6,15,35):
            a,b=T.report(x,x),T.report(x*x,x)
            self.assertEqual(a[1::2],b[1::2])
            self.assertNotEqual(a,b)
            self.assertNotEqual(T.report(1,x)[1::2],T.report(x,x)[1::2])

    def test_clock_and_radial_alias_exact_fibre(self):
        for x in (4,6,9):
            for a,b in product(range(1,2*x*x),repeat=2):
                same=T.report(a,x)[1::2]==T.report(b,x)[1::2]
                j,v=T.radial_deck(Q(a,b),x)
                pred=a==b or (v==1 and a%x==b%x==0)
                self.assertEqual(same,pred)

    def test_cocycle_associates(self):
        A=tuple(product(range(-1,2),repeat=2))
        for a,b,c in product(A,repeat=3):
            a=(*a,1);b=(*b,-1);c=(*c,2)
            self.assertEqual(T.cocycle(T.cocycle(a,b,6),c,6),T.cocycle(a,T.cocycle(b,c,6),6))

    def test_weyl_operator_independent(self):
        for x in (3,4,9):
            for a,b in product(product(range(-1,2),repeat=3),repeat=2):
                for k in range(x):
                    self.assertEqual(T.operator_pair(a,b,k,x),T.operator_action(T.cocycle(a,b,x),k,x))

    def test_orientation(self):
        for x in (3,4,35):
            for a,b in product(range(-3,4),repeat=2):
                self.assertEqual(T.rectangle_action(x,Q(a,x),Q(b,x)),Q(a*b,x))
                self.assertEqual(T.rectangle_action(x,-Q(a,x),Q(b,x)),-Q(a*b,x))

    def test_chiral_cycle_exchange(self):
        B=lambda v,w:v[1]*w[0]-w[1]*v[0]
        J=lambda v:(v[1],v[0])
        K=lambda v:(v[1],-v[0])
        for v,w in product(product(range(-3,4),repeat=2),repeat=2):
            self.assertEqual(B(J(v),J(w)),-B(v,w))
            self.assertEqual(B(K(v),K(w)),B(v,w))

    def test_source_path_telescopes(self):
        for m,n in ((1,8),(7,24),(24,71)):
            self.assertEqual(T.path_ratio(range(m,n+1)),Q(n,m))
        self.assertNotEqual(T.path_ratio((5,7,9)),1)

    def test_unknown_place_must_remain(self):
        with self.assertRaises(ValueError):
            T.deck_budget(45,{3:2,5:1},0,{3:0})
        for i,j,k in product(range(-2,3),repeat=3):
            self.assertEqual(T.deck_budget(45,{3:2,5:1},i,{3:j,5:k})==1,i==j==k)

    def test_window_exact_volume_and_square_branch(self):
        for p,q in ((2,3),(3,7),(5,11),(7,7)):
            x=p*q
            v=T.window_volume(x,Q(4,3))
            self.assertEqual(v,Q(p+q if p!=q else p,3))

    def test_window_no_primitive_result_for_prime_and_multifactor(self):
        self.assertEqual(T.window_volume(13),0)
        self.assertEqual(T.window_volume(30),Q(sum(d for d in range(2,30) if 30%d==0),2))
        with self.assertRaises(ValueError): T.window(15,3,2)

    def test_finite_node_bijection_group_and_char2(self):
        for p in (2,3,5,13,23):
            self.assertEqual(T.split_node_points(p),{T.node_chart(u,p) for u in range(1,p)})
            for u,v in product(range(1,p),repeat=2):
                self.assertEqual(T.node_add(T.node_chart(u,p),T.node_chart(v,p),p),T.node_chart(u*v%p,p))

    def test_signed_native_carry_mutation(self):
        out=T.native_bbp(21,list(range(2,8)),10)
        self.assertTrue(any(p=='Z' and Q(v)!=0 for row in out['raw'] for _,p,_,v in row['atoms']))
        for row in out['raw']:
            full=sum((Q(v) for _,_,_,v in row['atoms']),Q())
            cut=sum((Q(v) for _,p,_,v in row['atoms'] if p!='Z'),Q())
            if any(p=='Z' and Q(v)!=0 for _,p,_,v in row['atoms']):
                self.assertNotEqual(full,cut)
        for row in out['rows']:
            self.assertEqual(sum((Q(v) for _,v in row['completed_atoms']),Q()),Q(row['X'])+Q(row['signed_shadow']))
            self.assertGreater(Q(row['absolute_tail']),Q(row['signed_tail']))

    def test_receipt_replay(self):
        self.assertEqual(T.run(),json.loads((P/'RESULTS.json').read_text()))
