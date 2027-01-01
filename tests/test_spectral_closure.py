import unittest
from dataclasses import replace
from fractions import Fraction as F
from itertools import product
from math import prod
from observational_succ.spectral_closure import *
from observational_succ.duck_bbp import lifted_orbit

class SpectralClosure(unittest.TestCase):
    def good(self,start,L,H,y=0):
        for n in range(start,start+1500):
            W=window(n,L,H,y)
            if W.complete:return W
        self.fail("no calibrated complete window in finite test region")

    def test_original_marked_source_and_gamma(self):
        for n,L in product((1,2,11,31,97,1009),(1,3,5)):
            W=window(n,L,L+2)
            A=evaluated_rail(W,native_exponents(W))
            independent=sum((16**(n+L-1-t)*F(c,8*t+r)
                             for t in range(n,n+L) for c,r in zip(C,R)),F(0))
            self.assertEqual(A["value"],independent)
            self.assertEqual(A["value"],W.gamma[-1])
            self.assertEqual(A["value"],lifted_orbit(n+L-1)-16**L*lifted_orbit(n-1))
            for z in W.poles:
                self.assertEqual(prod(p**e for p,e in z.factors),z.denominator)
        bad=window(5,2,4)
        with self.assertRaises(ValueError):
            compare_rails(replace(bad,forces=(F(0),F(0))),native_exponents(bad),native_exponents(bad))

    def test_force_index_identification(self):
        values=[force_identity(n) for n in range(1,400)]
        self.assertEqual(len(set(x["phase"] for x in values)),len(values))
        self.assertEqual(values[0]["winding"],3)
        self.assertTrue(all(x["winding"]==0 for x in values[1:]))

    def test_exponent_injectivity_and_deleted_rail(self):
        for start in (100000,1000000,10001937):
            W=self.good(start,3,6)
            a=native_exponents(W)
            for i in range(len(a)):
                for exponent in (None,0,4,6):
                    b=tuple(exponent if j==i else e for j,e in enumerate(a))
                    R0=compare_rails(W,a,b)
                    self.assertEqual(R0["phase"]==0,a==b)
                    if a!=b:self.assertEqual(len(R0["moved"]),1)
            b=tuple(reversed(a));Q=compare_rails(W,a,b)
            self.assertEqual(len(Q["moved"]),8)
            self.assertEqual(Q["required_conductor"],prod(z["power"] for z in Q["moved"]))
            with self.assertRaises(ValueError):compare_rails(W,a,[W.cap+1]*len(a))

    def test_three_positions_and_mixed_boundary(self):
        W=self.good(1000000,4,7)
        for g in range(5):
            A=insert(W,((g,3),))
            closed=[r["shift"] for r in A["references"] if r["result"]["closes_phase"]]
            self.assertEqual(closed,[0] if g==0 else [1] if g==4 else [])
            self.assertEqual([x["moved_poles"] for x in A["references"]],[4*g,4*(4-g)])
        for edits in (((0,2),(4,-7)),((0,2),(4,9),(4,-1)),
                      ((0,1),(2,2),(4,3)),((1,1),(3,1))):
            A=insert(W,edits)
            self.assertEqual(any(r["result"]["closes_phase"] for r in A["references"]),
                             not any(0<g<4 for g,v in edits))
        with self.assertRaises(ValueError):insert(W,((4,1),(0,1)))

    def test_paid_rational_repair_and_integer_superposition(self):
        W=self.good(1030000,4,5)
        broken=insert(W,((2,0),))
        Q=broken["references"][0]["result"]["comparison"]
        # Contribution inserted at gap 2 is multiplied by 16**2.
        payload=-Q["delta"]/16**2
        paid=insert(W,((2,payload),))
        self.assertTrue(paid["references"][0]["result"]["closes_phase"])
        self.assertEqual(payload.denominator%Q["required_conductor"],0)
        a=native_exponents(W);R0=repair(W,a,a,123)
        self.assertTrue(R0["closes_phase"])
        self.assertEqual(R0["remaining_winding"],123)

    def test_real_first_clock_alias_retains_winding(self):
        W=window(1,3,5)
        self.assertEqual(15*forcing(1),47)
        T=insert(W,((1,1),))
        R0=T["references"][0]["result"]
        self.assertTrue(R0["closes_phase"])
        self.assertNotEqual(R0["remaining_winding"],0)
        self.assertFalse(W.complete)
        # A witnessed fixed mode cannot neutralize a deleted pole unless
        # it pays the prime power itself.
        W=self.good(1000000,2,4)
        a=native_exponents(W);b=tuple(None if i==0 else v for i,v in enumerate(a))
        Q=compare_rails(W,a,b);p=Q["moved"][0]["power"]
        self.assertFalse(repair(W,a,b,0,mode=1)["closes_mode"])
        self.assertEqual(repair(W,a,b,0,mode=p)["mode_required"],1)

    def test_partial_and_order_exceptions(self):
        W=window(1,2,5)
        self.assertFalse(W.complete)
        a=native_exponents(W);Q=compare_rails(W,a,tuple(None for _ in a))
        self.assertTrue(Q["unwitnessed"])
        # 257 divides 16**2+1, order four; size alone is insufficient.
        self.assertEqual(pow(16,4,257),1)
        n=(257+7)//8;W=window(n,1,4)
        self.assertEqual(W.poles[0].denominator,257)
        self.assertIsNone(W.poles[0].witness)
        # Enlarging threshold must not invent a witness.
        W1=window(1000000,2,4,10**9)
        self.assertFalse(W1.complete)

    def test_large_threshold_conductor_and_boundary_mass(self):
        W=self.good(10000000,3,5,200)
        Q=insert(W,((1,1),))["references"][1]["result"]["comparison"]
        self.assertGreater(Q["required_conductor"],200**len(Q["moved"]))
        for N in (3,17,61):
            z=tuple(F(n%7,7) for n in range(N))
            for g in (0,N//2,N):
                A=insertion_mass(z,((g,F(1,17)),))
                self.assertLessEqual(A["l1"],A["upper"])
            A=insertion_mass(z,((0,F(1,17)),(N,F(1,17))))
            self.assertLessEqual(A["l1"],A["upper"])

    def test_authentic_completion_cancels_raw_gamma(self):
        for n,L in product((1,11,97,100003),(1,4,7)):
            W=window(n,L,L+2)
            for depth in (0,2,5):
                Q=tail_compensation(W,depth)
                self.assertEqual(Q["right"],Q["scaled_minus_gamma"])
        A=native_slice(13,5,16)
        self.assertEqual(len(A["words"]),6)
        self.assertEqual(len(A["carries"]),5)
        self.assertIsNotNone(A["completed_zappa"])
        self.assertEqual(len(A["completed_intervals"]),6)

    def test_census_and_near_zero_native_control(self):
        S=gap_shell(1000000,30,6)
        self.assertEqual(S["complete"]+S["exceptional"],30)
        for n,complete,missing,poles in S["rows"]:
            self.assertEqual(complete,not missing)
            self.assertEqual(sum(p[-1] is None for p in poles),len(missing))
        W=self.good(1000000,2,5)
        self.assertTrue(W.complete)
        self.assertLess(W.gamma[-1],F(1,1000000))
        self.assertGreater(W.gamma[-1].denominator,1000000)
