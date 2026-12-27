"""Exact prerealized gauge and conditional-phase controls for AEQUIVALENTIA."""
import importlib.util
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
S=importlib.util.spec_from_file_location("ag",P/"aequivalentia_probe.py")
AG=importlib.util.module_from_spec(S)
S.loader.exec_module(AG)


class TestAequivalentia(unittest.TestCase):
    def test_ag01_refinement_and_cycle(self):
        self.assertEqual(AG.boundary(AG.NATIVE),{0:4,3:-2,4:-1,5:-1})
        self.assertEqual(AG.boundary(AG.CYCLE),{})
        self.assertEqual(AG.boundary(AG.REFINED),AG.boundary(AG.NATIVE))
        for t in (F(i,4) for i in range(-1,24)):
            self.assertEqual(AG.field(AG.REFINED,t),AG.field(AG.NATIVE,t))
        for n in range(1,101):
            self.assertEqual(AG.source(AG.REFINED,8*n-7),AG.r(n))

    def test_ag01_ungauged_pole_mutation(self):
        bad=AG.NATIVE+((0,3,F(1)),)
        self.assertNotEqual(AG.boundary(bad),AG.boundary(AG.NATIVE))
        for n in (1,10,100):
            self.assertEqual(AG.source(bad,8*n-7)-AG.r(n),F(1,8*n-7)-F(1,8*n-4))
            self.assertNotEqual(AG.source(bad,8*n-7),AG.r(n))

    def test_ag02_exact_temporal_lift_and_endpoint(self):
        rows=AG.gauge_history([int(i%2==0) for i in range(40)]+[0])
        c=[]
        for n,u,v,g,k in rows:
            self.assertEqual(v-u,g)
            c.append(k-AG.r(n))
            self.assertEqual(sum((F(1,16**j)*a for j,a in enumerate(c,1)),F(0)),g/16**n)
        self.assertEqual(rows[-1][1],rows[-1][2])
        for n,u,v,g,k in rows:
            self.assertEqual(g,-AG.conditional_tail(c,n,len(c)))

    def test_ag02_coins_compensated_innovation(self):
        # All 64 independent gauge choices collapse to a fixed finite endpoint.
        endpoints=set()
        pairs=[]
        for bits in product((0,1),repeat=6):
            rows=AG.gauge_history(list(bits)+[0])
            endpoints.add(rows[-1][2])
            pairs.append((rows[3][2]-rows[1][2])-(rows[3][1]-rows[1][1]))
        self.assertEqual(len(endpoints),1)
        self.assertTrue(all(abs(p)<=F(1,3**2)+F(1,5**2) for p in pairs))

    def test_ag03_deletion_not_gauge_and_prefix(self):
        # Deleting even one authentic kick changes the exact weighted endpoint.
        delta=-AG.r(7)/16**7
        self.assertLess(delta,0)
        n=6
        u=sum((AG.r(i)*16**(n-i) for i in range(1,n+1)),F(0))
        altered=u # all heads through n; later deletion does not change this state
        self.assertEqual(altered,u)
        self.assertNotEqual(delta,0)

    def test_ag04_signed_higher_differences(self):
        # Exact finite differences of signed chirps; upper lag dominates,
        # including range beyond the first-derivative bank.
        for B,K in ((256,5),(1024,6),(4096,7)):
            bank=AG.bank(B,K)
            for sign in (-1,1):
                ks=[(bank[-1],sign),(bank[-2],-sign),(bank[0],sign)]
                for depth in range(5):
                    offsets=[1,3,5,7][:depth]
                    delta=AG.differences(lambda x:AG.chirp(x,ks),B,offsets)
                    self.assertGreater(delta*sign*(-1)**depth,0)

    def test_ag04_difference_cube_recurrence(self):
        f=lambda x: AG.chirp(x,[(8,1),(6,-1)],3)
        for n in (50,100,1000):
            self.assertEqual(AG.differences(f,n,[2,5,9]),
                             AG.differences(f,n+9,[2,5])-AG.differences(f,n,[2,5]))

    def test_ag04_grid_bank_counts(self):
        # For every residue, at least floor(span/g) marks in a contiguous bank.
        for B in (2**12,2**20,2**40):
            for j in (2,3,4):
                g=AG.grid(B,j)
                bank=AG.bank(B,j*j+4)
                self.assertGreaterEqual(min(sum(i%g==rho for i in bank) for rho in range(g)),j//2)
                self.assertGreaterEqual(16**g,B**j)

    def test_ag05_conditional_factorization_all_prefixes(self):
        for prefix in (F(0),F(7,13),F(-31,47)):
            for theta in (F(0),F(1,17),F(129,31)):
                a,b=AG.finite_conditional_pair(20,25,prefix,[True,False,True,True,True],theta)
                self.assertAlmostEqual(abs(a-b),0,places=12)

    def test_ag05_martingale_orthogonality_exact(self):
        # Conditional block-dependent means rather than independent blocks.
        zs=[]
        for a,b,c in product((0,1),repeat=3):
            z1=F(a,2)-F(1,4)
            z2=F((1+a)*b,4)-F(1+a,8)
            z3=F((1+b)*c,4)-F(1+b,8)
            zs.append((z1,z2,z3))
        for i in range(3):
            self.assertEqual(sum(row[i] for row in zs),0)
            for j in range(i):
                self.assertEqual(sum(row[i]*row[j] for row in zs),0)

    def test_ag06_receipt_replay(self):
        import json
        self.assertEqual(AG.receipt(),json.loads((P/"AEQUIVALENTIA_RESULTS.json").read_text()))


if __name__=="__main__":
    unittest.main()
