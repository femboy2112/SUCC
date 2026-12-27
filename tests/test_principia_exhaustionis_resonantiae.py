"""Independent finite holdouts; no fitted asymptotic normality claim."""
import importlib.util
import math
import unittest
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_exhaustionis_resonantiae"
sp=importlib.util.spec_from_file_location("er",HERE/"probe.py")
er=importlib.util.module_from_spec(sp);sp.loader.exec_module(er)

class ExhaustionisResonantiae(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.rows=er.rt.history(316)

    def test_exact_protected_null_and_microscopic_anchor_holdout(self):
        B=101
        for p in er.rt.fo.primes(8*B):
            if not 6*B<p<8*B:continue
            z=er.primary_port(B,p)
            checks=er.check_port(self.rows,z,B)
            self.assertTrue(checks)
            self.assertEqual(z["T"],er.order(p))
            for r in checks:
                self.assertEqual(r["u"]+r["anchor_remainder"],r["anchor"])
                self.assertTrue(r["anchor_remainder"].denominator%p)
                self.assertTrue(r["signed_null_remainder"].denominator%p)
                # Change a primary residue by 1/p: p-integrality fails.
                self.assertEqual((r["anchor_remainder"]-F(1,p)).denominator%p,0)

    def test_relative_period_gate_and_injective_packets(self):
        B=137
        ports=[er.primary_port(B,p) for p in er.rt.fo.primes(8*B) if 6*B<p<8*B]
        x=er.greedy(ports,B)
        self.assertEqual(x["unresolved"],0)
        for D in (1,7,16,30,67):
            for p,T,r in er.gate(ports,B,D)["relative_orders"]:
                self.assertEqual(pow(16,D*r,p),1)
                self.assertTrue(all(pow(16,D*k,p)!=1 for k in range(1,r)))
        # Exact annihilation of non-q factors using their own period.
        a,z=ports[0],ports[-1]
        D=a["T"];q=z["p"]
        for n in range(B,B+4):
            self.assertEqual(er.primary(a,n+D),er.primary(a,n))
            self.assertEqual((er.primary(z,n+D)-er.primary(z,n))%1,
                             ((pow(16,D,q)-1)*er.primary(z,n))%1)

    def test_shadow_interval_non_grid_and_variable_gap_holdouts(self):
        for M,d in ((5,3),(17,7),(43,11),(91,0)):
            g=self.rows[M]["G"]
            # Exact non-b-adic rational interior target distinct from grid targets.
            A=(self.rows[M]["P"]+F(4,3*g))/16**M
            gap=(lambda n,d=d:d) if d else (lambda n:max(1,n.bit_length()//2))
            z=er.shadow(self.rows,M,M+110,A,gap)
            for r in z["rows"]:
                self.assertEqual(r["P"]-r["Q"],self.rows[r["n"]]["delta"])
                if not r["scheduled"]:self.assertEqual(r["e"],0)
            x=er.shadow(self.rows,M,M+110,er.target(self.rows,M),gap)
            self.assertTrue(any(r["e"]>0 for r in x["rows"]))
            self.assertEqual((16**(M+110)*x["A"]).denominator,1)

    def test_conductor_birth_and_frozen_error_holdouts(self):
        births=er.birth_digits(self.rows)
        self.assertGreater(len(births),20)
        # Raw p-primary and selected common digit are genuinely different.
        self.assertTrue(any(x["digit"]!=x["raw_pP"] for x in births))
        for B in (43,113,199):
            for W in ("P","Q"):
                z=er.frozen(self.rows,B,3*B//2,W)
                self.assertLess(z[-1]["error"],z[-1]["bound"])
                self.assertLess(z[-1]["bound"],F(1,1000))

    def test_exact_difference_design_and_rank_normalization(self):
        for M in (2,5,12):self.assertEqual(er.differences(M)["count"],1+2*M*(2*M-1))
        # Exact finite cyclic-character Sidon control: all ordered nonzero differences
        # are distinct; with w inverse one difference, a single entry is 1.
        N=31;labels=[0,1,3,8]
        ds=[(j-i)%N for i in labels for j in labels if j!=i]
        self.assertEqual(len(set(ds)),len(ds))
        w=-ds[2]
        C=[int((w+d)%N==0) for d in ds]
        self.assertEqual(sum(C),1)
        self.assertEqual(F(sum(C),len(labels)),F(1,4))

    def test_full_primary_jet_mutation_and_independent_literal_holdouts(self):
        wrong=0
        for N in (7,19,43,103,211):
            for p in (3,5,7,11,13,17,19,23,29,31):
                for W in ("P","Q"):
                    x=er.compressed(N,p,W,jets=True)
                    # Direct literal denominator address scan, not the recurrence.
                    c={"P":{1:4,4:-2,5:-1,6:-1},
                       "Q":{2:4,3:2,4:2,7:F(-1,2)}}[W]
                    raw=sum((F(c.get(m%8,0),m*16**((m+7)//8)) for m in range(1,8*N+1)),F())
                    expected=er.mod(x["q"]*raw,x["q"])
                    self.assertEqual(x["residue"],expected)
                    self.assertEqual(er.compressed(N,p,W)["residue"],expected)
                    wrong+=er.compressed(N,p,W,mutate=True)["residue"]!=expected
        self.assertGreater(wrong,0)

    def test_cartier_composite_coherence(self):
        for q,r in ((3,7),(9,5),(15,21),(25,11),(77,3)):
            self.assertEqual(er.tau(q*r),er.tau(q)**r*er.tau(r))
            for W in ("P","Q"):
                for m in (1,2,3,4,5,6,7,8,19,31):
                    self.assertEqual(er.a(W,q*r*m),er.chi4(q*r)*er.tau(q*r)**m*er.a(er.swap(W,q*r),m))

if __name__=="__main__":unittest.main()
