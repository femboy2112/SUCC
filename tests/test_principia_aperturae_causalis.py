"""Native carry-only aperture tests; exact arithmetic and hostile controls."""
import importlib.util
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from random import Random
import unittest
from observational_succ.duck_bbp import forcing

PATH=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_aperturae_causalis/probe.py"
SPEC=importlib.util.spec_from_file_location("apertura_probe",PATH)
P=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(P)


class CausalAperture(unittest.TestCase):
    def test_literal_poles_vs_combined_source(self):
        for t in range(1,257):
            self.assertEqual(P.force(t),forcing(t))
            self.assertEqual(P.denominator_bound(t-1)%P.force(t).denominator,0)

    def test_odd_decoder_holdout(self):
        k,j0=4,15
        n0=P.Native(k,j0)
        M=P.denominator_bound(n0.cut[j0])
        s=P.delay_for(M)
        n=P.Native(k,j0+s)
        self.assertEqual(P.gamma_decode(M,n.kicks[j0:],n.w[j0:]),n.gam[j0])
        self.assertLessEqual(s,8*(n.cut[j0]+1))

    def test_odd_fibre_and_force_mutation(self):
        with self.assertRaises(ValueError):
            P.gamma_decode(17,[F(0)],[0])  # 0 and 1/17 both fit
        self.assertEqual(P.gamma_decode(5,[F(0)],[3]),F(1,5))
        # Same carry, different force => different odd coordinate.
        self.assertEqual(P.gamma_decode(5,[F(16,5)],[3]),F(2,5))
        with self.assertRaises(ValueError):
            P.gamma_decode(5,[F(16)],[3])

    def test_joint_grid_exact_class_sizes_and_seams(self):
        for h in (1,2,3):
            for L in range(h+1):
                Q=16**L
                odd,gamma=F(2,7),F(10,13)
                counts=Counter()
                for k in range(16**h):
                    x=(F(k,16**h)+odd)%1
                    z,_=P.horizontal_word(x,gamma,L)
                    counts[P.aggregate(z)%Q]+=1
                    if L==h:
                        self.assertEqual(P.decode_grid_with_gamma(h,odd,gamma,z),k)
                self.assertEqual(len(counts),Q)
                self.assertEqual(set(counts.values()),{16**(h-L)})

    def test_joint_native_holdout_and_plateau_debit(self):
        k,j0,i,ell0=4,13,4,2
        n=P.Native(k,j0); s=P.delay_for(P.denominator_bound(n.cut[j0]))
        start=j0+s
        receipt=P.certify(k,j0,i,ell0,[start,start+2,start+31,start+76],4)
        for row in receipt["rows"]:
            self.assertEqual(row["h"],j0-i-ell0)
            self.assertEqual(row["L"]-row["P"],row["J"]-j0+ell0)

    def test_anchor_bootstrap_holdout_all_pairs(self):
        r=P.bootstrap(4,15,3,13)
        self.assertEqual(r["upgraded_winding_digits"],15)
        self.assertEqual(len(r["horizontal_symbols"]),12)
        self.assertGreater(r["later_pair_checks"],500)

    def test_vertical_alias_and_horizontal_discrimination(self):
        # Wrong anchor deck, same signed kicks, same gamma and all vertical words.
        k,j0,i,ell0,j=1,7,0,1,30
        a=P.Native(k,j)
        L=j-j0+ell0
        d=a.cut[j]-i
        self.assertGreater(L,j-a.cut[j])
        p=a.pair(i,j)
        mutant=p+16**L*F(P.radix_sum(j-i),16**(j-i))
        self.assertNotEqual(p%1,mutant%1)
        # Both share the same odd limb; vertical residue unchanged.
        def odd_primary(x):
            D=x.denominator
            M=D
            while M%2==0:
                M//=2
            return F(0) if M==1 else F(x.numerator*pow(D//M,-1,M)%M,M)
        self.assertEqual(odd_primary(p),odd_primary(mutant))
        self.assertEqual(odd_primary(p),P.odd_at(a.gam[j],j-i))
        self.assertEqual(a.W[j]%16**L,(a.W[j]+16**L)%16**L)
        h=j0-i-ell0
        z,_=P.horizontal_word(p%1,a.gam[j],h)
        z2,_=P.horizontal_word(mutant%1,a.gam[j],h)
        self.assertNotEqual(P.aggregate(z)%16**h,P.aggregate(z2)%16**h)
        # A full-anchor winding shift is invisible on ALL future pair phases.
        for i in range(j):
            self.assertEqual((16**j*F(P.radix_sum(j-i),16**(j-i)))%1,0)

    def test_plateau_is_actual_horizontal_tail_payment(self):
        n=P.Native(1,128)
        j=next(j for j in range(20,129) if n.cut[j]==n.cut[j-1])
        c=j-n.cut[j]
        i=0
        self.assertEqual((j-1)-i-c,n.cut[j-1]-i-1)
        self.assertEqual(j-i-c,n.cut[j]-i)
        x=n.pair(i,j)%1
        z,_=P.horizontal_word(x,n.gam[j],j-c)
        self.assertEqual(P.decode_grid_with_gamma(n.cut[j],P.odd_at(n.gam[j],j),
                                                   n.gam[j],z),n.true_R(i,j))

    def test_primitive_sibling_first_deck_is_missing_bit(self):
        n=P.Native(2,45); i,j=2,45; d=n.cut[j]-i
        x=n.pair(i,j)%1; g=n.gam[j]
        z,post=P.horizontal_word(x,g,1)
        Z=set()
        for l in range(16):
            z1,post1=P.horizontal_word((x+F(l,16))%1,g,1)
            self.assertEqual(post1,post)
            Z.add(z1[0]%16)
        self.assertEqual(len(Z),16)

    def test_early_column_exception_budget(self):
        k,j0,ell0,N=2,9,2,40
        a=P.Native(k,N)
        M=P.denominator_bound(a.cut[j0])
        jstar=j0+P.delay_for(M)
        anchor=a.W[j0]%16**ell0
        r=j0-ell0
        ga=P.gamma_decode(M,a.kicks[j0:jstar],a.w[j0:jstar])
        gj=ga
        for j in range(j0,jstar):
            gj=16*gj-a.kicks[j]-a.w[j]
        def B2(x):
            x=x%1
            return x*x-x+F(1,6)
        def K(x):
            return B2(x)-B2(16*x)/256
        error=F(0); exceptions=0
        for j in range(1,N):
            for i in range(j):
                x=(a.om[j]*F(P.radix_sum(j-i),16**(j-i)))%1
                if j<jstar or i<r:
                    y=F(0); exceptions+=1
                else:
                    y=P.phase_from_anchor(j0,j,i,gj,anchor,ell0,a.w[j0:j])
                    self.assertEqual(x,y)
                error+=K(x)-K(y)
            if j>=jstar:
                gj=16*gj-a.kicks[j]-a.w[j]
        self.assertLessEqual(abs(2*error/N**2),F(jstar*(jstar-1),4*N**2)+F(r,2*N))
        self.assertLessEqual(exceptions,jstar*(jstar-1)//2+r*N)

    def test_aggregate_filtration_not_nested(self):
        a,b=[P.horizontal_word((F(v,16**3)+F(2,7))%1,F(10,13),2)[0]
             for v in (50,51)]
        self.assertEqual(a,[3,15])
        self.assertEqual(b,[4,-1])
        self.assertEqual(P.aggregate(a),P.aggregate(b))
        self.assertNotEqual(a[0],b[0])

    def test_unwrapped_interval_guard(self):
        rng=Random(60944)
        for _ in range(30):
            d=3; ell=1; h=d-ell
            R=rng.randrange(16**d); odd=F(rng.randrange(21),21)
            gamma=F(rng.randrange(37),37)
            z,_=P.horizontal_word((F(R,16**d)+odd)%1,gamma,h)
            self.assertEqual(P.decode_grid_with_gamma(d,odd,gamma,z,R%16,ell),R)

if __name__=="__main__":
    unittest.main()
