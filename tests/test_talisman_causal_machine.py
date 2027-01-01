import unittest
from itertools import product
from fractions import Fraction as F
from observational_succ.talisman_causal_machine import *

class CausalMachine(unittest.TestCase):
    def test_gamma_word_decoder_and_cylinder(self):
        for n in range(1,6):
            for w in product((1,2,3),repeat=n):
                G=gamma_word(w);self.assertEqual(decode_gamma(n,G["A"],G["C"]),w)
                A=cylinder(G);x=A["residue"]
                for k in (0,1,5):check_word(x+k*A["modulus"],w)
                for cut in range(n+1):
                    Q=compose_gamma(gamma_word(w[:cut]),gamma_word(w[cut:]))
                    self.assertEqual(Q,G)
                if n<4:
                    possible=[x for x in range(1,A["modulus"],2)
                        if self.matches(x,w)]
                    self.assertEqual(possible,[A["residue"]])
        # Deliberate order mutation and exact commutator.
        A=adjacent_swap((1,1,2),1);self.assertEqual(A["signed_carry"],-4)
        S=gamma_word((1,1,2));T=gamma_word((2,1,1))
        self.assertEqual((S["C"],T["C"]),(19,29))
        self.assertEqual(check_word(7,S["word"]), (7,11,17,13))
        self.assertEqual(check_word(9,T["word"]), (9,7,11,17))
        with self.assertRaises(ValueError):decode_gamma(3,4,20)
        with self.assertRaises(ValueError):decode_gamma(2,1,5)

    @staticmethod
    def matches(x,w):
        for a in w:
            b,y=odd_arrow(x)
            if a!=b:return False
            x=y
        return True

    def test_four_exit_forms_and_macro(self):
        exits=set();forms=set()
        for x in range(1,8192,2):
            P=macro_plan(x);Y=check_word(x,P["word"])[-1]
            self.assertEqual(Y,P["target"]);exits.add(P["exit"]);forms.add(chiral_sector(x))
            if P["kind"] in ("A","V"):self.assertNotEqual(sector(Y),P["kind"])
            if sector(x)=="A":
                R=av_return(x);self.assertEqual(check_word(x,R["gamma"]["word"])[-1],R["target"])
        self.assertTrue({"AV","AD","VA","VD"}<=exits)
        self.assertEqual(forms,{"A","V","D+","D-","S"})
        self.assertEqual([macro_plan(x)["exit"] for x in (7,3,9,17)],["AV","AD","VA","VD"])
        self.assertEqual([chiral_sector(x) for x in (3,9,13,69)],["A","V","D+","D-"])
        # Same chiral D- but different next rail; label not a closed state.
        self.assertEqual(chiral_sector(69),chiral_sector(101))
        self.assertNotEqual(sector(odd_arrow(69)[1]),sector(odd_arrow(101)[1]))

    def test_native_return_family_and_motif(self):
        for k,l,ex,shift in product((1,2,4,8),(0,1,2,5),("A","D"),(0,2)):
            if l==0 and ex=="A":continue
            R=av_source(k,l,ex,shift);Q=av_return(R["seed"])
            self.assertEqual(R["target"],Q["target"])
            self.assertEqual(R["gamma"],Q["gamma"])
            self.assertEqual(R["growth"],R["gamma"]["H"]>R["gamma"]["P"])
        for x,w in product(range(1,80,2),((1,),(2,),(3,),(1,2),(1,1,2),(2,1),(3,1,2))):
            C=motif_repeats(x,w);r=C["repeat_count"];y=x;n=0
            while n<20 and self.matches(y,w):
                y=check_word(y,w)[-1];n+=1
            if r is None:self.assertEqual(n,20)
            else:self.assertEqual(n,r)
        self.assertIsNone(motif_repeats(1,(2,2,2))["repeat_count"])
        for k,l,m in product((1,2),(1,2),(1,4,8)):
            D=delayed_discharge(k,l,m)
            self.assertEqual(D["return_prefix"]["status"],"pending")
        self.assertEqual((av_return(27)["target"],av_return(107)["target"]),(31,91))

    def test_native_suspension_primitive_and_zappa(self):
        for x,n in product((1,3,27,233,703,6171,10087),(5,12,24)):
            T=machine(x,n);self.assertEqual(sum(b["turns"] for b in T["blocks"]),n)
            self.assertGreaterEqual(8*T["exposure"],T["area"])
            self.assertEqual(T["gamma"]["word"],tuple(z["letter"] for z in T["source"]["edges"]))
            for M in (6,18):
                Z=block_zappa(T,M)
                for s,L in Z["spectra"].items():
                    self.assertEqual(tuple(a+b+c for a,b,c in zip(L["within"],L["coarse"],L["coarse_debt"])),Z["native"]["spectrum"][s])
        for x,cap in product((5,13,29,45,61,101,109,10085),(1,4,12)):
            R=bumper_return(x,cap)
            if R["status"]=="return":self.assertEqual(sector(R["target"]),"D")
            elif R["status"]=="merger":self.assertEqual(R["target"],1)
            else:self.assertIn(sector(R["target"]),("A","V"))
            self.assertEqual(R["machine"]["blocks"][-1]["target"],R["target"])

if __name__=="__main__":unittest.main()
