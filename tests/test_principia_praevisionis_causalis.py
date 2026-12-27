"""Exact native future deck, conditional Gamma inverse and prequential capital."""
from fractions import Fraction as F
from pathlib import Path
from math import prod
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec=importlib.util.spec_from_file_location("praevisionis_probe",P/"praevisionis_probe.py")
PV=importlib.util.module_from_spec(spec)
spec.loader.exec_module(PV)


class TestPraevisionisCausalis(unittest.TestCase):
    def test_native_independent_fractional_recurrence_and_terminal(self):
        u,q=PV.native_fractional(128)
        self.assertEqual(q,PV.DC.raw_digits(128))
        for t in range(0,110,7):
            for L in (1,5,12):
                self.assertEqual(u[t],PV.native_terminal(u,q,t,L))
        # Resetting the actual future terminal changes the recovered origin.
        t=27;L=9
        self.assertNotEqual(u[t],PV.native_terminal(u,q,t,L)-u[t+L]/16**L)

    def test_exact_carry_and_raw_gamma_bridge(self):
        u,q=PV.native_fractional(96)
        eps=PV.completed_carries(u,q,96)
        for t in range(90):
            a=q[t]+eps[t+1]-16*eps[t]
            self.assertEqual(q[t]%16,(a-eps[t+1])%16)
        for t in range(0,80,7):
            L=8
            G=lambda v:sum((F(15,16**(l+1))*v[l] for l in range(L)),F(0))
            self.assertEqual(G([a%16 for a in q[t:t+L]]),
                15*(u[t]-u[t+L]/16**L)+G([PV.DC.r(t+l+1) for l in range(L)])
                -16*G([int(a==16) for a in q[t:t+L]]))

    def test_nonzero_carry_edge_mutation_control(self):
        # Alter ONLY the initial remainder for this countercontrol.
        # It is not the canonical zero-origin source.
        t=20; r=PV.DC.r(t+1)
        u=1-r/32
        v=16*u+r; raw=v.__floor__(); next_u=v-raw
        self.assertEqual(raw,16)
        self.assertEqual(next_u,r/2)
        # Deficiency r/32 < T_t by the first exact tail term r/16.
        # Next remainder plus T_(t+1) is < 1 by the native tail bound.
        self.assertLess(1-u,r/16)
        self.assertLess(next_u+F(1,(8*(t+1)+1)**2),1)
        # Thus eps_t=1, eps_(t+1)=0; completed digit and clip both zero.
        self.assertEqual(raw-16,0)
        self.assertEqual(F(raw,16)-F(16,16),0)
        self.assertEqual(next_u/16+(raw-r)/16,u)

    def test_gamma_exact_truncated_inverse(self):
        z=[q%16 for q in PV.DC.raw_digits(88)]
        for L in (1,2,7):
            g,tail=PV.gamma_rows(z,16,25,L)
            h,_=PV.gamma_rows(z,17,25,L)
            for i in range(25):
                y=PV.onehot(z[16+i],16)
                end=PV.onehot(z[16+i+L],16)
                self.assertEqual(tuple((a-b/16)*F(16,15) for a,b in zip(g[i],h[i])),
                                 tuple(a-tail*b for a,b in zip(y,end)))
        with self.assertRaises(ValueError):
            PV.gamma_rows(z,80,8,8)

    def test_gamma_subword_shift_and_seam(self):
        z=[q%16 for q in PV.DC.raw_digits(120)]
        B=48;N=48;J=3;k=1;L=5
        for ell in (0,1,2):
            # Same historical subword at shifted endpoint is recoverable
            # from the deeper marked history; no target included.
            labs=PV.labels(z,B,N,k)
            future=PV.labels(z,B+ell,N,J)
            self.assertEqual(labs,[c[J-k-ell:J-ell] for c in future])
            shifted,_=PV.gamma_rows(z,B+ell,N,L)
            same,_=PV.gamma_rows(z,B,N,L)
            self.assertLessEqual(PV.energy(labs,shifted),PV.energy(future,shifted))
            self.assertLessEqual(PV.energy(future,shifted),
                PV.energy(PV.labels(z,B,N,J),same)+F(6*ell,N))

    def test_row_weighted_nested_energy(self):
        z=[q%16 for q in PV.DC.raw_digits(128)]
        B=48;N=64
        ys=[PV.onehot(a,16) for a in z[B:B+N]]
        D=[PV.energy(PV.labels(z,B,N,k),ys) for k in range(6)]
        self.assertEqual(D,sorted(D))
        self.assertTrue(all(0<=d<=F(15,16) for d in D))

    def test_inverse_aperture_exact_rational_envelope(self):
        z=[q%16 for q in PV.DC.raw_digits(280)]
        B=128;N=128;J=3
        G,tail=PV.gamma_rows(z,B,N,6)
        d=PV.energy(PV.labels(z,B,N,J),G)
        # Cauchy envelope from the finite inverse plus tail:
        # sqrt(D_k) <= A sqrt(d+6/N) + tail, A=(1+rho)/(1-rho).
        # Squaring with (a+b)^2<=2(a²+b²) is rational and safe.
        A=F(17,15); cap=2*A*A*(d+F(6,N))+2*tail*tail
        y=[PV.onehot(a,16) for a in z[B:B+N]]
        for k in range(J):
            self.assertLessEqual(PV.energy(PV.labels(z,B,N,k),y),cap)

    def test_grouped_and_chronological_capital_exact(self):
        z=[q%16 for q in PV.DC.raw_digits(110)]
        for j in range(4):
            h=PV.counts(z,20,80,j)
            rows=list(PV.forecast_rows(z,20,80,j))
            capital=prod(16*p[a] for p,a,c,empty in rows)
            self.assertEqual(capital,PV.grouped_capital(h))
            mle=PV.empirical_mle_capital(h)
            self.assertLessEqual(capital,mle)
            self.assertLessEqual(mle,capital*PV.capacity(h))
            self.assertEqual(sum(empty for p,a,c,empty in rows),len(h))
            self.assertTrue(all(sum(p)==1 for p,a,c,e in rows))

    def test_no_future_label_leak_and_nonstationary_mutation(self):
        z=[0]*20+[1]*20
        old=list(PV.forecast_rows(z,0,40,0,2))
        new=list(PV.forecast_rows(z[:-1]+[0],0,40,0,2))
        self.assertEqual([r[0] for r in old],[r[0] for r in new])
        self.assertEqual(old[0][0],(F(1,2),F(1,2)))
        self.assertEqual(old[20][0],(F(21,22),F(1,22)))
        self.assertNotEqual(old[20][0],(F(1,2),F(1,2))) # final histogram leak

    def test_constant_and_debruijn_capacity_obstruction(self):
        tape=[7]*512
        d=PV.energy(PV.labels(tape,128,256,3),[PV.onehot(7,16)]*256)
        self.assertEqual(d,F(15,16))
        c=PV.debruijn(16,2);z=c*4
        self.assertEqual(len(c),256)
        self.assertEqual(len(set(zip(c,c[1:]+c[:1]))),256)
        ys=[PV.onehot(a,16) for a in z[256:512]]
        self.assertEqual(PV.energy(PV.labels(z,256,256,1),ys),0)
        self.assertEqual(PV.energy(PV.labels(z,256,256,2),ys),F(15,16))
        h=PV.counts(z,256,256,2)
        self.assertEqual(PV.grouped_capital(h),1)  # every row first contact!
        self.assertEqual(PV.capacity(h),16**256)  # capacity pays all the lock

    def test_context_mixture_never_free_selection(self):
        z=[3]*30+[2]*16+[3]*34
        K=[PV.grouped_capital(PV.counts(z,3,70,j)) for j in range(4)]
        w=[F(1,2),F(1,4),F(1,8),F(1,8)]
        mix=sum(a*b for a,b in zip(K,w))
        self.assertTrue(all(a*b<=mix for a,b in zip(K,w)))

    def test_receipt_exact_finite_shell_and_controls(self):
        R=PV.receipt()
        self.assertEqual(R["independent_prefix"]["terminal_checks"],185)
        self.assertEqual(R["controls"]["debruijn_shallow"]["D"],"0")
        self.assertEqual(R["controls"]["debruijn_deep"]["D"],"15/16")
        self.assertEqual(R["controls"]["debruijn_deep"]["log_capital_per_row_approx"],0)
        self.assertEqual(len(R["shells"]),12)


if __name__=="__main__":
    unittest.main()
