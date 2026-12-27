"""Independent literal lanes, transport quotient and adversarial mutation checks."""
import importlib.util
import math
import unittest
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parents[1]/"research"/"2026-12-24"/"principia_memoriae_originis"
sp=importlib.util.spec_from_file_location("mo",HERE/"probe.py")
mo=importlib.util.module_from_spec(sp);sp.loader.exec_module(mo)


def literal(j):
    return F(4,8*j-7)-F(2,8*j-4)-F(1,8*j-3)-F(1,8*j-2)


class MemoriaOriginis(unittest.TestCase):
    def test_independent_literal_and_quotient(self):
        # Independently compute from literal signed poles and explicit closed sum.
        for N,t,Q in [(1,2,[1]),(31,5,[3,-4,0,1]),(89,7,mo.delta(3)),(157,9,mo.delta(5))]:
            P=mo.conv([-16,1],Q)
            Z=[16**t*sum((16**(n-j)*literal(j) for j in range(1,n+1)),F())
               for n in range(N,N+len(P))]
            self.assertEqual(mo.dot(P,Z),16**t*sum(c*literal(N+i+1) for i,c in enumerate(Q)))
            self.assertEqual(mo.val(P,16),0)
            self.assertNotEqual(mo.val([P[0]+1]+P[1:],16),0)
            # Wrong seed invisible to quotient, but not to retained anchor.
            altered=[z+16**(N+t+i)*F(3,17) for i,z in enumerate(Z)]
            self.assertEqual(mo.dot(P,altered),mo.dot(P,Z))
            self.assertNotEqual(altered[0],Z[0])
            # Deleted anchor corrupts a nonempty raw deck.
            self.assertNotEqual(Z[1]-16*0,Z[1]-16*Z[0])

    def test_marks_and_innovation_mutation(self):
        U=mo.raw_prefix(37)
        ev={j:mo.go.event(j) for j in range(1,38)}
        out=mo.fold_record(31,5,[1,0,-1],U,ev)
        self.assertEqual(len(out["marks"]),3)
        self.assertTrue(all(z["weight"]==0 for z in out["marks"][1]["lanes"]))
        n=32
        self.assertEqual(sum(F(z["c"],z["d"]) for z in ev[n]["lanes"]),literal(n))
        ev[n]["lanes"][0]["deck"]+=1
        with self.assertRaises(AssertionError):
            mo.fold_record(31,5,[1,0,-1],U,ev)

    def test_positive_tower_independent_differencing(self):
        # Recursive finite differencing, not the binomial implementation.
        for n in (7,61,601):
            row=[literal(n+j+1) for j in range(8)]
            for d in range(7):
                self.assertGreater(row[0],0)
                self.assertEqual(row[0],mo.dot(mo.delta(d),[literal(n+i+1) for i in range(d+1)]))
                row=[x-y for x,y in zip(row,row[1:])]
        # Degree and independent coordinate matrix: adding the field coordinate
        # raises the maximum noncancelled derivative order by one.
        for L in range(2,8):
            P=mo.delta(L-1)
            c=mo.val(P,16)
            self.assertNotEqual(c,0)
            # Represent P(z)=c+(16-z)Q(z) by integer synthetic division.
            coeff=P.copy(); coeff[0]-=c
            Q=[0]*(L-1)
            for i in reversed(range(1,L)):
                Q[i-1]=-coeff[i]
                coeff[i]=0;coeff[i-1]-=16*Q[i-1]
            self.assertEqual(coeff,[0]*L)
            self.assertNotEqual(mo.val(mo.conv([-16,1],Q),1),0)
            self.assertEqual(mo.val(P,1),0)

    def test_rate_boxes_and_offset(self):
        for N,d in [(33,0),(997,1),(2003,3)]:
            out=mo.boxes(N,d,3)
            self.assertEqual(out["m"],d+2)
            self.assertLessEqual(out["mean_v"][1],out["baseline"])
            self.assertLess(out["root"][0],out["root"][1])
            self.assertLess(out["correction"][1],0)
            self.assertLess(out["oily"][1],F(40819,1000000))
        # A scale mutation is not the same unit exponential fixed point.
        lam=F(6180339887498948,10**16)
        self.assertLess(1/(1+2*lam),lam)

    def test_fake_zero_seed_and_contacts(self):
        U=mo.raw_prefix(89,mo.fake_force)
        for n in range(2,90):
            self.assertEqual(U[n]+mo.fake_tail(n),16**n*F(1,64))
            self.assertEqual((U[n]+mo.fake_tail(n))%1,0)
            self.assertGreater(mo.fake_force(n),0)
            self.assertNotEqual(mo.fake_force(n),literal(n))
        out=mo.bank(37,4,[1],mo.fake_force)
        self.assertLessEqual(out["maximum"],out["blockcap"])
        self.assertEqual(mo.max_arc([F(0),F(1,100),F(99,100)],F(1,50)),3)
        self.assertEqual(mo.max_arc([F(0),F(0),F(1,2)],F(0)),2)

if __name__=="__main__":
    unittest.main()
