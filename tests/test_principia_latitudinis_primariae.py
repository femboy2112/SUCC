"""Local mathematical regression, independent of the universal paper proofs."""
import importlib.util
import cmath
from fractions import Fraction as F
from math import gcd, lcm, pi, isqrt, log
from pathlib import Path
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
S=importlib.util.spec_from_file_location("lp",P/"latitudinis_probe.py")
LP=importlib.util.module_from_spec(S)
S.loader.exec_module(LP)


class TestLatitudinis(unittest.TestCase):
    def test_lp01_growing_support_cost_identity(self):
        primes=[3,5,7,11,13,17,19]
        for j in range(1,len(primes)+1):
            bank=primes[:j]
            orders=[LP.PP.order_mod(16,p) for p in bank]
            K=lcm(*orders)
            C=1
            for p,o in zip(bank,orders):
                c=LP.PP.vp(16**K-1,p)
                self.assertEqual(c,LP.PP.vp(16**o-1,p)+LP.PP.vp(K,p))
                C*=p**c
            self.assertGreaterEqual(C,3)
            # Direct independent order at small subset powers.
            if j<=4:
                Q=1
                for p in bank: Q*=p*p
                self.assertGreaterEqual(LP.PP.order_mod(16,Q)*C,Q)

    def test_lp02_exact_screening_nonunit_harmonics(self):
        for j,n,A,B,p,x in LP.breadth_states(5):
            d=2**j
            for h in (1,3,17,27,257):
                for s in (1,2,3,9,13):
                    expected=3**max(0,2*j-1-LP.PP.vp(s,3)-LP.PP.vp(h,3))
                    self.assertEqual(LP.screen_modulus(x,d,s,h),expected)
                    # Compare exact correlation of the original rational phase.
                    t=7
                    q=x.denominator
                    corr=(F(h*x.numerator*(pow(16,t+s*d,q)-pow(16,t,q)),q))%1
                    f=LP.PP.reduced_difference(q,h*x.numerator,[s*d])
                    self.assertEqual(corr,(f*16**t)%1)

    def test_lp02_insufficient_active_sector_control(self):
        # With A=1, short-order breadth is not enough. The Q=16^k-1
        # orbit stays almost entirely near phase 0.
        for k in (4,8,16,32):
            q=16**k-1
            self.assertEqual(LP.PP.order_mod(16,q),k)
            self.assertGreater(LP.PP.prefix_statistics(F(1,q),k)[0],0.95)

    def test_lp03_carry_and_primary_nesting(self):
        old=[]
        prev=0
        for j,n,A,B,p,x in LP.breadth_states(5):
            self.assertNotIn(p,old)
            self.assertTrue(all(p%d for d in range(2,isqrt(p)+1)))
            self.assertEqual(LP.PP.order_mod(16,p),2**j) if p<1000 else None
            self.assertEqual(pow(16,2**(j-1),p),p-1)
            self.assertEqual(x.denominator,A*B)
            self.assertEqual(gcd(x.numerator,x.denominator),1)
            self.assertEqual((9*A+7)//8-n,A)
            self.assertGreater(n,prev)
            self.assertTrue(all(x.denominator%q==0 for q in old))
            old.append(p)
            prev=n

    def test_lp03_direct_history(self):
        direct=F(0)
        for j,n,A,B,p,x in LP.breadth_states(4):
            direct+=F(1,A*p*16**n)
            self.assertEqual((direct*16**n)%1,x)

    def test_lp03b_literal_four_pole_with_breadth(self):
        prev=0
        poles=[]
        for i,pole,n,A,B,p,x,c in LP.literal_breadth_states():
            poles.append(pole)
            self.assertGreaterEqual(n,2*prev)
            prev=n
            exact={1:F(4,8*n-7),2:F(-2,8*n-4),3:F(-1,8*n-3),4:F(-1,8*n-2)}[pole]
            self.assertEqual(c,16*exact)
            self.assertEqual(x.denominator%(A*B),0)
            self.assertIn(x.denominator//(A*B),(1,13))
            self.assertEqual(LP.screen_modulus(x,3*2**i,1),max(1,A//9))
        self.assertEqual(poles,[4,1,3,2])

    def test_lp04_exact_cross_lag_transfer(self):
        for n in (1,10,100,1000):
            for d,e in ((1,2),(2,5),(4,10)):
                Jd,Je=LP.literal_transfer(n,d),LP.literal_transfer(n,e)
                rest=sum((16**(e-i)*LP.PP.R(8*(n+i)-7) for i in range(d+1,e+1)),F(0))
                self.assertEqual(Je-Jd,(16**(e-d)-1)*Jd+rest)
                self.assertGreater(Je,Jd)
                self.assertGreater(Je,LP.literal_transfer(n+1,e))
                self.assertGreater(Je-2*LP.literal_transfer(n+1,e)+LP.literal_transfer(n+2,e),0)

    def test_lp04_float_receipt_against_exact(self):
        for n in (17,257,4096,65536,131071):
            for d in (1,4,7,11):
                exact=float(LP.literal_transfer(n,d))
                self.assertAlmostEqual(LP.literal_transfer_float(n,d)/exact,1,places=12)

    def test_lp05_analysis_operator_on_actual_carried_states(self):
        B=256
        # Small diagnostic lag bank (includes lags outside asymptotic range).
        lags=(4,5,6,7)
        u=F(0)
        a=[]
        vecs=[[] for _ in lags]
        for n in range(1,2*B):
            u=(16*u+LP.PP.R(8*n-7))%1
            if n>=B:
                a.append(cmath.exp(2j*pi*float(u)))
                for v,d in zip(vecs,lags):
                    v.append(cmath.exp(2j*pi*float(LP.literal_transfer(n,d)%1)))
        inner=lambda x,y:sum(i.conjugate()*j for i,j in zip(x,y))/B
        grammax=max(abs(inner(x,y)) for i,x in enumerate(vecs) for y in vecs[:i])
        energy=sum(abs(inner(a,v))**2 for v in vecs)
        self.assertLessEqual(energy,1+(len(lags)-1)*grammax+1e-10)

    def test_lp05_locked_seed_exact_finite_tail_mutation(self):
        # For a finite closing tail, the pair identity is exact already.
        n=100
        D=12
        end=n+D+10
        tail=lambda k:sum((F(1,16**(i-k))*LP.PP.R(8*i-7)
                           for i in range(k+1,end+1)),F(0))
        tn=tail(n)
        for d in range(1,D+1):
            J=LP.literal_transfer(n,d)
            self.assertEqual((16**d-1)*(-tn)+J,tn-tail(n+d))
            self.assertLess(abs(tn-tail(n+d)),F(1,n*n))

    def test_lp06_underflow_and_exact_certificate(self):
        log_bound=LP.DS._log_bound(3,1,16384,8192,5492,2700*log(3),2699,1)
        self.assertLess(log_bound,-1000)
        self.assertGreater(LP.DS.bound_pk(3,1,16384,8192,5492,2700,1),0)
        exact=LP.DS.bound_exact(3,1,16384,3**8192,5492,3**2700,1)
        self.assertIsInstance(exact,F)
        self.assertGreater(exact,0)
        self.assertLess(exact,F(1,2**2000))
        # One-term prefix must be covered exactly.
        self.assertGreaterEqual(exact,F(1,3**8192))

    def test_lp06_exact_bound_small_and_rejected(self):
        for p,c,e,x,g,H in ((3,1,20,10,7,3),(5,1,16,8,6,4),(3,2,20,10,6,3)):
            exact=LP.DS.bound_exact(p,c,e,p**x,g,H,1)
            if exact is not None:
                actual=LP.DS.max_prefix_ratio(1,1+p**c,p**e,p**x)
                self.assertLessEqual(actual,float(exact)+1e-10)
        self.assertIsNone(LP.DS.bound_exact(3,1,10,3**8,6,3,2))
        with self.assertRaises(TypeError):
            LP.DS.bound_exact(3,1,10,3.0,6,3,2)


if __name__=="__main__":
    unittest.main()
