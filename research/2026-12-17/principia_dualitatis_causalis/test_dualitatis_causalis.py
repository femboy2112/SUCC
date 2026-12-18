import unittest
from fractions import Fraction as F
from math import comb
import probe as d


class Dual(unittest.TestCase):
    def test_source_row_beta_vs_differences(self):
        for L in (0,1,4,12):
            for j in (0,3):
                m=[d.pole_force(k+j+1) for k in range(L+1)]
                a=d.beta_row(L,j)
                self.assertEqual(a,d.pascal(m))
                self.assertEqual(d.moments(a),m)
                self.assertEqual(sum(a),m[0])

    def test_signed_inverse(self):
        for L in range(1,10):
            m=[F((-1)**k*(k*k+1),k+2) for k in range(L+1)]
            self.assertEqual(d.moments(d.pascal(m)),m)
            row=[F(k-3,k+2) for k in range(L+1)]
            self.assertEqual(d.pascal(d.moments(row)),row)

    def test_metric_boundary_aliases(self):
        # Exact tilted variance at clock zero is insensitive to
        # translation of log coordinates and common mass scaling.
        def var(us,weights):
            mass=sum(weights)
            avg=sum(u*w for u,w in zip(us,weights))/mass
            return sum(w*(u-avg)**2 for u,w in zip(us,weights))/mass
        u=[F(0),F(1),F(3)]; w=[F(1,5),F(2,5),F(4,5)]
        self.assertEqual(var(u,w),var([x+2 for x in u],[3*x for x in w]))
        self.assertNotEqual(sum(w),sum(3*x for x in w))
        # Z(s)=(a/(a+s))^r is a positive Gamma Laplace control;
        # A(s)=r/(a+s)^2 integrates once to tilted mean r/(a+s).
        # The twice-integrated boundary-calibrated ratio is exact
        # at rational s, for integer r.
        a=F(4,3); r=3; s=F(5,2)
        mean=r/(a+s); A=r/(a+s)**2
        Z=(a/(a+s))**r
        Z1=-mean*Z
        Z2=(A+mean**2)*Z
        self.assertEqual(Z2/Z-(Z1/Z)**2,A)
        self.assertEqual(Z,F(8,23)**3)

    def test_factorial_not_ordinary(self):
        row=d.beta_row(4,0)
        self.assertEqual(d.moments(row)[2],d.pole_force(3))
        self.assertNotEqual(sum((F(k,4)**2*v for k,v in enumerate(row))),d.pole_force(3))

    def test_finite_resolvent_flux(self):
        # finite geometric sum (16-x)V^J=mu-x^J/16^J mu
        for L in (0,1,6,12):
            for J in (1,3,5):
                v=d.vrow(L+1,J)
                a=d.beta_row(L,0)
                miss=d.beta_row(L,J)
                self.assertEqual(d.flux_row(v),[x-w/16**J for x,w in zip(a,miss)])

    def test_lattice_transcript(self):
        for N in (1,2,7,16,33):
            v,J,Q,err=d.transcript(N,N+2)
            r,unc=d.decode(v,N,err)
            self.assertEqual(r,[d.pole_force(n) for n in range(1,N+1)])
            self.assertTrue(all(abs(a-b)*d.den(n)<F(1,2) for n,(a,b) in enumerate(zip(r,unc),1)))

    def test_adversarial_valid_row_error(self):
        N=16
        v,J,Q,err=d.transcript(N)
        extra=F(1,128*(8*N)**4)
        # signed perturbations can target the worst coefficient, not just rounding down.
        for k in (0,N//2,N):
            for sign in (-1,1):
                a=list(v); a[k]+=sign*extra
                r,_=d.decode(a,N,err+extra)
                self.assertEqual(r,[d.pole_force(n) for n in range(1,N+1)])
        with self.assertRaises(AssertionError):
            d.decode(v,N,F(1,32*(8*N)**4))
        with self.assertRaises(AssertionError):
            d.nearest(F(1,6),3)

    def test_mutated_pole_detected(self):
        # Replace the fourth pole by zero: numerator and signed history change.
        N=8
        base=d.vrow(N,12)
        # direct exact lattice reading of the mis-marked force stream,
        # demonstrating that decoder does not hardcode the expected numerator.
        mut=[d.pole_force(n)+F(1,8*n-2) for n in range(1,N+1)]
        # Construct exact rational T_j from a finite arbitrary terminal T_N=0.
        ts=[F()]*(N+1)
        for n in range(N,0,-1):
            ts[n-1]=(mut[n-1]+ts[n])/16
        row=d.pascal(ts)
        r,_=d.decode(row,N,F(0))
        self.assertEqual(r,mut)
        self.assertNotEqual(r,[d.pole_force(n) for n in range(1,N+1)])
        self.assertNotEqual(row,base)

    def test_mark_pulse_cost(self):
        L=17
        for j in (0,1,6,17):
            a=F(-2,3)
            ms=[F()]*(L+1); ms[j]=a
            row=d.pascal(ms)
            self.assertEqual(sum(map(abs,row)),abs(a)*comb(L,j)*2**j)
            self.assertEqual(d.moments(row),ms)

    def test_literal_tensor_and_dark(self):
        B=8; row,J,Q,eps=d.transcript(2*B)
        r,_=d.decode(row,2*B,eps)
        U,C,a=d.sew(r)
        old=d.wc.history(B)
        self.assertEqual((U,C),(old[6],old[7]))
        z=d.folded(C,B); T=d.tensor(z)
        self.assertEqual(d.check_tensor(z,T),d.wc.action(z))
        self.assertEqual(d.dark(z,1)[1],{})
        self.assertEqual(d.dark([F(0)]*B,4)[1],{})
        self.assertTrue(d.dark(z,4)[1])
        other=d.folded(old[7],B)
        self.assertEqual(d.dark(z,4),d.dark(other,4))

    def test_reflection_and_signed_cross(self):
        z=[F(0),F(1,3),F(7,12),F(5,8)]
        refl=[(-x)%1 for x in z]
        self.assertEqual(d.tensor(z),d.tensor(refl))
        self.assertNotEqual((z[0]-z[1])%1,(refl[0]-refl[1])%1)
        # a pair with negative kernel, showing Gram positivity != sign of mixed term
        found=False
        for k in range(1,64):
            t=d.tensor([F(0),F(k,64)])
            if t[1][2]<0:
                found=True
                self.assertGreaterEqual(t[1][0]*t[1][1],t[1][2]**2)
        self.assertTrue(found)

    def test_anchor_and_mark_controls(self):
        B=8; row,J,Q,err=d.transcript(2*B)
        r,_=d.decode(row,2*B,err)
        raw,C,a=d.sew(r); z=d.folded(C,B)
        _,lock,_=d.sew(r,-raw[-1]/16**(2*B))
        self.assertNotEqual(d.tensor(z),d.tensor(d.folded(lock,B)))
        tape,td=d.marks(B)
        ms=d.moments(d.pascal(tape+[F()]))[:-1]
        _,cm,am=d.sew(r,edits=ms)
        self.assertEqual(a,am)
        self.assertEqual(cm,d.wc.history(B,td)[7])
        self.assertNotEqual(d.tensor(z),d.tensor(d.folded(cm,B)))


if __name__=='__main__':
    unittest.main()
