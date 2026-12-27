import random
import unittest
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/
    "research/2026-12-26/principia_renormalizationis_fibonaccianae"))
import fibren as R

class FibrenTests(unittest.TestCase):
    def test_fibonacci_budget_and_floor(self):
        self.assertEqual(R.oily_floor()["floor"],13)
        self.assertEqual([R.minimum_floor(*R.budget(k)) for k in range(1,13)],
                         [None,2,None,6,29,11,14,13,13,13,13,13])
        for m in (1,6,11,12,13,29,101):
            for k in range(2,13):
                a,b,c=[R.contraction(m,*R.budget(j)) for j in (k-1,k,k+1)]
                self.assertEqual(a*b,c)
        for k in range(8,16):
            self.assertEqual(R.minimum_floor(*R.budget(k)),13)

    def test_rank_and_farey(self):
        rng=random.Random(137)
        for _ in range(200):
            n=rng.randrange(1,100000);V=rng.randrange(n,4*n);k=rng.randrange(1,16)
            a=R.coordinates(n,V,k);b=R.coordinates(n,V,k+1)
            self.assertEqual(a["D"]+a["next_D"],b["next_D"])
            self.assertEqual(a["norm"],V*V-V*n-n*n)
        for m in (11,13,29):
            b=R.farey(m,64)
            lo,hi=b["lower"],b["upper"]
            self.assertGreater(lo[0]+hi[0],64)
            self.assertEqual(lo[0]*hi[1]-hi[0]*lo[1],1)
            # independent brute-force minimal contracting reduced ratio.
            best=min(F(v,n) for n in range(1,65) for v in range(n,2*n+1)
                     if R.contraction(m,n,v)<1)
            self.assertEqual(best,F(hi[1],hi[0]))
        self.assertEqual(R.farey(13,128)["upper"],(115,186))
        self.assertEqual(R.farey(13,1024)["upper"],(703,1137))

    def test_authentic_blocks_and_addresses(self):
        t=R.block_tape(13)
        self.assertEqual(t[5]["mark"].V,13)
        self.assertEqual(t[5]["mark"].n,8)
        xs=R.addresses(t)
        for r in xs:
            x=r["x"]
            self.assertEqual((x+r["C"]*pow(r["H"],-1,r["P"]))%r["P"],0)
        self.assertEqual(R.GT.decode(t[-1]["mark"]),t[-1]["word"])
        # Opposite order has same budget but different actual carry.
        a,b=t[4]["mark"],t[3]["mark"]
        self.assertNotEqual(a.then(b).C,b.then(a).C)

    def test_bounded_prefix_and_bipolar_limits(self):
        t=R.block_tape(15);rows=R.prefix_bound(t[-1]["word"])
        self.assertEqual(len(rows),610)
        interval=R.bipolar_limits(t)
        self.assertLess(interval["even"][1],interval["odd"][0])
        # Test all interval discrepancy errors independently on a smaller block.
        seq=t[10]["word"];E=[(0,0)]
        for i,a in enumerate(seq,1):E.append(R.qadd(E[-1],(a,-1)))
        for i in range(len(E)):
            for j in range(i+1,len(E)):
                d=R.qadd(E[j],R.qscale(E[i],-1))
                self.assertGreater(R.qsign(R.qadd(d,(0,1))),0)
                self.assertGreater(R.qsign(R.qadd((0,1),R.qscale(d,-1))),0)
        self.assertEqual(R.phase_period()[0],24)

    def test_native_gamma_and_ports(self):
        t=R.block_tape(10)
        for s in (F(1,2),1,F(-3,2)):
            q=F(2,7)
            r=R.block_gamma(t,s,q)
            self.assertTrue(any(r["impulses"]["C"][2:]))
            self.assertTrue(any(r["impulses"]["c"][2:]))
            self.assertFalse(any(r["impulses"]["V"][2:]))
            a=[1,-2,3,0,7,10]
            self.assertEqual(R.fib_gamma(-F(s),q,R.fib_gamma(s,q,a)),a)
        src=list(R.DB.CC.talisman_rows(R.DB.TC.SK.CT.birth_bound(4)))[-1]
        for r,tape in zip(R.native_ports(t,src),t):
            self.assertEqual(r["carry"]["decoded"],tape["mark"].C)
            self.assertEqual(r["root_defect"]["decoded"],tape["mark"].F0)

    def test_rational_finite_prefix(self):
        tape=R.block_tape(11)
        for row in tape[1:]:
            m=row["mark"];x=row["address"]["x"];w=row["word"]
            for d in (1,3,5,7):
                for z in (-2,-1,0,1,2):
                    p=d*x+2*m.P*z
                    r=R.rational_replay(p,d,w)
                    self.assertEqual(r["matched"],len(w))
                    self.assertEqual(r["numerators"][-1],(m.H*p+d*m.C)//m.P)
                    M=2*abs(p)+R.F(842*d,13)
                    self.assertTrue(all(abs(a)<=M for a in r["numerators"]))
        self.assertGreater(R.rational_horizon(-1,3)["impossible_prefix"],0)
        self.assertEqual(R.rational_replay(-1,3,(1,))["reason"],"zero numerator")

    def test_rank_gate_and_hostile(self):
        for x in (1,3,5,7,9,11):
            self.assertIn(1,R.LC.raw_history(x,30)[0])
        for n in (1,8,40):
            xs,aa=R.LC.raw_history(2**(n+1)-1,n)
            self.assertEqual(aa,[1]*n)
            self.assertEqual(R.rank_coercivity(aa)["E"],21*n)
        for n in (5,10,21):
            r=R.rank_coercivity([2]*n)
            self.assertLess(r["E"],0)
        for a in ([1,2,1,2,2],[2,2,4],[1]*10):
            r=R.conditional_gate(13,(34,55),a)
            self.assertEqual(r["upper"],R.rank_coercivity(a)["upper_34"])
        rng=random.Random(983)
        for _ in range(100):
            x=2*rng.randrange(2**24)+1
            n=rng.randrange(1,20)
            h=R.GT.descent_probe(x,n)
            self.assertEqual(h["actual"],F(h["terminal"]+1,x+1))
            R.rank_coercivity(h["labels"])

if __name__=="__main__":unittest.main()
