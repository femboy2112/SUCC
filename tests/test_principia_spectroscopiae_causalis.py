from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import json
import sys
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_spectroscopiae_causalis"
sp=importlib.util.spec_from_file_location("spectroscopy",P/"spectroscopy.py")
C=importlib.util.module_from_spec(sp);sp.loader.exec_module(C)

class Spectroscopiae(unittest.TestCase):
    def test_mass_inverse(self):
        for J in (1,7,19,37):
            r=C.reconstruct(J)
            self.assertEqual((r["A"],r["unknown"][1]),C.aperture(J))
            self.assertEqual([x["weight"] for x in r["marked"]],[4,-2,-1,-1])
            for n in range(J):self.assertEqual(r["forces"][n],C.S.D.forcing(n+1))

    def test_gamma_tail_sign_and_common_completion(self):
        for n,k in ((0,1),(9,4),(31,11)):
            g=C.lag_tail(n,k,7)
            a,b=g["tail_box"];self.assertLess(a,b);self.assertLess(b,0)
            u=C.S.D.lifted_orbit(n+k)-C.S.D.lifted_orbit(n)
            A,eps=C.aperture(n+k+19)
            q=(16**k-1)*16**n
            self.assertLessEqual(max(a,q*A-u),min(b,q*(A+eps)-u))
            self.assertEqual(sum(x["tail_center"] for x in g["lanes"]),g["tail_center"])

    def test_winding_primitive_independent(self):
        for q,a,w in ((7,Q(-2,3),Q(1,2)),(16,Q(1,71),Q(1,4)),(3,Q(3,16),Q(1,100)),(1,Q(),Q(1,16))):
            r=C.pair_average(q,a,w)
            self.assertEqual(r["average"],C.integral_independent(q,a,w))
        self.assertEqual(C.pair_average(7,Q(1,113),Q(3,7))["average"],0)

    def test_certified_selected_range_sweep(self):
        r=C.native_winding(15,3,9,2)["chart"]
        self.assertTrue(r["exact_range"])
        lo,hi=r["selected_range"]
        for f in (Q(),Q(1,7),Q(3,4),Q(1)):
            a=r["a"]+r["width"]*f
            v=C.S.aphex([r["m"]*16**(r["start"]+i)*a for i in range(r["N"])])
            self.assertLessEqual(lo,v);self.assertLessEqual(v,hi)
        self.assertEqual(r["mean"]+r["near_defect"]+r["far_defect"],r["centered_selected"])

    def test_winding_far_aperture_does_not_certify_selected_point(self):
        r=C.native_winding(7,15,8,2,limit=1)["chart"]
        self.assertFalse(r["exact_range"])
        self.assertLessEqual(r["mean"],r["mean_cap"])
        self.assertTrue(any(x["winding"]>1 for x in r["pairs"]))
        x=C.winding_chart(Q(),Q(1,16),0,8,1,limit=1)
        self.assertEqual(x["centered_selected"],C.K0)
        self.assertEqual(x["selected_range"][1],C.K0)

    def test_return_torsion(self):
        for k in (1,2,3,6):
            t=C.topology(k)
            self.assertEqual(t["H1_free_rank"],1)
            self.assertEqual(t["H1_torsion"],16**k-1)
            self.assertEqual(16*t["radix_inverse_mod_m"]%t["m"],1)
        a=C.torsion_energy([Q(0),Q(1,17),Q(5,19)],1)
        self.assertEqual(a["green"],a["retained"]+a["complement"])

    def test_staircase_and_pair_critical_addresses(self):
        for k in (1,3,5):
            m=16**k-1
            hold=None
            for j in range(1,45):
                q=m*16**j;c=C.critical(q)
                if hold is not None:self.assertIn(c-hold,(0,1))
                hold=c
                for i in (0,j-1):
                    x=C.critical(q-m*16**i)
                    self.assertIn(c-x,(0,1))
                self.assertLessEqual(16**c*(8*c+1)**2,q)
                self.assertLess(q,16**(c+1)*(8*c+14)**2)

    def test_selected_diagonal_and_clipped_boundary(self):
        for s,N,k,W in ((0,7,1,0),(0,13,1,3),(5,8,3,4),(22,9,2,2)):
            r=C.diagonal_band(s,N,k,W)
            self.assertEqual(r["diagonal_flux"],r["raw_band_flux"]+r["clipped_initial_boundary"])
            lo,hi=r["selected_flux_range"];a,b=r["selected_center_range"]
            self.assertLessEqual(max(lo,a),min(hi,b))
            self.assertEqual(r["offband_cap"],(C.CP/C.L+C.L)/16**W)
        v=C.locked_diagonal(0,12,2,3)
        self.assertLessEqual(abs(C.K0-C.K0/12-v["diagonal_flux"]),v["offband_cap"])

    def test_quantitative_topological_lift(self):
        for k,h in ((1,1),(2,-3),(1,16),(3,-256)):
            a,_=C.aperture(27);z=[16**i*a for i in range(20)]
            t=C.S.aphex([(16**k-1)*x for x in z])
            b=C.lift_bound(t,20,k,h,2)
            self.assertTrue(all(x["primitive_lag_harmonic"]%16 for x in b["rows"]))
            self.assertLessEqual(C.fourier_abs_square_box(z,h)[1],b["character_bound"]**2)
        self.assertEqual(C.lift_bound(C.K0,100,1,1,3)["character_bound"],1)

    def test_raw_aphex_payment(self):
        for s,N,k,J in ((0,8,1,14),(13,10,3,29),(51,7,5,66)):
            r=C.raw_transfer(s,N,k,J,6)
            a,b=r["actual_energy_range"];self.assertLessEqual(a,b)
            self.assertLessEqual(abs(r["raw_energy"]-r["center_energy"]),
                                 min(r["gamma_transport_bound"],r["telescoping_bound"])+r["center_error"])

    def test_finite_mass_mutation_control(self):
        for J in (1,3,5,7):
            r=C.polynomial_control(J)
            self.assertGreater(r["orthogonal_norm"],0);self.assertGreater(r["completion_variation_abs_lower"],0)
            self.assertEqual(r["coefficients"][-1],1)
            for n in range(J):
                self.assertEqual(sum(v*C.S.D.forcing(n+i+1) for i,v in enumerate(r["coefficients"])),0)

    def test_full_receipt_replay(self):
        sys.path.insert(0,str(P))
        try:
            spec=importlib.util.spec_from_file_location("spectro_probe",P/"probe.py")
            m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
            self.assertEqual(m.run(),json.loads((P/"receipt.json").read_text()))
        finally:sys.path.pop(0)

if __name__=="__main__":unittest.main()
