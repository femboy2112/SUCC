"""Exact birth-field transport, pole mixture, aperture and Oily controls."""
import importlib.util
import unittest
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parents[1]/"research"/"2026-12-24"/"principia_genesis_observatoris"
sp=importlib.util.spec_from_file_location("go",HERE/"probe.py")
go=importlib.util.module_from_spec(sp);sp.loader.exec_module(go)

class GenesisObserver(unittest.TestCase):
    def test_relative_transport_and_seed_mutation(self):
        d=go.transport([(0,1,4),(3,17,37),(11,11,13)])
        for z in d["records"]:
            N,M,L=z["N"],z["M"],z["L"]
            self.assertEqual(z["h"],16**(L-M)*z["f"]+z["g"])
            self.assertEqual(go.scale(z["tail"][0],16**(M-N)),go.add(z["tail"][1],go.point(z["f"])))
            # A new local state of zero is legitimate, forgetting its carrier deck is not.
            if N>0:
                self.assertNotEqual(z["source"][0],0)
                self.assertNotEqual(z["h"],z["source"][2])
        # All raw pole CRT marks, including integer parts, sew back exactly.
        for x in d["literal_events"]:
            for z in x["lanes"]:
                self.assertEqual(sum(m[2] for m in z["marks"])+z["deck"],F(z["c"],z["d"]))

    def test_aperture_interlacing_and_one_step_mutation(self):
        for n in (1,3,11,73,511,1009):
            l,h=go.tail_interval(n,18)
            self.assertLess(go.upper(n+1),l)
            self.assertLess(h,go.upper(n))
        self.assertEqual(go.actual_age(3,723)[:2],(0,1))
        d=go.birth_bank(37,723,1)
        self.assertLessEqual(len(d["mismatch"]),1)
        self.assertLessEqual(d["max_previous"],d["cap"])
        self.assertGreater(d["gap"],0)
        c=go.mean_character([[F(0),F(0)],[F(1,2),F(1,2)]])
        self.assertTrue(c["real"][0]<=0<=c["real"][1])
        self.assertTrue(c["imaginary"][0]<=0<=c["imaginary"][1])

    def test_positive_native_mixture_and_orientation_holdout(self):
        z=go.mixture(149)
        self.assertEqual(sum(m["weight"] for m in z["marks"]),z["norm"][0])
        self.assertLess(F(19,5),z["orientation"][0])
        self.assertLess(z["orientation"][1],F(59,15))
        self.assertLess(z["roots"]["p"][1],z["roots"]["q"][0])
        self.assertLess(z["oily"]["q"][1],z["oily"]["p"][0])
        self.assertTrue(0<z["fisher"][0]<=z["fisher"][1])

    def test_oily_mixed_grade_and_null(self):
        n=149;z=go.oily_grade(n,go.mixture(n))
        for m in z["modes"]:
            if m["z"]==1:
                self.assertTrue(m["scaled_covariance"][0]<=0<=m["scaled_covariance"][1])
            else:self.assertGreater(m["scaled_covariance"][0],0)
        self.assertEqual(z["modes"][0]["limit"],F(16,27))

    def test_birth_kl_and_log_integral(self):
        x,y=go.mixture(43),go.mixture(91)
        z=go.birth_kl(x,y)
        self.assertGreater(z["forward"][0],0)
        self.assertGreater(z["reverse"][0],0)
        self.assertGreater(z["hidden_chronology"][0],0)
        self.assertGreater(z["joint_reverse"][0],z["reverse"][1])
        self.assertTrue(0<z["survival"][0]<=z["survival"][1]<1)
        l=go.log_interval(F(2))
        self.assertTrue(F(6931,10000)<l[0]<=l[1]<F(6932,10000))
        g=go.gamma_bracket()
        self.assertTrue(F(5772,10000)<g[0]<=g[1]<F(5773,10000))

if __name__=="__main__":unittest.main()
