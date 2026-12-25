"""Independent literal prime scan, transport, age-twist and resonance controls."""
import importlib.util
import unittest
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parents[1]/"research"/"2026-12-24"/"principia_fibrae_originis"
sp=importlib.util.spec_from_file_location("fo",HERE/"probe.py")
fo=importlib.util.module_from_spec(sp);sp.loader.exec_module(fo)


def independent_rows(N,p):
    out=[]
    for j in range(1,N+1):
        for c,D in [(4,8*j-7),(-2,8*j-4),(-1,8*j-3),(-1,8*j-2)]:
            if D%p==0:out.append((j,c,D))
    return out


class FibraeOriginis(unittest.TestCase):
    def test_literal_packet_and_integrality_holdout(self):
        for N in (19,67,149,311):
            P=fo.packet(N,fo.primes(8*N))
            A=sum((fo.literal(j)/16**j for j in range(1,N+1)),F())
            S,C=fo.signed_check(N,P,A)
            self.assertEqual(A,S+C)
            self.assertTrue(P)
            for p,j,c,D,s in P:
                self.assertEqual(independent_rows(N,p),[(j,c,D)])
                self.assertTrue(all(q%p for q in (8*N+1,8*N+4,8*N+5,8*N+6)))
                self.assertEqual((A-s).denominator%p!=0,True)
                self.assertEqual((C+F(1,p)).denominator%p,0)
            # Mutate one packet's signed representative; the source verifier rejects.
            wrong=P.copy()
            p,j,c,D,s=wrong[0]
            wrong[0]=(p,j,c,D,s+F(1,p))
            with self.assertRaises(AssertionError):
                fo.signed_check(N,wrong,A)

    def test_switch_and_compensation(self):
        ps=fo.primes(8*101)
        found=False
        U=fo.mo.raw_prefix(101,fo.literal)
        for N in range(73,101):
            P,Q=fo.packet(N,ps),fo.packet(N+1,ps)
            split=fo.packet_switch(P,Q)
            step=split["impulse"]
            if step:found=True
            self.assertEqual(step,fo.packet_sum(Q)-fo.packet_sum(P))
            C=U[N]/16**N-fo.packet_sum(P)
            C1=U[N+1]/16**(N+1)-fo.packet_sum(Q)
            self.assertEqual(C1-C+step,fo.literal(N+1)/16**(N+1))
        self.assertTrue(found)

    def test_same_endpoint_gram_and_marks(self):
        x=fo.bank(43,3,3,1,[1],2)
        self.assertLessEqual(len(x["exceptional"]),x["M"]*len(x["switches"]))
        for i,n in enumerate(range(x["B"],2*x["B"])):
            first=x["rows"][x["t0"]][i]
            for t,rows in x["rows"].items():
                z=rows[i]
                self.assertEqual(z["N"]+t,n)
                self.assertEqual(z["P"]+z["K"],z["Z"])
                self.assertEqual(fo.shift(z["Y"],z["Z"]),fo.shift(first["Y"],first["Z"]))
                if n not in x["exceptional"]:
                    self.assertEqual(z["P"],first["P"])
        self.assertLessEqual(x["frozen_mean2"][0],x["gram_bound"])

    def test_resonant_and_age_dependent_control(self):
        # h=k, Q=0 makes F identically zero, hence Gram = 1.
        z=fo.bank(29,3,3,1,[],0,k=1)
        for rows in z["rows"].values():
            for r in rows:self.assertEqual(r["f"],[F(0),F(0)])
        for c in z["grams"]:
            self.assertLessEqual(c["character"]["real"][0],1)
            self.assertGreaterEqual(c["character"]["real"][1],1)
        # If independent age-dependent weights were licensed, choose inverse phases.
        for t in (2,3,4):
            f=16**t*fo.mo.fake_tail(31-t)
            self.assertEqual(f+(-f),0)
        U=fo.mo.raw_prefix(53,fo.mo.fake_force)
        for n in range(31,54):
            self.assertEqual((U[n]+fo.mo.fake_tail(n))%1,0)

    def test_deterministic_age_selector(self):
        z={3:[F(1,2),F(0),F(0)],4:[F(1,20),F(1,30),F(1,9)],
           5:[F(1,100),F(1,100),F(1,100)]}
        self.assertEqual(fo.select_age(z,3),(3,4))
        z[4][2]=F(1,9)+F(1,1000)
        self.assertEqual(fo.select_age(z,3),(3,5))
        self.assertEqual(fo.select_age({3:[F(2)],4:[F(3)]},1),(0,3))

    def test_order_and_finite_character_polynomial(self):
        for h,Q,k in [(1,[],0),(-2,[1,3],0),(0,[1,-2,1],0),(2,[],2)]:
            P=fo.mo.conv([16,-1],Q) if Q else [0]
            P[0]+=k-h
            self.assertEqual(fo.mo.val(P,16),k-h)
            self.assertEqual(all(x==0 for x in P),k==h and not any(Q))
        # Top derivative nonzero for all formal orders in test range.
        for d in range(6):
            Q=fo.mo.delta(d)
            P=fo.mo.conv([16,-1],Q)
            self.assertEqual(fo.mo.val(P,16),0)
            self.assertTrue(any(P))

if __name__=="__main__":unittest.main()
