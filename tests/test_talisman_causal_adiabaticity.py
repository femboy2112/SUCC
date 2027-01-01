import unittest
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_causal_adiabaticity import *
from observational_succ.talisman_causal_adiabaticity import _native_rows
from observational_succ.talisman_residual_transport import _marked_native

TRIPLE=133554870028580552267027101660698150873
RETREAT=268932414164392776572772172233326412733


class CausalAdiabaticity(unittest.TestCase):
    def test_binary_exit_and_saturated_actual_retreat(self):
        T=adiabatic_trace(RETREAT,109);L=T["links"][-1];Q=L["renewal"]
        self.assertEqual((L["native"]["native"]["i"],L["native"]["native"]["j"]),(106,108))
        self.assertEqual((Q["binary_advance"],Q["ternary_advance"],Q["numerator_gap"]),(13,-1,-1))
        self.assertEqual(Q["common_primitive"],1)
        self.assertEqual(Q["source"]["u"],24576*Q["target"]["u"]+1)
        self.assertEqual(Q["rho"],-F(1,Q["source"]["u"]))
        self.assertEqual(Q["D"],Q["source"]["u"]);self.assertEqual(Q["signed_retreat"],1)
        self.assertEqual(L["exit"]["exit_clock"],107)
        self.assertLess(Q["primitive_ratio"],F(1,24576))
        self.assertEqual(T["distinct_prefix"]["retreat_bits"],13)
        self.assertEqual(T["distinct_prefix"]["retreat_signed_trits"],1)
        self.assertTrue(L["bottleneck"])
        for T0 in (T,adiabatic_trace(TRIPLE,10),adiabatic_trace(18207,24)):
            rows=_native_rows(T0["native"])
            word=T0["native"]["native"]["native"]["native"]["native"]["word"]
            for r in T0["links"]:
                B=r["native"]["native"];i,j=B["i"],B["j"];X=r["exit"]
                lam=X["letter"]
                k=next(k for k in range(i+1,j+1) if word[k]!=lam)
                self.assertEqual(k,X["exit_clock"])
                self.assertEqual(vp(rows[k]["P"],2)+min(word[k],lam),r["renewal"]["source"]["beta"])
                self.assertGreaterEqual(r["renewal"]["binary_advance"],word[j]-1)
                self.assertNotEqual(B["signed_carry"],0)
                # Removing the exit is not an admissible certificate.
                mut=list(word);mut[i+1:j+1]=[lam]*(j-i)
                with self.assertRaises((AssertionError,ValueError)):
                    binary_exit(rows,tuple(mut),i,j,B["old_sign"])

    def test_exact_rational_quantum_and_thresholds(self):
        for b,d,u,B,D,V in product(range(3),range(-1,2),(1,5,7),range(3),range(-1,2),(1,5,7)):
            a=F(2**b*u)*F(3)**(-d);z=F(2**B*V)*F(3)**(-D)
            Q=renewal_fraction(factor_normalized(a),factor_normalized(z));g=z/a
            self.assertEqual((Q["N"],Q["D"]),(g.numerator,g.denominator))
            self.assertEqual(Q["rho"],g-1)
            self.assertLessEqual(Q["quantum"],Q["log_lower"])
        T=adiabatic_trace(RETREAT,109)
        for start,stop in ((0,109),(18,109),(29,109),(106,109),(108,109)):
            W=tail_window(T,start,stop);ids=set(W["links"])
            self.assertLessEqual(W["quantum_sum"],W["tail_cap"])
            self.assertLessEqual(W["head_count"],3*W["log_lower_sum"])
            for D in (1,3,128,10**15,10**35):
                got=sum(L["renewal"]["D"]<=D for L in T["links"] if L["mark"] in ids)
                self.assertLessEqual(got,threshold_count(W,D))
        self.assertTrue(tail_window(T,108,109)["crossing"])
        R=adiabatic_trace(1,8);self.assertFalse(R["links"])
        with self.assertRaises(ValueError):tail_window(R,0,2)

    def test_moving_source_obstruction(self):
        T=moving_alias(RETREAT,109,10**12)
        a=T["original"]["links"][-1];b=T["alias"]["links"][-1]
        self.assertEqual(a["renewal"]["frontier_retreat"],b["renewal"]["frontier_retreat"])
        self.assertEqual(a["native"]["native"]["signed_carry"],b["native"]["native"]["signed_carry"])
        self.assertLess(abs(b["renewal"]["rho"]),abs(a["renewal"]["rho"]))
        self.assertNotEqual(a["renewal"]["D"],b["renewal"]["D"])
        self.assertEqual(b["renewal"]["source"]["value"]-a["renewal"]["source"]["value"],T["shift"])

    def test_marked_zappa_quantum_direct_pair_recompute(self):
        Z=adiabatic_zappa(TRIPLE,10,6);self.assertEqual(len(Z["events"]),90)
        reports=_marked_native(Z["native"]["native"]["native"])["reports"]
        nonzero=0
        for f,w in Z["weights"].items():
            for l,(a,b) in enumerate(product((0,1),repeat=2)):
                for k,s in product(range(3),repeat=2):
                    val=lambda i:reports[i] if k==2 else reports[i][k]
                    old=new=fr=F(0)
                    for i,j in product(range(10),repeat=2):
                        if i==j:continue
                        u=w[i][a]*w[j][b]/abs(i-j)**s
                        v=w[i+1][a]*w[j+1][b]/abs(i-j)**s
                        I=int(val(i)==val(j));J=int(val(i+1)==val(j+1))
                        old+=u*I;new+=v*J;fr+=u*(J-I)
                    Q=Z["spectra"][f][s]
                    self.assertEqual((old,new,fr),(Q["before"][l][k],Q["after"][l][k],Q["frozen"][l][k]))
                    nonzero+=bool(fr)
        self.assertGreater(nonzero,0)

if __name__=="__main__":unittest.main()
