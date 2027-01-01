import unittest
from fractions import Fraction as F
from itertools import product
from decimal import Decimal,localcontext
from observational_succ.talisman_vacuum_coercivity import *
from observational_succ.talisman_spectral_relaxation import silent_alias

class Coercivity(unittest.TestCase):
    def test_log_intervals(self):
        for p,q in product((1,2,3,7,19,101,2**80-1),(1,2,5,23,111)):
            r=F(p,q);a=log_interval(r);b=log2_interval(r)
            # Independent high precision sanity check, not proof authority.
            with localcontext() as c:
                c.prec=80
                d=(Decimal(p)/Decimal(q)).ln()
                for target,v in ((d,a),(d/Decimal(2).ln(),b)):
                    lo,hi=(Decimal(z.numerator)/Decimal(z.denominator) for z in v)
                    self.assertLessEqual(lo,target);self.assertLessEqual(target,hi)
            self.assertLessEqual(a[1]-a[0],F(1,2**42))
        for n in (4,16,64,128):
            g=gamma_bracket(n);self.assertTrue(g[0]<F(577216,1000000)<g[1])
            h=harmonic_lanes((1,)*n)
            self.assertEqual(h["log_product"],n+1)
            self.assertEqual(h["harmonic_total"],harmonic(n))
            self.assertLess(h["finite_part"][1],g[1])
        with self.assertRaises(ValueError):log_interval(0)
        with self.assertRaises(ValueError):harmonic_lanes((-1,))

    def test_native_lanes_and_primitive(self):
        for x,n in product((1,3,5,27,703,6171,10087,12345),(8,24)):
            T=native_coercivity(x,n);P=T["primitive"];r=T["charges"];B=T["envelope_constant"];R=sum(r)
            self.assertEqual(T["lanes"]["charge_total"],R)
            if P["length"]:
                self.assertEqual(P["harmonic_charge"],T["lanes"]["harmonic_total"])
                self.assertEqual(P["exact_product"],prod((F(3*z["raw"]["x"]+1,3*z["raw"]["x"]) for z in P["rows"]),start=F(1)))
                for z in P["rows"]:
                    c=z["raw"]["recharge"];a,b=z["stripped"]
                    self.assertEqual(F(2)**c*b/a,3*z["eta_ratio"])
            self.assertGreaterEqual(T["oil_tail"],0);self.assertLessEqual(R,2*n+B)
            for t in (F(1,2),F(9,10),F(99,100)):
                A=abel_window(T,t)
                self.assertLessEqual(A["partial"],A["upper"])
                if T["first_merger"] is not None:self.assertEqual(A["partial"],A["upper"])
            for p in (2,3):
                Z=integer_dirichlet(T,p);self.assertGreaterEqual(Z["tail_upper"],0)
        T=native_coercivity(3,8)
        self.assertEqual(T["charges"],(2,0,0,0,0,0,0,0))
        self.assertGreater(T["oil_limit_interval"][0],gamma_bracket(128)[1])
        self.assertEqual(native_coercivity(1,8)["oil_limit_interval"],ZERO)
        # Steady harmonic charge zero, update still preserves all raw clocks.
        self.assertEqual(len(T["source"]["centered"]),8)
        with self.assertRaises(ValueError):primitive_telescope(T["source"]["centered"])

    def test_tail_holdouts_and_rebase(self):
        for x in (27,703,6171,10087,12345):
            S=native_coercivity(x,48)
            for m in (4,12,24):
                T=native_coercivity(x,m)
                a,b=T["oil_limit_interval"];c,d=S["lanes"]["finite_part"]
                self.assertLessEqual(a,d);self.assertLessEqual(c,b)
                for t in (F(1,2),F(9,10)):
                    self.assertLessEqual(abel_window(S,t)["partial"],abel_window(T,t)["upper"])
                self.assertLessEqual(integer_dirichlet(S,2)["partial"],integer_dirichlet(T,2)["upper"])
            for cut in (0,5,18,40):
                Q=rebase_compare(S,cut,F(9,10));self.assertEqual(Q["local"]-Q["absolute"],Q["shift_debt"])
        # A cut after root has no artificial charge or fabricated zero valuation.
        S=native_coercivity(3,12)
        self.assertEqual(rebase_compare(S,5,F(1,2))["local"],0)

    def test_weighted_rz_and_sharp_aliases(self):
        for x,n in product((1,3,27,703,6171,10087),(6,12)):
            T=native_coercivity(x,n)
            for d,c in ((1,1),(4,3)):
                R=weighted_rz(T,d,c)
                self.assertEqual(R["mass"],T["lanes"]["harmonic_total"])
                self.assertEqual(sum(z["signed_current"] for z in R["pairs"]),R["signed_current"])
                if R["mass"]==0:self.assertIsNone(R["purity_after"])
        for n,d,c in product((4,8,24),(2,4),(1,3)):
            A=growing_alias(n,d,c);T=A["history"];R=A["rz"]
            self.assertEqual(T["lanes"]["harmonic_total"],harmonic(n))
            self.assertEqual(R["signed_current"],0)
            self.assertEqual(R["purity_after"],1)
            V=silent_alias(n,d,c);U=native_coercivity(V["source"],n);Z=weighted_rz(U,d,c)
            self.assertEqual(Z["mass"],0)
            self.assertEqual(Z["native"]["motion"]["signed_current"],R["native"]["motion"]["signed_current"])
            self.assertEqual(Z["native"]["motion"]["purities"],R["native"]["motion"]["purities"])
            self.assertIsNone(Z["purity_after"])

    def test_oily_reference(self):
        for n in (2,8,32,128):
            r=oily_bbp_reference(n)
            self.assertEqual(r["product"],r["source"][0]/r["source"][-1])
            self.assertTrue(all(x>0 for x in r["source"]))
            # Separate BBP law, retained ratios, no invented native coupling.
            self.assertEqual(len(r["ratios"]),n-1)

if __name__=="__main__":unittest.main()
