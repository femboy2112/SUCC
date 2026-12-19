"""Exact discriminators for EI source/geometry loop."""
from fractions import Fraction as F
from itertools import product
from math import lcm
import unittest
import probe as e


class Einstein(unittest.TestCase):
    def test_bound_all_n_threshold(self):
        n=32; m=2*n-3
        self.assertGreater(2**m,64*(8*n)**4*m*(m+1))
        self.assertLess(F(33,32)**4*F(63*64,61*62),4)
        for n in (32,33,64,128):
            H=lcm(3,*range(1,2*n-2,2))
            self.assertGreater(H,64*(8*n)**4)
            for a in (e.LITERAL,(32,0,0),(0,0,1)):
                r=e.force(a,n)
                self.assertTrue(F(1,(8*n)**2)<=r<1)
                self.assertEqual((r*e.du.den(n)).denominator,1)

    def test_unoriented_circle_exhaustive(self):
        # 5^4 arrays include all endpoints, ties, interior opposite signs.
        points=[F(0),F(1,8),F(3,8),F(1,2),F(7,8)]
        for z in product(points,repeat=4):
            result=e.reconstruct(e.real_kernel(z))
            self.assertIn(list(z),result)
            self.assertIn([(-x)%1 for x in z],result)
            self.assertLessEqual(len(result),2)

    def test_inconsistent_distance_rejected(self):
        diag,pair=e.real_kernel([F(0),F(1,3),F(1,4),F(1,2)])
        pair[0,1]=F(1,4) # wrong distance from zero
        with self.assertRaises(AssertionError):
            e.reconstruct((diag,pair))

    def test_roundtrip_literal_DU(self):
        row,J,Q,err=e.du.transcript(80)
        rs,_=e.du.decode(row,80,err)
        _,corr,_=e.du.sew(rs)
        for n in (32,64,75):
            z=e.window(corr,n)
            a,w,q,r=e.infer(e.real_kernel(z),n)
            self.assertEqual(a,e.LITERAL)
            self.assertEqual(w,z)
            self.assertEqual(r,[e.force(e.LITERAL,k) for k in range(n,n+3)])
            self.assertTrue(all(0<x<2 for x in q))
            self.assertTrue(all(14<x<16 for x in e.q_lifts([(-x)%1 for x in w])))

    def test_changed_coefficients_and_holdout(self):
        for v in [(1,0,0),(0,3,1),(4,0,2),(32,0,0),(1,2,29),e.ALT]:
            _,c,_=e.raw_corr(v,61)
            a,*_=e.infer(e.real_kernel(e.window(c,32)),32)
            self.assertEqual(a,v)
            # Independent positive-star force versus Laurent four poles
            for n in range(35,61):
                u=8*n-7
                self.assertEqual(e.force(a,n),F(sum(v),u)-sum(F(k,u+d) for k,d in zip(v,e.D)))

    def test_seed_and_early_marks(self):
        N=75
        r,c,a=e.raw_corr(e.LITERAL,N)
        _,m,_=e.raw_corr(e.LITERAL,N,seed=-r[-1]/16**N)
        tape=[F()]*N; tape[5]=F(1,3)
        _,h,ah=e.raw_corr(e.LITERAL,N,edits=tape)
        self.assertEqual(a,ah)
        for w in (m,h):
            z=e.window(w,64)
            self.assertNotEqual(z,e.window(c,64))
            self.assertEqual(e.infer(e.real_kernel(z),64)[0],e.LITERAL)

    def test_noisy_all_ten_signs(self):
        n=32; eps=F(1,32768*(8*(n+2))**4)
        _,c,_=e.raw_corr(e.ALT,36)
        data=e.real_kernel(e.window(c,n))
        # all vertices of the error cube; theorem covers its interior too
        for signs in product((-1,1),repeat=10):
            self.assertEqual(e.infer_noisy(e.noisy(data,eps,signs),n,eps),e.ALT)

    def test_noisy_seams(self):
        eps=F(1,100000)
        zs=([eps,F(1,2)-eps,1-eps,F(1,2)+eps],
            [F(1,4),eps,F(1,2)-eps,F(3,4)],
            [F(0),F(1,2),F(0),F(1,2)])
        for z in zs:
            data=e.real_kernel(z)
            for signs in product((-1,1),repeat=10):
                w=e.reconstruct_noisy(e.noisy(data,eps,signs))
                gap=min(max(e.dist(x,y) for x,y in zip(w,z)),
                        max(e.dist(x,-y) for x,y in zip(w,z)))
                self.assertLessEqual(gap,11*eps)

    def test_wrong_budget_rejected(self):
        _,c,_=e.raw_corr(e.LITERAL,36)
        with self.assertRaises(AssertionError):
            e.infer_noisy(e.real_kernel(e.window(c,32)),32,F(1,100))

    def test_metric_response_exact(self):
        for t in (F(1,5),F(3,4),F(31,32)):
            self.assertEqual(e.C(e.LITERAL,t),e.C((4,2,2),t))
            self.assertEqual(e.delta_C(e.LITERAL,e.LITERAL,t),0)
            for da in ((1,0,0),(0,2,-1)):
                self.assertEqual(e.delta_C(e.LITERAL,da,t),e.delta_C_independent(e.LITERAL,da,t))
        self.assertNotEqual(e.C(e.LITERAL,F(3,4)),e.C(e.ALT,F(3,4)))
        self.assertEqual(e.jet(e.LITERAL),F(7,16))
        self.assertEqual(e.jet(e.ALT),F(77,180))
        self.assertEqual(-4*(e.jet(e.LITERAL)-e.jet(e.ALT)),-F(7,180))

    def test_unrestricted_source_collision(self):
        for N in (1,3,5):
            self.assertGreater(e.general_source_collision(N),0)
        a,b=e.gram_collision()
        self.assertNotEqual(a,b)
        self.assertEqual(e.agg(a),e.agg(b))

    def test_finite_aggregate_inverse(self):
        bank,collisions=e.aggregate_bank()
        self.assertEqual(len(bank),6544)
        self.assertEqual(collisions,0)
        roots=sorted((key[1],a) for key,a in bank.items())
        self.assertEqual(len(set(v for v,a in roots)),6544)
        gap=min(y[0]-x[0] for x,y in zip(roots,roots[1:]))
        self.assertEqual(gap,F(985622677119894005483,158423762469778183846522454400))
        small,_=e.aggregate_bank(limit=4)
        # Independent slow path: each original force stream, full rational
        # Gram and direct cut sums instead of linear basis lift.
        for coeff in small.values():
            _,c,_=e.raw_corr(coeff,34)
            z=e.window(c,32)
            G=e.du.signed_pairs(z)
            key=tuple(v/16 for triple in e.agg(G) for v in triple)
            self.assertEqual(bank[key],coeff)

    def test_continuous_floor_mutation(self):
        N=12
        raw,c,_=e.raw_corr(e.LITERAL,N)
        inc,_,_=e.raw_corr((1,0,0),N)
        H=1; bound=F(1)
        for n in range(1,N+1):
            H=lcm(H,3,2*n-1)
            bound=min(bound,(c[n]+F(1,H)-raw[n])/inc[n])
        eps=bound/2
        changed=(2+eps,F(1),F(1))
        _,cc,_=e.raw_corr(changed,N)
        self.assertEqual(c,cc)
        self.assertNotEqual(e.jet(changed),e.jet(e.LITERAL))


if __name__=='__main__':
    unittest.main()
