from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import json
import sys
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_synchroniae_arithmeticae"
spec=importlib.util.spec_from_file_location("synchrony",P/"synchrony.py")
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)

class Synchroniae(unittest.TestCase):
    def test_signed_native_clock_and_gamma_mass(self):
        for n,k,g in ((0,1,1),(9,5,2),(27,11,3)):
            for h in (Q(1),Q(-7,16),Q()):
                r=S.phase_block(n,k,g,h,n+k+g+5)
                self.assertEqual(r["accrued_phase_increment"],-r["q"]*r["gamma_mass"])
                self.assertEqual(r["accrued_phase_increment"]+r["future_phase_increment"],0)
                self.assertEqual(r["gamma_mass"],-r["signed_block"])
                self.assertEqual(r["lag_future_coefficients"][1],16**g*r["lag_future_coefficients"][0])
                self.assertEqual([v["weight"] for v in r["lane_residuals"]],[4,-2,-1,-1])

    def test_all_marked_mellin_exchange_moments(self):
        for n,k,g,q in ((0,1,1,Q(1,16)),(14,7,4,Q(-5,16)),(61,16,3,Q(3,16**3))):
            for p in range(5):
                r=S.mellin_exchange(n,k,g,q,p)
                self.assertEqual(r["source_moment"],S.P.weighted_mellin(n,k,g,p))
                self.assertEqual(r["SUCC"]+r["FUCC"],0)
                for row in r["lanes"]:
                    self.assertEqual(row["SUCC"]+row["FUCC"],0)
                    self.assertGreater(row["source_moment"]*row["weight"],0)
                if p==0:self.assertEqual(r["source_moment"],-S.I.block(n,k,g)["signed"])

    def test_shared_unknown_is_not_set_to_zero(self):
        r=S.phase_block(7,3,4,Q(-5,16),20)
        for t in (0,r["shared_unknown"][1]/3,r["shared_unknown"][1]):
            a,b=[u+v*t for u,v in zip(r["complete_lag_centers"],r["lag_future_coefficients"])]
            self.assertEqual(r["h"]*a,r["q"]*b)
            self.assertEqual(r["h"]*a,r["completed_phase"]+r["phase_unknown_coefficient"]*t)
        self.assertNotEqual(r["phase_unknown_coefficient"],0)

    def test_block_composition_and_deck_mutation(self):
        a=S.phase_block(5,4,2,Q(7,16),20)
        b=S.phase_block(7,4,3,a["q"],20)
        c=S.phase_block(5,4,5,a["h"],20)
        for key in ("accrued_phase_increment","future_phase_increment"):
            self.assertEqual(a[key]+b[key],c[key])
        self.assertEqual(a["completed_phase"],c["completed_phase"])
        self.assertNotEqual((c["q"]*(c["raw_lags"][1]%1-c["raw_lags"][1]))%1,0)

    def test_gamma_rate_normalization_and_memory(self):
        for n,k,g in ((0,1,1),(18,4,3),(201,7,5),(1001,101,4)):
            r=S.gamma_calibration(n,k,g)
            self.assertGreater(r["Z"],0)
            self.assertLessEqual(r["TV_cap"],r["universal_TV_cap"])
            self.assertGreater(r["TV_cap"],0)
            self.assertTrue(all(0<v<1 for _,v in r["integer_moment_ratios"]))
        self.assertLess(S.gamma_calibration(1001,4,3)["TV_cap"],S.gamma_calibration(18,4,3)["TV_cap"])

    def test_gamma_exact_signature_scale_discriminator(self):
        # Full normalized exponent signatures, not fitted Gamma samples.
        seen={}
        for n in (0,1,7,13):
            for k in (1,2,3,5):
                for g in (1,2,3,4):
                    for scale in (Q(1,16),Q(1),Q(8*n+1)):
                        key=tuple(S.gamma_signature(n,k,g,scale))
                        self.assertEqual(seen.setdefault(key,(n,k,g,scale)),(n,k,g,scale))
                        self.assertEqual(key[1][0]-key[0][0],3/scale)

    def test_kinetics_gamma_cotransport(self):
        n,k=3,4
        v={(1,0):(Q(1,7),Q(2,9)),(-5,7):(Q(2,5),Q(1,3)),(3,-1):(Q(4,7),Q(-1,6))}
        a=S.shift_bank(v,n,k,2)
        b=S.shift_bank(a,n+2,k,3)
        c=S.shift_bank(v,n,k,5)
        self.assertEqual(b,c)
        self.assertEqual(S.energy(b,n+5,k),S.energy(v,n,k))
        result=S.bank_receipt(v,n,k,5,22)
        self.assertEqual(result["readout_energy"]+result["memory_energy"],S.energy(v,n,k))
        self.assertGreater(result["memory_energy"],0)
        # Independent source rotation cocycle in turns.
        p=S.phase_twists(v,n,k,2,22);q=S.phase_twists(a,n+2,k,3,22);r=S.phase_twists(v,n,k,5,22)
        for u,d in v:self.assertEqual(p[u,d]+q[u,d-2],r[u,d])
        with self.assertRaises(ValueError):S.energy({(16,0):(Q(1),Q())},n,k)

    def test_atom_tick_equivalence_not_metric_equivalence(self):
        for h,D,L in ((1,7,16),(-3,13,8),(5,29,16),(7,5,3)):
            r=S.atom_pair(h,D,L)
            self.assertEqual(r["a"]["observed_turn"],r["b"]["observed_turn"])
            self.assertEqual(r["a"]["order"],r["b"]["order"])
            self.assertEqual(r["a"]["observed_turn"],r["aliased_atom"]["observed_turn"])
            self.assertNotEqual(r["a"]["winding"],r["aliased_atom"]["winding"])
            self.assertEqual(r["same_angle_kinetic_multiplier"]*r["same_angle_inverse_green_multiplier"],1)

    def test_aphex_fixed_lag_boundary(self):
        for start,N,k,J in ((0,1,2,5),(4,9,2,20),(9,17,3,34)):
            r=S.lag_chart(start,N,k,J)
            self.assertLessEqual(abs(r["aphex_transverse"]-Q(255,256)*r["global_green"]),r["boundary_cap"])
            for z in (0,r["shared_unknown"][1]/2,r["shared_unknown"][1]):
                # Re-evaluate some compatible completions: intervals must cover.
                a=r["source_partial"]+z
                x=[(16**k-1)*16**(start+i)*a for i in range(N)]
                lo,hi=r["aphex_interval"]
                self.assertLessEqual(lo,S.aphex(x));self.assertLessEqual(S.aphex(x),hi)

    def test_countermodels(self):
        self.assertEqual(S.aphex([Q(0)]*16),Q(255,1536))
        self.assertEqual(S.aphex([Q(i,16) for i in range(16)]),0)
        self.assertEqual(S.aphex([Q(i) for i in range(16)]),S.N.cap(16))
        for n in range(1,12):
            self.assertLess(-S.D.lifted_orbit(n),0)
            self.assertEqual(-S.D.lifted_orbit(n),-16*S.D.lifted_orbit(n-1)-S.D.forcing(n))

    def test_full_receipt_replay(self):
        sys.path.insert(0,str(P))
        try:
            spec=importlib.util.spec_from_file_location("syn_probe",P/"probe.py")
            m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
            self.assertEqual(m.run(),json.loads((P/"receipt.json").read_text()))
        finally:
            sys.path.pop(0)

if __name__=="__main__":unittest.main()
