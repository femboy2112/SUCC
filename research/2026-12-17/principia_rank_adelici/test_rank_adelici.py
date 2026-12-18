import unittest
from fractions import Fraction as F
from itertools import product
from probe import (bank,literal,verify_shadow,floor_sum,rank_intersection,
                   rank_second,green_second,direct_green,matrix_check,folded_action_mean,
                   coefficient_bound,shifted,crt_marks,low_bound)


class Rank(unittest.TestCase):
    def test_floor_sum(self):
        for n,m,a,b in product(range(8),range(1,9),range(-7,8),range(-6,7)):
            self.assertEqual(floor_sum(n,m,a,b),sum((a*i+b)//m for i in range(n)))

    def test_intersections(self):
        for M in (7,9,15):
            for A,c,L,R in product((1,2,4,16),(-3,0,5),range(M+1),range(M+1)):
                self.assertEqual(rank_intersection(M,A,c,L,R),
                                 sum((A*k+c)%M<R for k in range(L)))

    def test_rank_moment(self):
        B=8
        xs=[x for x,_,_,_ in literal(B)[B-1:2*B-1]]
        for M,t in product((5,7,15,21),(F(0),F(1,3),F(1,2),F(7,8),F(1))):
            direct=sum((F(sum(x<t for x in shifted(xs,M,y)),B)-t)**2
                       for y in range(M))/M
            self.assertEqual(rank_second(xs,M,t),direct)

    def test_green_moment(self):
        xs=[v for _,v,_,_ in literal(8)[7:15]]
        for M in (3,5,7,15,21):
            self.assertEqual(green_second(xs,M),
                 sum((direct_green(shifted(xs,M,y)) for y in range(M)),F())/M)

    def test_folded_action_mean(self):
        from probe import pl
        z=pl.literal(4)[1][4:8]
        for M in (3,5,7,15):
            self.assertEqual(folded_action_mean(z,M),
                 sum((sum(map(sum,pl.action(shifted(z,M,y)))) for y in range(M)),F())/M)

    def test_matrix_majorant(self):
        for M in (275,1025,4097,4369):
            matrix_check(M,64)

    def test_legal_common_marks(self):
        for B in (8,16,32):
            ps,M=bank(B)
            for y in (0,1,M//2,M-1):
                verify_shadow(B,y,ps,M)
                self.assertEqual(sum(j*F(16**(B-t),p) for t,(j,p) in crt_marks(B,y,ps,M).items())%1,F(y,M))

    def test_conditional_rank(self):
        # Every label of a complete additive bank, fixed remaining
        # residues, exact shifted grid rank bound; includes a seam.
        for p,x,t in product((5,7,11),(F(0),F(1,9),F(8,9)),(F(0),F(1,3),F(1,2),F(1))):
            v=F(sum((x+F(j,p))%1<t for j in range(p)),p)
            self.assertLessEqual(abs(v-t),F(1,p))

    def test_order_filter(self):
        from probe import order_receipt
        from math import gcd
        B=32
        ps,M=bank(B)
        gmax,count=order_receipt(B,ps,M)
        for h in range(1,4*B+4):
            g=gcd(M,pow(2,h,M)-1)
            self.assertLessEqual(g,gmax)
            self.assertLessEqual(sum(g%p==0 for p in ps),count)
        # Distinct time-cut pairs never exceed the full exponent bank.
        for d,s,t in product(range(B), (1,2,4,8), (1,2,4,8)):
            if d or s!=t:
                self.assertLessEqual(gcd(M,s-t*pow(16,d,M)),gmax)

    def test_zero_rank_operator_mutation(self):
        # Constant multiplier instead of authentic radix evolution
        # preserves a biased stationary rank label. The no-wrap
        # estimate must use the power-16 relation.
        M=100003
        B=256
        self.assertLess(coefficient_bound(M,B),F(1,2))
        self.assertEqual(F(sum(F(y,M)<F(1,2) for y in [0]*B),B)-F(1,2),F(1,2))

if __name__=='__main__':
    unittest.main()
