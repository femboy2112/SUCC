"""Exact numerator, full-resolution lift, and quadratic-ridge controls."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec=importlib.util.spec_from_file_location("numeratorum_probe",P/"numeratorum_probe.py")
RN=importlib.util.module_from_spec(spec);spec.loader.exec_module(RN)
RP=RN.RP;CP=RN.CP;DC=RN.DC;AP=RN.AP


class TestResolutionisNumeratorum(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.U=CP.rational_history(540);cls.R=RP.raw_cofactor(cls.U)

    def test_crt_signed_winding(self):
        for r in (F(-101,315),F(1031,729),F(4),F(-9,25),F(0)):
            w,parts=RN.crt_numerator(r)
            self.assertEqual(w.denominator,1)
            self.assertEqual(w+sum((v for p,d,v in parts),F(0)),r)
            for p,d,v in parts:
                self.assertEqual(d%p,0)
                self.assertEqual(d%v.denominator,0)

    def test_crt_literal_lanes(self):
        for n in range(1,161):
            w,parts=RN.crt_numerator(DC.r(n))
            for p,d,v in parts:
                self.assertEqual(RP.frac(v),RP.frac(sum((RP.lane_primary(8*n-o,k,p) for o,k in DC.POLES),F(0))))

    def test_code_all_small_denominators(self):
        for Q in range(2,123):
            for a in range(1,Q):
                if gcd(a,Q)!=1: continue
                j,A,H,v=RN.code_witness(F(a,Q),12345)
                self.assertGreaterEqual(RN.dist(v),F(1,32))
                self.assertEqual(H-A,16**j)
                self.assertEqual(v,RP.frac((H-A)*F(a,Q)))

    def test_code_minimal_actual_numerator_step(self):
        for n in (17,69,127,255):
            Q=DC.r(n).denominator
            for a in (1,-1,Q-1):
                j,A,H,v=RN.code_witness(F(a,Q),n**4)
                self.assertGreaterEqual(RN.dist(v),F(1,32))
                self.assertLessEqual(j,RN.CN.ceil_log_b(Q)+1)

    def test_reference_alias_cannot_hide_edit(self):
        j,A,H,v=RN.code_witness(F(1,243),243)
        self.assertEqual(RP.frac(F(A,243)),0)
        self.assertGreaterEqual(RN.dist(v),F(1,32))

    def test_integer_edit_requires_winding(self):
        for x in (0,1,-5):
            with self.assertRaises(ValueError): RN.code_witness(F(x),99)

    def test_adjacent_comparator_native_through_births(self):
        for n in range(1,200):
            delta,ph=RN.comparator(self.U,self.R,self.U,n,[-11,1,65536])
            self.assertEqual(delta,0);self.assertEqual(ph,[0,0,0])

    def test_denominator_faithful_shadow_detected(self):
        x=RN.code_shadow_probe()
        self.assertGreater(x["actual_edits"],0)
        self.assertEqual(x["actual_edits"],x["detected_nonintegral_edits"])
        self.assertGreaterEqual(F(x["min_witness_distance"]),F(1,32))

    def test_full_lift_signed_through_structural_events(self):
        for B,h in ((128,-3),(256,1),(256,15)):
            d,q=RN.full_lift(B,h);self.assertEqual(q,h*16**d)
            self.assertTrue(B**4<=abs(q)<16*B**4)
            rows=[AP.chart(self.U,self.R,t,1,h,d,540) for t in range(B,2*B)]
            self.assertTrue(any(self.R[r[0]][4] for r in rows))
            self.assertTrue(all(r[6]>0 for r in rows))

    def test_force_derivative_leading_constants(self):
        x=4096
        for k in range(6):
            v,debt=RN.S_derivative(x,k)
            from math import factorial
            lead=F((-1)**k*factorial(k+1),4*x**(k+2))
            self.assertLess(abs(v-lead)+debt,abs(lead)/100)

    def test_joint_prime_diff_actual_conductors(self):
        r=RN.prime_difference_probe()
        for p in (3,5):
            old=r["primary_conductors"][str(p)]["before"]
            new=r["primary_conductors"][str(p)]["after_all_differences"]
            self.assertEqual(old%new,0);self.assertLess(new,old)
        self.assertEqual(r["real_leaf_curvature_sign"],-1)

    def test_difference_orientation(self):
        self.assertEqual(RN.finite_diff(lambda n:F(n**3),2,(3,5,7)),630)
        self.assertEqual(RN.finite_diff(lambda n:F(n**2),2,(3,5,7)),0)

    def test_quadratic_lock_survives_ridge(self):
        D=[CP.char(F(3*j*j+2*j,31)) for j in range(16)]
        v=[x.conjugate() for x in D]
        hit=RN.ridge_projector(v,D,8,0)
        self.assertLess(AP.rms([x-y for x,y in zip(v,hit)]),1e-10)
        self.assertAlmostEqual(AP.rms(hit),1)

    def test_ridge_excludes_opposite_local_frequency(self):
        D=[CP.char(F(j*j,31)) for j in range(16)]
        v=[x.conjugate()*CP.char(F(j,8)) for j,x in enumerate(D)]
        self.assertLess(AP.rms(RN.ridge_projector(v,D,8,0)),1e-10)

    def test_finite_joint_ridge_covariance_and_rank(self):
        for B,bank in ((128,(3,)),(256,(3,5))):
            r=RN.finite_ridge_probe(B,4,0,4,bank)
            self.assertAlmostEqual(r["matched_real"],r["centered_real"]+r["factored_real"])
            self.assertLessEqual(r["outside_abs"],r["outside_bound"]+1e-10)
            self.assertLessEqual(r["rank_deleted_abs"],r["rank_bound"]+1e-10)
            self.assertEqual(r["ridge_rank"],B//4)


if __name__=="__main__": unittest.main()
