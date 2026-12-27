"""Exact source tests; no finite run certifies asymptotic Weyl claims."""
import importlib.util
import math
import unittest
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_chromodynamices_arithmeticae"
spec=importlib.util.spec_from_file_location("ch_probe",HERE/"probe.py")
ch=importlib.util.module_from_spec(spec);spec.loader.exec_module(ch)

class Chromodynamices(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows=ch.rt.history(291)

    def test_primary_projection_and_raw_birth(self):
        rows,colors=ch.charge_rows(self.rows)
        self.assertEqual(len(rows),291)
        self.assertTrue(any(p*p>8*291 and len(v)==3 for p,v in colors.items()))
        for x in rows[20:]:
            for W in ("P","Q"):
                r=x["rails"][W]
                self.assertEqual(sum(r["ports"].values(),F())%1,r["phase"])

    def test_birth_fourier_phase(self):
        for H,q,c in ((11,5,28),(21,3,-13),(7,1,2)):
            self.assertEqual(ch.birth_induction(H,q,c)["checks"],H*H*q)

    def test_weyl_birth_seam(self):
        count=0
        for n in range(3,len(self.rows)):
            z=self.rows[n];old=self.rows[n-1];H=z["H"];M=old["H"];q=H//M
            if q==1:continue
            h=(q//2)*M
            th={W:H*z[W]%1 for W in ("P","Q")}
            e=math.floor(H*z["P"])-math.floor(H*z["Q"])-math.floor(H*z["delta"])
            olde=math.floor(M*old["P"])-math.floor(M*old["Q"])-math.floor(M*old["delta"])
            self.assertIn(e,(0,1))
            self.assertEqual((F(h*e,H)-F(h*16*olde,M))%1,F((q//2)*e,q))
            count+=e
        self.assertGreater(count,0)

    def test_hodge_trace(self):
        for N in (3,7,11,21):
            avg=sum((ch.hodge(N,x,d) for x in range(N) for d in range(N)),F())/N**2
            self.assertEqual(avg,F(N*N-1,6*N*N))

    def test_actual_disjoint_arcs(self):
        z=ch.actual_current(self.rows)
        self.assertGreater(z["disjoint"],250)
        for n,cov in z["last_cov"]:self.assertLess(cov,0)

    def test_screening_holdouts(self):
        for n in (109,188,271):
            for ages in ([(2,"P",7),(-1,"Q",2)],[(5,"P",4),(-7,"P",0),(3,"Q",1)]):
                self.assertGreater(ch.screen(self.rows,n,ages)["high_ports"],0)
            self.assertGreater(ch.full_screen(self.rows,n)["prime_count"],0)

    def test_actual_interbirth_telescope_and_monotone(self):
        for n in (41,83,177,257):
            for L in (2,5,11):
                for W in ("P","Q"):
                    w,f=ch.block(self.rows,n,L,W)
                    v,_=ch.block(self.rows,n+1,L,W)
                    self.assertGreater(w,v)
                    self.assertLessEqual(abs(w-f),F(16**L+1,self.rows[n]["H"]))

    def test_shadow_gauge_and_variation(self):
        z=ch.shadow(self.rows,38,278)
        self.assertGreater(z["spikes"],0)
        self.assertEqual(z["edits"],z["spikes"])

    def test_stripped_gauge_mutation(self):
        self.assertGreater(ch.stripped(self.rows[:80]),0)
        g=15;H=45
        self.assertEqual(len({H*m%g for m in range(g)}),1)
        self.assertEqual(len({m%g for m in range(g)}),g)

    def test_lake_critical_and_overlap(self):
        z=ch.capacity();K=z["K"];n=z["cutoff"]
        self.assertEqual(ch.lake(n,9,K-1)["verdict"],"gap")
        self.assertEqual(ch.lake(n,9,K)["verdict"],"overlap")
        self.assertEqual(ch.lake(8,9,K)["verdict"],"gap")

    def test_event_count_holdout(self):
        z=ch.event_bank(2071)
        self.assertGreater(z["clustered"],0)
        self.assertGreater(z["isolated"],0)
        self.assertTrue(all(x<=z["active"] for x in z["lags"]))

if __name__=="__main__":unittest.main()
