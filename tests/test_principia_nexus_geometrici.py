"""Native Gram dynamical stress, exact source, and EHHS selection firewall."""
import importlib.util
from fractions import Fraction as Q
from pathlib import Path
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-23/principia_nexus_geometrici"
S=importlib.util.spec_from_file_location("nexus",P/"probe.py")
N=importlib.util.module_from_spec(S);S.loader.exec_module(N)

class Nexus(unittest.TestCase):
    def test_all_mode_gram_entropy(self):
        for m in (2,3,5,15):
            for z in ([Q(0)],[Q(1,7)]*4,[Q(i,11) for i in range(7)]):
                q=N.budget(z,m)
                self.assertGreaterEqual(q["harmonic_discard_debt"],0)
                self.assertEqual(q["mixed_register_linear_entropy"],
                                 q["mean_conditional_linear_entropy"]+q["harmonic_discard_debt"])
                self.assertEqual(N.transverse(z,m),N.mean(N.kernel(a-b,m) for a in z for b in z))

    def test_exact_quarter_circle_gram_oracle(self):
        # Algebraic fourth roots: spectral masses by finite DFT of the
        # Bernoulli kernel, no trigonometric roundoff or fitted coefficients.
        roots=[(1,0),(0,1),(-1,0),(0,-1)]
        z=[Q(0),Q(1,4),Q(1,4),Q(3,4)]
        for m in (3,5,15):
            c=N.cap(m);T=A=Q()
            for h in range(4):
                mass=N.mean(N.kernel(Q(j,4),m)*roots[(h*j)%4][0] for j in range(4))
                self.assertGreaterEqual(mass,0)
                a=N.mean(roots[(h*int(4*x))%4][0] for x in z)
                b=N.mean(roots[(h*int(4*x))%4][1] for x in z)
                # rho=G^T/2, Tr(rho^2)=(1+a²+b²)/2
                trace2=(1+a*a+b*b)/2
                self.assertEqual(2*(1-trace2),1-a*a-b*b)
                T+=mass*(a*a+b*b);A+=mass*a
            q=N.budget(z,m)
            self.assertEqual(T,q["transverse"]);self.assertEqual(A,q["signed_trace"])
            self.assertEqual(1-T/c,q["mean_conditional_linear_entropy"])

    def test_lorentz_filter_entropy_not_invariant(self):
        # SL(2) congruence diag(2,1/2) acting on identity Gram.
        G=(Q(4),Q(1,4))
        self.assertEqual(G[0]*G[1],1)
        self.assertNotEqual(4*G[0]*G[1]/(G[0]+G[1])**2,1)

    def test_phase_loss_hostile(self):
        q=N.controls()
        self.assertEqual(q["deterministic_phase"]["mean_conditional_linear_entropy"],0)
        self.assertGreater(q["deterministic_phase"]["harmonic_discard_debt"],0)

    def test_spectral_flux(self):
        for m in (3,5,15,7):
            z=[Q(i*i+2*i,37) for i in range(9)]
            q=N.successor_budget(z,m)
            self.assertEqual(q["selected"]*256,q["successor"])
            self.assertEqual(q["selected"]+q["other"],N.transverse(z,m))
        with self.assertRaises(ValueError):N.successor_budget([Q(0)],2)

    def test_flux_both_signs(self):
        q=N.controls()
        self.assertLess(q["decrease"]["delta"],0)
        self.assertGreater(q["increase"]["delta"],0)

    def test_slope_analytic_chambers(self):
        for m in (2,3,5,15):
            for j in range(m):
                x=Q(3*j+1,3*m);y=Q(3*j+2,3*m)
                self.assertEqual(N.kernel(y,m)-N.kernel(x,m),N.slope(x,m)*(y-x))
            with self.assertRaises(ValueError):N.slope(Q(1,m),m)

    def test_signed_distribution(self):
        for m in (2,3,5,15):
            eps=Q(1,100*m)
            jumps=[N.slope(Q(j,m)+eps,m)-N.slope(Q(j,m)-eps,m) for j in range(m)]
            self.assertEqual(jumps,[-2*Q(m-1,m)]+[Q(2,m)]*(m-1))
            self.assertEqual(sum(jumps,Q()),0)

    def test_nonvacuous_force(self):
        z=[Q(1,23),Q(5,23),Q(10,23),Q(17,23)]
        m=5;e=[Q(0)]*len(z)
        lo,hi,amb=N.gradient_boxes(z,e,m)
        self.assertEqual(amb,0);self.assertEqual(lo,hi)
        self.assertEqual(sum(lo,Q()),0);self.assertTrue(any(lo))
        for i,g in enumerate(lo):
            y=z.copy();delta=Q(1,10000);y[i]+=delta
            self.assertEqual((N.transverse(y,m)-N.transverse(z,m))/delta,g)

    def test_force_wall_uncertainty(self):
        z=[Q(0),Q(1,3)];e=[Q(1,100)]*2
        lo,hi,amb=N.gradient_boxes(z,e,3)
        self.assertEqual(amb,1);self.assertNotEqual(lo,hi)
        with self.assertRaises(ValueError):N.flrw_initial(z,z,3,e)

    def test_chamber_integral(self):
        for m in (3,5,7):
            for i in range(-3,4):
                for j in range(-5,6):
                    a=Q(i,11);b=Q(j,7)+3
                    w,_,_=N.pair_work(a,b,m)
                    self.assertEqual(w,N.kernel(b,m)-N.kernel(a,m))
                    self.assertEqual(w,-N.pair_work(b,a,m)[0])

    def test_radix_alias(self):
        self.assertEqual(N.unique_alias(Q(2,7),Q(4,7),Q(0),Q(0)),[4,4])
        with self.assertRaises(AssertionError):N.unique_alias(Q(2,7),Q(3,7),Q(0),Q(0))

    def test_source_journal_and_integer_carry(self):
        pre,f,rows=N.source_journal(23)
        for n,lanes in rows:
            total=sum((Q(a,d) for a,d,atoms in lanes),Q())
            self.assertEqual(total,f[n])
            self.assertEqual(pre[n]-16*pre[n-1],total)
            for a,d,atoms in lanes:
                self.assertEqual(sum((Q(v) for p,s,v in atoms),Q()),Q(a,d))
                self.assertTrue(any(p=="Z" and s==0 for p,s,v in atoms))
        a=N.source_endpoint(13,pre,f)
        self.assertGreater(a["absolute_future_atom_bound"],a["signed_future_bound"])

    def test_uv_and_ward(self):
        z=[Q(0),Q(1,7),Q(2,7)];y=[Q(1,5),Q(2,9),Q(4,11)]
        r=N.flrw_initial(z,y,5,[Q(0)]*3)
        self.assertEqual(r["ward_residual"],0);self.assertEqual(r["constraint_derivative"],0)
        q=r["quantum_metric"]
        self.assertGreater(q[-1]["raw"],q[0]["raw"])
        self.assertEqual(len({x["per_twice_mode"] for x in q}),1)
        self.assertEqual(N.uv_metric([Q(1)]*4,3,64)["raw"],0)

    def test_native_fresh_and_holdout(self):
        for fresh,off in (([(3,3),(5,2)],7), ([(3,2),(5,3)],11)):
            c=N.native(fresh,off,[1])
            r=c["rows"][0]
            self.assertEqual(r["unique_aliases"],c["parameters"]["L"])
            self.assertEqual(r["ambiguous_pairs"],0)
            self.assertGreater(r["work_interval"][0],0)
            self.assertGreater(r["before_intervals"]["harmonic_discard_debt"][0],0)
            self.assertEqual(r["declared_local_dynamics"]["ward_residual"],0)
            self.assertTrue(c["source_journal"])

    def test_joint_prime_source_holdout(self):
        c=N.native([(3,3),(5,3)],17,[1])
        r=c["rows"][0]
        self.assertEqual(r["m"],15)
        self.assertEqual(r["unique_aliases"],225)
        self.assertEqual(r["ambiguous_pairs"],0)
        self.assertLess(r["work_interval"][1],0)
        self.assertGreater(r["before_intervals"]["harmonic_discard_debt"][0],0)

if __name__=="__main__":
    unittest.main()
