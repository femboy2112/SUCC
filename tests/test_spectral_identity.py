import unittest
from fractions import Fraction as Q
from itertools import product
from observational_succ.spectral_identity import *
from observational_succ.bipolar_decoder import merge_pair, paired_pp, ChiralReport
from observational_succ.cucc import actual_word


class SpectralIdentity(unittest.TestCase):
    def test_relative_vacuum(self):
        for n in (*range(100),2**300+11):
            C=certificate(n)
            self.assertEqual(C["hurwitz"],-Q(1,12)-sum(range(1,n+1)) if n<100 else -Q(1,12)-n*(n+1)//2)
            self.assertEqual(from_potential(C["deficit"]),n)
            self.assertEqual(from_boundary(C["weighted_boundary"],True),n)
        for n in (2,4,5,7,8,9):
            with self.assertRaises(ValueError):from_potential(n)

    def test_finite_windows(self):
        for n,l,w in product((0,1,8,251),(1,2,5,17),(False,True)):
            W=window(n,l,w)
            self.assertEqual(moment(tuple((int(x),v) for x,v in W["folded"]),0),0)
            self.assertEqual(from_boundary(W["lower"],w),n)
        with self.assertRaises(ValueError):from_boundary(((2,-1),(5,1)))

    def test_relative_pair(self):
        for x,y in product(range(25),repeat=2):
            d,e=pair_moments(x,y)
            raw=tuple((i,1 if x>y else -1) for i in range(min(x,y)+1,max(x,y)+1))
            self.assertEqual((moment(raw,0),moment(raw,1)),(d,e))
            R=recover_pair(d,e)
            if x==y:self.assertEqual(R["status"],"unresolved diagonal")
            else:self.assertEqual((R["left"],R["right"]),(x,y))
        with self.assertRaises(ValueError):recover_pair(0,1)
        with self.assertRaises(ValueError):recover_pair(2,2)

    def test_modular_alias(self):
        for M in range(1,65):
            P=joint_period(M)
            seen={joint_modular(n,M) for n in range(P)}
            self.assertEqual(len(seen),P)
            for n in range(P):self.assertEqual(joint_modular(n,M),joint_modular(n+P,M))
        self.assertEqual(moment(((1,1),(3,1)),1),moment(((2,2),),1))
        self.assertNotEqual(moment(((1,1),(3,1)),2),moment(((2,2),),2))

    def test_paid_native_pair(self):
        for w,z in (((1,3,3),(2,4,1)),((1,3,3),(1,3,3))):
            p=merge_pair(w,z)
            for h in (0,17,101):
                t=paired_pp(p,h)["tape"]
                for M in (0,16,81):
                    rr=tuple(ChiralReport(i,i,"delta",v%M if M else v,M) for i,v in enumerate(t["delta"]))
                    R=paid_pair_certificate(p,rr)
                    if M or w==z:
                        self.assertEqual(R["status"],"unresolved")
                        self.assertNotEqual(R["target"]["witnesses"][0][1],R["target"]["witnesses"][1][1])
                    else:
                        self.assertEqual(R["payload"],(t["left"][0],t["right"][0],t["left"][-1]))

    def test_causal_transport(self):
        for x in (1,3,27,703,10087,2**65+1):
            w,y=actual_word(x,20)
            T=transport(certificate(x),w)
            self.assertEqual(T["terminal"]["source"],y)
            self.assertEqual(pullback(T["terminal"],w)["origin"]["source"],x)
        with self.assertRaises(ValueError):transport(certificate(3),(2,))
        with self.assertRaises(ValueError):pullback(certificate(1),(1,))

    def test_paid_history_decoder(self):
        from observational_succ.talisman_entanglement import lag_one
        for x in (1,3,27,703,10087):
            T=lag_one(x,5)
            D=tuple((i,a-b) for i,(a,b) in enumerate(zip(T["states"],T["states"][1:])))
            R=paid_history_certificate(T["C_impulse_delta"],T["B_impulse_delta"],D)
            self.assertEqual(R["status"],"identified")
            self.assertEqual(R["payload"][0],x)
            self.assertEqual(R["payload"][-1],T["states"][-1])
