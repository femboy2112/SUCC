from fractions import Fraction as Q
from itertools import product
from random import Random
from unittest import TestCase
from observational_succ import bipolar_staircases as bs
from observational_succ.virtual_diagrams import WordDiagram, actual_worldline
from observational_succ.quartic_coercivity import Bank
from observational_succ.cucc import Context


class StaircaseTests(TestCase):
    def test_maximal_switches(self):
        for x in range(3,4096,2):
            p=bs.switch_law(x)
            w=p["world"]
            a=w.diagram.word[0]
            X,Y=w.source,w.states[-1]
            y=X
            for letter in w.diagram.word:
                z=3*y+1
                e=0
                while z%2==0:
                    z//=2;e+=1
                self.assertEqual(e,letter)
                y=z
            self.assertEqual(y,Y)
            if a==1:
                self.assertEqual(2**len(w.diagram.word)*(Y+1),3**len(w.diagram.word)*(X+1))
                self.assertEqual(p["next_a"],bs.next_exponent(Y))
            elif a==2:
                self.assertEqual(4**len(w.diagram.word)*(Y-1),3**len(w.diagram.word)*(X-1))
                self.assertEqual(p["next_a"],bs.next_exponent(Y))
            self.assertEqual(bs.blocks(w)[0].complete,True)
        with self.assertRaises(ValueError):bs.maximal_block(1)
        for t in range(3,100):
            w=bs.maximal_block(1+2**t)
            self.assertEqual(len(w.diagram.word),(t-1)//2)
        self.assertEqual(bs.maximal_block(129).states,(129,97,73,55))
        self.assertEqual(bs.maximal_block(17).states,(17,13))
        self.assertFalse(bs.blocks(actual_worldline(129,2))[-1].complete)
        self.assertFalse(bs.blocks(actual_worldline(1,10))[-1].complete)

    def test_pair_core_and_crossing(self):
        count=0
        for kind in ("AB","BA"):
            for r,s in product(range(1,16),repeat=2):
                for eps in ((1,2) if kind=="AB" else (1,)):
                    v,P=bs.pair_core_residue(kind,r,s,eps)
                    for k in (0,1):
                        w=bs.pair_from_core(kind,r,s,v+k*P,eps)
                        d=bs.pair_descent(w,kind,r,s)
                        cap=bs.pair_window(kind,r,s,eps)
                        self.assertEqual(d["margin"],2**sum(w.diagram.word)*(w.states[-1]-w.source))
                        if d["gap"]>0:
                            self.assertEqual(w.states[-1]>=w.source,v+k*P<=cap["cap"])
                            if kind=="AB":
                                self.assertLessEqual(w.states[-1],w.source)
                        count+=1
        self.assertEqual(count,1350)
        # Order is not a harmless swap: it changes complete carry.
        a,b=WordDiagram((1,2)),WordDiagram((2,1))
        self.assertEqual((a.matrix[0],a.matrix[3]),(b.matrix[0],b.matrix[3]))
        self.assertEqual(b.matrix[1]-a.matrix[1],2)
        for r in range(1,60):
            s=bs.first_subcritical(r)
            self.assertLess(3**(r+s),2**(r+2*s))
            self.assertGreater(3**(r+s-1),2**(r+2*s-2))

    def test_triple_crt_and_precisions(self):
        for kind in ("ABA","BAB"):
            for r,s,t in product(range(1,6),repeat=3):
                for eps in ((1,) if kind=="ABA" else (1,2)):
                    c,P=bs.triple_core_cylinder(kind,r,s,t,eps)
                    w=bs.bind_triple(kind,r,s,t,0,eps)
                    w2=bs.bind_triple(kind,r,s,t,1,eps)
                    self.assertEqual(w.diagram,w2.diagram)
                    self.assertTrue(all(b.complete for b in bs.blocks(w)))
                    V=sum(w.diagram.word)
                    self.assertEqual(w2.source-w.source,2**(V+(2 if kind=="ABA" else eps+1)))
                    self.assertEqual(w2.states[-1]-w.states[-1],3**len(w.diagram.word)*2**(2 if kind=="ABA" else eps+1))
                    self.assertLess(c,P)
        with self.assertRaises(ValueError):bs.pair_from_core("AB",3,3,1)

    def test_commutator_group_gate(self):
        for a in range(1,25):
            self.assertEqual(bs.commutator(a),bs.TRANSLATE)
        for x in range(1,500,2):
            d=bs.lawful_boundary(x)
            self.assertEqual(d["odd_endpoint"]-d["even_endpoint"],1)
            self.assertEqual(bs.next_exponent(d["sibling"]),d["a"]+2)
            # Naive fixed valuation is never valid on the sibling.
            with self.assertRaises(ValueError):
                WordDiagram((d["a"],)).bind(d["sibling"])
        for j in (1,2,3,4):
            formula=bs.seven_group_formula(j)
            M=formula["modulus"]
            self.assertEqual(len(bs.slope_group(M)),6*7**(j-1))
            if j<=2:self.assertEqual(len(bs.affine_group(M)),formula["group_order"])
            for g,k in ((bs.R,formula["R_order"]),(bs.B,formula["B_order"])):
                a,b=g.mod(M)
                self.assertEqual(pow(a,k,M),1)
                for p in (2,3,7):
                    if k%p==0:self.assertNotEqual(pow(a,k//p,M),1)
        self.assertEqual(len(bs.affine_group(385)),23100)
        self.assertEqual(len(bs.slope_group(5*49*11)),420)

    def test_paid_blocks_and_mutations(self):
        bank=Bank(((5,1),(7,1),(11,1)))
        for x,n in ((1,0),(1,10),(7,5),(27,32),(129,2),(2**70-1,25)):
            w=actual_worldline(x,n)
            for s in (-2,0,1,3):
                p=bs.paid_staircases(w,Context(str(x),"test","odd steps"),bank,bank.epoch,s)
                self.assertEqual(p["decoded"],w)
                self.assertEqual(p["raw"]["carries"],w.carries)
                t=p["recovered"]
                self.assertEqual(bs.decode_blocks(x,n,sum(w.diagram.word),bank.modulus,*(t.get(k,()) for k in ("kind","length","extra","complete"))),w)
                self.assertEqual(bs.paid_commutator(2,bank,bank.epoch,s)["affine_mod"][-1],(1,1))
        with self.assertRaises(ValueError):
            bs.paid_commutator(2,bank,bank.epoch,Q(1,2))
        root=actual_worldline(1,5)
        rr=bs.block_lanes(root)
        with self.assertRaises(ValueError):
            bs.decode_blocks(1,5,10,385,rr["kind"],rr["length"],rr["extra"],(1,0,0,0,0))
        w=actual_worldline(129,2)
        t=bs.block_lanes(w)
        with self.assertRaises(ValueError):
            bs.decode_blocks(129,2,4,385,t["kind"],t["length"],t["extra"],(1,0))
        with self.assertRaises(ValueError):
            bs.decode_blocks(129,2,4,385,t["kind"],(1,0),t["extra"],t["complete"])
        with self.assertRaises(ValueError):
            bs.paid_staircases(w,Context("129","test","odd steps"),bank,bank.epoch-1,1)
        with self.assertRaises(ValueError):
            bs.decode_blocks(129,2,400,7,t["kind"],t["length"],t["extra"],t["complete"])

    def test_window_scan_is_scoped(self):
        # Rank scan is a finite exhaustive image of each core class, not a universal claim.
        bins={}
        for kind in ("AB","BA"):
            n=hit=0
            for r,s in product(range(1,81),repeat=2):
                for eps in ((1,2) if kind=="AB" else (1,)):
                    v=bs.pair_window(kind,r,s,eps)
                    if v["gap"]>0:
                        n+=1;hit+=v["count"]
            bins[kind]=(n,hit)
        self.assertEqual(bins,{"AB":(4516,0),"BA":(2258,0)})
