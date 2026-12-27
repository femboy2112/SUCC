"""Exact checks of native cross-place transport and floor-blind controls."""
from collections import Counter
from fractions import Fraction as F
import importlib.util
from pathlib import Path
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
S=importlib.util.spec_from_file_location("ta",P/"transductionis_probe.py")
TA=importlib.util.module_from_spec(S)
S.loader.exec_module(TA)


class TestTransductionis(unittest.TestCase):
    def test_ta01_rational_collapse_and_isometry(self):
        for n in range(-25,100):
            self.assertEqual(TA.r(n),TA.rational_r(n))
            self.assertEqual(TA.r(n).denominator%2,1)
        for n in range(-10,15):
            for m in range(n+1,25):
                d=TA.r(n)-TA.r(m)
                self.assertEqual(TA.vp(d.numerator,2)-TA.vp(d.denominator,2),TA.vp(n-m,2))

    def test_ta01_clock_permutation_and_native_clock(self):
        for u in range(1,10):
            self.assertEqual(len({TA.binary_clock(n,u) for n in range(2**u)}),2**u)
        states=TA.exact_states(80)
        for n in range(1,81):
            for u in (1,4,7,12,17):
                lhs=(TA.binary_clock(n,u)-pow(16,n,2**u)*TA.binary_clock(0,u))%2**u
                self.assertEqual(lhs,TA.residue(states[n],2**u))

    def test_ta02_missing_ordinal_quotient(self):
        u,m=4,3
        counts=Counter((TA.binary_clock(n,u),n%3**m) for n in range(2**u*3**m))
        self.assertEqual(len(counts),2**u*3**m)
        self.assertEqual(set(counts.values()),{1})
        for r in range(2**u):
            self.assertEqual(len({(r+2**u*q)%3**m for q in range(3**m)}),3**m)

    def test_ta03_native_birth_by_direct_scan(self):
        for a in range(1,8):
            D=3**a
            actual=next(n for n in range(1,TA.birth(a)+1)
                        if any((8*n-b)%D==0 for b,c in TA.POLES))
            self.assertEqual(actual,TA.birth(a))

    def test_ta03_exact_states_and_holonomy(self):
        states=TA.exact_states(TA.birth(7))
        for a in range(1,7):
            for k in range(1,min(3,(a+2)//2)+1):
                mod=3**k
                misses=0
                for n,i,b,z,H,H0 in TA.event_states(a,5,k):
                    actual=TA.residue(3**a*states[n],mod)
                    self.assertEqual(z,actual)
                    self.assertEqual(H,actual*pow(16,-n,mod)%mod)
                    misses+=H!=H0
                self.assertLessEqual(misses,len(TA.event_rows(a,k)))

    def test_ta03_top_trit_cancellation(self):
        for a in (3,4,5,6):
            cells=TA.ideal_cells(a,1,TA.event_rows(a,1))
            self.assertEqual(cells,[(1,4,1),(4,5,2),(5,6,0)] if a%2==0 else [(2,3,1)])

    def test_ta04_joint_counting_and_model_contraction(self):
        for a,u,k in ((4,2,2),(6,2,2),(8,2,2),(7,3,3)):
            dist=TA.joint_tv(a,u,k)
            # deliberately loose finite envelope for boundary counts
            self.assertLessEqual(dist,32*F(2**u*3**(2*k),3**a))
        self.assertLess(TA.joint_tv(8,2,2),TA.joint_tv(4,2,2))

    def test_ta05_certified_floor_signed_carry(self):
        states=TA.exact_states(80)
        prev_A=0; prev_eps=0
        for n in range(1,81):
            U=states[n]; A,K=TA.selected_prefix(n,U)
            eps=A-U.__floor__()
            self.assertIn(eps,(0,1))
            d=A-16*prev_A
            self.assertTrue(0<=d<16)
            q=(16*(states[n-1]%1)+TA.r(n)).__floor__()
            self.assertEqual(d,q+eps-16*prev_eps)
            P,Q=U.numerator,U.denominator; B=P-Q*A
            self.assertEqual(F(B,Q),U-A)
            v=TA.vp(Q,3); Qp=Q//3**v
            mod=3**4
            self.assertEqual(((P-B)//3**v)*pow(Qp,-1,mod)%mod,A%mod)
            prev_A,prev_eps=A,eps

    def test_ta05_projected_floor_ambiguity(self):
        n=22; a=4; k=3; u=5; m=3
        U=TA.exact_states(n)[n]
        A,_=TA.selected_prefix(n,U)
        self.assertEqual(len({(A+2**u*j)%3**m for j in range(3**m)}),3**m)
        for j in range(3**m):
            V=U+2**u*j
            self.assertEqual(TA.residue(U,2**u),TA.residue(V,2**u))
            self.assertEqual(TA.residue(3**a*U,3**k),TA.residue(3**a*V,3**k))

    def test_ta05b_transition_and_return_lag_controls(self):
        # Actual floors certified against the analytic tail.
        states=TA.exact_states(100)
        A=[0]+[TA.selected_prefix(n,states[n])[0] for n in range(1,101)]
        for seq,raw in ((A,[u.__floor__() for u in states]),):
            eps=[x-y for x,y in zip(seq,raw)]
            for m,d in ((1,1),(2,3),(3,9)):
                mod=3**m
                for n in range(1,101-d):
                    diff=(seq[n+d]-16**d*seq[n])-(raw[n+d]-16**d*raw[n])
                    self.assertEqual(diff,eps[n+d]-16**d*eps[n])
                    if diff%mod:
                        self.assertTrue(any(eps[j]!=eps[j-1] for j in range(n+1,n+d+1)))
        # Hostile synthetic completed path: many zeros but nontrivial
        # activations and deactivations, with a decreasing certified tail.
        alpha=sum((F(1,16**j) for j in (10,20,30,40)),F(0))
        xs=[16**n*alpha%1 for n in range(45)]
        eps=[int(x<F(1,(8*n+1)**2)) for n,x in enumerate(xs)]
        activates=[n for n in range(1,len(eps)) if eps[n]>eps[n-1]]
        self.assertGreaterEqual(len(activates),2)
        for n in activates:
            L=0
            while 16**(L+1)<=(8*n+1)**2:L+=1
            for j in range(n+1,min(n+L+1,len(eps))):
                self.assertEqual(xs[j],16**(j-n)*xs[n])
                self.assertLessEqual(eps[j],eps[j-1])

    def test_ta06_constant_digit_joint_hostile_control(self):
        u,m=3,3
        cnt=Counter()
        for n in range(2**u*3**m):
            prefix=(16**n-1)//15
            cnt[TA.binary_clock(n,u),prefix%3**m]+=1
            self.assertEqual((16**(n+1)-1)//15-16*prefix,1)
        self.assertEqual(len(cnt),2**u*3**m)
        self.assertEqual(set(cnt.values()),{1})

    def test_ta06_oriented_word_decoder(self):
        states=TA.exact_states(70)
        A=[0]+[TA.selected_prefix(n,states[n])[0] for n in range(1,71)]
        for n in range(1,60):
            for ell in (1,2,3,4,5):
                mod=3
                while mod<16**ell:mod*=3
                W=A[n+ell]-16**ell*A[n]
                self.assertTrue(0<=W<16**ell)
                self.assertEqual((A[n+ell]%mod-pow(16,ell,mod)*(A[n]%mod))%mod,W)


if __name__=="__main__":
    unittest.main()
