import importlib.util
from fractions import Fraction as Q
from pathlib import Path
import unittest

path=Path(__file__).resolve().parents[1]/"research/2026-12-22/principia_susceptibilitatis/probe.py"
spec=importlib.util.spec_from_file_location("suscept",path)
v=importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


class SusceptibilityTests(unittest.TestCase):
    def test_paired_log_differential(self):
        for z in ((Q(0),Q(0)),(Q(1),Q(0)),(Q(1,3),Q(0)),
                  (Q(3,5),Q(1,7)),(Q(1),Q(1,10))):
            a=v.log_arm_derivative(z,1)
            b=v.log_arm_derivative(z,-1)
            self.assertEqual(v.scale(v.add(a,b),Q(1,8)),v.kernel(z))
        self.assertEqual(v.log_arm_derivative((Q(1),Q()),1),(Q(),Q(-2)))
        self.assertEqual(v.log_arm_derivative((Q(1),Q()),-1),(Q(),Q(2)))

    def test_literal_source_and_polynomial(self):
        U,_=v.front.native(12)
        for n in range(1,13):
            self.assertEqual(v.r_gauss(n,(Q(1),Q())),(v.front.force(n),Q()))
            self.assertEqual(v.U_gauss(n,(Q(1),Q())),(U[n],Q()))
            self.assertEqual(v.U_poly(n,(Q(1),Q())),(U[n],Q()))
        for z in ((Q(1,3),Q(2,7)),(Q(2),Q(1,5))):
            self.assertEqual(v.U_gauss(5,z),v.U_poly(5,z))

    def test_gaussian_binary_orientation_for_all_even_residues(self):
        for n in range(2,130,2):
            y=1 if n%4==0 else 5
            self.assertEqual(v.orient(v.mod_r(n,(0,y)))%16,(v.front.z(n)+1)%16)

    def test_two_adic_integrality(self):
        for n in (1,2,3,8):
            for a in range(8):
                for b in range(8):
                    u=v.r_gauss(n,(Q(a),Q(b)))
                    self.assertTrue(all(x.denominator%2 for x in u))
                    self.assertEqual(tuple(v.front.mod(x,16) for x in u),v.mod_r(n,(a,b)))

    def test_endpoint_crt_and_new_prime(self):
        for n in (2,4,8):
            z,p,s,D,eta=v.endpoint(n)
            self.assertGreater(p,8*n)
            self.assertEqual(v.front.mod(z[0],32),0)
            self.assertEqual(v.front.mod(z[1],32),1 if n%4==0 else 5)
            self.assertEqual(v.front.mod(z[0],D),1)
            self.assertEqual(v.front.mod(z[1],D),0)
            self.assertTrue(all(abs(a-b)<Q(1,n*n*4**n) for a,b in zip(z,(Q(1),eta/4**n))))

    def test_all_old_odd_lanes_and_new_depth(self):
        for n in (2,4,6,10):
            row=v.audit(n)
            self.assertEqual(row["carry_depth"],row["endpoint_depth"]*(8*n-2))
            self.assertEqual(row["binary_to"],(row["binary_from"]+1)%16)

    def test_orientation_mutation(self):
        n=2
        z,p,s,D,eta=v.endpoint(n)
        U=v.U_gauss(n,z)
        self.assertNotEqual(v.front.mod(U[0],16),(v.front.z(n)+1)%16)
        self.assertEqual(v.front.mod(v.orient(U),16),(v.front.z(n)+1)%16)

    def test_signed_history_profile(self):
        prev=None
        for n in (4,8,12):
            z,p,s,D,eta=v.endpoint(n)
            hist=[16**(n-j)*(v.orient(v.r_gauss(j,z))-v.front.force(j)) for j in range(1,n+1)]
            delta=v.orient(v.U_gauss(n,z))-v.front.native(n)[0][n]
            self.assertEqual(sum(hist),delta)
            err=sum(abs(a-Q(15,16**j)) for j,a in enumerate(hist,1))+Q(1,16**n)
            if prev is not None:self.assertLess(err,prev)
            prev=err
        self.assertLess(prev,Q(1,10000))

    def test_future_coalescence_asymptotic_not_exact(self):
        n=8
        z,p,s,D,eta=v.endpoint(n)
        U,_=v.front.native(n+1)
        delta0=v.orient(v.U_gauss(n,z))-U[n]
        delta1=v.orient(v.U_gauss(n+1,z))-U[n+1]
        self.assertLess(abs(delta0-1),Q(1,1000))
        self.assertLess(abs(delta1-16),Q(1,50))
        self.assertNotEqual(delta0,1)
        self.assertNotEqual(delta1,16)

    def test_earlier_binary_history_not_preserved(self):
        z,p,s,D,eta=v.endpoint(6)
        self.assertTrue(any(v.front.mod(v.orient(v.U_gauss(j,z)),16)!=v.front.z(j)
                            for j in range(1,6)))

    def test_authentic_recurrent_parity_obstruction(self):
        r=v.recurrent_parity_obstruction()
        self.assertEqual(r["unpaid_per_period"],170)
        self.assertEqual(r["max_exact_pairs"],83351)
        self.assertGreater(r["witness_even"],r["witness_odd"])
        self.assertEqual(r["coarse_signed"],[0]*17)
        self.assertEqual(len(r["signed_histogram"]),20)

    def test_native_finite_current_and_compensation(self):
        a=v.compensated_samples()
        self.assertEqual(a["forced_intra_fibre_moves"],170)
        self.assertEqual(a["exact_shell_matches"],83351)
        self.assertEqual(a["tested_pairs"],432)
        self.assertLessEqual(Q(a["max_old_plus_wave_defect"]),Q(a["mesh"])/2)

    def test_real_axis_cannot_flip_even_parity(self):
        for n in (2,4,6):
            for a in range(16):
                rr=v.mod_r(n,(a,0))
                self.assertEqual(v.orient(rr)%2,0)


if __name__=="__main__":
    unittest.main()
