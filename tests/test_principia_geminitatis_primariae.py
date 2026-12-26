"""Literal twin seam, exact local masks, Green kernel and hostile controls."""
from pathlib import Path
import importlib.util
import unittest
from fractions import Fraction as F
from math import gcd

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec=importlib.util.spec_from_file_location("geminitatis_probe",P/"geminitatis_probe.py")
G=importlib.util.module_from_spec(spec);spec.loader.exec_module(G)

class Geminitatis(unittest.TestCase):
    def test_adjacent_literal_and_signed_primary(self):
        row=G.native_checks(512)
        self.assertEqual(row["lane_rows"],1024)
        self.assertGreater(row["isolated_primary_valuations"],1024)
        self.assertGreater(row["twin"],0)

    def test_seam_and_composite(self):
        for k in range(1,100):
            n,m,d,L=G.literal_pair(k)
            self.assertEqual(n%3,0)
            self.assertEqual((m[0]%12,m[1]%12),(11,1) if k%2==0 else (5,7))
            self.assertEqual(gcd(*m),1)
        self.assertFalse(all(G.factor(m)=={m:1} for m in G.literal_pair(6)[1]))
        self.assertTrue(all(G.factor(m)=={m:1} for m in G.literal_pair(2)[1]))

    def test_source_energy(self):
        r=G.energy()
        self.assertEqual(F(r["primitive_total"]),F(65,12))
        self.assertEqual(F(r["even_eighth"]),F(40,12))
        self.assertEqual(F(r["odd_eighth"]),F(25,12))

    def test_exact_sieve_class_counts(self):
        r=G.sieve_checks([5,7,11,13])
        self.assertEqual(set(r["survivors_per_clock_class"].values()),{1485})
        self.assertEqual(F(r["density"]),F(27,91))

    def test_valuation_root_tower(self):
        for p in (5,7,11,13,17):
            for e in range(1,4):
                P=p**e;hit=pow(6,-1,P)
                for k in (hit,hit+P,-hit,hit+1):
                    self.assertEqual((6*k-1)%P==0,k%P==hit)
                    self.assertEqual((6*k+1)%P==0,k%P==(-hit)%P)

    def test_zero_origin(self):
        self.assertTrue(G.admissible(0,[5,7,11,13]))
        for k in range(-100,101):
            if k:
                p=next(iter(G.factor(abs(6*k-1))))
                self.assertFalse(G.admissible(k,[p]))

    def test_reference_green(self):
        for p in ([5],[5,7],[5,7,11]):
            r=G.reference_green(p)
            s=G.reference_green(p,2)
            self.assertLessEqual(F(r["green"]),F(r["bound"]))
            self.assertLessEqual(F(s["green"]),F(s["bound"]))

    def test_hidden_composite_both_sides(self):
        for r in range(12):
            q=G.hostile([5,7,11,13],12,r)
            k=q["center_k"];a,b=q["hidden_divisors"]
            self.assertEqual(k%12,r)
            self.assertTrue(G.admissible(k,[5,7,11,13]))
            self.assertEqual((6*k-1)%a,0)
            self.assertEqual((6*k+1)%b,0)

    def test_selberg_explicit_minimizer(self):
        for R in (7,17,31):
            r=G.selberg(R,1024)
            self.assertGreaterEqual(r["actual_majorant"],r["survivors"])
            self.assertGreater(F(r["G"]),0)

if __name__=="__main__":unittest.main()
