import unittest
from fractions import Fraction as F
from math import gcd
import probe as p


class OleoChemiae(unittest.TestCase):
    def test_rational_force_and_collatz_numerator(self):
        for n in range(1,300):
            A,D=p.polynomial(n); k=2*n-1
            t=(3*k+1)//2
            self.assertEqual(F(A,D),p.chm.direct_force(n))
            self.assertEqual(F(A,D),F(4,4*k-3)-F(1,4*k+1)-F(t,k*(2*k+1)))
            self.assertEqual(F(A,D),F(60*k*k+31*k+3,2*k*(2*k+1)*(4*k-3)*(4*k+1)))

    def test_dyadic_permutations_and_seed_correction(self):
        for b in range(1,10):
            q=2**b
            self.assertEqual(len({p.p2force(n,b) for n in range(q)}),q)
            self.assertEqual(len({p.f2(n,b) for n in range(q)}),q)
            for n in range(q):
                self.assertEqual((p.f2(n,b)-16*p.f2(n-1,b))%q,p.p2force(n,b))
        u=F()
        for n in range(1,55):
            u=16*u+p.chm.direct_force(n)
            for b in (3,7,11,19):
                q=2**b
                self.assertEqual(u.numerator*pow(u.denominator,-1,q)%q,
                                 (p.f2(n,b)-pow(16,n,q)*p.f2(0,b))%q)

    def test_ternary_divisor_root(self):
        def A(k):return 60*k*k+31*k+3
        rho=0
        for a in range(1,9):
            q=3**a
            rho=next(x for x in [rho+t*3**(a-1) for t in range(3)] if A(x)%q==0)
            if a==2:self.assertEqual(rho,6)
            for k in range(1,81,2):
                self.assertEqual(min(p.val(A(k),3),a),a if k%q==rho else p.val(k-rho,3))
        for k,want in [(F(0),3),(F(-1,2),F(5,2)),(F(3,4),60),(F(-1,4),-1)]:
            self.assertEqual(A(k),want)

    def test_exact_births_vs_literal_rationals(self):
        births={p.birth(a):a for a in range(1,6)}
        # Independent literal Fraction recurrence and maximal negative valuation.
        u=F(); record=0
        for n in range(1,max(births)+1):
            u=16*u+p.chm.direct_force(n)
            v=p.val(u.numerator,3)-p.val(u.denominator,3)
            if n in births:
                a=births[n]; self.assertEqual(v,-a)
                self.assertEqual((u*3**a).numerator*pow((u*3**a).denominator,-1,3)%3,1)
                record=a
            else:self.assertGreaterEqual(v,-record)
        # Separately exact transcript decode on a modest source aperture.
        N=11
        row,_,_,err=p.du.transcript(N)
        force,_=p.du.decode(row,N,err)
        raw,_,_=p.du.sew(force)
        for a in range(1,5):
            rec=p.first_birth_record(a); u=raw[rec['N']]*rec['q']
            self.assertEqual(u.numerator*pow(u.denominator,-1,rec['q'])%rec['q'],rec['BBP_unit'])

    def test_common_phase_seam_and_orientation(self):
        for a in range(1,9):
            r=p.first_birth_record(a); q=r['q']
            # Independent exhaustive discrete log over actual phase orbit.
            x=r['BBP_unit']; y=r['phase_orientation']*r['collatz_y']%q
            matches=[]
            for j in range(r['cycle_size']):
                if x==y:matches.append(j)
                x=x*16%q
            self.assertEqual(matches,[r['radix_index']])
            self.assertEqual(x,r['BBP_unit'])
            self.assertEqual(r['collatz_y']*2**r['collatz_binary_gap'],3*r['k']+1)
        self.assertEqual([p.birth(a) for a in range(1,11)],[1,2,7,11,61,92,547,821,4921,7382])

    def test_every_address_active_conductor(self):
        u=F()
        for N in range(1,100):
            u=16*u+p.chm.direct_force(N)
            expected=max(0,p.val(u.denominator,3)-p.val(u.numerator,3))
            r=p.full_address(N)
            self.assertEqual(r['active'],expected)
            if expected:
                q=3**expected; z=u*q
                self.assertEqual(r['b'],z.numerator*pow(z.denominator,-1,q)%q)
                self.assertEqual(r['orientation']*r['b']*pow(16,r['index'],q)%q,r['y']%q)
            else:self.assertIsNone(r['index'])

    def test_binary_hostile_families_and_gap_classes(self):
        for b in range(1,9):
            q=2**b
            self.assertEqual(len({p.binary_birth(m,b) for m in range(q)}),q)
            for g in range(1,b+1):
                # For this n mod 2^g, v2(3n-1)=g-1.
                N=((1+2**(g-1))*pow(3,-1,2**g))%2**g
                m=p.invert_binary(p.binary_birth,N,g)+2**g
                n=p.birth(2*m)
                self.assertEqual(1+p.val(3*n-1,2),g)
        for row in p.binary_controls():
            self.assertEqual(row['readout'],p.f2(row['N_mod_2b'],row['bits']))

    def test_full_rotor_order_not_carry_sign(self):
        u=F()
        for n in range(1,50):
            u=16*u+p.chm.direct_force(n)
            g=1+p.val(3*n-1,2)
            for h in (1,2,3,5,6):
                x=(h*u)%2
                order=2*x.denominator//gcd(x.numerator,2*x.denominator)
                self.assertEqual(order%2==0,(h%2==1 and g>=2))
        # At N=3 the floor carry sign is + although the full rotor has even order.
        self.assertEqual(p.chm.source(3)[8]['eta'],1)
        self.assertEqual(p.chm.source(3)[8]['order']%2,0)

    def test_gauge_matching_and_constraint_ground(self):
        import sympy as s
        for a in (1,2,3):
            r=p.first_birth_record(a); M=r['cycle_size']; q=r['q']; b=r['BBP_unit']
            phase=[b*pow(16,i,q)%q for i in range(M)]
            diag=[int((x-y)%q==0) for x in phase for y in phase]
            self.assertEqual(diag,[int(i==j) for i in range(M) for j in range(M)])
            if M>1:
                # Independent exact ring matrices in the whole paired sector.
                P=s.diag(*diag); T=s.zeros(M)
                for i in range(M):T[(i+1)%M,i]=1
                S=s.kronecker_product(T,T); I=s.eye(M*M)
                H=2*I-S-S.T+I-P; v=s.Matrix(diag)
                self.assertEqual(H*v,s.zeros(M*M,1))
                self.assertEqual(H.rank(),M*M-1)
                self.assertEqual(S*P,P*S)

    def test_independent_contact_resolvent(self):
        import sympy as s
        for M in (3,9):
            T=s.zeros(M)
            for i in range(M):T[(i+1)%M,i]=1
            L=4*s.eye(M)-2*(T+T.T)
            for e in (F(-1,2),F(-1,9),F(-1,100)):
                gr=(L-s.Rational(e)*s.eye(M)).inv()[0,0]
                self.assertEqual(p.secular_above_one(M,e),gr>1)
            lo,hi=p.energy_bracket(M,bits=20)
            self.assertFalse(p.secular_above_one(M,lo))
            self.assertTrue(p.secular_above_one(M,hi))
            # The full two-particle H reduced by diagonal shift invariant is
            # exactly relative L minus the same source-neutral projection.
            I=s.eye(M); one=2*I-T-T.T
            P=s.diag(*[int(i==j) for i in range(M) for j in range(M)])
            H=s.kronecker_product(one,I)+s.kronecker_product(I,one)-P
            B=s.Matrix(M*M,M,lambda ij,r:s.Integer(int((ij%M-ij//M)%M==r)))
            self.assertEqual(H*B,B*(L-s.diag(1,*([0]*(M-1)))))

    def test_limiting_binding_certified_brackets(self):
        for a in range(1,8):
            M=3**(a-1); lo,hi=p.energy_bracket(M)
            self.assertEqual(hi-lo,F(1,2**40))
            self.assertLess(hi,0)
        # E_inf = 4 - sqrt(17) at g=1; avoid floating evaluation.
        lo,hi=p.energy_bracket(729)
        center=F(-123105625617,10**12)
        self.assertLess(abs(lo-center),F(1,10**10))
        self.assertGreater((4-center+F(1,10**10))**2,17)
        self.assertLess((4-center-F(1,10**10))**2,17)


if __name__=='__main__':
    unittest.main()
