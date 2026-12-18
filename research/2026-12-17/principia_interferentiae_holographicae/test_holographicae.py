import unittest
from cmath import exp, pi
from fractions import Fraction as F
from math import prod,sqrt,lcm
from itertools import product,combinations
from probe import (ar,pl,E,aperture,grid_harmonics,nearest_rational,upper_ppb,
                   lower_ppb,top_bound,phase_rows,shell,SCALE)


class Bridge(unittest.TestCase):
    def test_vertex(self):
        # Independently sum address amplitudes for actual BC type dimensions.
        for H,R,d,g,c in [(1,1,3,3,1),(3,16,1,3,4),(3,16,5,15,7)]:
            K=H*d; D=R*H; N=16*R*K; lam=K//g
            addresses=[(16*d*x+c+lam*j+K*l)%N for x in range(D)
                       for j in range(d) for l in range(16)]
            self.assertEqual(sorted(addresses),list(range(N)))
            for u,v,j,l in product(range(min(D,4)),range(min(N,55)),range(d),(0,1,15)):
                direct=sum(exp(2j*pi*(u*x/D-v*((16*d*x+c+lam*j+K*l)%N)/N))
                           for x in range(D))/sqrt(D*N)
                formula=(exp(-2j*pi*v*(c+lam*j+K*l)/N)/sqrt(16*d) if v%D==u else 0)
                self.assertAlmostEqual(abs(direct-formula),0,places=11)

    def test_channel_conservation_and_calibration(self):
        for K,x in product((2,4,16,32),(F(0),F(1,2),F(1,17),F(7,13),F(15,16))):
            weights=[abs(sum(exp(2j*pi*h*float(x-F(r,K))) for h in range(K))/K)**2
                     for r in range(K)]
            self.assertAlmostEqual(sum(weights),1,places=12)
            d=min(x%1,1-x%1)
            self.assertLessEqual(weights[0],upper_ppb(d.numerator,d.denominator,K)/SCALE+1e-12)
            self.assertGreaterEqual(weights[0],lower_ppb(d.numerator,d.denominator,K)/SCALE-1e-12)
            if x==0:
                self.assertAlmostEqual(weights[0],1)
            if x==F(1,2):
                self.assertAlmostEqual(weights[0],0)

    def test_conditional_harmonics(self):
        # Exact integer polynomial check of root-of-unity filtering; compare
        # direct complex sums only as an independent calibration.
        for K,M in product((2,4,16,32),(3,5,15,35,77)):
            poly=grid_harmonics(K,M)
            if M>=K:
                self.assertEqual(poly,{0:K})
            for x in (F(0),F(1,19),F(1,2)):
                direct=sum(abs(sum(exp(2j*pi*h*float(x+F(j,M))) for h in range(K))/K)**2
                           for j in range(M))/M
                closed=sum(w*exp(2j*pi*h*float(x)) for h,w in poly.items()).real/K**2
                self.assertAlmostEqual(direct,closed,places=12)

    def test_active_top_order(self):
        ps=(5,7,11); M=prod(ps)
        def L(x):
            u=x%1
            return F(1,4)-min(u,1-u)
        for slope,alpha,y in product((1,7,25,16**2-1,16**3-1),
                                    (F(0),F(1,17),F(1,2)),(0,1,12,M-1)):
            active=[p for p in ps if slope%p]
            def P(T):
                k=prod(T)
                return sum((L(alpha+slope*(F(y,M)+F(j,k))) for j in range(k)),F())/k
            diff=sum(((-1)**len(T)*P(T) for j in range(len(active)+1)
                      for T in combinations(active,j)),F())
            self.assertLessEqual(abs(P(())-diff),top_bound(active,True)/4)

    def test_rank_top_order(self):
        ps=(5,7,11); M=prod(ps)
        for y,t in product((0,1,23,M-1),(F(0),F(1,9),F(1,2),F(1))):
            def P(T):
                k=prod(T)
                return F(sum(((F(y,M)+F(j,k))%1)<t for j in range(k)),k)-t
            diff=sum(((-1)**len(T)*P(T) for j in range(len(ps)+1)
                      for T in combinations(ps,j)),F())
            self.assertLessEqual(abs(P(())-diff),top_bound(ps))

    def test_nearest_center(self):
        for N,Q in product((7,19,47),(1,2,5,8)):
            centers={F(a,q) for q in range(1,Q+1) for a in range(q+1)}
            for j in range(N):
                self.assertEqual(nearest_rational(j,N,Q),min(abs(F(j,N)-x) for x in centers))

    def test_actual_anchored_drift(self):
        B=16
        ps,M,z,shadow=phase_rows(B)
        self.assertEqual(len(z),B)
        self.assertEqual(len(shadow),B)
        for n,m,s,t in product(range(B-1),range(B-1),E,E):
            x=(s*z[n+1]-t*z[m+1]-16*(s*z[n]-t*z[m]))%1
            y=(s*shadow[n+1]-t*shadow[m+1]-16*(s*shadow[n]-t*shadow[m]))%1
            self.assertEqual(x,y)
        H=lcm(3,*(2*n-1 for n in range(1,2*B+1)))
        D=16**(2*B)*H
        for x in z+shadow:
            self.assertEqual((D*x).denominator,1)
        self.assertEqual(D%aperture(B),0)

    def test_refractory_signed_drift(self):
        # On a rational center bank a small nonzero signed drift
        # prevents short returns even when the initial hit is exact
        # or displaced by the maximal allowed error. A zero drift
        # is the matched negative control.
        Q=8
        centers={F(a,q) for q in range(1,Q+1) for a in range(q)}
        drift=F(1,2**24)
        rho=drift/64
        def hit(x):
            return nearest_rational((x%1).numerator,(x%1).denominator,Q)<=rho
        for f,sign,err in product(centers,(-1,1),(-rho,F(),rho)):
            x=f+err
            self.assertTrue(hit(x))
            for _ in range(3):
                x=(16*x+sign*drift)%1
                self.assertFalse(hit(x))
        for f in centers:
            self.assertTrue(hit(16*f))

    def test_stationary_phase_mutation(self):
        # Removing the signed drift causes perfect bright transmission,
        # even at the fine aperture, and is not a valid BBP control.
        B=16
        a=shell([F()]*B,aperture(B),8)
        self.assertEqual(a['zero_center_fine_bright_mean_upper_ppb'],SCALE)
        self.assertEqual(a['zero_center_coarse_bright_mean_lower_ppb'],SCALE)
        self.assertEqual(a['normalized_bright_abs_action_upper_ppb'],
                         (4*sum(j*j for j in range(1,B+1))*SCALE+B**3-1)//B**3)

    def test_holographic_reference(self):
        # For each input label, the output record is normalized. Distinct
        # retained labels are orthogonal, so the Choi reduced state is I/d.
        K=8; d=7
        for y in range(d):
            amp=[sum(exp(2j*pi*h*(y/d-r/K)) for h in range(K))/K
                 for r in range(K)]
            self.assertAlmostEqual(sum(abs(a)**2 for a in amp)/d,1/d,places=12)


if __name__=='__main__':
    unittest.main()
