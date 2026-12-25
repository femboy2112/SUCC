"""Local proof regressions, distinct from the analytic proof in POLI_POLORUM.md."""
import cmath
from fractions import Fraction as F
import importlib.util
from itertools import product
from math import gcd, lcm, pi
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"research/2026-12-25/principia_scalae/poli_polorum_probe.py"
spec=importlib.util.spec_from_file_location("pp",SRC)
pp=importlib.util.module_from_spec(spec)
spec.loader.exec_module(pp)


class TestPoliPolorum(unittest.TestCase):
    def test_pp01_generator_identity(self):
        for s in range(1,301):
            r=pp.R(s)
            self.assertEqual(r,pp.generator(s))
            self.assertEqual(r,F(15*s*s+121*s+240,s*(s+3)*(s+4)*(s+5)))
            self.assertLessEqual(F(15,(s+5)**2),r)
            self.assertLessEqual(r,F(15,s*s))

    def test_pp02_order_bound_holdout_prime_sets(self):
        for P in ((3,13),(5,7),(7,11),(3,5,7)):
            K=lcm(*(pp.order_mod(16,p) for p in P))
            c={p:pp.vp(16**K-1,p) for p in P}
            CP=1
            for p in P:
                CP*=p**c[p]
            for es in product(range(1,4),repeat=len(P)):
                Q=1
                for p,e in zip(P,es):
                    Q*=p**e
                tau=pp.order_mod(16,Q)
                self.assertGreaterEqual(tau*CP,Q)

    def test_pp02_exact_repeated_differences_holdout(self):
        # Independently form the alternating additive cube and compare its
        # fractional phase to the factored recurrence. Includes non-unit h.
        for Q in (3**7,5**5,3**5*13**2,7**3*11**2):
            for a, offsets in ((1,[3,9]),(5,[2,4,7]),(27,[3,6,9])):
                for t in (0,1,13):
                    cube=0
                    for bits in product((0,1),repeat=len(offsets)):
                        shift=sum(d*b for d,b in zip(offsets,bits))
                        cube+=(-1)**(len(offsets)-sum(bits))*a*pow(16,t+shift,Q)
                    factored=pp.reduced_difference(Q,a,offsets)
                    self.assertEqual(F(cube,Q)%1,(factored*pow(16,t,Q))%1)

    def test_pp02_exact_primary_reduction(self):
        for P in ((3,),(3,13),(5,7)):
            K=lcm(*(pp.order_mod(16,p) for p in P))
            exps={p:12+i for i,p in enumerate(P)}
            Q=1
            d=K
            for p,e in exps.items():
                Q*=p**e
                d*=p**(e//4)
            for shifts in ((1,2),(3,5),(7,13)):
                f=pp.reduced_difference(Q,1,[d*s for s in shifts])
                expected=1
                for p,e in exps.items():
                    v=sum(pp.vp(16**K-1,p)+e//4+pp.vp(s,p) for s in shifts)
                    expected*=p**max(0,e-v)
                self.assertEqual(f.denominator,expected)

    def test_pp02_finite_vdc_inequality(self):
        for Q in (81,625,729,3**4*13):
            seq=[cmath.exp(2j*pi*pow(16,t,Q)/Q) for t in range(47)]
            for L in (1,7,17,47):
                z=seq[:L]
                for d,H in ((1,2),(3,4),(13,7),(49,4)):
                    self.assertLessEqual(abs(sum(z))**2,pp.vdc_rhs(z,d,H)+1e-8)
        # Locked/constant control: correlations attain their full overlap.
        z=[1+0j]*31
        self.assertGreaterEqual(pp.vdc_rhs(z,3,4),31**2)

    def test_pp04_all_orders_and_history(self):
        for m in (1,2,3,4,7,12):
            states=list(pp.theta_states(m,5))
            for j,D,n,x in states:
                self.assertEqual(x.denominator,D**m)
                self.assertEqual(x.numerator%3,1)
                self.assertEqual((9*D+7)//8-n,D)
                # Independent direct finite expression at small j.
                if j<=3:
                    direct=sum((F(16**(n-(9**i+7)//8),9**(i*m)) for i in range(1,j+1)),F(0))
                    self.assertEqual(x,direct%1)

    def test_pp04_difference_moduli(self):
        for j,D,n,x in pp.theta_states(2,5):
            for h in (1,2,3,9,27):
                for s in range(1,1+3**(j//2)):
                    f=pp.reduced_difference(x.denominator,h*x.numerator,[s*3**j])
                    self.assertEqual(f.denominator,3**max(0,3*j-1-pp.vp(h,3)-pp.vp(s,3)))

    def test_pp05_signed_coupled_sector(self):
        prev=0
        for j,pole,n,x in pp.synchronized_states(8):
            self.assertGreater(n,prev)
            prev=n
            a=2*j-(pole==4)
            self.assertEqual(pp.vp(x.denominator,3),a)
            c=x.denominator//3**a
            self.assertIn(c,(1,13))
            self.assertEqual(x.numerator*pow(c,-1,3)%3,2 if pole==2 else 1)

    def test_pp06_literal_cross_kick(self):
        x=F(0)
        states=[x]
        for n in range(1,40):
            x=16*x+pp.R(8*n-7)
            states.append(x)
        for n,d in product((1,4,10,20),(1,2,5,11)):
            J=pp.gap_correction(n,d)
            self.assertEqual(states[n+d]-states[n],(16**d-1)*states[n]+J)
            self.assertLessEqual(F(15*16**(d-1),(8*n+6)**2),J)
            self.assertLessEqual(J,F(16**d-1,(8*n+1)**2))
            div=gcd(states[n].denominator,16**d-1)
            self.assertLessEqual(div,16**d-1)

    def test_hostile_growing_support_tiny_order(self):
        for k in (4,8,16):
            Q=16**k-1
            self.assertEqual(pp.order_mod(16,Q),k)
            mean,_=pp.prefix_statistics(F(1,Q),k)
            self.assertGreater(mean,.95)

    def test_same_tick_third_and_fourth_not_ternary_tower(self):
        for j in range(1,12):
            D=9**j
            self.assertEqual(pp.vp(D+3,3),1)
            self.assertEqual(pp.vp(D+4,3),0)
            self.assertEqual(pp.vp(D+5,3),0)


if __name__=='__main__':
    unittest.main()
