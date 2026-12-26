"""Exact principal charts, Yoneda witness, native affine transport."""
from pathlib import Path
import importlib.util
import unittest
from math import lcm

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec=importlib.util.spec_from_file_location("aphexi_probe",P/"aphexi_probe.py")
A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)

class Aphexi(unittest.TestCase):
    def test_signed_direct_and_inverse(self):
        self.assertEqual(A.chart_checks()["signed_window_roundtrips"],840)

    def test_seven_fulcrum(self):
        C=A.coefficients(7,1)
        self.assertEqual(C,((5,1),(1,5)))
        self.assertEqual(A.inverse(C,7),((4,2),(2,4)))
        self.assertEqual(A.conjugate(7,1,((80,0),(0,16))),((1,3),(4,4)))
        self.assertEqual(A.conjugate(7,1,((16,0),(0,176))),((0,3),(4,3)))

    def test_eleven_missing_digit_and_witness(self):
        for k in range(1,5):
            self.assertEqual(len({A.raw11(k,0,j*11**(k-1)) for j in range(11)}),1)
            self.assertEqual(len({A.chart(11,k,0,j*11**(k-1)) for j in range(11)}),11)
        # In F11, F=G/d imposes no condition on H. The incidence
        # functor has 121 points; the raw image has only eleven.
        self.assertEqual(A.coefficients(11,1),((1,0),(0,3)))
        self.assertEqual(len({A.raw11(1,a,b) for a in range(11) for b in range(11)}),11)
        self.assertEqual(len({A.chart(11,1,a,b) for a in range(11) for b in range(11)}),121)

    def test_reverse_unit_compatibility_exhaustive(self):
        for r,s,t in ((1,1,1),(2,2,1),(1,1,0)):
            m=lcm(2**r,3**s,6,7**t)
            lam=A.ell(2,r,-11);al=A.ell(3,s,-5);be=A.ell(3,s,-11)
            c,d=A.coefficients(7,max(t,1))[1]
            actual={((a+lam*b)%2**r,b%2,(al*a+be*b)%3**s,(a+b)%2,
                     (5*a+4*b)%6,(c*a+d*b)%7**t)
                    for a in range(m) for b in range(m)}
            expected={(x,u,y,v,z,w) for x in range(2**r) for u in range(2)
                      for y in range(3**s) for v in range(2) for z in range(6)
                      for w in range(7**t) if v==x%2 and z%2==(x-u)%2 and z%3==2*y%3}
            self.assertEqual(actual,expected)
            self.assertEqual(len(actual)*12,2**r*2*3**s*2*6*7**t)

    def test_exact_bbp_affine_and_complement(self):
        x=A.exact_history(256)
        self.assertEqual(x["exact_affine_chart_steps"],1280)
        self.assertTrue(all(v>0 for v in x["envelope_births"].values()))

    def test_actual_small_projection_positive_control(self):
        res=A.modular_history(256,{p:1 for p in A.PS})
        self.assertEqual(res["cells"],256)
        self.assertEqual(res["projection_power_numeric"],1.0)

    def test_odd_clock_periods(self):
        for k in range(1,5):
            for p,J in ((3,3**(k-1)),(5,5**(k-1)),(7,3*7**(k-1)),(11,5*11**(k-1))):
                self.assertEqual(pow(16,J,p**k),1)
                if k>1:self.assertNotEqual(pow(16,J//p,p**k),1)

    def test_crt_negative_winding(self):
        depths={2:3,3:2,5:1,7:2,11:3}
        M=1
        for p,k in depths.items():M*=p**k
        a,b=-3*M-7,8*M+11
        v=A.recover({p:A.chart(p,k,a,b) for p,k in depths.items()},depths)
        self.assertEqual(v,(a%M,b%M))
        self.assertEqual(tuple(x+M*((y-x)//M) for x,y in zip(v,(a,b))),(a,b))

if __name__=="__main__":unittest.main()
