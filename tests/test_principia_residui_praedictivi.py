"""Exact source/crew controls; numerical diagnostics separately identified."""
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
from collections import Counter
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec=importlib.util.spec_from_file_location("residui_probe",P/"residui_probe.py")
RP=importlib.util.module_from_spec(spec);spec.loader.exec_module(RP)
CP=RP.CP


class TestResiduiPraedictivi(unittest.TestCase):
    def test_signed_primary_lane_and_exact_birth_recombination(self):
        U=CP.rational_history(96)
        for p,D in ((3,9),(5,25)):
            P,delta,lanes,events=RP.literal_lane_ports(96,p,D)
            for n in range(1,97):
                actual=sum((RP.lane_primary(8*n-i,w,p) for i,w in RP.DC.POLES),F(0))
                self.assertEqual(RP.frac(lanes[n]),RP.ppart(RP.DC.r(n),p))
                self.assertEqual(actual,lanes[n])
                self.assertEqual(P[n],16*P[n-1]+delta[n])
                self.assertEqual(U[n]-P[n],16*(U[n-1]-P[n-1])+RP.DC.r(n)-delta[n])
                if not events[n]:
                    self.assertEqual(delta[n],0)
                    self.assertEqual(P[n],16*P[n-1])

    def test_deep_address_jet_decoder_exactly_reconstructs_primary(self):
        H=24
        for p,D in ((3,9),(5,5)):
            P,_,_,_=RP.literal_lane_ports(H,p,D)
            rows=[row for row in CP.bank(H,p) if row[0]%D==0]
            for n in (0,7,14,H):
                self.assertEqual(RP.frac(P[n]),RP.ppart(CP.jet_decode(rows,p,n),p))
                # Before the first selected literal address, there is no deep jet.
                if not any(t<=n for _,t,_ in rows):
                    self.assertEqual(P[n],0)

    def test_terminal_gauge_future_deck_not_real_division(self):
        N=81; U=CP.rational_history(N)
        for p,D in ((3,9),(5,25)):
            P,_,_,_,past,tail=RP.gauge_identity(U,N,p,D)
            for n in (0,1,17,49,N):
                term=RP.group_transport(RP.ppart(U[N],p),n-N,p)
                self.assertEqual(RP.frac(term-P[n]),RP.frac(past[n]+tail[n]))
                self.assertEqual(RP.frac(P[n]+past[n]),RP.ppart(U[n],p))
            self.assertEqual(tail[N],0)
        self.assertNotEqual(RP.group_transport(F(1,9),-1,3),F(1,144))
        # An unborn deepest charge is not a forward-origin event.
        N=100;U=CP.rational_history(N)
        P,_,_,_,past,tail=RP.gauge_identity(U,N,5,125)
        self.assertEqual(P[0],0)
        self.assertNotEqual(tail[0],0)

    def test_actual_deep_conductor_and_union_epoch(self):
        U=CP.rational_history(210)
        for p,D in ((3,27),(5,25)):
            P,_,_,events=RP.literal_lane_ports(210,p,D)
            nontrivial=0
            for n in range(100,211):
                Q=p**CP.vp(U[n].denominator,p)
                if Q>=D:
                    self.assertEqual(P[n].denominator,Q);nontrivial+=1
                if n>100 and not events[n]:
                    self.assertEqual(P[n].denominator,P[n-1].denominator)
            self.assertGreater(nontrivial,80)

    def test_depth_sweep_retains_exact_compensating_rail(self):
        U=CP.rational_history(128)
        for p,cutoffs in ((3,(3,9,27)),(5,(5,25,125))):
            prior=None
            for D in cutoffs:
                P,delta,_,events=RP.literal_lane_ports(128,p,D)
                C=[u-v for u,v in zip(U,P)]
                if prior is not None:
                    oldP,oldC,olde=prior
                    self.assertLessEqual(sum(events),sum(olde))
                    for n in (0,25,72,128):
                        self.assertEqual(P[n]-oldP[n],oldC[n]-C[n])
                        self.assertEqual(P[n]+C[n],oldP[n]+oldC[n])
                prior=P,C,events

    def test_raw_cofactor_nonbirth_integer_replay(self):
        U=CP.rational_history(150);R=RP.raw_cofactor(U)
        self.assertTrue(any(x[4] for x in R[1:]))
        self.assertTrue(any(not x[4] for x in R[1:]))
        for n in range(1,len(R)):
            H,theta,k,m,event,c=R[n]
            self.assertEqual(F(k,H)+theta/H,RP.frac(U[n]))
            self.assertEqual(H*U[n],m+theta)
            if not event:
                self.assertEqual(k,(16*R[n-1][2]+c)%H)

    def test_exact_nonbirth_shadow_controls_integer_cofactor(self):
        U=CP.rational_history(150);R=RP.raw_cofactor(U)
        s=next(t for t in range(40,100) if not R[t][4])
        delta=F(1,R[s][0]) # labelled nonliteral historical-denominator edit
        changed=U[:s]+[U[n]+16**(n-s)*delta for n in range(s,len(U))]
        P,_,_,_=RP.literal_lane_ports(150,5,25)
        self.assertNotEqual(changed[s]-P[s],U[s]-P[s])
        born=0
        for n in range(s,151):
            H,theta,k,m,event,c=R[n]
            altered=H*changed[n]
            m2=altered.__floor__()
            self.assertEqual(altered-m2,theta)
            if n>s:
                lam=H//R[n-1][0]
                if lam>1:
                    self.assertEqual(m2%lam,m%lam);born+=1
            else:
                self.assertEqual(m2-m,1)
        self.assertGreater(born,0)

    def test_gamma_fleet_exact_age_weights_and_tail(self):
        for M in (2,4,7,16):
            w,tau,S=RP.fleet(M)
            self.assertEqual(sum(w),1)
            self.assertLessEqual(tau,F(32,15*M))
            self.assertTrue(all(x>0 for x in w))
            self.assertLessEqual(max(w)*(1-tau),F(15,S))
            self.assertLessEqual(sum(x*x for x in w),max(w))
            self.assertLessEqual(sum(j*x for j,x in enumerate(w)),M-1)

    def test_good_mask_charges_structural_switch_and_endpoints(self):
        B=16;J=2;M=4
        events=[False]*35;struct=[False]*35;eps=[0]*35
        events[19]=True;struct[26]=True
        eps[27:]=[1]*(len(eps)-27)
        mask=RP.good_mask(B,J,M,events,struct,eps)
        for t,on in zip(range(B,2*B),mask):
            if on:
                self.assertLessEqual(t+M,2*B)
                self.assertFalse(any(events[v] or struct[v] for v in range(t-J+1,t-J+M)))
                self.assertEqual(len(set(eps[t-J:t+M+1])),1)
        self.assertFalse(mask[-1])
        self.assertTrue(any(mask))
        # Empty bank mass remains 0, never divides by selected count.
        struct=[True]*35
        self.assertFalse(any(RP.good_mask(B,J,M,events,struct,eps)))

    def test_exact_age_covariance_and_mask_identity(self):
        # Rational payload exact independent centered-mean calculation.
        w,tau,_=RP.fleet(3);A=[F(1),F(2),F(-1),F(3)]
        Y=[F(2),F(-2),F(1),F(4)];g=[1,0,1,1]
        total=F(0);centered=F(0);factor=F(0)
        for t in range(4):
            aa=[A[(t+j)%4] for j in range(3)]
            yy=[Y[(t+j)%4] for j in range(3)]
            a=sum(x*y for x,y in zip(w,aa));y=sum(x*z for x,z in zip(w,yy))
            total+=F(g[t],4)*sum(x*u*v for x,u,v in zip(w,aa,yy))
            centered+=F(g[t],4)*sum(x*(u-a)*(v-y) for x,u,v in zip(w,aa,yy))
            factor+=F(g[t],4)*a*y
        self.assertEqual(total,centered+factor)

    def test_exact_birth_switch_gamma_commutator(self):
        _,_,_,events=RP.literal_lane_ports(29,3,9)
        M=5;w,_,_=RP.fleet(M);N=len(events)
        m=[int(x) for x in events];f=[F(i%7-3,3) for i in range(N)]
        # Partial future ages, shifts crossing right edge unavailable.
        G=lambda x,t:sum((w[j]*x[t+j] for j in range(min(M,N-t))),F(0))
        lhs=[m[t]*G(f,t)-G([a*b for a,b in zip(m,f)],t) for t in range(N)]
        rhs=[sum((w[j]*(m[t]-m[t+j])*f[t+j] for j in range(min(M,N-t))),F(0))
             for t in range(N)]
        self.assertEqual(lhs,rhs)
        V=sum(abs(m[i+1]-m[i]) for i in range(N-1))
        self.assertLessEqual(sum(map(abs,lhs))/N,F(V,N)*sum(j*x for j,x in enumerate(w)))

    def test_numerical_rank_and_relative_gram_bound(self):
        B=128;M=8
        P,_,_,_=RP.literal_lane_ports(2*B,5,25)
        A=[CP.char(x) for x in P[B:2*B]]
        U=CP.rational_history(2*B)
        Y=[CP.char(n-p) for n,p in zip(U[B:2*B],P[B:2*B])]
        w,_,_=RP.fleet(M);g=[t%11!=0 for t in range(B)]
        u,v,cov,fact,shared,abar=RP.columns(A,Y,w,g)
        gram=RP.max_offdiag(A,M);cap=max(w)*(1+(M-1)*gram)
        basis=RP.adaptive_basis(v,3)
        q=RP.projected_pair(u,v,basis)
        self.assertLessEqual(abs(q),sqrt(float(cap)*len(basis))+1e-10)
        self.assertAlmostEqual(shared.real, (cov+fact).real,places=10)
        self.assertLessEqual(abar**2,float(sum(x*x for x in w))+gram+1e-10)
        # Bessel, arbitrary frozen actual complement including selected age.
        eps=max(abs(RP.inner(A,RP.shift(A,d))) for d in range(1,2*M-1))
        total=sum(abs(RP.mean([x*y*on for x,y,on in zip(RP.shift(A,d%B),Y,g)]))**2
                  for d in range(-M+1,M))
        self.assertLessEqual(total,(1+(2*M-2)*eps)*sum(g)/B+1e-10)

    def test_numerical_coherent_control_retains_centered_current(self):
        B=128;M=7;P,_,_,_=RP.literal_lane_ports(2*B,5,25)
        A=[CP.char(x) for x in P[B:2*B]];w,_,_=RP.fleet(M)
        Y=[a.conjugate() for a in A]
        u,v,cov,fact,shared,abar=RP.columns(A,Y,w,[True]*B)
        self.assertAlmostEqual(shared.real,1,places=12)
        self.assertAlmostEqual(cov.real+fact.real,1,places=12)
        self.assertGreater(cov.real,.25)
        self.assertAlmostEqual(fact.real,abar**2,places=10)
        q=RP.projected_pair(u,v,RP.adaptive_basis(v,1))
        self.assertGreaterEqual(q.real,-1e-12)
        self.assertLessEqual(q.real,cov.real+1e-12)

    def test_finite_receipts_keep_empty_and_nonempty_banks(self):
        R=RP.receipt()
        self.assertEqual(len(R["shells"]),3)
        occupancy=[]
        for row in R["shells"]:
            vals=row["charts"]
            self.assertAlmostEqual(vals["3"]["full_current_approx"],vals["35"]["full_current_approx"],places=8)
            self.assertAlmostEqual(vals["5"]["full_current_approx"],vals["35"]["full_current_approx"],places=8)
            for x in vals.values():
                occupancy.append(x["good_rows"])
                self.assertAlmostEqual(x["full_current_approx"],x["low_current_approx"]+x["high_current_approx"],places=8)
                self.assertAlmostEqual(x["high_current_approx"],x["full_bank_centered_approx"]+x["full_bank_factorized_approx"],places=8)
                if x["good_rows"]==0:
                    self.assertEqual(x["good_bank_centered_approx"],0)
        self.assertIn(0,occupancy)
        self.assertTrue(any(n>0 for n in occupancy))


if __name__=="__main__":
    unittest.main()
