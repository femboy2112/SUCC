import unittest
from itertools import product
from fractions import Fraction as F
from observational_succ.talisman_primitive_compensation import *
from observational_succ.talisman_spectral_relaxation import certify_basin

class Compensation(unittest.TestCase):
    def test_complete_rails_and_sharp_coercivity(self):
        cases=set()
        for x in range(1,8192,2):
            E=edge(x);a,y=odd_arrow(x);A=E["source"];B=E["target"]
            self.assertEqual(B["x"],y)
            for sign,key in ((-1,"minus"),(1,"plus")):
                for z,S in ((x,A),(y,B)):
                    if S[key] is None:self.assertEqual(z+sign,0);continue
                    b,d,u=S[key];self.assertEqual(2**b*3**d*u,z+sign);self.assertEqual(gcd(u,6),1)
            self.assertGreaterEqual(8*E["pair_max"],x-1)
            cases.add(E["coercive_case"])
        self.assertEqual(len(cases),7)
        E=edge(233);self.assertEqual((E["target"]["x"],E["pair_max"]),(175,29))
        self.assertEqual(8*E["pair_max"],232)
        self.assertEqual(rail_state(161)["primitive_max"],5)
        self.assertLess(8*rail_state(161)["primitive_max"],160)

    def test_macro_and_both_resonance_families(self):
        for b,k in product((1,3,5,11,27),(1,2,3,8,16,32)):
            E=rail_macro(b,k);self.assertEqual(E["target"],2*b*3**(k-1)-1)
            self.assertEqual(len(E["rows"]),k-1)
            if E["rows"]:self.assertEqual(E["rows"][0]["source"]["plus"][2],E["rows"][-1]["target"]["plus"][2])
        for k,s in product((2,3,4,8,16,32,64),(-1,1)):
            E=resonance_family(k,s);self.assertEqual(E["resonance"][0 if s==-1 else 1]["extra"],k-1)
        self.assertEqual(edge(69)["target"]["minus"][1],1)
        self.assertEqual(edge(101)["target"]["minus"][1],2)
        self.assertEqual(edge(5)["resonance"][0]["case"],"merger")
        with self.assertRaises(ValueError):rail_macro(2,4)

    def test_gamma_joint_recharge_and_truncated_holdout(self):
        for x,n in product((1,3,5,27,233,703,6171,10087),(6,24)):
            E=native_compensation(x,n)
            self.assertEqual(len(E["gamma"]),n)
            for j,S in enumerate(E["edges"]):
                self.assertEqual(S["minus"],E["source"]["centered"][j])
                if not S["live"]:self.assertEqual(E["primitive"][j],0)
            L=E["live_summary"]
            if L:self.assertGreaterEqual(L["joint"],L["minimum"])
            for K in (1,32,512):
                A=truncated_spectrum(E,K)
                self.assertLessEqual(A["abel"][0],A["abel"][1])
                if E["first_merger"] is not None:self.assertEqual(A["abel"][0],A["abel"][1])
        for x in (27,703,6171,10087):
            S=native_compensation(x,48);T=native_compensation(x,12)
            for K in (4,512):
                A=truncated_spectrum(T,K);B=truncated_spectrum(S,K)
                self.assertLessEqual(B["abel"][0],A["abel"][1])
                self.assertLessEqual(B["dirichlet"][0],A["dirichlet"][1])

    def test_crt_fibres_and_zappa(self):
        for x,M in product(range(1,512,2),(6,12,18,30)):
            r=report(x,M);A=join_reports(*r,M)
            if x==1:self.assertTrue(A["terminal"]);continue
            self.assertEqual(x%A["modulus"],A["residue"])
            for k in (1,3):self.assertEqual(report(x+k*A["modulus"],M),r)
        with self.assertRaises(ValueError):join_reports((2,0,1),(1,0,1),6)
        with self.assertRaises(ValueError):join_reports(None,(1,0,5),6)
        for x,n,M in product((1,3,27,233,703,6171),(6,12),(6,12,18)):
            T=native_compensation(x,n);Z=joint_zappa(T,M)
            for k in (0,1,2):
                self.assertEqual(Z["spectrum"][k],tuple(a+b for a,b in zip(Z["excluded"][k],Z["remaining"][k])))
        for x,n,M in ((27,12,6),(703,24,12),(6171,32,18)):
            A=alias(x,n,M,5);self.assertGreater(A["alias"],x)
            self.assertEqual(joint_zappa(A["history"],M)["reports"],joint_zappa(A["lifted"],M)["reports"])

    def test_primitive_certificate(self):
        B=certify_basin(4095,256);self.assertTrue(B["certified"])
        for x in (1,27,233,703,6171,99991):
            E=native_compensation(x,24);P=primitive_hitting(E,B)
            self.assertEqual(P["cutoff"],511)
            self.assertEqual(P["certificate"],any(z["pair_max"]<=511 for z in E["edges"]))
        with self.assertRaises(ValueError):primitive_hitting(native_compensation(27,4),dict(B,rows=B["rows"][:-1]))

if __name__=="__main__":unittest.main()
