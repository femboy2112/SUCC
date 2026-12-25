"""Actual chronological cancellation and exact residual-fiber controls."""
import importlib.util
import math
import unittest
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parents[1]/"research"/"2026-12-24"/"principia_compensationis_geometricae"
sp=importlib.util.spec_from_file_location("cg_probe",HERE/"probe.py")
cg=importlib.util.module_from_spec(sp)
sp.loader.exec_module(cg)

class GeometricCompensation(unittest.TestCase):
    def test_native_holdout(self):
        d=cg.native(157,2)
        self.assertGreater(d["switch_count"],0)
        self.assertLessEqual(d["event_debt"],d["total_debt"])
        self.assertTrue(all(z["primary_impulse"]+z["complement_impulse"]==z["net"] for z in d["edges"]))
        self.assertTrue(all(z["net"]<=0 for z in d["edges"]))
        refs={q["J"]:q for q in d["references"]}
        for e in d["edges"]:
            u,v=refs[e["J"]],refs[e["Jnext"]]
            a,c=u["E"]//e["index_gcd"],v["E"]//e["index_gcd"]
            self.assertEqual(a*v["index"]-c*u["index"],e["index_carry"])
            self.assertNotEqual(a*(v["index"]+1)-c*u["index"],e["index_carry"])
        self.assertTrue(all(z["geometry_flags"].count("?")==0 for z in d["rows"]))
        self.assertTrue(all(a["pair_distinct"] and a["moment_order"]>=157 for a in d["alias"]))
        self.assertTrue(all(g[0]==g[1] for g in d["grid_words"]))
        self.assertEqual(d["common_residual"],math.gcd(*(r["E"] for r in d["references"])))
        self.assertEqual(d["common_residual"]%d["common_low_product"],0)
        self.assertEqual(d["common_entry_indices"],[0,0])
        self.assertTrue(all(a["pair_distinct"] for a in d["common_alias"]))
        ev=next(e for e in d["edges"] if e["event"] and e["primary_impulse"])
        self.assertNotEqual(ev["primary_impulse"]-ev["complement_impulse"],ev["net"])
        # A dropped birth mark and a reset seed are not the authentic recurrence.
        self.assertNotEqual(ev["complement_impulse"],ev["net"])
        self.assertEqual(d["references"][0]["raw"]-d["references"][0]["S"],d["references"][0]["C"])

    def test_split_inert_marks(self):
        for J in (29,67,113):
            bank=cg.packet(J,cg.pa.primes(8*J))
            a=cg.pc.decode(J)
            self.assertEqual(a["P"],math.prod(bank))
            for p,t,c,r,term in cg.signed_marks(J,bank):
                self.assertEqual(cg.pa.primary(a["selected"],p),r)
                self.assertEqual(cg.pa.primary(term,p),r)

    def test_exact_moments_and_alias_mutation(self):
        out=cg.toy()
        self.assertTrue(all(r["haar"]==r["lattice"] for r in out["moment"]))
        self.assertGreater(out["alias_mutation"],6)
        self.assertEqual(out["coherent_index_zero"],[6,15])
        self.assertTrue(all(r["count"]<=out["cylinder_count"]*(out["E"]//2**out["depth"]+1) for r in out["sample_counts"]))
        self.assertFalse(cg.alias_certificate(15,1,1,6)["single_distinct"])

    def test_latent_product_and_joint_scalar_constraint(self):
        # Coefficients in commuting polynomial algebra, not scalar multiplication.
        a,b,c,d=2,3,1,2
        prod=(a*c,a*d+b*c,b*d)
        self.assertEqual(prod,(2,7,6))
        self.assertEqual(sum(prod),15)
        # determinant +1: simultaneous faithful equations uniquely force unit coordinates.
        det=a*d-b*c
        self.assertEqual(det,1)
        self.assertEqual((F(d*5-b*3,det),F(a*3-c*5,det)),(1,1))
        # A single scalar evaluation is noninjective, even on products.
        self.assertNotEqual(prod,(0,0,15))

    def test_empty_prefix_and_cut_seed(self):
        # Null origin, but a nonempty prefix is not a null local state.
        r=[cg.forcing(t) for t in range(1,9)]
        u=F()
        for f in r[:4]: u=16*u+f
        v=u
        for f in r[4:]:v=16*v+f
        reset=F()
        for f in r[4:]:reset=16*reset+f
        self.assertEqual(v-reset,16**4*u)
        self.assertNotEqual(v,reset)

if __name__=="__main__":
    unittest.main()
