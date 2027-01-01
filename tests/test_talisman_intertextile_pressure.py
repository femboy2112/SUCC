import unittest
from fractions import Fraction as F
from math import prod
from observational_succ.talisman_intertextile_pressure import (
    pressure_tape,chord,pressure_zappa,geodesic_quadrature,harmonic_cap,
    low_fraction,sparse_language,vp,
)
from observational_succ.talisman_causal_machine import cylinder,gamma_word

def direct(x,n):
    xs=[x];Q=[F(1)];W=[F(x)];letters=[]
    for _ in range(n):
        y=3*x+1;a=0
        while y%2==0:y//=2;a+=1
        x=y;xs.append(x);letters.append(a);Q.append(Q[-1]*F(2**a,3))
        W.append(Q[-1]*x)
    return xs,Q,W,letters

class TestPressure(unittest.TestCase):
    def test_native_independent_history(self):
        seen=set()
        for x in range(1,256,2):
            T=pressure_tape(x,9,15,2)
            xs,Q,W,letters=direct(x,9)
            for a,b,c,d in zip(T["states"],xs,Q,W):
                self.assertEqual((a["x"],a["Q"],a["W"]),(b,c,d))
            self.assertEqual(T["gain"],prod(1+F(1,3*z) for z in xs[:-1]))
            self.assertEqual([r["a"] for r in T["rows"]],letters)
            seen.update(r["form"] for r in T["rows"])
        self.assertEqual(seen,{"A","V","D+","D-","S"})

    def test_exact_chords_and_three_place_tree(self):
        for seed in (1,3,9,13,27,69,871):
            T=pressure_tape(seed,8)
            xs,Q,W,a=direct(seed,8)
            for i in range(8):
                for j in range(i+1,9):
                    c=chord(T,i,j)
                    expected=sum(3**(j-1-k)*2**sum(a[i:k]) for k in range(i,j))
                    self.assertEqual(c["gamma"]["C"],expected)
                    self.assertEqual(c["real"]*c["dyadic"]*c["ternary"],expected)
                    self.assertEqual(c["real"],W[j]-W[i])
                    self.assertEqual(c["ternary"],3**j)
                    for k in range(j+1,9):
                        d,e=chord(T,j,k),chord(T,i,k)
                        self.assertEqual(e["real"],c["real"]+d["real"])
                        self.assertEqual(e["dyadic"],c["dyadic"])
                        self.assertEqual(e["ternary"],d["ternary"])

    def test_aperture_count_and_cap(self):
        self.assertEqual(harmonic_cap(),F(171954853,2150997))
        self.assertLess(harmonic_cap(),80)
        self.assertLess(harmonic_cap(128),F(1,1000))
        for m in (0,1,2,3):
            X=2**(5*m+1)
            actual=sum(sum(direct(x,3*m)[3])<=5*m for x in range(1,X,2))
            self.assertEqual(F(actual,X//2),low_fraction(m))
            self.assertLessEqual(low_fraction(m),F(1024,1125)**m)

    def test_pressure_measure_and_quadrature(self):
        for seed in range(1,80,2):
            T=pressure_tape(seed,7)
            _,Q,W,a=direct(seed,7)
            L=W[-1]-W[0]
            self.assertEqual(sum(T["sector_charge"].values()),1-Q[-1])
            self.assertEqual(sum(Q[i]*(3-2**a[i])/3 for i in range(7)),1-Q[-1])
            G=geodesic_quadrature(T)
            self.assertEqual(G["exact"],L**3/3)
            if seed==1:self.assertNotEqual(G["left"],G["exact"])
        # Single interval: no original off-diagonal cohort, nonzero diagonal.
        G=geodesic_quadrature(pressure_tape(9,1))
        self.assertEqual(G["left"],0);self.assertEqual(G["diagonal"],F(1,81))

    def test_zappa_transport_and_roof(self):
        for seed in (1,9,27,69):
            Z=pressure_zappa(seed,6,12)
            self.assertEqual(len(Z["events"]),30)
            self.assertEqual(len(Z["diagonal"]),6)
            keys={tuple(E["clocks"]):E for E in Z["events"]}
            for (i,j),E in keys.items():
                R=keys[j,i]
                self.assertEqual(E["signed_chord"],tuple(-d for d in R["signed_chord"]))
                for kind,t in E["terms"].items():
                    self.assertEqual(t,R["terms"][kind])
                    self.assertEqual(t["total"],tuple(x+y for x,y in zip(t["current"],t["transport"])))
            self.assertEqual(Z["quadrature"]["exact"],Z["pressure"]["length"]**3/3)
        Z=pressure_zappa(1,4,12)
        self.assertTrue(all(not any(E["native"]["pair"]["current"]) for E in Z["events"]))
        self.assertTrue(any(any(E["terms"]["pressure"]["transport"]) for E in Z["events"]))

    def test_fixed_source_vs_word_only(self):
        w=(1,2,3,1);g=gamma_word(w);c=cylinder(g)
        x=c["residue"];y=x+101*c["modulus"]
        A,B=pressure_tape(x,len(w)),pressure_tape(y,len(w))
        self.assertEqual(A["native"]["gamma"],B["native"]["gamma"])
        self.assertEqual(A["length"],B["length"])
        self.assertEqual(chord(A,0,4),chord(B,0,4))
        self.assertNotEqual(A["gain"],B["gain"])
        self.assertNotEqual(A["states"][0]["Y"],B["states"][0]["Y"])

    def test_cycle_and_moving_source_mutants(self):
        T=pressure_tape(1,15)
        self.assertFalse(T["distinct_sources"])
        self.assertEqual(T["length"],F(4,3)**15-1)
        self.assertGreater(T["states"][-1]["Q"],1)
        R=sparse_language(65)
        self.assertEqual(sum(z["marker"] for z in R),7)
        for a,b in zip(R,R[1:]):
            self.assertGreaterEqual(b["origin"],a["origin"])
            self.assertEqual(b["origin"]%a["cylinder"]["modulus"],a["origin"])
            if b["marker"]:self.assertGreater(b["origin"],a["origin"])
        self.assertLess(R[-1]["Q"],F(1,10000))
        # Static near-constant W mutant with correct prime aperture, wrong recurrence.
        x=1;n=25;Wstar=F(6);Q=F(2,3)**n
        def y(q):
            v=int(Wstar/q-12)
            while v%2==0 or v%3==0:v-=1
            return v
        u,v=Q*y(Q),Q*F(2,3)*y(Q*F(2,3))
        self.assertGreater(v-u,F(4,3)*Q)
        self.assertNotEqual(v-u,Q/3)

if __name__=="__main__": unittest.main()
