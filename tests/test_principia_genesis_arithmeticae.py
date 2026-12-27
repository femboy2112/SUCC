"""Genesis ancestor tests; exact prime guards and golden sheet carry."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import unittest

P = Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec = importlib.util.spec_from_file_location("genesis_probe", P/"genesis_probe.py")
G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)


class TestGenesisArithmeticae(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw=G.restart_control(256)
        cls.norm=G.restart_control(512,True)
        cls.field=G.field_probe()

    def test_two_envelopes(self):
        H=M=1
        U=G.CP.rational_history(100)
        for n in range(1,101):
            h,m=G.born_envelopes(n)
            self.assertEqual(h%H,0)
            self.assertEqual(m%M,0)
            self.assertEqual(m%h,0)
            self.assertEqual(m%U[n].denominator,0)
            for d in range(1,4*n,2): self.assertEqual(m%d,0)
            H,M=h,m

    def test_full_suffix_restart(self):
        self.assertEqual(self.raw["locked_queries"],256)
        self.assertTrue(self.raw["all_suffix_raw_envelopes_kept"])
        self.assertTrue(self.raw["odd_predecessor_rejected"])
        self.assertGreater(self.raw["ridge_norm2_numeric"],.9999)

    def test_strict_normalized_restart(self):
        self.assertTrue(self.norm["all_suffix_normalized_birth_reports_kept"])
        self.assertGreater(self.norm["locked_queries"],512*.6)
        self.assertGreater(self.norm["ridge_norm2_numeric"],.6)
        self.assertTrue(self.norm["odd_predecessor_rejected"])

    def test_ancestral_lattice(self):
        for s in (3,9,20):
            _,M=G.born_envelopes(s)
            for delta in (F(1,M),F(3,M),F(16**s),F(0)):
                valid=all((delta*G.born_envelopes(k)[1]/16**(s-k)).denominator==1
                          for k in range(s+1))
                self.assertEqual(valid,(delta/16**s).denominator==1)

    def test_narrow_grid_cylinders(self):
        for Q in (31,127,255,1023):
            for L in (1,2,3,4):
                eps=F(1,20);a=F(1,29)
                count=0
                for k in range(Q):
                    z=a+F(k,Q)
                    if all(min((16**i*z)%1,(-16**i*z)%1)<=eps for i in range(L)):
                        count+=1
                self.assertLessEqual(count,2*eps*Q/16**(L-1)+2)

    def test_literal_prime_guards(self):
        for p,h in ((1031,1),(1061,-1),(4129,5)):
            r=G.fresh_probe(p,h)
            self.assertGreaterEqual(r["guard_radius"],1)
            self.assertGreater(r["newborn_residue"],0)
        with self.assertRaises(ValueError): G.fresh_probe(1061,1061)

    def test_guard_incidence(self):
        for B in (16384,65536):
            row=G.guard_coverage(B)
            self.assertEqual(row["incidences"],row["prime_births"]*row["radius"])
            self.assertGreaterEqual(row["covered"]*row["max_multiplicity"],row["incidences"])
            self.assertGreater(row["covered"],0)
            self.assertTrue(row["finite_only"])

    def test_sheet_model(self):
        self.assertGreaterEqual(self.field["sheet_birational_checks"],100)
        self.assertEqual(self.field["F5_order"],8)
        self.assertEqual(self.field["F11_order"],12)
        self.assertEqual(self.field["F121_order"],144)

    def test_golden_selector_and_mutation(self):
        self.assertEqual(self.field["rivals"][0]["conic_poles"],[])
        self.assertEqual(self.field["rivals"][1]["conic_poles"],[2,11])
        for p in (5,7,11,13,17,19,23,29,31,73):
            solutions=[g for g in range(p) if (g*g-16)%p==0 and (g*g-g-1)%p==0]
            self.assertEqual(solutions,[15%p] if p in (11,19) else [])

    def test_full_depth_golden_carry(self):
        self.assertEqual(G.hensel_g(2),37)
        self.assertEqual((G.hensel_g(2)**2-16)%121,22)
        for row in self.field["golden_lifts"]:
            self.assertEqual(row["ratio_order"],11**(row["depth"]-1))
            self.assertEqual(pow(16,5*11**(row["depth"]-1),11**row["depth"]),1)

    def test_no_elliptic_translation(self):
        for q in (11,121):
            order=self.field[f"F{q}_order"]
            self.assertNotEqual(order%11,0)
            self.assertNotEqual(order%5,0)

    def test_numerical_status(self):
        for row in (self.raw,self.norm): self.assertTrue(row["calibration_only"])


if __name__=="__main__":unittest.main()
