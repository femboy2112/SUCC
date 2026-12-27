from pathlib import Path
import importlib.util
import unittest
from fractions import Fraction as F
P=Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_couplationis_cyclotomicae/cyclotomic.py"
sp=importlib.util.spec_from_file_location("cyc",P);c=importlib.util.module_from_spec(sp);sp.loader.exec_module(c)

class Coupling(unittest.TestCase):
    def test_cyclotomic(self):
        self.assertEqual(c.power(c.Z,12),c.ONE)
        self.assertEqual(c.mul(c.U2,c.power(c.ALPHA,2)),c.scale(2,c.ONE))
        self.assertEqual(c.mul(c.U3,c.power(c.BETA,2)),c.scale(3,c.ONE))
        self.assertEqual(c.scale(3,c.power(c.ALPHA,2)),c.scale(2,c.mul(c.power(c.Z,5),c.power(c.BETA,2))))
        self.assertEqual((c.norm(c.ALPHA),c.norm(c.BETA)),(4,9))
    def test_odd_runs(self):
        for x in range(1,2048,2):
            r=c.run(x);self.assertEqual(r["replay"]["terminal"],r["terminal"])
            self.assertEqual(r["grade"],5*r["mark"][1]-3*r["mark"][0])
    def test_equal_valuation(self):
        r=c.run(141);self.assertEqual((r["e"],r["h"],r["chi"],r["after"]),(2,1,2,(1,3,1)))
        self.assertNotEqual(r["after"][1],min(sum(r["before"][:2]),r["h"]))
    def test_projected_cycle(self):
        a,b=c.run(11),c.run(55)
        self.assertEqual(a["after"][1:],b["before"][1:])
        self.assertEqual(b["after"][1:],a["before"][1:])
        self.assertEqual(a["credit"]+b["credit"],1)
        self.assertGreaterEqual(min(a["replay"]["path"]+b["replay"]["path"]),11)
        self.assertIsNone(c.finite_credit([(a["before"][1:],a["after"][1:],a["credit"]),(b["before"][1:],b["after"][1:],b["credit"])]))
    def test_finite_credit_controls(self):
        edges=[("a","b",2),("b","a",-2),("b","c",4)]
        H=c.finite_credit(edges);self.assertTrue(all(H[x]>=w+H[y] for x,y,w in edges))
        self.assertIsNone(c.finite_credit(edges+[("c","a",-5)]))
        self.assertEqual(c.finite_credit([]),{})
    def test_phantom(self):
        r=c.sew([11,55],11);self.assertFalse(r["faithful"])
        self.assertEqual([z["delta"] for z in r["rows"]],[42,-36])
        self.assertEqual([z["J"] for z in r["rows"]],[336,-144])
        self.assertEqual(r["rows"][-1]["terms"],[9072,-9216])
    def test_endpoint_cancellation(self):
        r=c.sew([1,9],1);self.assertFalse(r["faithful"])
        self.assertEqual([z["J"] for z in r["rows"]],[32,0])
        self.assertGreater(c.gamma_journal(r,F(-1))["energy"],0)
    def test_faithful_positive_credit(self):
        r=c.sew([55,47]);self.assertTrue(r["faithful"])
        self.assertGreater(r["rows"][0]["credit"],0)
        self.assertEqual(c.gamma_journal(r,2)["energy"],0)
    def test_gamma_orders(self):
        for t in (c.sew([11,55],11),c.sew([1,9],1),c.sew([11,13])):
            for s in (F(-3,2),-1,0,1,F(5,2)):
                for q in (F(1,16),F(-1,3)):
                    g=c.gamma_journal(t,s,q)
                    self.assertEqual(g["decoded"],[r["delta"] for r in t["rows"]])
                    self.assertEqual(g["energy"]==0,t["faithful"])
                    self.assertEqual(g["prefix_energy"]==0,t["faithful"])
    def test_talisman(self):
        for t in (c.sew([11,55],11),c.sew([1,9],1),c.sew([11,13])):
            for r in t["rows"]:
                p=c.port(t,r["index"])
                self.assertEqual(p["recovered"],r["J"])
                self.assertGreater(p["moduli"][0]*p["moduli"][1],2*r["bound"])
                if p["d"]:self.assertLessEqual(p["moduli"][0]*p["moduli"][1]//3,2*r["bound"])
    def test_residue_self_loop(self):
        for e in range(1,9):
            for h in range(7):
                x=2**(e+4)*3**h-1;y=c.RX.short_step(x)
                self.assertGreaterEqual(x,11)
                self.assertEqual(x%(2**e*3**h),y%(2**e*3**h))
                self.assertEqual(5-3,2)
    def test_vacuum(self):
        for x in range(11,301):
            y=x;n=0
            while y>=11 and n<25:y=c.RX.short_step(y);n+=1
            if n:c.vacuum_bound(x,n)
    def test_unbounded_family(self):
        for a in (1,2,7,20,31):
            for b in (2,3,9,17):
                r=c.regeneration_family(a,b)
                self.assertEqual(r["credit"],2*a-6)
                self.assertEqual(r["chi"],b-1)
    def test_full_credit_gamma(self):
        for case in (c.sew([11,55],11),c.sew([55,47])):
            for s in (F(-3,2),0,2):
                r=c.full_credit_gamma(case,s)
                self.assertEqual(r["inverse"]["output"],r["input"])
    def test_errors(self):
        for x in (0,-1,2):self.assertRaises(ValueError,c.run,x)
        self.assertRaises(ValueError,c.sew,[])
        self.assertRaises(ValueError,c.gamma_journal,c.sew([1]),1,0)
        self.assertRaises(ValueError,c.vacuum_bound,1,1)
        self.assertRaises(ValueError,c.port,c.sew([1]),1,10)

if __name__=="__main__":unittest.main()
