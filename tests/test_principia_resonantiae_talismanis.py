"""RT independent exact holdouts and adversarial mutation controls."""
import importlib.util
import math
import unittest
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_resonantiae_talismanis"
sp=importlib.util.spec_from_file_location("rt",HERE/"probe.py")
rt=importlib.util.module_from_spec(sp);sp.loader.exec_module(rt)

class ResonantiaeTalismanis(unittest.TestCase):
    def test_literal_conductor_and_primary_winding(self):
        rows=rt.history(157)
        for r in rows[1:]:
            n=r["n"];a=8*n-7
            p=F(6,a*(a+3))+F(4,a*(a+4))+F(5,a*(a+5))
            q=F(2,4*n-3)+F(2,8*n-5)+F(1,2*(2*n-1))-F(1,2*(8*n-1))
            self.assertEqual((r["p"],r["q"]),(p,q))
            self.assertEqual(r["G"],math.gcd(p.denominator,q.denominator))
            self.assertEqual(r["P"]%1,r["a"]+F(r["k"],r["H"]))
            self.assertEqual(r["Q"]%1,(r["a"]+F(r["k"],r["H"])-r["delta"])%1)
            for W in ("P","Q"):
                for m in r[W+"marks"]:
                    self.assertEqual(m["winding"]+sum(x[2] for x in m["primary"]),F(m["c"],m["d"]))
        self.assertEqual(rows[8]["g"],3*rows[8]["G"])
        self.assertNotEqual(rows[8]["G"],rows[8]["g"])

    def test_sharp_hankel_holdout_and_identical_path_mutation(self):
        for L in (1,2,4,9,11):
            j=rt.jets(L)
            self.assertEqual(j["literal_2P2Q_jet"][:-1],[0]*(2*L-1))
            self.assertNotEqual(j["first_coefficient"],0)
            self.assertTrue(all(x>0 for x in j["pivots"]))
        # Identical rail has exact nontrivial annihilator (1,-1).
        for n in (2,19,37):
            self.assertEqual(rt.force(n,"P")-rt.force(n,"P"),0)
            self.assertNotEqual(rt.force(n,"P")-rt.force(n,"Q"),0)

    def test_natural_endpoint_and_wrong_endpoint(self):
        rows=rt.history(75)
        for n in (11,36,74):
            g=rt.go.add([rows[n]["P"]]*2,rt.tail(n,"P",14))
            for W in ("P","Q"):
                for t in (1,3,5):
                    N=n-t
                    end=rt.go.add(rt.go.scale(rt.tail(N,W,14+t),16**t),[16**t*rows[N][W]]*2)
                    self.assertLessEqual(max(g[0],end[0]),min(g[1],end[1]))
                    # Shift endpoint by one, retaining age; intervals no longer meet.
                    wrong=rt.go.add(rt.go.scale(rt.tail(N+1,W,14+t),16**t),[16**t*rows[N+1][W]]*2)
                    self.assertLess(g[1],wrong[0])

    def test_critical_shadow_arbitrary_prefix_holdouts(self):
        rows=rt.history(201)
        for M in (3,8,26,113):
            x=rt.shadow(rows,M,M+70)
            for r in x["rows"]:
                j=r["n"];a=rows[j]
                self.assertEqual(r["P"]-r["Q"],a["delta"])
                self.assertEqual((16**j*x["target"])%1,0)
                self.assertEqual(r["P"]+r["d"],16**j*x["target"])
                self.assertEqual(a["p"].denominator%r["p"].denominator,0)
                self.assertEqual(a["q"].denominator%r["q"].denominator,0)
            self.assertTrue(any(r["p"]>=F(1,rows[r["n"]]["g"]) for r in x["rows"]))

    def test_whole_q_oily_and_size_bias(self):
        # Holdouts outside receipt; limit coefficient is about -1.65836.
        for N in (67,531):
            z=rt.q_oily(N)
            self.assertLess(z["scaled_oily_defect"][0],F(-8,5))
            self.assertGreater(z["scaled_oily_defect"][1],F(-17,10))
            p=rt.tail(N,"P",14);q=rt.tail(N,"Q",14)
            ratio=rt.go.scale(rt.go.div(p,q),8*N+1)
            self.assertGreater(ratio[0],F(19,10))
            self.assertLess(ratio[1],F(21,10))

    def test_coherent_operator_identity_exact_walsh_control(self):
        # Two orthonormal reference vectors in four coordinates.
        V=[(1,1,1,1),(1,1,-1,-1)]
        def inner(x,y):return sum(F(a*b,4) for a,b in zip(x,y))
        for w,diag,scatter,leak in [((1,1,1,1),1,0,0),
                                    ((1,1,-1,-1),0,2,0),
                                    ((1,-1,1,-1),0,0,2)]:
            W=[tuple(a*b for a,b in zip(w,v)) for v in V]
            C=[[inner(v,u) for u in W] for v in V]
            self.assertEqual(C[0][0],diag);self.assertEqual(C[1][1],diag)
            s=sum(C[i][j]**2 for i in range(2) for j in range(2) if i!=j)
            l=0
            for j,u in enumerate(W):
                residual=[x-sum(C[i][j]*V[i][k] for i in range(2)) for k,x in enumerate(u)]
                l+=inner(residual,residual)
            self.assertEqual((s,l),(scatter,leak))
            self.assertEqual(2*diag**2+s+l,2)

    def test_certified_directed_bank_holdout(self):
        x=rt.bank(rt.history(63),29,3,2)
        for z in x["scattering"]:
            if z["i"]==z["j"]:self.assertEqual(z["phase"],x["mu"])
        for r in x["raws"]:
            for p in r["points"]:
                self.assertEqual(rt.go.add(p["Y"],[p["Z"]]*2),r["G"])

if __name__=="__main__":unittest.main()
