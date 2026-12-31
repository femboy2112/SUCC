import unittest
from itertools import product
from fractions import Fraction as Q
from math import gcd,prod
from observational_succ.adelic_rigidity import *
from observational_succ.cucc import actual_word
from observational_succ.talisman_entanglement import lag_one,silent_parameter


class AdelicRigidity(unittest.TestCase):
    def test_gamma_resultant_and_composition(self):
        for x in range(1,90,2):
            w,y=actual_word(x,7)
            W=word_cofactor(x,w)
            self.assertEqual(W["gcd"],gcd(6*x+1,6*y+1))
            for k in (1,3,6):
                a=word_cofactor(x,w[:k])
                b=word_cofactor(a["terminal"],w[k:])
                self.assertEqual(W["B"],3**len(b["word"])*a["B"]+2**a["K"]*b["B"])
                self.assertEqual(W["B"],6*W["C"]+2**W["K"]-3**7)
            self.assertEqual(gcd(W["B"],6),1)
        with self.assertRaises(ValueError):word_cofactor(3,(2,))
        with self.assertRaises(ValueError):word_cofactor(1,())

    def test_cofactor_horizon_and_price(self):
        for x,y in product(range(1,44,2),repeat=2):
            R=cofactor_shells(x,y,7)
            self.assertEqual(R["cofactor_shells"],tuple(2*z for z in R["source_shells"]))
            if x!=y:
                u,v=valuation(x-y,2),valuation(x-y,3)
                self.assertGreaterEqual(R["height_max"],1+2**(u+1)*3**(v+1))
            else:self.assertEqual(R["height_product"],1)

    def test_turnover_vector_and_clock_budget(self):
        for x in (1,3,27,703,10087,29011):
            R=adelic_tape(x,24,audit_factors=True)
            self.assertEqual(prod(Q(p)**e for p,e in R["prime_vector"].items()),R["net_primitive"])
            self.assertGreaterEqual(R["turnover"],R["switch_height"])
            self.assertEqual(sum(z["recharge"] for z in R["switches"]),R["parent"]["native"]["recharge"])
            self.assertLessEqual(2**R["K"][-1]*R["parent"]["endpoint"]["terminal"],4**24*x)
        root=adelic_tape(1,5,audit_factors=True)
        self.assertEqual(root["turnover"],1)
        self.assertEqual(root["net_primitive"],1)
        self.assertEqual(root["real_correction"],Q(4,3)**5)

    def test_prime_spacing_and_deck(self):
        for x in (1,27,703,10087):
            T=lag_one(x,20);xs,w=T["states"],T["letters"]
            for q in (5,7,11,13,19,25,35,49,125):
                R=recurrence_spacing(xs,w,q)
                self.assertEqual(R["indices"],tuple(i for i,y in enumerate(xs) if (6*y+1)%q==0))
                self.assertLessEqual(len(R["indices"]),R["upper"])
            for S,b in product(((7,),(5,7,11),(13,19,31)),(1,4,8,16)):
                R=finite_deck(xs,w,S,b)
                self.assertLessEqual(R["high"],R["upper"])
                for r in R["rows"]:
                    f=dict(factor(r["m"]))
                    self.assertEqual(r["part"],prod(p**f.get(p,0) for p in S))
        with self.assertRaises(ValueError):finite_deck((1,1),(2,),(7,7),4)
        with self.assertRaises(ValueError):finite_deck((1,1),(2,),(25,),4)
        with self.assertRaises(ValueError):recurrence_spacing((1,1),(2,),6)

    def test_factorization_free_support_floor(self):
        for x in (27,703,10087,29011,99991):
            T=lag_one(x,30);xs,w=T["states"],T["letters"]
            R=support_floor(xs,w)
            if len(set(xs))!=len(xs):
                self.assertEqual(R["status"],"outside distinct-state domain")
                continue
            S={p for y in xs for p,e in factor(cofactor(y))}
            self.assertLessEqual(R["lower"],len(S))
        self.assertEqual(support_floor((1,1),(2,))["status"],"outside distinct-state domain")

    def test_silent_control(self):
        for R in (1,3,5,8):
            L=silent_parameter(R);x=2**(L+1)-1
            T=lag_one(x,L+2+R);i=L+1;e=T["edges"][i]
            self.assertEqual(e[14],R)
            x1,x2=T["states"][i+1:i+3]
            P=cofactor_shells(x1,x2,R+2)
            self.assertGreaterEqual(P["height_product"],1+2**(R+1)*3**(e[13]+1))

    def test_clock_density_bound_arithmetic(self):
        for q,r in product((1,5,7,19,2**80),(1,2,5)):
            s=min_spacing(q,r)
            self.assertGreaterEqual((6*3**s)**r,q)
            if s>1:self.assertLess((6*3**(s-1))**r,q)
