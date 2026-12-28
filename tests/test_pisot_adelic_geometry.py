"""Exact positive, negative and hostile controls for the norm-six packet."""
from itertools import product
from pathlib import Path
from fractions import Fraction as Q
import sys
import unittest

HERE=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_geometriae_pisotianae_adelicae"
sys.path.insert(0,str(HERE))
import pisot as p


class TestNormSix(unittest.TestCase):
    def test_field_and_product(self):
        self.assertEqual(p.BETA*p.BETA,p.ZBeta(6,7))
        self.assertEqual(p.BETA*p.BETA_BAR,p.ZBeta(-6))
        self.assertEqual(p.BETA.norm(),-6)
        for a,b in product(range(-10,11),repeat=2):
            z=p.ZBeta(a,b)
            self.assertEqual(z*z.conj(),p.ZBeta(z.norm()))
            self.assertEqual((z*p.BETA).norm(),-6*z.norm())
            self.assertEqual((z*p.BETA).div_beta(),z)
        with self.assertRaises(ValueError):
            p.ZBeta(1).div_beta()

    def test_hensel_independent_exhaustive(self):
        for q in (2,3):
            for k in range(1,8):
                m=q**k
                roots=[r for r in range(0,m,q) if (r*r-7*r-6)%m==0]
                self.assertEqual(roots,[p.root(q,k)])
                if k>1:
                    self.assertEqual(p.ordp(roots[0],q),1)

    def test_quotient_and_tail(self):
        for k in range(8):
            for a,b in product(range(-8,9),repeat=2):
                z=p.ZBeta(a,b);r=p.integer_class(z,k)
                self.assertEqual(p.ports(z,k,k),p.ports(p.ZBeta(r),k,k))
                p.exact_div_pow(z-p.ZBeta(r),k)
                ds,t=z.digits(k)
                self.assertEqual(p.ZBeta.from_digits(ds,t),z)
                # Quotient ring operation; no tail-free reconstruction.
                self.assertEqual(p.integer_class(z*p.BETA,k),r*p.integer_class(p.BETA,k)%6**k)
            if k:
                for prime in (2,3):
                    # Dividing by beta^k locally requires exactly k digits in each port.
                    z=p.ZBeta(6**(k-1))
                    self.assertNotEqual(p.ports(z,k,k)[prime-2],0)
        self.assertEqual(p.ZBeta(0).digits(2)[0],(0,0))
        self.assertEqual((p.BETA*p.BETA).digits(2)[0],(0,0))
        self.assertNotEqual(p.ZBeta(0).digits(2)[1],(p.BETA*p.BETA).digits(2)[1])

    def test_signed_aperture(self):
        for x in range(-17,18):
            self.assertEqual(p.signed_lift(x%8,x%9,3,2,17),x)
        with self.assertRaises(ValueError): p.signed_lift(0,0,1,1,3)
        with self.assertRaises(ValueError): p.signed_lift(7,8,3,2,0)

    def test_substitution_rank_and_raw_carry(self):
        for n in range(1,5):
            for w in product(range(1,5),repeat=n):
                m=p.Affine23.word(w);s=p.sigma(w)
                out=p.sigma_mark(w)
                self.assertEqual(out,p.Affine23.word(s))
                self.assertEqual(out.C,p.P_word(p.bits(s),3))
                self.assertEqual(p.unsigma(s),w)
                self.assertEqual((out.V,out.n),(7*m.V+6*m.n,m.V))
                z=p.rank_element(m.V,m.n)
                self.assertEqual(p.rank_element(out.V,out.n),p.BETA*z)
                self.assertEqual(p.unrank((p.BETA*z).div_beta()),(m.V,m.n))
                self.assertEqual(p.decode(out.n,out.V,int(out.C)),s)
        with self.assertRaises(ValueError): p.unsigma((7,13))
        with self.assertRaises(ValueError): p.unsigma((13,8))

    def test_marked_actual_and_substitution_source_price(self):
        for n in range(1,4):
            for w in product(range(1,5),repeat=n):
                source=p.source_cylinder(w)
                r=p.actual(source,w)
                self.assertEqual(r["states"][-1],(3**r["n"]*source+r["C"])//2**r["V"])
                s=p.sigma(w);z=p.source_cylinder(s)
                t=p.actual(z,s)
                self.assertGreaterEqual(z,2**(t["V"]-2*t["n"]))
                self.assertGreaterEqual(z,32**t["n"])
                self.assertEqual(t["rank"],p.BETA*r["rank"])
        w=(1,2); x=p.source_cylinder(w)
        with self.assertRaises((ValueError,ArithmeticError)):
            p.actual(x,p.sigma(w))
        s=p.sigma(p.sigma((1,)))
        src=p.source_cylinder(s)
        r=p.actual(src,s)
        self.assertGreaterEqual(src,2**(r["V"]-2*r["n"]))

    def test_literal_fixed_source_and_nonconvergence(self):
        for x in range(1,256,2):
            z=x;w=[]
            for _ in range(9):
                a=p.v2(3*z+1);z=(3*z+1)//2**a;w.append(a)
            r=p.actual(x,tuple(w),source_id=f"odd:{x}")
            prev=0;V=0
            for i,a in enumerate(w,1):
                C=r["gamma"][i];V+=a
                self.assertEqual(p.ordp(Q(C,3**i)+x,2),V)
                self.assertEqual(p.ordp(Q(C,2**V)-r["states"][i],3),i+p.ordp(x,3))
                if i>=3:
                    self.assertEqual(p.ordp(C-prev,2),1)
                prev=C

    def test_shallow_alias_and_full_rectangular_recovery(self):
        a=p.actual(19,(1,3));b=p.actual(29,(3,1))
        self.assertEqual((a["n"],a["V"]),(b["n"],b["V"]))
        self.assertEqual(p.ports(p.ZBeta(a["C"]),1,1),p.ports(p.ZBeta(b["C"]),1,1))
        self.assertNotEqual(a["C"],b["C"])
        self.assertEqual(p.pair_normalized(a["C"],2,4,1,1),p.pair_normalized(b["C"],2,4,1,1))
        self.assertNotEqual(a["ports"],b["ports"])
        for r in a,b:
            self.assertEqual(p.replay_ports(r["n"],r["V"],r["ports"]),(r["C"],r["word"]))
        with self.assertRaises(ValueError): p.replay_ports(2,4,(0,0))

    def test_gamma_depth_and_paid_masks(self):
        for k in range(1,10):
            self.assertEqual(p.gamma_precision(k),((k,)*k,tuple(range(1,k+1))))
        # Predicted exact missing-bit probes, not rounded approximations.
        left=p.gamma((0,0,0),1,3)
        right=p.gamma((4,0,0),1,3)
        self.assertEqual(left[-1]%4,right[-1]%4)
        self.assertNotEqual(left[-1]%8,right[-1]%8)
        for k in range(1,5):
            t=p.first_birth(3,k)
            self.assertEqual(p.paid_ternary(-37,k,t),-37%3**k)
            self.assertEqual(p.paid_ternary(11,k,t),11%3**k)
            with self.assertRaises(ValueError): p.paid_ternary(11,k,t-1)
            self.assertEqual(p.talisman_turn(11,2**k),0)


if __name__=="__main__":
    unittest.main()
