import sys
import unittest
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] /
    'research/2026-12-26/principia_convolutionis_ternariae'))
import spline as s


class TernarySplineTests(unittest.TestCase):
    def test_uniform_independent_enumeration(self):
        for q, m in product((1, 3, 9), range(1, 5)):
            expected = Counter(map(sum, product(range(q), repeat=m)))
            self.assertEqual(s.uniform(q, m), expected)
            self.assertEqual({k:s.coefficient(q,m,k) for k in expected}, expected)
            self.assertEqual(s.coefficient(q,m,-1), 0)
            self.assertEqual(s.coefficient(q,m,m*(q-1)+1), 0)

    def test_dilation_and_boundary_difference(self):
        for q,m in product((1,3,9,27), range(1,7)):
            p=s.uniform(q,m)
            self.assertEqual(s.uniform(3*q,m),
                s.conv(p,{q*k:v for k,v in s.uniform(3,m).items()}))
            self.assertEqual(s.differences(p,m),
                {j*q:(-1)**j*s.comb(m,j) for j in range(m+1)})

    def test_laurent_sewing_signed(self):
        a={-9:2,-1:-1,0:5,7:-3}; b={-5:1,2:7,12:-2}
        for q in (1,3,9,27):
            joined=s.sewn_product(s.fold(a,q),s.fold(b,q),q)
            self.assertEqual(s.unfold(joined,q),s.conv(a,b))
            self.assertEqual(s.fold(s.unfold(joined,q),q),joined)
        self.assertNotEqual(s.fold({0:1},9), s.fold({9:1},9))

    def test_carry_rails_and_transfer_refinement(self):
        for q in (3,9,27):
            for r in range(q):
                self.assertEqual(s.transfer(q,2,r,0,0),r+1)
                self.assertEqual(s.transfer(q,2,r,0,1),q-1-r)
                self.assertEqual(s.transfer(q,2,r,1,0),r)
                self.assertEqual(s.transfer(q,2,r,1,1),q-r)
        for q,Q,m in product((3,9),(3,9),range(1,5)):
            for r,i,o in product(range(q*Q),range(m),range(m)):
                self.assertEqual(s.transfer(q*Q,m,r,i,o),s.refine_transfer(q,Q,m,r,i,o))
            for i in range(m):
                for r in range(q):
                    self.assertEqual(sum(s.transfer(q,m,r,i,o) for o in range(m)),q**(m-1))

    def test_signed_actual_words(self):
        for x in range(1,301,2):
            w,xs=s.CC.itinerary(x,11)
            for n in (0,1,4,11):
                u=w[:n]; A=sum(u)
                for depth in (0,1,4,10):
                    cj=s.signed_journal(s.native_terms(u),depth)
                    dj=s.signed_journal(s.native_terms(u,x),depth)
                    self.assertEqual(cj['value'],s.CC.mark(u)[2])
                    self.assertEqual(dj['value'],2**A*(x-xs[n]))
                    self.assertEqual((dj['quotient'],dj['residue']),divmod(dj['value'],3**depth))
                    for _, digits, incoming,r,outgoing in dj['rows']:
                        self.assertEqual(sum(digits)+incoming,r+3*outgoing)
        self.assertEqual(s.signed_journal((-1,),5)['quotient'],-1)
        self.assertEqual(s.signed_journal((-1,),5)['residue'],242)
        self.assertNotEqual(s.signed_journal((-1,),5)['value'],242)

    def test_gamma_integral_fractional_sewing(self):
        for Q,m in product((3,9),range(1,6)):
            for k in range(m*(Q-1)+3):
                self.assertEqual(s.gamma_rail(m,Q,k),s.coefficient(Q,m,k))
        for Q,a in product((3,9),(F(1,2),F(-2,3),F(3),F(-2))):
            for N in range(35):
                self.assertEqual(s.gamma_sew(a,Q,N),s.CC.coefficients(a,N+1)[N])
        self.assertLess(s.gamma_rail(F(1,2),3,3),0)

    def test_gamma_common_marked_history(self):
        # Actual carry and margin terms at each time, with source summands retained.
        w,_=s.CC.itinerary(27,10)
        rows=[{i:v for i,v in enumerate(s.native_terms(w[:n],27)) if v}
              for n in range(11)]
        for a,b,forward in product((F(1,2),F(-3,2),F(2)),
                                    (3,F(1,3)),(False,True)):
            lifted=s.gamma_journal(a,b,rows,forward)
            self.assertEqual(s.gamma_journal(-a,b,lifted,forward),rows)
            self.assertEqual([sum(row.values()) for row in lifted],
                s.CC.order(a,b,[sum(row.values()) for row in rows],forward))
        # Native reciprocal endpoint convention; changing endpoint is visible.
        X,p,f=s.CC.endpoints(w)
        self.assertEqual(s.CC.order(1,3,p),X)
        self.assertEqual(s.CC.order(1,F(1,3),f,False),X)

    def test_authentic_prime_births_and_phase(self):
        from observational_succ.duck_bbp import forcing
        rows={j:(R,D,lanes) for j,R,D,K,lanes in s.CC.talisman_rows(s.birth_bound(5))}
        for k in range(1,6):
            N=s.birth_bound(k); R,D,lanes=rows[N]; q=3**k
            self.assertEqual(sum(lanes),15*forcing(N))
            self.assertEqual(D%q,0)
            for v in (-1000,-1,0,1,1000):
                self.assertEqual(s.masked_ternary(R,v,q),v%q)
            # Adjacent lifts invisible mod q, visible mod 3q.
            self.assertEqual(s.masked_ternary(R,1,q),s.masked_ternary(R,1+q,q))
            self.assertNotEqual(s.masked_ternary(R,1,3*q),s.masked_ternary(R,1+q,3*q))

    def test_actual_first_crossing_compression(self):
        large=0
        for x in range(1,5000,2):
            w,_=s.CC.itinerary(x,180)
            n=s.first_crossing(w)
            if n is None:
                continue
            u=w[:n]; record=s.first_crossing_receipt(u,x)
            self.assertEqual(record['word'],u)
            self.assertEqual(record['carry'],s.CC.mark(u)[2])
            self.assertEqual(record['margin'],s.CC.margin(u,x))
            self.assertLessEqual(record['k'],n)
            self.assertGreater(3**record['k']*2**(record['A']+1),record['hi']-record['lo'])
            large=max(large,record['k'])
        self.assertGreater(large,0)

    def test_first_crossing_word_cylinders(self):
        def traverse(w,A):
            n=len(w)
            if n and 2**A>3**n:
                yield w
            elif n<9:
                for a in range(1,6):
                    yield from traverse(w+(a,),A+a)
        for w in traverse((),0):
            x,_=s.CC.cylinder(w)
            rec=s.first_crossing_receipt(w,x)
            self.assertEqual(rec['word'],w)
            self.assertEqual(rec['carry'],s.CC.explicit(w))
            self.assertTrue(rec['agrees'])

    def test_signed_moment_filtration(self):
        for Q,m in product((3,9),range(1,6)):
            for r,c,ell in product(range(Q),range(m),range(m)):
                self.assertEqual(s.normalized_moment(Q,m,r,c,ell),
                                 s.moment_formula(Q,m,r,c,ell))
            for ell in range(1,m):
                # finite difference measure annihilates every lower monomial
                w=[(-1)**(ell-c)*s.comb(ell,c) for c in range(ell+1)]
                before=sum(v*c**ell for c,v in enumerate(w))
                for r in range(Q):
                    self.assertEqual(s.signed_moment(Q,m,r,w,ell),
                                     F(before,Q**ell))
                    for d in range(ell):
                        self.assertEqual(s.signed_moment(Q,m,r,w,d),0)
        self.assertEqual(s.gamma_moment_rate(F(1,3),1,1),F(3,4))
        self.assertEqual(s.gamma_moment_rate(F(1,3),2,1),F(9,13))
        self.assertEqual(s.gamma_moment_rate(F(1,3),0,7),1)

    def test_mutations(self):
        self.assertEqual(s.CC.mark((1,2))[2],s.CC.mark((1,9))[2])
        # Same coarse residue and opposite signs; quotient is essential.
        self.assertEqual(s.signed_journal((-1,),3)['residue'],s.signed_journal((26,),3)['residue'])
        self.assertNotEqual(s.signed_journal((-1,),3)['quotient'],s.signed_journal((26,),3)['quotient'])
        with self.assertRaises(ValueError):
            s.first_crossing_receipt((1,2),1)
        with self.assertRaises(ValueError):
            s.suffix_residue(5,10,(1,),2)


if __name__ == '__main__':
    unittest.main()
