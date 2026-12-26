"""Marked contextual attention, exact lifted cofactor and finite band controls."""
from fractions import Fraction as F
from math import factorial,gcd
from pathlib import Path
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec=importlib.util.spec_from_file_location("permutativae_probe",P/"permutativae_probe.py")
AP=importlib.util.module_from_spec(spec);spec.loader.exec_module(AP)
CN=AP.CN;RP=AP.RP;CP=AP.CP;DC=AP.DC
MarkedEdge=AP.MarkedEdge;MarkedAttention=AP.MarkedAttention


class TestAttentionisPermutativae(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.U=CP.rational_history(600);cls.R=RP.raw_cofactor(cls.U)

    def test_marked_joint_exact_reciprocity_and_laplacian(self):
        receipt=AP.general_probe()
        self.assertEqual(receipt["marks"],5)
        self.assertEqual(receipt["positive_support"],4)
        self.assertGreater(F(receipt["conditional_loss"]),0)

    def test_edge_mass_stationary_and_symmetric(self):
        C=MarkedAttention([MarkedEdge(1,"a",7,F(1,6)),MarkedEdge(2,"a",8,F(1,3)),
                          MarkedEdge(3,"b",7,F(1,2)),MarkedEdge(4,"b",9,F(0))])
        W=C.roundtrip_edge_mass()
        for y in (7,8):
            self.assertEqual(sum(W[y,z] for z in (7,8)),C.mu_y[y])
            for z in (7,8):
                self.assertEqual(W[y,z],W[z,y])
        self.assertEqual(C.return_attention({7:F(1),8:F(1)}),{7:F(1),8:F(1)})
        self.assertNotIn(9,C.return_attention({7:F(1),8:F(1)}))

    def test_same_legal_relation_different_mass_and_no_cartesian_support(self):
        a=MarkedAttention([MarkedEdge(0,0,0,F(1,2)),MarkedEdge(1,1,1,F(1,2))])
        b=MarkedAttention([MarkedEdge(0,0,0,F(1,4)),MarkedEdge(1,1,1,F(3,4))])
        self.assertEqual(set(a.joint),set(b.joint))
        self.assertNotEqual(a.mu_x,b.mu_x)
        self.assertNotIn((0,1),a.joint)
        self.assertEqual(a.mu_x[0]*a.mu_y[1],F(1,4))
        x={0:F(1),1:F(-1)}
        self.assertEqual(a.conditional_loss(x),0)
        self.assertEqual(a.return_attention(x),x)

    def test_reject_invalid_marks_and_mass(self):
        with self.assertRaises(ValueError):
            MarkedAttention([MarkedEdge(0,"x","a",F(1,3))])
        with self.assertRaises(ValueError):
            MarkedAttention([MarkedEdge(0,"x","a",F(2)),MarkedEdge(1,"x","b",F(-1))])
        with self.assertRaises(ValueError):
            MarkedAttention([MarkedEdge(0,"x","a",F(1,2)),MarkedEdge(0,"x","b",F(1,2))])

    def test_actual_path_joint_not_composed_markov_model(self):
        # X=Z even though both are invisible under Y=constant.
        XY=MarkedAttention([MarkedEdge(0,0,"blind",F(1,2)),MarkedEdge(1,1,"blind",F(1,2))])
        YZ=MarkedAttention([MarkedEdge(0,"blind",0,F(1,2)),MarkedEdge(1,"blind",1,F(1,2))])
        XZ=MarkedAttention([MarkedEdge(0,0,0,F(1,2)),MarkedEdge(1,1,1,F(1,2))])
        z={0:F(1),1:F(-1)}
        self.assertEqual(XY.pullback(YZ.pullback(z)),{0:F(0),1:F(0)})
        self.assertEqual(XZ.pullback(z),z)

    def test_row_softmax_without_stationarity_is_not_dirichlet(self):
        # Q=[[1,0],[1,0]], uniform row mass, not reversible.
        v=[F(0),F(1)];W=[[F(1),F(0)],[F(1),F(0)]]
        direct=sum(v[i]*(v[i]-sum(W[i][j]*v[j] for j in range(2))) for i in range(2))/2
        paired=sum(W[i][j]*(v[i]-v[j])**2 for i in range(2) for j in range(2))/4
        self.assertEqual(direct,F(1,2));self.assertEqual(paired,F(1,4))

    def test_permutation_birth_fourier_turns_exact(self):
        for H,lam in ((1,3),(15,1),(15,3),(21,5)):
            for c in (-7,0,11):
                image=set()
                for k in range(H):
                    y=AP.affine_inject(k,16,H,H*lam,c)
                    image.add(y)
                    self.assertEqual(AP.affine_inverse(y,16,H,H*lam,c),k)
                    for h in (-5,0,1,16):
                        a,v=AP.affine_character_turn(k,16,H,H*lam,c,h)
                        self.assertEqual((a-v).denominator,1)
                self.assertEqual(image,{y for y in range(H*lam) if (y-c)%lam==0})
                if lam>1:
                    self.assertIsNone(AP.affine_inverse((next(iter(image))+1)%(H*lam),16,H,H*lam,c))

    def test_gamma_monotone_exact(self):
        for M in (2,4,7,12,20):
            w,tau,_=RP.fleet(M)
            self.assertTrue(all(w[j]>=w[j+1] for j in range(M-1)))
            self.assertEqual(sum(w),1)
            self.assertEqual(sum(w[j]-w[j+1] for j in range(M-1)),w[0]-w[-1])

    def test_native_cofactor_permutation_phase_includes_normalized_anchor(self):
        for n in range(1,300):
            H,theta,_,_,_,c=self.R[n];Hp,tp,_,_,_,_=self.R[n-1]
            self.assertEqual(F(c,H),DC.r(n)+16*tp/Hp-theta/H)
            if not self.R[n][4]:
                self.assertEqual(H,Hp)
                self.assertEqual((16*self.R[n-1][2]+c)%H,self.R[n][2])

    def test_exact_analytic_lift_through_births_and_seams(self):
        for h in (-3,1,5):
            d=AP.finite_lift(256,h,"asymptotic")
            e=0
            for t in range(256,512):
                n,q,A,C,G,S,tail=AP.chart(self.U,self.R,t,1,h,d,600)
                self.assertEqual((A+C-G).denominator,1)
                self.assertEqual(q,h*16**d)
                self.assertGreater(tail,0)
                e+=self.R[n][4]
            self.assertGreater(e,0)

    def test_dropping_analytic_tail_at_high_lift_changes_phase(self):
        n,q,A,C,G,S,tail=AP.chart(self.U,self.R,256,1,1,6,600)
        T=AP.completed_finite(self.U,n,600)-self.U[n]
        self.assertNotEqual((A-q*T+C-G).denominator,1)
        # At the original target the tail is much smaller than at the high lift.
        self.assertGreater(abs(q*T),F(1,1000))

    def test_nested_prime_recombination_keeps_anchor_at_high_harmonic(self):
        N=520;d=4;h=5;q=h*16**d
        for p,D in ((3,27),(5,25)):
            P,_,_,_=RP.literal_lane_ports(N,p,D)
            self.assertEqual(CP.vp(abs(q*16),p),CP.vp(abs(h),p))
            for t in (141,166,242,511):
                n,_,A,co,G,_,_=AP.chart(self.U,self.R,t,1,h,d,600)
                H,theta,k,_,_,_=self.R[n-1]
                merged=q*16*(P[n-1]+self.U[n-1]-P[n-1])-F(q*16)*theta/H
                self.assertEqual((merged-co).denominator,1)
                self.assertLessEqual(abs(F(q*16)*theta/H),F(abs(q*16),H))

    def test_signed_force_derivative_constants_rational_fixture(self):
        # Finite S partial sum; this checks algebra of the leading constants,
        # not an infinite tail proof. At x=10000 omitted geometric weights tiny.
        x=10000;weights=DC.POLES
        for k,lead in ((0,F(1,4)),(1,F(-1,2)),(2,F(3,2)),(3,F(-6))):
            val=sum((F((-1)**k*factorial(k)*8**k*w,16**j*(8*(x+j)-off)**(k+1))
                     for j in range(20) for off,w in weights),F(0))*x**(k+2)
            self.assertLess(abs(val-lead),F(1,100))
            self.assertEqual(val>0,lead>0)

    def test_finite_matched_band_bilinear_sign_and_control(self):
        d=AP.finite_band_probe(128,2,3)
        self.assertLessEqual(d["outside_abs"],d["outside_bound"]+1e-10)
        self.assertGreater(d["coherent_matched_real"],.75)
        self.assertGreaterEqual(d["true_plateau_rows"],0)
        if d["true_plateau_rows"]==0:
            self.assertEqual(d["plateau_gamma_symbol_mean_on_original_shell"],0)
        positive=AP.finite_band_probe(256,2,5)
        self.assertGreater(positive["true_plateau_rows"],0)
        self.assertGreater(d["matched_bins"],0)
        self.assertLess(d["matched_bins"],128)

    def test_local_frequency_ridge_weighted_mass(self):
        receipt=AP.local_ridge_probe()
        self.assertLessEqual(receipt["outside_abs"],receipt["outside_bound"]+1e-10)
        self.assertLess(receipt["matched_bins_total"],receipt["B"])
        self.assertGreater(receipt["coherent_matched_real"],.75)

    def test_complete_opposite_bin_convolution(self):
        B=32
        # Exact support by chosen discrete bin; bilinear opposite sign.
        a=[CP.char(F(-3*t,B)) for t in range(B)]
        f=[CP.char(F(3*t,B)) for t in range(B)]
        self.assertAlmostEqual(AP.mean([x*y for x,y in zip(a,f)]).real,1,places=12)
        self.assertLess(AP.rms([x-y for x,y in zip(f,AP.project(f,{3}))]),1e-12)
        self.assertLess(AP.rms(AP.project(f,{(-3)%B})),1e-12)

    def test_denominator_lattice_precision_and_minimal_shift(self):
        n=next(n for n in range(128,256) if not self.R[n][4])
        den=DC.r(n).denominator
        self.assertEqual(CN.edit_spacing(n,self.R),F(1,den))
        a=den//2
        self.assertLess(abs(F(a,den)-F(1,2)),F(1,den))
        self.assertGreater(abs(CP.char(F(a,den))-1),1.99)

    def test_shadow_chart_differs_only_literal_force_and_tail_in_A(self):
        edits,locks,_=CN.build_shadow(256,self.U,self.R)
        mut,_=CN.verify_edit_tape(self.U,self.R,edits)
        self.assertTrue(edits)
        N=600;q=16**5
        for n in (min(edits),min(edits)+1,min(edits)+17):
            Hp,tp,_,_,_,_=self.R[n-1]
            T=AP.completed_finite(self.U,n,N)-self.U[n]
            T2=AP.completed_finite(mut,n,N)-mut[n]
            r2=DC.r(n)+edits.get(n,F(0))
            A=q*(DC.r(n)+T+16*tp/Hp)
            A2=q*(r2+T2+16*tp/Hp)
            delta=sum((v/AP.b**(s-n) for s,v in edits.items() if s>=n),F(0))
            self.assertEqual(A2-A,q*delta)
            self.assertEqual(RP.frac(self.R[n][0]*mut[n]),self.R[n][1])


if __name__=="__main__":
    unittest.main()
