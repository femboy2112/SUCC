"""Exact scoped tests of graded arithmetic transport, not global Collatz/normality."""
import unittest
from fractions import Fraction as F
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from itertools import product
from math import gcd,lcm
p=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_gradationis_arithmeticae/probe.py"
s=spec_from_file_location("gax_test",p);G=module_from_spec(s);s.loader.exec_module(G)

class TotientGamma(unittest.TestCase):
    def test_capacity_and_occupation_are_distinct(self):
        for p in (3,7,11,19):
            self.assertEqual(G.chi4(p),-1)
            self.assertEqual(G.chi4(p*p),1)
            self.assertEqual(G.vp(p-1,2),G.vp(p*(p-1),2))

    def test_rotor_order(self):
        for p,e in product((3,5,7,11,17,41),range(1,4)):
            q=p**e;l=G.order(16,q);a=G.order(2,q)
            self.assertEqual(l,a//gcd(4,a))
            self.assertEqual(G.vp(l,2),G.vp(G.order(16,p),2))
            if p%4==3:self.assertEqual(l%2,1)

    def test_realized_return_controls(self):
        self.assertEqual(G.order(16,17),2)
        self.assertEqual(G.order(16,41),5)
        p=1093;l=G.order(16,p)
        self.assertEqual(pow(16,l,p*p),1)

    def test_contact_enumeration(self):
        for p,J in product((7,11,17,23),(0,6,25,80,126)):
            self.assertEqual(G.contacts(p,J),G.direct_contacts(p,J))

    def test_all_depth_lifts_vs_exact_prefix(self):
        for p,J in product((7,11,13,17),(9,16,25,47,92,116)):
            d=G.full_lift(p,J);E=d["E"]
            if E:
                x=G.direct_C(J)
                self.assertEqual(d["R"],G.mod_rat(p**E*x,p**E))
                self.assertEqual(d["denom_exp_C"],max(0,-G.vq(x,p)))

    def test_rational_sign_at_prime_power_birth(self):
        for p,e in product((7,11,13,17),(1,2,3)):
            P=p**e;t=1 if P%4==1 else 2;l=P*t%8;J=(P*t-l)//8
            d=G.full_lift(p,J)
            self.assertEqual(d["E"],e)
            self.assertEqual(d["sign"],G.chi4(P))
            self.assertEqual(F(d["shadow"])>0,G.chi4(p)**e>0)

    def test_deep_principal_unit_mutation(self):
        x=G.full_lift(7,6)
        self.assertEqual(x["E"],2)
        self.assertEqual(x["R"],18)
        self.assertEqual(x["principal_unit_dropped_R"],46)
        self.assertNotEqual(x["R"],x["principal_unit_dropped_R"])

    def test_deep_modular_zero(self):
        x=G.full_lift(7,25)
        self.assertEqual(x["E"],2)
        self.assertEqual(F(x["shadow"]),F(105,32))
        self.assertEqual(x["R"],21)
        self.assertEqual(x["shadow_residue"],0)
        self.assertEqual(x["denom_exp_C"],1)

    def test_height_qualified_persistence(self):
        p=1223;e=2;P=p**e;J=(P-1)//8
        r=G.full_lift(p,J,detailed=False)
        self.assertEqual((r["E"],r["denom_exp_C"],F(r["shadow"])),(2,2,F(4)))
        self.assertEqual(r["R"]%p,4)

    def test_actual_raw_primary_lift(self):
        n=G.CC.AP.Native(1,60)
        for i,p in product((20,37,60),(7,11,13,17,19)):
            J=n.cut[i];r=G.full_lift(p,J);E=r["E"]
            if E:
                P=p**E;self.assertEqual((n.m*pow(16,i,P)*r["R"])%P,G.mod_rat(P*n.om[i],P))

class Exchange(unittest.TestCase):
    def test_gauss_vs_euler(self):
        for p in (3,5,7,11,17,19,31,41):
            for a in range(-p,2*p):self.assertEqual(G.gauss(a,p),G.legendre(a,p))

    def test_classical_reciprocity(self):
        for p,q in product((3,5,7,11,17,19,23,41),repeat=2):
            if p!=q:self.assertEqual(G.legendre(p,q)*G.legendre(q,p),(-1)**(G.deg(p)*G.deg(q)))

    def test_primary_power_character(self):
        for p,e,u in product((3,5,7,11),range(1,4),(2,3,5,7,11,13)):
            self.assertEqual(G.unit_character(u,p,e),G.legendre(u,p))
            self.assertEqual(G.jacobi(u,p**e),G.legendre(u,p)**e)

    def test_composite_reciprocity(self):
        for P,Q in product((3,9,7,49,21,63,5,11,175),(13,19,23,25,27,35,77)):
            if gcd(P,Q)==1:
                self.assertEqual(G.jacobi(P,Q)*G.jacobi(Q,P),(-1)**(G.deg(P)*G.deg(Q)))

    def test_shared_factor_not_unit(self):
        self.assertEqual(G.jacobi(3,21),0)
        self.assertEqual(G.jacobi(21,3),0)
        with self.assertRaises(AssertionError):G.chart_pair(F(1,21),3,21)

    def test_actual_chart_example(self):
        n=G.CC.AP.Native(1,37);d=G.chart_pair(n.om[37],19,23)
        self.assertEqual((d["rP"],d["rQ"],d["jointP"],d["jointQ"]),(12,12,10,21))
        self.assertEqual((d["directed_P"],d["directed_Q"],d["exchange"]),(1,-1,-1))

    def test_power_chart_overlap_free(self):
        for P,Q in ((7**2,11),(7,11**2),(7**3,11**3),(5**3,7),(21,19)):
            x=F(1,2*P*Q)
            d=G.chart_pair(x,P,Q)
            self.assertEqual(d["exchange"],(-1)**(G.deg(P)*G.deg(Q)))

    def test_no_chart_guess_if_factor_absent(self):
        with self.assertRaises(AssertionError):G.chart_pair(F(1,19),19,23)

    def test_odd_radix_characters(self):
        for p in (3,5,7,11,17,19,23):
            for h in range(1,9):self.assertEqual(G.legendre(pow(16,h,p),p),1)

    def test_affine_loop_formula(self):
        Q=7*11
        for a,b in product((0,1,19,41,76),repeat=2):
            f=(16,-a%Q);g=(16,-b%Q)
            w=G.compose(G.inv(G.compose(f,g,Q),Q),G.compose(g,f,Q),Q)
            self.assertEqual(w,(1,15*pow(16,-2,Q)*(b-a)%Q))

    def test_double_cover_commutators_are_canonical(self):
        for Q in (7,17,21,49):
            L=G.order(16,Q)
            for twist,t,u,h,k,z,w in product((0,1),(0,1,Q-1),(0,1,Q-1),(0,L-1),(0,L-1),(0,1),(0,1)):
                a=(t,h,z);b=(u,k,w)
                ab=G.double_mul(a,b,Q,L,twist);ba=G.double_mul(b,a,Q,L,twist)
                d=G.double_mul(G.double_inv(ab,Q,L,twist),ba,Q,L,twist)
                self.assertEqual(d[1:],(0,0))

    def test_multiplier_return_flip_even_vs_odd(self):
        for Q in (7,17):
            L=G.order(16,Q)
            for twist in (0,1):
                for z in (0,1):
                    s=(0,0,0);g=(0,1%L,z^(twist if L==1 else 0))
                    for _ in range(L):s=G.double_mul(s,g,Q,L,twist)
                    self.assertEqual(s,(0,0,twist^(z*(L%2))))

    def test_cocycle_distinct_odd_and_repeat(self):
        p=(3,5,7)
        a=(1,0,0);b=(0,0,1)
        self.assertEqual(G.cocycle(a,b,p)*G.cocycle(b,a,p),-1)
        self.assertEqual(G.overlap_sign(a,a,p),1)
        self.assertEqual(G.cocycle(a,a,p),1)
        self.assertEqual(G.overlap_sign((2,0,0),b,p),1)
        self.assertEqual(G.overlap_sign(a,(0,1,0),p),1)

    def test_associativity_with_integer_exponents(self):
        p=(3,5,7,11)
        V=[(0,0,0,0),(1,1,2,0),(2,-1,3,2),(5,0,4,-3),(1,0,1,1)]
        plus=lambda a,b:tuple(x+y for x,y in zip(a,b))
        for a,b,c in product(V,repeat=3):
            self.assertEqual(G.cocycle(a,b,p)*G.cocycle(plus(a,b),c,p),
                             G.cocycle(b,c,p)*G.cocycle(a,plus(b,c),p))
            self.assertEqual(G.cocycle(a,b,p)*G.cocycle(b,a,p),G.overlap_sign(a,b,p))

    def test_exchange_rank(self):
        for n in range(15):
            rows=[((1<<n)-1)^(1<<i) for i in range(n)]
            self.assertEqual(G.rank_f2(rows),n-n%2)

class CollatzGrading(unittest.TestCase):
    def test_exact_exchange_growth(self):
        for n in range(1,1500,2):
            v,a=G.T(n);b=G.vp(n,3);u=n//3**b
            sign=(-1)**b*G.jacobi(u,3)*G.jacobi(3,u)
            self.assertEqual(sign,G.chi4(n))
            self.assertEqual(sign==-1,v>n)
            self.assertEqual(sign==1 and n>1,v<n)
            self.assertEqual(v%3,pow(2,-a,3))

    def test_first_three_overlap(self):
        for n in (3,9,21,27,63,81):
            self.assertEqual(G.jacobi(3,n),0)
            v,a=G.T(n)
            self.assertNotEqual(v%3,0)

    def test_centered_depth(self):
        for n in range(3,1500,2):
            nu=G.vp(n-1,2);u=(n-1)>>nu;x,a=G.T(n)
            if nu==1:self.assertEqual(G.vp(x-1,2),G.vp(3*u+1,2))
            elif nu==2:self.assertEqual((x,a),(G.T(u)[0],G.T(u)[1]+2))
            else:self.assertEqual((x,a),(1+3*2**(nu-2)*u,2))

    def test_prime_power_centered_depth(self):
        for p,e in product((3,5,7,11,13,17),range(1,10)):
            x=p**e;d=G.vp(x-1,2)
            expected=G.vp(p-1,2)+(0 if e%2 else G.vp(p+1,2)+G.vp(e,2)-1)
            self.assertEqual(d,expected)
            self.assertEqual(G.T(x)[1]==1,G.chi4(p)**e==-1)

    def test_unbounded_negative_runs_preserve_finite_odd_mark(self):
        for r,Q in product((7,31,63,111),(7,15,1001)):
            x=2**(r+1)*Q-1
            for _ in range(r):
                y,a=G.T(x);self.assertEqual(a,1);self.assertGreater(y,x)
                self.assertEqual(y%Q,(-1)%Q);x=y
            self.assertEqual(G.chi4(x),1)
            self.assertEqual(x,2*3**r*Q-1)

    def test_paired_sector_switch_can_expand(self):
        for r,Q in product((1,2,7,41,103),(1,15,77)):
            t=5*pow(3,-r,8)%8
            u=Q*(t*pow(Q,-1,8)%8)
            n=2**(r+1)*u-1;x=n
            for _ in range(r):
                x,a=G.T(x);self.assertEqual(a,1)
            self.assertEqual(G.vp(x-1,2),3)
            v,a=G.T(x);self.assertEqual(a,2)
            self.assertEqual(v,(3**(r+1)*u-1)//2)
            self.assertGreater(v,n);self.assertEqual(G.chi4(v),-1)

    def test_val_word_and_odd_crt_holdout(self):
        for word in product((1,2,4),repeat=4):
            n,M=G.collatz_word_residue(word)
            Q=143;x=n+M*((42-n)*pow(M,-1,Q)%Q)
            self.assertEqual(x%Q,42)
            for a in word:x,b=G.T(x);self.assertEqual(a,b)

    def test_ternary_slope_character(self):
        for n,p,e in product((7,19,21,63,871),(5,7,11,17,19),(1,2,3)):
            q=p**e;x,a=G.T(n)
            v=3*pow(2,-a,q)%q
            self.assertEqual((v*n+pow(2,-a,q))%q,x%q)
            self.assertEqual(G.unit_character(v,p,e),G.chi4(p)*G.legendre(p,3)*G.legendre(2,p)**a)
            if G.legendre(2,p)==-1:self.assertEqual(G.legendre(2,p)**a,1 if x%3==1 else -1)

    def test_fixed_point_not_identity_slope(self):
        # Root 1 has a=2; mod7 the multiplier is 3/4 !=1 but 1 is a fixed point.
        self.assertEqual(G.T(1),(1,2))
        self.assertNotEqual(3*pow(4,-1,7)%7,1)
        self.assertEqual((3+1)*pow(4,-1,7)%7,1)

if __name__=="__main__":unittest.main()
