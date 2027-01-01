import unittest
from fractions import Fraction as Q
from random import Random
from probe import reference
import calorimetry as C

class Radiation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.RH=C.load("rad_test_rh","research/2026-12-30/principia_recyclationis_horizontis/recycling.py")
        cls.RHB=cls.RH.RHB
    def test_full_reference_character_towers(self):
        for q,d in ((2,5),(3,3),(4,3)):
            r=reference(q,d)
            self.assertEqual(r["actual"]["energy"],tuple((q-1)*q**j for j in range(d)))
            self.assertEqual(r["actual"]["endpoint_energy"],q**d-1)
    def test_nonuniform_cross_terms_not_vacuum(self):
        for q in (2,3,4):
            W=C.aggregate(q,4,((Q(1),5,"one survivor"),))
            self.assertNotEqual(W["endpoint_energy"],W["total_energy"])
            self.assertEqual(W["corrected"],tuple(q**j for j in range(4)))
            self.assertNotEqual(W["mixed"][0][-1],0)
            D=C.aggregate(q,4,((Q(1),0,"first split"),))
            self.assertEqual(D["N_rail"],(1,0,0,0,0))
    def test_signed_square_ambiguity(self):
        # Binary square equal for split and survive at same shell; signed term/next level required.
        a,b=C.shell(2,0,1),C.shell(2,1,1)
        self.assertEqual(a["square"],b["square"])
        self.assertNotEqual(a["shell"],b["shell"])
        self.assertNotEqual(a["censor"],b["censor"])
        # Nonbinary square is not the survival indicator without the signed correction.
        s=C.shell(3,2,3)
        self.assertNotEqual(s["square"][0],s["corrected"][0])
        self.assertEqual(s["decoded"],(1,1,1))
    def test_occupation_envelope_exact_block(self):
        for r in range(2,1025):
            A=(1+Q(1,18*r-3))*(1+Q(1,18*r+3))
            self.assertLessEqual(A**9,Q(r,r-1))
        for x in (3,5,27,97):
            fs,_=self.RHB.EA.history((x-1)//2,30)
            for n in range(31):
                s=tuple(f.x for f in fs[:n+1])
                a=C.chronological(s,fs[n].word.labels)
                if a["distinct_nonroot"]:
                    self.assertLessEqual(a["L"]**9,a["cap9"])
                    self.assertLessEqual(a["heat"],a["variation"]**2)
    def test_mutant_invalid_word_and_repeated_root(self):
        with self.assertRaises((ValueError,AssertionError)):C.chronological((27,41),(2,))
        fs,_=self.RHB.EA.history(0,4)
        f=C.chronological(tuple(x.x for x in fs),fs[-1].word.labels)
        self.assertFalse(f["distinct_nonroot"])
        self.assertIsNone(f["cap9"])
        with self.assertRaises(ValueError):C.aggregate(3,2,((-1,1,"invalid"),))
    def test_hostile_silent_and_censor(self):
        for R in (2,5,8):
            d=self.RH.silent_prefix(R);r=C.local_crossing(d["pulse"]);a=C.local_crossing(d["pulse"],(4,4))
            self.assertEqual(r["channels"][0]["net"],R)
            self.assertEqual(r["channels"][1]["net"],-4)
            z=C.silent_area(d);self.assertLess(z["variation"],Q(112,81)*z["rho_L"])
            if R>=4:
                self.assertFalse(a["channels"][0]["complete"])
                self.assertEqual(a["channels"][0]["net"],3)
        # 1 and 5 converge in one turn; merger is genuinely separate.
        e=self.RHB.crossing(1,5);f=C.local_crossing(e)
        self.assertTrue(f["merged"])
        self.assertFalse(f["channels"][0]["complete"])
    def test_actual_lag_and_source_bounds(self):
        r=Random(982341)
        for i in range(24):
            t=self.RHB.self_lag(2*r.randrange(1,2**17)+1,r.randrange(1,4),r.randrange(5,17))
            if t.source==t.rival:continue
            f=C.lag_budget(t)
            self.assertEqual(f["gain2"],t.recharge2)
            self.assertEqual(f["signed_beta"],-2*t.signed_loss3)
            self.assertEqual(f["signed_scale"],2**t.rank_sum*(t.left_frames[f["N"]].x-t.right_frames[f["N"]].x))
    def test_origin_credit_independent_of_recharge(self):
        bank=self.RH.bank_cut(13,1);r=C.EX.origin_exterior(bank["receipt"]["left"],bank["receipt"]["right"])
        self.assertGreater(r["source_gap"],0)
        e=self.RH.silent_prefix(3);a=self.RH.inverse_census(e["terminal"],e["source"],e["cut"])
        self.assertEqual(len(a),1)
        self.assertGreater(C.local_crossing(e["pulse"])["channels"][0]["net"],0)

if __name__=="__main__":unittest.main()
