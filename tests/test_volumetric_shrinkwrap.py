"""Rational exact control of the constrained-extension price."""
import unittest
from fractions import Fraction as F

class VolumetricShrinkwrapTest(unittest.TestCase):
    def test_contact_price(self):
        def J(x):
            a,b=x
            return 2*a*a+2*a*b+2*b*b
        x=(F(1),F(-1,2))
        self.assertEqual(J(x),F(3,2))
        for h in [F(-7,3),F(0),F(1,2),F(1),F(2)]:
            self.assertEqual(J((1,x[1]+h))-J(x),2*h*h)
        # M^-1=(1/3)[[2,-1],[-1,2]], A=[1,0], K=diag(0,1/2).
        M_inv=[[F(2,3),F(-1,3)],[F(-1,3),F(2,3)]]
        K=[[M_inv[i][j]-M_inv[i][0]*M_inv[0][j]/M_inv[0][0] for j in range(2)] for i in range(2)]
        self.assertEqual(K,[[0,0],[0,F(1,2)]])
        r=F(1,2)-x[1]
        self.assertEqual(J((1,F(1,2)))-J(x),r*r/K[1][1])
        self.assertEqual(K[0][0],0) # duplicate contact is fixed

    def test_constraint_can_hide_negative_direction(self):
        def W(x):return x[0]**2-x[1]**2
        self.assertEqual(W((0,1)),-1)
        self.assertTrue(all(W((F(k,3),0))>=0 for k in range(-8,9)))

if __name__=="__main__":
    unittest.main()
