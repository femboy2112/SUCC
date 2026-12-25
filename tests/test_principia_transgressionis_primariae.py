"""Exact critical carry, return-conductor, and collision regressions."""
from collections import Counter
from fractions import Fraction as F
import importlib.util
from math import lcm, prod
from pathlib import Path
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"


def load(name):
    spec=importlib.util.spec_from_file_location(name,P/(name+".py"))
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


TG=load("transgressionis_probe")
TA=load("transductionis_probe")


class TestTransgressionis(unittest.TestCase):
    def test_tg01_exact_fraction_and_full_carry(self):
        U=TA.exact_states(160)
        for M in (1,3,9,15,17,255,16**5-1):
            for n,(L,S) in enumerate(TG.states(160,M)):
                self.assertEqual((L*U[n]).denominator,1)
                self.assertEqual(S,int(L*U[n])%(M*L))
                self.assertEqual(S//L,U[n].__floor__()%M)
                self.assertEqual(F(S%L,L),U[n]%1)

    def test_tg01_compatible_refinement_and_critical_depth(self):
        U=TA.exact_states(170)
        m=3
        low=list(TG.states(170,3**m))
        high=list(TG.states(170,3**m*85))
        for n,((L,S),(K,V)) in enumerate(zip(low,high)):
            self.assertEqual(L,K)
            self.assertEqual(S,V%(3**m*L))
            a=TA.vp(L,3)
            q=3**(a+m)
            z=TA.residue(3**a*U[n],q)
            self.assertEqual(S*pow(L//3**a,-1,q)%q,z)
            if n>=1:
                self.assertLessEqual(TA.vp(U[n].denominator,3),a)

    def test_tg02_uniform_complement_fiber(self):
        for p,a,m,K in ((3,1,1,7),(3,2,2,19),(5,1,2,13),(3,0,2,2),(3,2,1,1)):
            M=p**m; L=p**a*K
            for c in range(p**(a+m)):
                S=[c+p**(a+m)*t for t in range(K)]
                self.assertEqual(len({x%K for x in S}),K)
                cnt=Counter(x//L for x in S)
                self.assertTrue(all(cnt[j] in (K//M,(K+M-1)//M) for j in range(M)))
                tv=sum(abs(F(cnt[j],K)-F(1,M)) for j in range(M))/2
                self.assertLessEqual(tv,F(M,2*K))

    def test_tg03_exact_selected_floor_words(self):
        U=TA.exact_states(120)
        A=[TA.selected_prefix(n,U[n])[0] for n in range(121)]
        FF=[u.__floor__() for u in U]
        eps=[a-f for a,f in zip(A,FF)]
        for d in (1,2,3,5,7):
            B=16**d; M=B-1; N=121-d
            raw=TG.return_words(TG.floors(120,M),d,M,N)
            corrections=[]
            for n,v in enumerate(raw):
                W=A[n+d]-B*A[n]
                self.assertTrue(0<=W<B)
                self.assertEqual(v,(FF[n+d]-B*FF[n])%M)
                self.assertEqual(W%M,(v+eps[n+d]-eps[n])%M)
                corrections.append(eps[n+d]-eps[n])
            self.assertLessEqual(abs(sum(corrections)),min(d,N))

    def test_tg03_persistent_and_nonreturn_controls(self):
        # Exact synthetic integer prefixes, with dense correction and
        # arbitrary changes. Not alternate authentic BBP states.
        A=[(16**n-1)//15 for n in range(64)]
        for eps in ([1]*64,[n%2 for n in range(64)]):
            FF=[a-e for a,e in zip(A,eps)]
            for d in (1,2,3,7):
                B=16**d; M=B-1
                for n in range(64-d):
                    self.assertEqual((A[n+d]-B*A[n])%M,
                                     (FF[n+d]-FF[n]+eps[n+d]-eps[n])%M)
        d=1; B=16; M=9
        self.assertNotEqual((1-B)%M,0)
        with self.assertRaises(ValueError):
            TG.return_words(A,d,M,10)

    def test_tg03_full_return_decoder_and_quotient_multiplicity(self):
        for d,b in ((1,1),(1,3),(2,1),(2,15),(3,1),(3,15)):
            B=16**d; M=(B-1)//b
            cnt=Counter(w%M for w in range(B))
            self.assertEqual(cnt[0],b+1)
            self.assertTrue(all(cnt[j]==b for j in range(1,M)))
            self.assertEqual(M*TG.collision([w%M for w in range(B)]),
                             1+F(M-1,B*B))

    def test_tg04_collision_transfer_with_hostile_correction(self):
        # Exhaustive legal words, then heavily correlated/discontinuous
        # synthetic endpoint bits; count all correspondences jointly.
        B=256
        for M in (255,17,15,5,3):
            W=list(range(B))*3
            Y=[w%M for w in W]
            V=[(w-((i//3)%3-1))%M for i,w in enumerate(W)]
            cw,cy,cv=map(TG.collision,(W,Y,V))
            self.assertLessEqual(cw,cy)
            self.assertLessEqual(cy,3*cv)
            self.assertLessEqual(cv,3*cy)
            self.assertLessEqual(cy,(B//M+1)*cw)
            # No independence: reverse concentrated population.
            W=[0]*80+[B-1]*20
            V=[(w-(i%3-1))%M for i,w in enumerate(W)]
            self.assertLessEqual(TG.collision(W),3*TG.collision(V))

    def test_tg05_constant_digit_and_uniform_controls(self):
        for d in (1,2,3,7):
            B=16**d; M=B-1
            A=[(16**n-1)//15 for n in range(80)]
            vals=TG.return_words(A,d,M,70)
            self.assertEqual(TG.collision(vals),1)
            self.assertEqual(set(vals),{M//15})
        # Enumerated uniform legal words, no finite empirical inference.
        d=3; B=16**d; M=B-1
        self.assertEqual(M*TG.collision([w%M for w in range(B)]),
                         1+F(M-1,B*B))

    def test_tg06_prime_lag_return_bank(self):
        for d in (7,11,13):
            K=(16**d-1)//15
            self.assertEqual(lcm(K,15),K*15)
            # Avoid very large trial factorization; check small-prime exclusion.
            for p in range(2,2*d+1):
                if all(p%q for q in range(2,p)):
                    self.assertNotEqual(K%p,0)
        K=(16**7-1)//15
        factors=TG.factor_prime_powers(K)
        self.assertEqual(prod(factors),K)
        for q in factors:
            self.assertEqual(q%(2*7),1)
            self.assertEqual(pow(16,7,q),1)

    def test_tg06_marginal_uniformity_is_not_joint(self):
        table=((3,2,0,0,0),(0,1,3,1,0),(0,0,0,2,3))
        vals=[]
        for a,row in enumerate(table):
            for b,k in enumerate(row):
                vals += [next(v for v in range(15) if v%3==a and v%5==b)]*k
        self.assertEqual(Counter(v%3 for v in vals),{0:5,1:5,2:5})
        self.assertEqual(Counter(v%5 for v in vals),dict.fromkeys(range(5),3))
        rows=TG.filtration(vals,[3,5])
        self.assertEqual(F(rows[0]["conditional_excess"]),0)
        self.assertGreater(F(rows[1]["conditional_excess"]),0)
        product=prod(1+F(row["conditional_excess"]) for row in rows)
        self.assertEqual(product,15*TG.collision(vals))
        reverse=TG.filtration(vals,[5,3])
        self.assertEqual(product,prod(1+F(row["conditional_excess"]) for row in reverse))

    def test_tg06_native_filtration_order_and_diagonal(self):
        d=5; M=16**d-1; N=500
        vals=TG.return_words(TG.floors(N+d,M),d,M,N)
        factors=TG.factor_prime_powers(M)
        self.assertEqual(prod(factors),M)
        for order in (factors,factors[::-1]):
            rows=TG.filtration(vals,order)
            self.assertEqual(prod(1+F(row["conditional_excess"]) for row in rows),
                             M*TG.collision(vals))
            self.assertTrue(all(F(row["conditional_excess"])>=0 for row in rows))
        self.assertGreaterEqual(TG.collision(vals),F(1,N))

if __name__=="__main__":
    unittest.main()
