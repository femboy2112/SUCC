from pathlib import Path
import sys,unittest
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_exhaustionis_causalis"))
import exhaustion as E

class ExhaustionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows,cls.null,cls.births=E.recover(344)
    def test_exact_null_cofactor(self):
        self.assertEqual(len(self.births),122)
        self.assertTrue(all(b["d"]==self.rows[b["t"]]["k"]%b["p"] for b in self.births))
    def test_literal_and_comparison_admission(self):
        b=self.births[-2]
        for e in (b["d"],(b["d"]+1)%b["p"]):
            a=E.admission(self.rows,self.null,b,e,b["t"]+1)
            self.assertEqual(a["literal_range"],e==b["d"])
            self.assertTrue(a["exact_null"])
    def test_shell_mass_and_signed_carry(self):
        for x,h,m in [(64,1,2),(192,-3,2),(320,1,3)]:
            s=E.shell(self.rows,self.births,x,24,h,m)
            self.assertEqual(sum(s["weights"])+s["tail"],1)
            self.assertEqual(sum(b["missing"] for b in s["blocks"]),24*s["rho"])
            self.assertTrue(s["all_pressure_certified"])
            self.assertEqual(s["selected"][0]-s["comparison_baseline"],s["signed"][0])
            self.assertEqual(s["scaled_capital_before_log5"][1],s["eta"]*s["selected"][1])
    def test_finite_exact_moments(self):
        w=E.V.crew_prior(3)["weights"];d=sum(x*x for x in w)
        self.assertEqual(E.moment_diagonal(593,1,w,1),d)
        self.assertEqual(E.moment_diagonal(593,1,w,2),2*d*d-sum(x**4 for x in w))
        self.assertLessEqual(E.moment_diagonal(1031,1,w,4),24*d**4)
        for r in (16,0):
            with self.assertRaises(ValueError):E.moment_diagonal(593,1,w,r)
    def test_dissociation_and_alias(self):
        self.assertEqual(E.signed_support(593,-3,3)[0],1)
        self.assertGreater(E.signed_support(17,1,3)[0],1)
        with self.assertRaises(ValueError):E.moment_diagonal(17,1,[F(1,3)]*3,2)
    def test_direct_certified_fibre(self):
        b=next(x for x in E.blocks(320,24,3,self.births) if x["good"])
        f=E.fibre(self.rows,b,1,E.V.crew_prior(3)["weights"])
        for k,m in zip(("comparison_second","comparison_fourth"),f["exact_moments"]):
            self.assertLessEqual(f[k][0],m);self.assertGreaterEqual(f[k][1],m)
    def test_constant_lock_and_alias(self):
        c=E.controls()
        self.assertGreater(c["lock_selected"],c["lock_comparison"])
        self.assertGreater(c["alias_energy"],c["alias_naive_diagonal"])
    def test_complementary_source_shadow(self):
        self.assertFalse(E.Q.shadow_admission(638,79,79)["common_offset_in_local_lattice"])
    def test_blocks_no_wrap(self):
        bank=E.blocks(320,24,3,self.births)
        self.assertEqual(sum(x["length"] for x in bank),24)
        self.assertTrue(all(n+2<b["hi"] for b in bank for n in b["good"]))

if __name__=="__main__":unittest.main()
