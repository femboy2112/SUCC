import unittest
from fractions import Fraction as Q
from pathlib import Path
from math import floor
import sys

PATH=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_vacui_selectivi"
sys.path.insert(0,str(PATH))
import selective as S
# Explicit filename avoids collision with other Principia probe modules.
import importlib.util
_spec=importlib.util.spec_from_file_location("vacui_selectivi_probe",PATH/"probe.py")
P=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(P)

class TestSelectiveVacuum(unittest.TestCase):
    def test_modular_primitive(self):
        chart=S.shadow_chart()
        for row in chart:
            a=row["a"]
            for t in (Q(0),Q(1,17),Q(1,2),Q(16,17)):
                self.assertEqual(S.B**2*S.V.C.kernel((a+t)/S.B),
                     row["integration_constant"]+row["slope"]*(t-Q(1,2)))
            x=Q(a,S.B);h=Q(1,10000)
            self.assertEqual((S.V.C.kernel(x+h)-S.V.C.kernel(x))/h, row["slope"]/S.B)
        self.assertEqual(sum(r["integration_constant"] for r in chart),0)
    def test_cyclic_and_phase_divergence(self):
        for xs in ([Q(0),Q(1,16),Q(1,4),Q(1,2),Q(11,13)],
                   [Q(1,31)]*13, [Q(i,16) for i in range(16)], []):
            d=S.occupancy_divergence(xs)
            self.assertEqual(d["variance"]+d["mixed"],
                             sum((S.B**2*S.V.C.kernel(x) for x in xs),Q()))
    def test_crt_fold_signed_windings(self):
        for n in range(-100,101,7):
            for d in (1,16,21,48,256*17,4096*15):
                x=Q(n,d);m=S.V.S.C.crt_fraction(x.numerator,x.denominator)
                z=S.crt_fold(m)
                self.assertEqual(x,z["combined_integer_deck"]+Q(z["a"]+z["t"],16))
    def test_binary_digit_and_source_lanes(self):
        for j in range(1,35):
            d=min(j,5)
            for k in (1,3):
                v=S.native_digit(j,d,k)
                self.assertEqual(v["address"]%16,3 if j%2 else 15)
                self.assertTrue(all(sum(a["force"] for a in lanes)==g for lanes,g in zip(v["signed_lanes"],v["forces"])))
    def test_gamma_period(self):
        for j in (0,1,13,29):
            for d in (1,2,4):
                z=S.gamma_period(j,d,3)
                self.assertNotEqual(z["g"],z["g_shift"])
    def test_actual_odd_twist_and_endpoint(self):
        for s,k,j in ((0,1,1),(0,1,14),(17,2,17),(49,3,11)):
            r=S.row_transport(s,k,j)
            self.assertEqual(r["rows"][-1]["raw"],0)
            self.assertEqual(r["rows"][-1]["w"],-Q(1,2))
            self.assertTrue(all(x["phase_wrap"] in (0,1) for x in r["rows"][:-1]))
    def test_exact_lag_and_tail(self):
        for r in (S.row_transport(0,1,12),S.row_transport(17,3,9)):
            for R in (0,1,4,20):
                v=S.lag_integral(r,R)
                self.assertEqual(sum(x["signed"] for x in v),
                                 sum(S.B**2*S.V.C.kernel(x["raw"]) for x in r["rows"][:-1]))
            # Nonzero endpoint remainder cannot be erased even with full history.
            self.assertNotEqual(S.lag_integral(r,20)[-1]["tail"],0)
    def test_ladder_both_cut_regimes(self):
        steps=[S.ladder_step(0,1,j) for j in range(1,19)]
        self.assertEqual({r["step"] for r in steps},{0,1})
        self.assertTrue(any(r["step"] and r["binary_lifts"] for r in steps))
        self.assertTrue(any(not r["step"] and r["binary_lifts"] for r in steps))
    def test_odd_only_mutation(self):
        x=S.odd_mutation_control(0,1,13)
        self.assertNotEqual(x["signed_change"],0)
        self.assertTrue(any(p["native_branch"]!=p["mutant_branch"] for p in x["pairs"]))
        self.assertTrue(any(p["odd_native"]!=p["odd_mutant"] for p in x["pairs"]))
    def test_complete_signed_window(self):
        for c in ((0,1,1,0),(0,14,1,0),(0,14,1,3),(27,11,2,8)):
            a=S.selective_window(*c)
            self.assertEqual(a["reconstructed_energy"],a["diagonal"]+a["local_signed"]+a["tail"])
            self.assertEqual(a["source_selected_range"],S.V.boundary_energy(*c[:3])["selected_range"])
            self.assertLessEqual(abs(a["tail"]),a["long_tail_cap"]+a["short_tail_cap"])
    def test_virtual_fiber_not_selected(self):
        for t in (Q(0),Q(7,11)):
            u=S.occupancy_divergence([(a+t)/S.B for a in range(S.B)])
            self.assertEqual((u["variance"],u["mixed"]),(0,0))
        v=S.occupancy_divergence([Q(0)]*16)
        self.assertGreater(v["variance"]+v["mixed"],0)
    def test_receipt_replay(self):
        import json, gzip
        self.assertEqual(P.run(),json.loads(gzip.decompress((PATH/"receipt.json.gz").read_bytes())))

if __name__=="__main__":unittest.main()
