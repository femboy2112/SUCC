"""Exact chart, Gamma/Talisman, return pressure and transverse controls."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import cos,pi,sin,log
import unittest

from observational_succ.duck_bbp import forcing
from observational_succ.talisman_overlap import Overlap,certified_bank,signed_taps,aperture,charge
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_tensor import (
    gamma_one,gamma_inverse,talisman_turn,talisman_origin_turn,Chart,Report,glue,source_states,
    origin_trace,edge_packet,phase_pair,tent_numerator,Tensor,pressure,
    hot_chains,return_edges,weighted_force_budget,reset_currents,
)


class TensorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.small=Overlap.replay((97,113))
        cls.o=Overlap.replay(certified_bank(1024))

    def test_gamma_original_signed_upper_reference_and_origin_conjugacy(self):
        o=self.small;a=o.start;b=a+8
        U=tuple(F(o.scaled[n],o.D) for n in range(a,b+1))
        V=tuple(v+forcing(n+1)/15 for n,v in zip(range(a,b+1),U))
        g=tuple(sum((x-y for x,y in zip(signed_taps(n+1),signed_taps(n+2))),F(0))/15
                for n in range(a,b))
        self.assertEqual(gamma_one((V[0],)+tuple(-z for z in g)),V)
        self.assertEqual(gamma_one(tuple(z/16 for z in g)+(V[-1],),F(1,16),future=True),V)
        self.assertEqual(gamma_inverse(V),(V[0],)+tuple(-z for z in g))
        bad=list(U);bad[4]+=F(1,7)
        diff=tuple(x-y for x,y in zip(bad,U))
        scaled=tuple(x/16**n for n,x in zip(range(a,b+1),diff))
        residual=gamma_inverse(diff)
        self.assertEqual(gamma_inverse(scaled,1),tuple(x/16**n for n,x in zip(range(a,b+1),residual)))
        self.assertNotEqual(residual[4],0)

    def test_talisman_common_time_port_and_integer_winding(self):
        o=self.small
        for n in range(o.start,o.start+4):
            U=F(o.scaled[n],o.D)
            for u in (F(1,7),F(-2,15),F(1)):
                Y=U+16**n*u
                for d in (1,3,5,16,32,39):
                    left=(talisman_turn(15*Y,16**n*d)-talisman_turn(15*U,16**n*d))%1
                    self.assertEqual(left,talisman_turn(15*u,d))
        # An entry delta in the odd lift need not have an odd-denominator
        # backtransported origin; use the full solenoid's inverse map.
        for a in (1,3,7):
            delta=F(3,11)
            for d in (1,3,16,39):
                self.assertEqual(talisman_origin_turn(delta/16**a,d),
                                 talisman_turn(delta,16**a*d))
        for x in (F(1,16),F(-7,32),F(4,9)):
            for y in (F(3,8),F(-6,13)):
                for d in (1,5,16):
                    self.assertEqual(talisman_origin_turn(x+y,d),
                          (talisman_origin_turn(x,d)+talisman_origin_turn(y,d))%1)
        self.assertNotEqual(talisman_origin_turn(F(1,16),1),F(1,16))
        self.assertNotEqual(talisman_turn(F(1),13),0)
        with self.assertRaises(ValueError):talisman_turn(F(1,2),16)

    def test_affine_frame_cocycle_and_report_gluing(self):
        o=self.small
        s,t,w=[Chart(n,F(o.scaled[n],o.D),F(i+1)) for i,n in enumerate((o.start,o.start+3,o.start+7))]
        p=s.point(o.start+5,F(1,13))
        self.assertEqual(s.transport(p,t),t.point(o.start+5,F(1,13)))
        self.assertEqual(t.transport(s.transport(p,t),w),s.transport(p,w))
        self.assertEqual(t.transport(s.transport(p,t),s),p)
        reports=(Report(1,5,0,1),Report(0,6,0,2),Report(0,6,0,3))
        self.assertTrue(all(glue(pair) is not None for pair in combinations(reports,2)))
        self.assertIsNone(glue(reports))
        self.assertEqual(glue((Report(-8,22,1,3),Report(0,19,3,4))),(7,12,2))
        self.assertIsNone(glue((Report(0,20,0,2),Report(0,20,1,2))))

    def test_full_return_edge_and_phase_gauge(self):
        o=self.small; states=source_states(o)
        n=o.start;m=n+5
        p=edge_packet(o,states,n,m)
        self.assertEqual(p.residual,0);self.assertEqual(p.transverse,0)
        gap=F(p.scaled_gap,o.D);self.assertEqual(p.bank_gap,p.scaled_gap%o.Q)
        a,b=phase_pair(o,states,n,m,3,())
        c,d=phase_pair(o,states,n,m,3,(o.ports[0].p,))
        self.assertEqual((a-b)%1,3*gap%1)
        self.assertEqual((a-b)%1,(c-d)%1)
        self.assertEqual((c-a)%1,(d-b)%1)
        bad=list(states);bad[m-n]+=o.Q
        s=edge_packet(o,tuple(bad),n,m)
        self.assertEqual(s.residual,F(o.Q,o.D))
        self.assertEqual(s.transverse,s.residual/16**m)

    def test_exact_tent_kernel_and_tensor_covariance(self):
        o=self.small;M=16;H=4
        P=pressure(o,M,H)
        self.assertEqual(P.tensor.tu,0);self.assertEqual(P.tensor.uu,0)
        direct=F(0)
        states=source_states(o)
        for h in range(1,H+1):
            for i in range(o.N-h):
                r=F(states[i+h]-states[i],o.D)%1
                direct+=max(F(0),1-F(M,2)*min(r,1-r))/o.N
        self.assertEqual(P.tensor.tt,direct)
        T=Tensor(F(3),F(2),F(5));J=((F(2),F(1)),(F(0),F(3)))
        v=T.transport(J)
        self.assertEqual(v,Tensor(F(25),F(27),F(45)))
        # Recompute transformed second moment from two nonparallel vectors.
        vectors=((F(1),F(2)),(F(2),F(-1)))
        def mom(vs):return Tensor(sum(x*x for x,y in vs),sum(x*y for x,y in vs),sum(y*y for x,y in vs))
        self.assertEqual(mom(vectors).transport(J),mom(tuple((2*x+y,3*y) for x,y in vectors)))
        self.assertGreaterEqual(tent_numerator(1,17,16),0)
        # Fourier implementation calibration only; exact pressure above is rational.
        a=2/M;t=F(3,97);K=512
        f=a+2*sum(a*(sin(pi*k*a)/(pi*k*a))**2*cos(2*pi*k*float(t)) for k in range(1,K+1))
        exact=F(tent_numerator(t.numerator,t.denominator,M),2*t.denominator)
        self.assertLessEqual(abs(float(exact)-f),M/(pi*pi*K)+1e-12)

    def test_pressure_positive_with_zero_transverse_on_same_force_control(self):
        o=self.o;M=16;H=4
        c=literal_force_lock(o,M,1024//8)
        A=origin_trace(o,c.scaled)
        self.assertEqual(len(set(A)),1);self.assertNotEqual(A[0],0)
        self.assertEqual(A[0],c.delta/16**o.start)
        P=pressure(o,M,H,scaled=c.scaled)
        self.assertEqual(P.tensor.tu,0);self.assertEqual(P.tensor.uu,0)
        starts=c.locked_end-c.start+1
        self.assertGreaterEqual(P.tensor.tt,F(sum(starts-h for h in range(1,H+1)),2*o.N))
        bad=list(c.scaled);bad[1]+=o.Q
        B=origin_trace(o,tuple(bad));self.assertGreater(len(set(B)),1)
        self.assertEqual(B[1]-B[0],F(o.Q,o.D*16**(o.start+1)))
        # pressure tensor remains PSD on any marked comparison.
        W=pressure(o,M,H,scaled=tuple(bad)).tensor
        self.assertGreater(W.uu,0)
        self.assertGreaterEqual(W.tt*W.uu-W.tu*W.tu,0)
        # A zero endpoint residual can hide signed intermediate impulses.
        self.assertEqual(edge_packet(o,tuple(bad),o.start,o.start+2).residual,0)
        self.assertNotEqual(edge_packet(o,tuple(bad),o.start+1,o.start+2).residual,0)

    def test_hot_return_chains_and_shared_force_budget(self):
        o=self.small; M=16;H=4;L=2
        lab=charge(o,M).bins
        hot=set(j for j,_ in Counter(lab).most_common(3))
        c=hot_chains(lab,hot,H,L)
        self.assertGreaterEqual(c["short_edges"],c["mass"]-c["fibers"]-c["fibers"]*o.N//H)
        self.assertEqual(c["runs"],c["mass"]-c["short_edges"])
        self.assertGreaterEqual(c["long_chain_mass"],c["mass"]-(L-1)*c["runs"])
        self.assertLessEqual(F(c["short_edges"],2*o.N),pressure(o,M,H).tensor.tt)
        w,t,cov=weighted_force_budget(o,lab)
        for i,n in enumerate(range(o.start,o.end+1)):
            direct=sum(Counter(lab)[x] for a,b,x in return_edges(lab) if a<i<=b)
            self.assertEqual(cov[i],direct)
        direct=tuple(sum((F(cov[n-o.start],o.N*16**(n-o.start))*signed_taps(n)[j]
                         for n in range(o.start+1,o.end+1)),F(0)) for j in range(4))
        self.assertEqual(w,direct)
        self.assertTrue(0<=sum(w)<=sum(t))
        self.assertTrue(all(abs(x)<=abs(y) for x,y in zip(w,t)))

    def test_quantitative_charge_envelope(self):
        o=self.o;M=16;H=8;eta=0.5
        ce=literal_force_lock(o,M,1024//8)
        for tape in (source_states(o),ce.scaled):
            c=charge(o,M,scaled=tape)
            B=sum(log(1+float(c.charged(i))) for i in range(o.N))/o.N
            P=pressure(o,M,H,scaled=tape).tensor.tt
            envelope=eta+2*float(P)+M**(1-eta)/o.N+M**(1-eta)/H+log(2)/log(M)
            self.assertLessEqual(B/log(M),envelope+1e-12)

    def test_patch_current_bounded_but_not_zero(self):
        entries=((13,F(1,7)),(29,F(-2,17)),(74,F(5,19)))
        cur,var=reset_currents(entries)
        self.assertEqual(sum(cur),entries[-1][1]/16**entries[-1][0])
        self.assertGreater(var,0)
        self.assertLess(var,2*sum(F(1,16**a) for a,_ in entries))
        with self.assertRaises(ValueError):reset_currents((entries[1],entries[0]))


if __name__=="__main__":
    unittest.main()
