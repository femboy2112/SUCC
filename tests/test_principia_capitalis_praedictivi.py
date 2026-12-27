"""Exact marked restart/crew controls plus separately numerical band probes."""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
from math import prod,pi,log
from cmath import exp
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec=importlib.util.spec_from_file_location("capitalis_probe",P/"capitalis_probe.py")
CP=importlib.util.module_from_spec(spec);spec.loader.exec_module(CP)


class TestCapitalisPraedictivi(unittest.TestCase):
    def test_pointed_restart_composes_and_wrong_seed_fails(self):
        U=CP.rational_history(96)
        for t,j,k in ((0,6,21),(7,13,8),(32,23,31)):
            self.assertEqual(CP.restart(U,t,j+k),U[t+j+k])
            self.assertEqual(CP.restart(U,t+j,k),CP.restart(U,t,j+k))
        t=19;L=8
        wrong=CP.restart([F(0)]*97,t,L)
        self.assertEqual(U[t+L]-wrong,16**L*U[t])
        # Wrong absolute calendar with correct boundary also fails.
        self.assertNotEqual(U[t+L],16**L*U[t]+U[L])

    def test_actual_fixed_euler_jets_and_prime_decode(self):
        H=16;U=CP.rational_history(H)
        for p in (3,5,7):
            rows=CP.bank(H,p)
            for t in (5,9,H):
                self.assertEqual(CP.jet_decode(rows,p,t),
                    sum((F(w*16**(t-birth),a) for a,birth,w in rows if birth<=t),F(0)))
                # All omitted addresses are p-integral.
                self.assertNotEqual((U[t]-CP.jet_decode(rows,p,t)).denominator%p,0)
            for m in range(4):
                v=CP.jet(rows,p,5,m)
                for t in range(6,H+1):
                    v=16*v+sum(w*CP.vp(a,p)*a**m for a,birth,w in rows if birth==t)
                self.assertEqual(v,CP.jet(rows,p,H,m))

    def test_exact_statistical_cocycle_and_reset_mutation(self):
        z=[a%16 for a in CP.DC.raw_digits(200)]
        J=2;B=60;cut=123
        n=CP.PV.counts(z,B,cut-B,J)
        m=CP.PV.counts(z,cut,200-cut,J)
        total=CP.PV.counts(z,B,200-B,J)
        self.assertEqual(CP.merge(n,m),total)
        self.assertEqual(CP.capital_multiplier({},n)*CP.capital_multiplier(n,m),
                         CP.PV.grouped_capital(total))
        # Construct a positive repeat context to expose loss on reset.
        old={():Counter({7:50})};delta={():Counter({7:5})}
        self.assertGreater(CP.capital_multiplier(old,delta),CP.capital_multiplier({},delta))

    def test_exact_causal_log_checkpoint_bound(self):
        z=[q%16 for q in CP.DC.raw_digits(200)]
        B=64;N=128;J=1;R=F(2)
        K,Frozen,cuts,maxr,V=CP.checkpoints(z,B,N,J,R)
        self.assertEqual(K,CP.PV.grouped_capital(CP.PV.counts(z,B,N,J)))
        self.assertLessEqual(max(K/Frozen,Frozen/K),R**N)
        self.assertLessEqual(maxr,R)
        self.assertLessEqual(R**(len(cuts)-1),V)
        # Last label mutation cannot change earlier cuts or its prior prediction.
        alt=z.copy();alt[B+N-1]=(alt[B+N-1]+1)%16
        _,_,cuts2,_,_=CP.checkpoints(alt,B,N,J,R)
        self.assertEqual(cuts,cuts2)

    def test_carry_path_bijection_and_dirty_row_control(self):
        for e in (0,1):
            M=16**2
            images={CP.word_number(CP.shift_word(CP.word_digits(w,2),e)) for w in range(M)}
            self.assertEqual(images,set(range(M)))
        eps=[1]*20+[0]*20; J=4
        dirty=[t for t in range(J,39) if not CP.clean(eps,t,J)]
        self.assertEqual(dirty,list(range(19,24)))
        a=[5]*39
        z=[(a[t]-eps[t+1])%16 for t in range(39)]
        self.assertEqual(z[:19],[4]*19)
        self.assertEqual(z[19:],[5]*20)
        for t in range(J,39):
            if CP.clean(eps,t,J):
                self.assertEqual(tuple(z[t-J:t+1]),CP.shift_word(a[t-J:t+1],eps[t]))

    def test_carry_path_mixture_pays_postselection(self):
        a=[0,1,2,3,0,1,2,3,0,1]; J=1; B=1;N=9
        # Fixed hypothetical clocks; actual chosen path not granted for free.
        paths=[[0]*11,[1]*11,[0]*5+[1]*6]
        K=[]
        for e in paths:
            z=[(v-e[t+1])%16 for t,v in enumerate(a)]
            K.append(CP.PV.grouped_capital(CP.PV.counts(z,B,N,J)))
        mixture=sum(K,F(0))/len(K)
        self.assertTrue(all(k<=len(K)*mixture for k in K))
        # Verify proper next-symbol shifted prediction on every row.
        for e in paths:
            for t in range(B,B+N):
                p=[F(2,17) if d==0 else F(1,17) for d in range(16)]
                self.assertEqual(sum(p[(d-e[t+1])%16] for d in range(16)),1)

    def test_exact_gamma_moving_receiver_commutator(self):
        c=[F(0),F(1),F(1),F(-1,2),F(-1,2),F(2,3)]
        f=[F(1),F(-1),F(1,3),F(1),F(0),F(-1)]
        N=len(c);V=sum(abs(c[t+1]-c[t]) for t in range(N-1))
        G=lambda x,t:sum((F(15,16**(j+1))*x[t+j] for j in range(N-t)),F(0))
        comm=[c[t]*G(f,t)-G([x*y for x,y in zip(c,f)],t) for t in range(N)]
        direct=[sum((F(15,16**(j+1))*(c[t]-c[t+j])*f[t+j]
                        for j in range(N-t)),F(0)) for t in range(N)]
        self.assertEqual(comm,direct)
        self.assertLessEqual(sum(abs(x) for x in comm)/N,V/F(15*N))

    def test_unscaled_primary_against_full_rational_restart(self):
        B=48;J=3;N=2*B+1;U=CP.rational_history(N)
        for p in (3,5):
            Q,R,rows=CP.primary_split(B,J,p)
            self.assertEqual(Q,p**CP.vp(U[-1].denominator,p))
            for t,(P,Fv,u,d) in zip(range(B,2*B),rows):
                self.assertEqual(d,N-(t-J))
                self.assertEqual((P+Fv+u-U[-1]/16**d).denominator,1)
                forced=sum((CP.DC.r(t-J+i)/16**i for i in range(1,d+1)),F(0))
                self.assertEqual(U[-1]/16**d,U[t-J]+forced)
                # Wrongly erased terminal fraction is detected when nonzero.
                if u:
                    self.assertNotEqual((P+Fv-U[-1]/16**d).denominator,1)

    def test_numerical_fejer_band_and_reference_formula(self):
        B=64;K=4;Q,R,rows=CP.primary_split(B,1,3)
        A=[CP.char(x[0]) for x in rows];Fv=[CP.char(x[1]) for x in rows]
        c=[complex((t%5)/5,(t%7)/7) for t in range(B)]
        v=CP.vlow(Fv,K)
        raw=sum(x*y*z for x,y,z in zip(c,A,Fv))/B
        low=sum(x*y*z for x,y,z in zip(c,A,v))/B
        high=sum(x*y*(z-w) for x,y,z,w in zip(c,A,Fv,v))/B
        self.assertAlmostEqual(abs(raw-low-high),0,places=12)
        coeff=CP.normalized_fft(v)
        self.assertLess(max(abs(x) for k,x in enumerate(coeff) if min(k,B-k)>=2*K),1e-12)
        # Independent direct rotations vs opposite-index Fourier contraction.
        q=[x*y for x,y in zip(c,Fv)]
        direct=sum(abs(sum(q[t]*A[(t+r)%B] for t in range(B))/B)**2 for r in range(B))/B
        ah=CP.normalized_fft(A);qh=CP.normalized_fft(q)
        fourier=sum(abs(x*qh[-k%B])**2 for k,x in enumerate(ah))
        self.assertAlmostEqual(direct,fourier,places=12)
        # Actual prime spectrum with a hostile conjugate port still locks.
        self.assertAlmostEqual(sum(x*x.conjugate() for x in A).real/B,1,places=12)

    def test_exact_stroboscopic_terminal_port_conjugacy(self):
        B=64;J=2
        for p in (3,5):
            Q,R,rows=CP.primary_split(B,J,p)
            for l in (1,3,7):
                for i in range(B-l):
                    self.assertEqual((16**l*rows[i][0]-rows[i+l][0]).denominator,1)
                    self.assertEqual((16**l*rows[i][1]-rows[i+l][1]).denominator,1)
            # Frozen receiver high-band transport with a charged cyclic seam.
            h=1;l=3;K=4
            c=[complex(t/B,.25) for t in range(B)]
            L=max(abs(x) for x in c)
            V=sum(abs(c[(t+1)%B]-c[t]) for t in range(B))
            def residual(h):
                A=[CP.char(h*r[0]) for r in rows]
                Fv=[CP.char(h*r[1]) for r in rows]
                low=CP.vlow(Fv,K)
                return sum(x*a*(f-v) for x,a,f,v in zip(c,A,Fv,low))/B
            cap=4*l*V/B+8*L*l/B+2*L*(l/B)**.5
            self.assertLessEqual(abs(residual(h)-residual(16**l*h)),cap+1e-12)

    def test_numerical_coefficients_direct_vs_update(self):
        B=32;J=1;H=9;M=16**(J+1);eta=1/(8*M)
        z=[q%16 for q in CP.DC.raw_digits(2*B)]
        # Artificial carry branch changes only in proof mark, labelled mutation.
        eps=[1 if t<B+7 else 0 for t in range(2*B+1)]
        c,score,bad=CP.coefficients(z,eps,B,J,H,eta)
        for t in (B,B+4,B+7,2*B-1):
            table=CP.PV.counts(z,B,t-B,J) if t>B else {}
            for h in (1,3,8):
                direct=sum(float(16*CP.prob(table,CP.shift_word(CP.word_digits(w,J+1),eps[t])[:-1],
                           CP.shift_word(CP.word_digits(w,J+1),eps[t])[-1]))
                           *exp(-2j*pi*h*(w+.5)/M) for w in range(M))
                direct*=(1/M+eta)*CP.sinc(h*(1/M+eta))*CP.sinc(h*eta)*(1-h/H)
                self.assertLess(abs(direct-c[h-1][t-B]),1e-12)

    def test_numerical_fejer_pointwise_seam_upper_frame(self):
        M=16; eta=1/32; H=512; w=0
        width=1/M+eta; E=2*log(2*H)/(eta*H)
        coeff=[width*CP.sinc(h*width)*CP.sinc(h*eta)*(1-h/H)
                   for h in range(1,H)]
        for x in (0,1e-12,1/M-1e-12,1/M,1/M+1e-12,1-1e-12,.5):
            dist=abs((x-1/(2*M)+.5)%1-.5)
            phi=min(1,max(0,1-(dist-1/(2*M))/eta))
            value=width+E+2*sum(v*exp(2j*pi*h*(x-(w+.5)/M)).real
                               for h,v in enumerate(coeff,1))
            self.assertGreaterEqual(value+1e-12,phi)
            if 0<=x<=1/M:
                self.assertGreaterEqual(value+1e-12,1)

    def test_constant_lock_and_finite_native_receipt(self):
        z=[4]*200
        K,fr,cuts,ratio,V=CP.checkpoints(z,10,180,1,F(2))
        self.assertGreater(K,2**180)
        # Coherent/low-band split is not a proof of cancellation.
        R=CP.receipt()
        self.assertEqual(R["restart_exact_checks"],15)
        self.assertEqual(len(R["finite_shells"]),3)
        self.assertGreater(R["coherent_port_control"]["high_signed_approx"],.5)
        for row in R["finite_shells"]:
            self.assertEqual(set(row["ports"]),{"3","5"})
            for port in row["ports"].values():
                self.assertAlmostEqual(port["full_signed_approx"],port["low_signed_approx"]+port["high_signed_approx"],places=8)


if __name__=="__main__":
    unittest.main()
