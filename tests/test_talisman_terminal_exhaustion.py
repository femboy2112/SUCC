import json
import unittest
from fractions import Fraction as F
from pathlib import Path
from observational_succ.talisman_terminal_exhaustion import (
    predecessor_ladder,eligible_residues,coverage_cone,roof,pullback_snapshot,
    exponent_words,count_envelope,check_growth_certificate,stopping_line,shell_certificate,
    low_fraction,
)
from observational_succ.talisman_terminal_borwein import terminal_catalog,certificate
W=Path(__file__).resolve().parents[1]/"research/2026-12-31/principia_exhaustionis_terminalis/WEIGHTS.json"

def step(x):
    y=3*x+1;a=0
    while y%2==0:y//=2;a+=1
    return y,a

def hit(x,N):
    for i in range(N+1):
        if x==1:return i
        x,_=step(x)
    return None

class TestTerminalExhaustion(unittest.TestCase):
    def test_ladder_and_local_residues(self):
        for y in range(1,100,2):
            result=dict(predecessor_ladder(y,512))
            target={x:step(x)[1] for x in range(3,513,2) if step(x)[0]==y}
            self.assertEqual(result,target)
            live=eligible_residues(y)
            all_=eligible_residues(y,False)
            if y%3:
                self.assertEqual(len(all_),3)
                self.assertEqual({z for _,z in all_},{0,1,2})
                self.assertEqual(len(live),2);self.assertEqual({z for _,z in live},{1,2})
            else:self.assertEqual((live,all_),((),()))

    def test_causal_cones_and_roof_mutation(self):
        for X in (7,31,127,255):
            for N in (0,3,5,8):
                C=coverage_cone(X,N)
                self.assertTrue(C["complete"])
                self.assertEqual(C["covered"],tuple(x for x in range(1,X+1,2) if hit(x,N) is not None))
                self.assertEqual(C["exact_defect"],tuple(x for x in range(1,X+1,2) if hit(x,N) is None))
                self.assertEqual(C["total_weight"],C["covered_weight"]+sum(C["exact_defect"]))
        true=coverage_cone(7,5);false=coverage_cone(7,5,naive=True)
        self.assertIn(7,true["covered"]);self.assertNotIn(7,false["covered"])
        self.assertIsNone(false["exact_defect"])
        self.assertIsNone(coverage_cone(255,10,max_nodes=1)["exact_defect"])

    def test_transfer_and_signed_weight(self):
        for X,N in ((31,3),(127,5),(255,8)):
            Y=roof(X,1);B=coverage_cone(Y,N);C=coverage_cone(X,N+1)
            f=pullback_snapshot(B["covered"],X);g=pullback_snapshot(B["exact_defect"],X)
            self.assertEqual(f["origins"],C["covered"])
            self.assertEqual(g["origins"],C["exact_defect"])
            self.assertEqual(f["weight"],f["scaled_target_weight"]+f["vacuum"])
            self.assertEqual(g["weight"],g["scaled_target_weight"]+g["vacuum"])
            self.assertEqual(f["vacuum"],-F(len(f["origins"]),3))

    def test_exponent_counts_and_carrier(self):
        for n in range(1,5):
            for L in range(0,25,4):
                R=exponent_words(n,L);lo,hi=count_envelope(n,L)
                self.assertLessEqual(lo,len(R));self.assertLessEqual(len(R),hi)
                self.assertEqual(len(R),len({s["x"] for s in R}))
                self.assertTrue(all(s["A"]<=L for s in R))
        for n in range(1,4):
            L=14;R=exponent_words(n,L)
            catalog={x for A in range(n+3,L+1) for x in terminal_catalog(n,A)}
            self.assertEqual({s["x"] for s in R},catalog)
            for s in R:
                e=[];v=0
                for a in s["word"]:e.append(v);v+=a
                C=certificate(s["x"],n,s["A"],tuple(e))
                self.assertEqual(C["gamma"],(s["P"],s["H"],s["C"]))
                self.assertEqual(C["rows"][0]["pair_max"],s["pair_max"])

    def test_exact_growth_and_mutation(self):
        P=json.loads(W.read_text())
        for p in P:
            C=check_growth_certificate(p)
            self.assertTrue(C["valid"]);self.assertGreater(C["min_slack"],0)
            self.assertEqual(len(C["rows"]),2*C["modulus"])
            mutant={**p,"weights":{k:1 for k in p["weights"]}}
            self.assertFalse(check_growth_certificate(mutant)["valid"])
            Fline=stopping_line(100000,p)
            self.assertEqual(sum(s["probability"] for s in Fline["leaves"]),1)
            self.assertEqual(Fline["count"],len({s["record"]["x"] for s in Fline["leaves"]}))
            self.assertTrue(all(s["record"]["x"]<=100000 for s in Fline["leaves"]))
            for s in Fline["leaves"]:
                r=s["record"]
                self.assertEqual(hit(r["x"],r["n"]),r["n"])

    def test_low_shell_exact_descent(self):
        beta=F(1024,1125)
        self.assertLess(beta**8,F(1,2))
        for j in (5,10,15):
            S=shell_certificate(j);k=S["k"];m=S["m"]
            self.assertEqual(S["cylinder_mass"],low_fraction(m))
            self.assertLessEqual(S["cylinder_mass"],beta**m)
            E=set()
            for x in range(2**j+1,2**(j+1),2):
                y=x;A=0
                for _ in range(k):
                    y,a=step(y);A+=a
                if A<=5*m:
                    self.assertEqual(S["low"][x]["target"],y)
                else:
                    self.assertNotIn(x,S["low"])
                    self.assertLess(y,x)
                if y>=x:E.add(x)
            self.assertEqual(E,set(S["exceptional"]))
            self.assertLessEqual(len(E),S["upper_exception"])

if __name__=="__main__":unittest.main()
