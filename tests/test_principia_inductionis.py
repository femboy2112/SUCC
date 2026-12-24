import importlib.util
from fractions import Fraction as Q
from pathlib import Path
import unittest

path=Path(__file__).resolve().parents[1]/"research/2026-12-22/principia_inductionis/probe.py"
spec=importlib.util.spec_from_file_location("inductionis",path)
p=importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)


class Inductionis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a,cls.b,cls.mid,cls.end=p.census()
        cls.s=p.geometry(cls.a,cls.b)

    def test_literal_lanes_and_return(self):
        self.assertEqual((self.a,self.b,self.mid,self.end),p.census(False))
        self.assertEqual((self.mid,self.end),(68,0))
        self.assertEqual(pow(16,p.HALF,p.MOD),288)

    def test_coarse_exact_alias(self):
        low=p.geometry(p.coarsen(self.a,17),p.coarsen(self.b,17))
        self.assertEqual(low["m"],0)
        self.assertEqual(low["tv"],0)
        self.assertEqual(p.commutator(low["m"])["rank"],0)

    def test_native_forced_current(self):
        self.assertEqual(self.s["tv"],Q(170,83521))
        self.assertEqual(sum(r["even"]!=r["odd"] for r in self.s["rows"]),20)
        self.assertLess(self.s["tv"]**2,self.s["m"])
        self.assertLess(self.s["m"],self.s["tv"])

    def test_native_metric(self):
        self.assertEqual(self.s["m"]+self.s["posterior_mean_metric"],1)
        for prior in (Q(3,23),Q(22,29),Q(5,8)):
            s=p.geometry(self.a,self.b,prior)
            self.assertEqual(s["m"]+s["posterior_mean_metric"],4*prior*(1-prior))

    def test_commutator_order_and_gram(self):
        m=self.s["m"]
        c=p.commutator(m)
        self.assertEqual(c["rank"],2)
        self.assertEqual(c["matrix"],[[0,1-m],[-m,0]])
        self.assertNotEqual(p.mul(c["matrix"],c["matrix"]),[[m*(1-m),0],[0,m*(1-m)]])

    def test_native_fields(self):
        fields=p.field_rows(self.s)
        self.assertEqual(len(fields),289)
        self.assertEqual(sum(r["weight"]*abs(f["ratio"]) for r,f in zip(self.s["rows"],fields)),self.s["tv"])
        self.assertEqual(sum(r["weight"]*f["ratio"]**2 for r,f in zip(self.s["rows"],fields)),self.s["m"])
        self.assertTrue(any(f["sign_E"]<0 for f in fields))
        self.assertTrue(any(f["sign_E"]>0 for f in fields))

    def test_parity_reversal(self):
        rev=p.geometry(self.b,self.a)
        self.assertEqual(rev["m"],self.s["m"])
        for x,y in zip(p.field_rows(self.s),p.field_rows(rev)):
            self.assertEqual(x["ratio"],-y["ratio"])
            self.assertEqual(x["EB"],-y["EB"])
            self.assertEqual(x["B2"],y["B2"])

    def test_boost_group_and_congruence(self):
        for x,y in ((Q(4,3),Q(9,5)),(Q(11,4),Q(2,7))):
            self.assertEqual(p.mul(p.boost_exact(x),p.boost_exact(y)),p.boost_exact(x*y))
            f=p.field_congruence(x)
            r=p.field_congruence(1/x)
            self.assertEqual(f[0][2],-r[0][2])
            self.assertEqual(f[1][2],r[1][2])
        with self.assertRaises(ValueError):
            p.boost_exact(0)

    def test_no_information_and_complete_information(self):
        i=p.geometry({0:1,1:3},{0:1,1:3})
        c=p.geometry({0:4},{1:4})
        self.assertEqual((i["m"],c["m"]),(0,1))
        self.assertEqual(p.commutator(i["m"])["rank"],0)
        self.assertEqual(p.commutator(c["m"])["rank"],0)
        self.assertEqual(p.field_rows(c),[])
        self.assertTrue(all("boundary" in x for x in c["rows"]))

    def test_native_spin_geometry(self):
        m=self.s["m"]
        for a,b in ((Q(5,3),Q(7,4)),(Q(13,8),Q(2,5)),(Q(8,7),Q(11,6))):
            r=p.spin_geometry(m,a,b)
            self.assertTrue(r["order_differs"])
            self.assertEqual(r["isotropic_rotation"],[[0,0],[0,0]])
        self.assertFalse(p.spin_geometry(m,Q(1),Q(5,3))["order_differs"])

    def test_independent_cell_projection(self):
        r=p.direct_cell_projection(self.a,self.b)
        self.assertEqual(r["cells"],578)
        self.assertEqual(r["m"],self.s["m"])
        self.assertEqual(r["oriented_pair"],p.commutator(self.s["m"])["k2"])
        self.assertEqual(p.direct_cell_projection(p.coarsen(self.a,17),p.coarsen(self.b,17))["oriented_pair"],0)

    def test_projection_phase_countermodel(self):
        c=p.phase_extension_control(self.a,self.b)
        self.assertEqual(c["pass_residuals"],[0])
        self.assertEqual(c["fail_residuals"],[Q(15,16)])
        self.assertEqual(c["unchanged_mark_m"],self.s["m"])
        with self.assertRaises(ValueError):
            p.field_rows(p.geometry(self.a,self.b,Q(3,4)))

    def test_mutations(self):
        # Independent coarse reports really cannot distinguish the strong control.
        a,b={0:9,17:1},{0:1,17:9}
        self.assertEqual(p.geometry(p.coarsen(a,17),p.coarsen(b,17))["m"],0)
        self.assertEqual(p.geometry(a,b)["m"],Q(16,25))
        # Discarding the negative sign of the oriented current changes the mean.
        self.assertNotEqual(sum(r["weight"]*abs(r["posterior_bias"]) for r in self.s["rows"]),0)
        with self.assertRaises(ValueError):
            p.geometry({0:1},{0:2})

    def test_refinement_and_geometry_not_invariant(self):
        partial=p.geometry({0:4,1:1},{0:1,1:4})
        self.assertEqual(partial["posterior_mean_metric"],Q(16,25))
        self.assertEqual(partial["m"],Q(9,25))
        self.assertNotEqual(partial["prior_metric"],partial["posterior_mean_metric"])


if __name__=="__main__":
    unittest.main()
