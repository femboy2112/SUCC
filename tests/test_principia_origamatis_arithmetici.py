import importlib.util
from fractions import Fraction
from pathlib import Path
from itertools import product
import unittest
P=Path(__file__).resolve().parents[1]/"research"/"2026-12-26"/"principia_origamatis_arithmetici"/"origami.py"
spec=importlib.util.spec_from_file_location("origami",P)
o=importlib.util.module_from_spec(spec);spec.loader.exec_module(o)

class OrigamiTests(unittest.TestCase):
    def test_root_templates(self):
        for x in range(1,3000,2):
            y,a=o.T(x);c,m=o.primitive(x)
            b,a0,A=o.branch(y)
            self.assertEqual((c,a),(b,a0+2*m))
            self.assertEqual(x,c+A*o.R(m))
            for j in range(4):
                self.assertEqual(o.T(o.S(x,j)),(y,a+2*j))
            h,j=o.terminal_anchor(y)
            self.assertEqual(h%3,0)
            self.assertTrue(all(o.S(c,k)%3 for k in range(j)))
        self.assertEqual([o.S(3,m) for m in range(5)],[3,13,53,213,853])
    def test_b_to_s(self):
        for x in range(1,10000,2):
            z,a=o.T(x)
            self.assertEqual(o.T(o.B(x))[0],2**a*z+1)
            r,t,z,a=o.runway(x)
            for k in range(1,5):
                y=o.B(x,k);u=x
                for _ in range(r):
                    u,aa=o.T(u);y,bb=o.T(y)
                    self.assertEqual((aa,bb,y),(1,1,o.B(u,k)))
                self.assertEqual(u,t)
                y,b=o.T(y)
                self.assertEqual((y,b),(2**(k+a-1)*z+2**k-1,1))
                self.assertEqual(o.T(y)[0]==o.T(z)[0],k==1 and a==2)
            if a==2:
                self.assertEqual(o.inverse_pair(z,r),(x,o.B(x)))
    def test_anchor_uniqueness(self):
        anchors=[]
        for z in range(1,50000,2):
            r,t,u,a=o.runway(o.B(z))
            if a==2 and u==o.S(z):
                anchors.append(z)
        self.assertEqual(anchors,[3])
    def test_inverse_pair(self):
        for z in range(1,5000,6):
            for r in range(o.v(2*z+1,3)):
                x,y=o.inverse_pair(z,r)
                for _ in range(r):
                    x,a=o.T(x);y,b=o.T(y)
                    self.assertEqual((a,b),(1,1))
                self.assertEqual(o.T(x),(z,2))
                self.assertEqual(o.T(y),(o.S(z),1))
                self.assertEqual(o.T(z)[0],o.T(o.S(z))[0])
    def test_clock(self):
        for r in range(1,7):
            q=3**r
            self.assertEqual(len({o.root_mod(m,r) for m in range(q)}),q)
            for x in range(q):
                m=o.clock(x,r)
                self.assertEqual(o.root_mod(m,r),x)
                self.assertEqual(o.clock(4*x+1,r),(m+1)%q)
            for c in (1,3,13,53):
                for t in (0,1,2,8,15):
                    m=o.phase(c,t,r)
                    self.assertEqual((pow(4,m,3*q)*(3*c+1)-1)//3%q,t%q)
    def test_all_finite_word_folds(self):
        for r in range(0,5):
            for w in product(range(1,4),repeat=r):
                t,q=o.target_class(w)
                m=o.phase(1,t,r)
                z=o.S(1,m)
                x=o.inverse_word(z,w)
                self.assertEqual(o.T(z)[0],1)
                u=x
                for a in w:
                    u,b=o.T(u);self.assertEqual(a,b)
                self.assertEqual(u,z)
                c=o.center(w);res,mod=o.cylinder(w)
                self.assertEqual(c.numerator*pow(c.denominator,-1,mod)%mod,res)
                self.assertEqual(o.lifted_fold(x,w,q),o.inverse_word(o.S(z,q),w))
                if r:
                    with self.assertRaises(ValueError):o.lifted_fold(x,w,1)
                self.assertEqual(o.common_target_classes(w,w),(t,q))
    def test_protection(self):
        for y in (1,3,13,53,81):
            for r in range(0,4):
                for ports in (((5,1),(7,1)),((23,1),(29,1)),((5,2),(11,1))):
                    m=o.protected_stride(y,r,ports)
                    self.assertEqual(m%3**r,0)
                    for p,k in ports:self.assertEqual((o.S(y,m)-y)%p**k,0)
                    for q in (2,3,5,7,11,23,29):
                        if m%q==0:
                            n=m//q
                            self.assertTrue(n%3**r or any((o.S(y,n)-y)%p**k for p,k in ports))
    def test_ternary_fold_aperture(self):
        for c in (1,3,13,53,101):
            for r in range(5):
                q=3**(r+1)
                t=-pow(2,-1,q)%q
                m=o.phase(c,t,r+1)
                z=o.S(c,m)
                self.assertEqual((2*z+1)%q,0)
                self.assertEqual(len([j for j in range(q) if (2*o.S(c,j)+1)%q==0]),1)
        self.assertEqual(o.phase(3,-pow(2,-1,27)%27,3),1)

if __name__=="__main__":unittest.main()
