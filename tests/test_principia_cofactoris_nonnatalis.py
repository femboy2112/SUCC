"""Exact two-clock cofactor/carry tests and clearly finite phasor controls."""
from fractions import Fraction as F
from math import gcd,sqrt
from pathlib import Path
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec=importlib.util.spec_from_file_location("cofactoris_probe",P/"cofactoris_probe.py")
CN=importlib.util.module_from_spec(spec);spec.loader.exec_module(CN)
RP=CN.RP
CP=CN.CP
DC=CN.DC


class TestCofactorisNonnatalis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.U=CP.rational_history(1030)
        cls.R=RP.raw_cofactor(cls.U)

    def test_literal_denominator_depth_and_lower_envelope(self):
        ratios=set()
        for n in range(1,1031):
            q,E=CN.denominator_class(n)
            a,d,f,g=CN.odd_factors(n)
            self.assertEqual(DC.r(n),F(4,f)-F(1,2*a)-F(1,g)-F(1,2*d))
            self.assertLessEqual(a*d*f*g,15*E)
            self.assertEqual(15%(E//q),0)
            self.assertEqual(q%2,1)
            ratios.add(E//q)
        self.assertIn(1,ratios)

    def test_marked_restart_composes_and_inverts(self):
        for s,t,u in ((0,1,40),(21,51,121),(77,111,280),(512,530,551)):
            a,d,f=CN.marked_restart(self.R,s,t)
            aa,dd,ff=CN.marked_restart(self.R,t,u)
            aaa,ddd,fff=CN.marked_restart(self.R,s,u)
            self.assertEqual(aaa,a*aa)
            self.assertEqual(ddd,aa*d+dd)
            self.assertEqual(fff,16**(u-t)*f+ff)
            self.assertEqual(CN.marked_restart(self.R,s,s),(1,0,F(0)))

    def test_restart_image_coset_bijection_and_wrong_birth_mark(self):
        # Small odd conductors: enumerate the exact full fiber.
        for H,lam,j,d in ((15,1,3,29),(15,3,1,-4),(45,5,2,22),(9,15,4,81)):
            HT=H*lam;scale=16**j*lam
            image={(scale*k+d)%HT for k in range(H)}
            self.assertEqual(image,{k for k in range(HT) if (k-d)%lam==0})
            self.assertEqual(len(image),H)
            for k in range(H):
                dest=(scale*k+d)%HT
                self.assertEqual((dest-d)//lam*pow(16**j,-1,H)%H,k)
                if lam>1:
                    self.assertNotIn((dest+1)%HT,image)

    def test_no_birth_plateau_forces_kept(self):
        used=0
        for s in range(20,250):
            for j in (1,2,3):
                if any(self.R[v][4] for v in range(s+1,s+j+1)):
                    continue
                H,theta,k,_,_,_=self.R[s]
                a,d,force=CN.marked_restart(self.R,s,s+j)
                self.assertEqual(d,H*force+(16**j*theta).__floor__())
                self.assertEqual(self.R[s+j][2],(16**j*k+d)%H)
                used+=1
        self.assertGreater(used,10)

    def test_endpoint_tail_restarts_not_new_endpoint(self):
        # Finite rational completion at terminal N, with exact residual.
        N=180;alpha=self.U[N]/16**N
        for s,j in ((0,7),(25,13),(92,4)):
            T=16**s*alpha-self.U[s]
            a,d,f=CN.marked_restart(self.R,s,s+j)
            self.assertEqual(16**j*T-f,16**(s+j)*alpha-self.U[s+j])
            if s:
                self.assertNotEqual(self.U[s+j],f)
            else:
                self.assertEqual(self.U[j],f)

    def test_lattice_edit_preserves_all_marks_and_wrong_edit_detected(self):
        s=next(n for n in range(64,200) if not self.R[n][4])
        q=DC.r(s).denominator
        self.assertEqual(CN.edit_spacing(s,self.R),F(1,q))
        # Allow reduced denominator divisor for this classification replay.
        mut,counts=CN.verify_edit_tape(self.U,self.R,{s:F(1,q)},False)
        self.assertNotEqual(mut[s],self.U[s])
        self.assertGreater(counts["changed_cofactors"],0)
        self.assertGreater(counts["births"],0)
        # Historical denominator alone is not the instantaneous lattice.
        wrong=F(1,self.R[s][0])
        self.assertNotEqual((wrong/CN.edit_spacing(s,self.R)).denominator,1)
        with self.assertRaises(AssertionError):
            CN.verify_edit_tape(self.U,self.R,{s:wrong},False)

    def test_birth_mark_detects_admissible_denominator_wrong_edit(self):
        # Find a genuine growth clock whose literal force includes the new prime;
        # a 1/q edit has preserved normalized theta but changes the new digit
        # whenever H_n/q is integral and not a multiple of lambda.
        trials=[]
        for n in range(3,300):
            H=self.R[n][0];prev=self.R[n-1][0];lam=H//prev;q=DC.r(n).denominator
            if lam>1 and H%q==0 and (H//q)%lam:
                trials.append((n,H,q,lam))
        self.assertTrue(trials)
        n,H,q,lam=trials[0]
        self.assertEqual(RP.frac(H*(self.U[n]+F(1,q))),self.R[n][1])
        self.assertNotEqual((self.R[n][3]+H//q)%lam,self.R[n][3]%lam)
        with self.assertRaises(AssertionError):
            CN.verify_edit_tape(self.U,self.R,{n:F(1,q)},False)

    def test_unit_rounding_exact_denominator_and_nonzero(self):
        for q,N in ((15,1),(105,2),(3*5*7*11*13,17),(17,1)):
            self.assertEqual(gcd(N,q),1)
            for dstar in (F(0),F(3,7),F(-91,3),F(120,7)):
                d,rad=CN.unit_round(dstar,N,q)
                self.assertNotEqual(d,0)
                self.assertEqual(F(N+d,q).denominator,q)
                self.assertLessEqual(abs(F(d)-dstar),rad+1)

    def test_constructive_instantaneous_denominator_shadow_prefix(self):
        edits,locks,receipt=CN.build_shadow(512,self.U,self.R)
        self.assertGreater(len(edits),0)
        self.assertGreater(receipt["lock_rows"],0)
        self.assertGreater(receipt["changed_cofactors"],0)
        self.assertEqual(len(edits),len(locks))
        for s,delta in edits.items():
            self.assertFalse(self.R[s][4])
            self.assertEqual((DC.r(s)+delta).denominator,DC.r(s).denominator)
            self.assertNotEqual(delta,0)
        mut,_=CN.verify_edit_tape(self.U,self.R,edits,True)
        self.assertNotEqual(mut,self.U)
        # Finite analogue: all future edits are after earlier declared locks.
        for a,c in zip(locks,locks[1:]):
            self.assertGreater(c[0],a[1]+a[2]-1)

    def test_one_joined_shadow_prefix_replays_earlier_locks(self):
        result=CN.joined_shadow((128,256,512),self.U,self.R)
        self.assertGreater(result["prefix_edits"],0)
        self.assertEqual(result["prefix_edits"],result["edits"])
        self.assertGreater(result["locked_rows"],0)
        self.assertTrue(result["analytic_endpoint_shift_nonzero"])
        self.assertLessEqual(result["past_lock_rational_error"],result["past_lock_error_bound"])
        self.assertEqual(len(result["shell_receipts"]),3)
        self.assertGreater(result["shell_receipts"][-1]["edits"],result["shell_receipts"][0]["edits"])

    def test_exact_restart_word_carries_and_dyadic_transport(self):
        B=256;M=3;m=4
        P,delta,_,ev=RP.literal_lane_ports(2*B+1,3,27)
        used=0
        for n in range(B,2*B-M):
            if any(ev[v] or self.R[v][4] for v in range(n+1,n+M)):
                continue
            x,z,u,v,W,dx,dz=CN.restart_word(P,self.R,n,M,m)
            self.assertEqual(x,F(u,W)+dx)
            self.assertEqual(z,F(v,W)+dz)
            for j in range(M):
                self.assertEqual(RP.frac(16**j*x),RP.frac(P[n+j]))
                force=sum((16**(j-i)*DC.r(n+i) for i in range(1,j+1)),F(0))
                theta=self.R[n][1];H=self.R[n][0]
                self.assertEqual(RP.frac(16**j*(z-x+theta/H)+force),
                                 RP.frac(self.U[n+j]-P[n+j]))
                self.assertLessEqual(abs(16**j*(dz-dx)),F(16**j,W))
            used+=1
        self.assertGreater(used,0)

    def test_exact_conditional_pair_formula_with_uneven_cells(self):
        # Independent rational bilinear oracle; no complex rounding.
        a=[F(1),F(9,2),F(-3),F(4),F(2),F(7)]
        v=[F(2),F(-1,3),F(11),F(6),F(-2),F(8)]
        groups=[[0,2,4],[1,3],[5]];n=len(a)
        within=F(0);pairs=F(0);between=F(0)
        for C in groups:
            ma=sum(a[t] for t in C)/len(C);mv=sum(v[t] for t in C)/len(C)
            within+=sum((a[t]-ma)*(v[t]-mv) for t in C)/n
            pairs+=sum((a[t]-a[s])*(v[t]-v[s]) for t in C for s in C)/(2*n*len(C))
            between+=F(len(C),n)*ma*mv
        self.assertEqual(within,pairs)
        self.assertEqual(within+between,sum(x*y for x,y in zip(a,v))/n)

    def test_local_conditional_energy_and_adaptive_rank_bound(self):
        B=144;M=6;w,_,_=RP.fleet(M)
        P,_,_,_=RP.literal_lane_ports(2*B+M,5,25)
        for s,t in ((B,B+47),(B+47,2*B)):
            L=t-s
            A=[[CP.char(P[i+j]) for i in range(s,t)] for j in range(M)]
            Fv=[[CP.char(self.U[i+j]-P[i+j]) for i in range(s,t)] for j in range(M)]
            gram=max(abs(RP.inner(A[i],A[j])) for i in range(M) for j in range(i+1,M))
            cap=float(max(w))*(1+(M-1)*gram)
            mask=[i%11!=0 for i in range(L)]
            U,V,Ur=CN.state_columns(A,Fv,w,[1]*L,mask)
            groups=CN.partition_rows([i//3 for i in range(L)],mask,3)
            QUr=CN.mean_cell_projection(Ur,groups);QV=CN.mean_cell_projection(V,groups)
            self.assertLessEqual(CN.pair(QUr,QUr).real,len(groups)*cap+1e-10)
            self.assertLessEqual(abs(CN.pair(U,QV)),sqrt(len(groups)*cap)+1e-10)
            self.assertLess(abs(CN.pair(U,CN.subtract(V,QV))-CN.within_pairs(U,V,groups)),1e-10)
            self.assertLess(abs(CN.pair(U,V)-CN.pair(U,QV)-CN.within_pairs(U,V,groups)),1e-10)
            basis=RP.adaptive_basis(V,2)
            self.assertLessEqual(abs(RP.projected_pair(U,V,basis)),sqrt(len(basis)*cap)+1e-10)

    def test_coherent_lock_survives_between_cell_deletion(self):
        B=150;M=8;w,_,_=RP.fleet(M)
        P,_,_,_=RP.literal_lane_ports(2*B+M,5,25)
        A=[[CP.char(P[t+j]) for t in range(B,2*B)] for j in range(M)]
        U,V,_=CN.state_columns(A,[[a.conjugate() for a in col] for col in A],w,[1]*B,[True]*B)
        Q=CN.mean_cell_projection(V,[list(range(B))])
        remaining=CN.pair(U,CN.subtract(V,Q))
        self.assertAlmostEqual(remaining.imag,0,places=12)
        self.assertGreater(remaining.real,.15)
        self.assertLess(abs(remaining-CN.within_pairs(U,V,[list(range(B))])),1e-10)

    def test_joint_harmonic_alias_bound(self):
        diag=CN.joint_bank_probe()
        self.assertGreater(diag["pair_columns"],diag["distinct_frequencies"])
        self.assertEqual(diag["max_alias"],2)
        self.assertLessEqual(diag["projected_primary_energy"],diag["observed_gram_bound"]+1e-9)

    def test_empty_cells_charge_zero_not_nan(self):
        w,_,_=RP.fleet(2)
        A=[[1j,1j],[1j,1j]]
        U,V,Ur=CN.state_columns(A,A,w,[1,1],[False,False])
        self.assertEqual(CN.pair(U,V),0)
        self.assertEqual(CN.within_pairs(U,V,[]),0)
        self.assertEqual(CN.pair(U,CN.mean_cell_projection(V,[])),0)


if __name__=="__main__":
    unittest.main()
