import unittest
from fractions import Fraction as F
from cmath import exp,pi
from math import exp as rexp, sinh, log
from itertools import product
from probe import (force_mix,gamma_moments,gamma_envelope_ppb,
    dark_envelope_ppb,hi,ar,pl,SCALE,shell,POLES)


def A(k,x):
    return sum(exp(2j*pi*h*float(x)) for h in range(k))/k


def phi(k,x):
    return abs(A(k,x))**2


def L(x):
    x=x%1
    return F(1,4)-min(x,1-x)


def packet(N,K,x):
    _,rows=force_mix(N)
    v=exp(2j*pi*float(x))
    return sum(float(p)*(1-rexp(-float(a)/(N*K)))/(1-rexp(-float(a)/(N*K))*v)
                   *(1-rexp(-float(b)/(N*K)))/(1-rexp(-float(b)/(N*K))*v)
               for a,b,p in rows)


class Dark(unittest.TestCase):
    def test_force_mixture_exact(self):
        for n in range(1,257):
            r,rows=force_mix(n)
            self.assertEqual(r,F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2))
            self.assertEqual(sum(p for _,_,p in rows),1)
            self.assertTrue(all(a>0 and b>a and p>0 for a,b,p in rows))

    def test_gamma_exact_moments(self):
        for n in (8,16,32,64,128,256):
            mean,var,l1=gamma_moments(n)
            self.assertGreater(mean,2)
            self.assertGreater(var,2)
            self.assertLessEqual(l1,F(8,n))
            self.assertLessEqual(abs(mean-2),F(4,n))
            self.assertLessEqual(abs(var-2),F(8,n))

    def test_laplace_transform(self):
        # Exact Laplace transform of the normalized source density.
        for n,t in product(range(1,15),(0,1,2,7,16)):
            r,rows=force_mix(n)
            got=sum(p*a*b/((a+t)*(b+t)) for a,b,p in rows)
            expect=pl.r(n+t)/r
            self.assertEqual(got,expect)

    def test_mellin_phase_factor(self):
        # Independent complex powers on each endpoint vs integrated
        # convex factor; midpoint quadrature only finite calibration.
        for n,w in product((2,8,32),(0,.5,2,10)):
            r,rows=force_mix(n)
            z=1+1j*w
            direct=0j
            quad=0j
            for (a,b,p),(d,weight) in zip(rows,POLES):
                a,b=float(a),float(b)
                direct+=weight*(a**(-z)-b**(-z))*n**(1j*w)/(8*float(r)*z)
                step=(b-a)/2000
                quad+=weight*sum((a+(i+.5)*step)**(-2)*(n/(a+(i+.5)*step))**(1j*w)
                                 for i in range(2000))*step/(8*float(r))
            self.assertLess(abs(direct-quad),2e-7)
            self.assertLessEqual(abs(direct),1+1e-12)

    def test_radix_and_ward(self):
        for k,x,d in product((2,5,16),(F(0),F(1,7),F(1,3),F(5,19)),(F(0),F(1,113),-F(1,97))):
            child=(16*x+d)%1
            self.assertAlmostEqual(abs(A(16*k,x)-A(16,x)*A(k,16*x)),0,places=11)
            p=phi(16,x); q=phi(k,child)
            rhs=(1-p)*float(L(x))+p*float(L(child))*(1-q)
            rhs+=p*(1-q)*float(L(x)-L(child))
            rhs+=p*float(L(x))*(q-phi(k,16*x))
            self.assertAlmostEqual(float(L(x))*(1-phi(16*k,x)),rhs,places=12)

    def test_release_record(self):
        for x in (F(0),F(1,7),F(1,3),F(7,17)):
            s=1.; total=0.
            for j in range(4):
                p=phi(16,16**j*x)
                total+=s*(1-p)
                s*=p
            self.assertAlmostEqual(total+s,1,places=12)
            self.assertAlmostEqual(s,phi(256,x)*phi(256,256*x),places=11)

    def test_actual_stitch(self):
        B=32
        ps,M,z,shadow=hi.phase_rows(B)
        for rows,n,m,s,t in product((z,shadow),(0,5),(7,12),(1,2),(1,8)):
            raw=[s*rows[n+j]-t*rows[m+j] for j in range(5)]
            # Reconstruct the true small signed cofactor drift, not
            # the large integer winding. Mod lifts use nearest integer.
            ds=[(raw[j+1]-16*raw[j]+F(1,2))%1-F(1,2) for j in range(4)]
            star=raw[0]+sum(d/F(16**(i+1)) for i,d in enumerate(ds))
            for j in range(5):
                tail=sum(ds[i]/F(16**(i-j+1)) for i in range(j,4))
                self.assertEqual((raw[j]-16**j*star+tail)%1,0)
                self.assertLess(abs(tail),F(1,10*B))

    def test_gamma_packet_envelope(self):
        for N,K,x in product((2,8,32),(1,4,16,64),(F(0),F(1,3),F(2,17),F(1,19),F(1,2))):
            value=packet(N,K,x)
            d=min(x%1,1-x%1)
            self.assertLessEqual(abs(value),gamma_envelope_ppb(d.numerator,d.denominator,K)/SCALE+1e-12)
            if x==0:
                self.assertAlmostEqual(abs(value),1)

    def test_folded_geometric_charge(self):
        # Fold each residue modulo an authentic odd test conductor;
        # folded and unbounded generating functions agree numerically.
        for N,K,D in product((4,16),(1,7),(5,9,17)):
            _,rows=force_mix(N)
            for q in range(D):
                v=exp(2j*pi*q/D)
                total=0j
                for a,b,p in rows:
                    def folded(x):
                        rho=rexp(-float(x)/(N*K))
                        return sum((1-rho)*rho**j/(1-rho**D)*v**j for j in range(D))
                    total+=float(p)*folded(a)*folded(b)
                self.assertAlmostEqual(abs(total-packet(N,K,F(q,D))),0,places=11)

    def test_stationary_rational_negative_control(self):
        # With zero drift, 1/3 is fixed by 16x, and q=3 resonates
        # at every scale. Dark factor at theta=1/3 stays nonzero.
        theta=F(1,3)
        self.assertEqual(16*theta%1,theta)
        self.assertGreater(abs(float(L(theta))*(1-phi(16,theta))),.08)
        self.assertAlmostEqual(abs(packet(32,65536,3*theta)),1)

    def test_shell_positive_envelopes(self):
        ps,M,z,shadow=hi.phase_rows(16)
        for rows in (z,shadow):
            d=shell(rows,hi.aperture(16),8)
            for k,v in d.items():
                if k!='full_action_floor_ppb':
                    self.assertGreaterEqual(v,0)


if __name__=='__main__':
    unittest.main()
