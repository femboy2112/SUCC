import sys, unittest, importlib.util
from fractions import Fraction as F
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_impulsus_adelici"
sys.path.insert(0,str(P))
import impulse as I
sp=importlib.util.spec_from_file_location("impulse_probe",P/"probe.py")
probe=importlib.util.module_from_spec(sp);sp.loader.exec_module(probe)
sys.path.pop(0)

class Impulsus(unittest.TestCase):
    def test_impulse_kernel_exact_source(self):
        for b in (2,3,4,16,17):
            a=I.source_certificate(b)
            self.assertEqual(a["grid_energy"],0)
            self.assertEqual(sum(a["hamiltonian_masses"]),0)
            self.assertEqual(a["impulse_energy"],(1-F(1,b*b))/6)
        self.assertEqual(I.source_certificate()["impulse_energy"],F(85,512))
    def test_interval_oracle_and_orientation(self):
        x=[F(0),F(1,4),F(1,2),F(3,4)]
        a,sq=I.spectrum(x)
        self.assertEqual(sq[1],(F(1),F(1)))
        self.assertEqual(sq[3],(F(0),F(0)))
        b=I.fiber(x,[(-j)%1 for j in x],1)
        self.assertEqual(b["mean_energy"],(F(1),F(1)))
        self.assertEqual(b["tail"],(F(0),F(0)))
    def test_flat_chirp_control(self):
        c=I.controls()
        self.assertEqual(c["zero_kick_receipt"]["mean_energy"],(F(1),F(1)))
        self.assertGreater(c["chirp_aligned"]["tail_necessary"],F(1,2))
        self.assertLess(c["chirp_smooth"]["selected_cap"],F(1,3))
    def test_impulsive_angular_link(self):
        c=I.fejer_certificate([F(0)]*9+[F(1,64)],F(0),8)
        self.assertEqual(c["mass"],1)
        self.assertGreater(c["green_lower"],0)
        self.assertLessEqual(c["green_lower"],c["green_exact"])
    def test_exact_native_mixed_transport(self):
        b=I.DA.shell(160,1,2,80,2,-1)
        z=I.measure(b,b["blocks"][0],1,1,1)
        self.assertEqual(z["Q"],18)
        self.assertGreater(len(z["kicks"]),0)
        self.assertTrue(len(z["lost"])>0)
        self.assertTrue(I.overlaps(z["selected_mean"],z["direct_selected_mean"]))
        self.assertLess(z["alpha"],1)
        self.assertLessEqual(z["inverse_tail"],z["tail"][1])
    def test_native_complete_orbit_gauss_control(self):
        # Full extension is a diagnostic, not the actual finite chronological window.
        b=I.DA.shell(24,0,1,10,1,1)
        z=I.measure(b,b["blocks"][0],1,1,1)
        rail=next(x for x in z["surviving"] if x["p"]==83)
        p=rail["p"];d=rail["reduced_order"]
        self.assertEqual(d,41)
        c=int(p*rail["primary"][0])
        turns=[F(c*pow(16,18*j,p)%p,p) for j in range(d)]
        self.assertEqual(len(set(turns)),d)
        _,squares=I.spectrum(turns)
        self.assertLess(max(u for _,u in squares),F(1,20))
        self.assertLessEqual(max(l for l,_ in squares),F(p,d*d))
        # Independent direct angular sum for the positive-frequency sign.
        direct=I.divide(I.sum_boxes([I.unit(v-F(j,d)) for j,v in enumerate(turns)]),d)
        self.assertTrue(I.overlaps(direct,I.spectrum(turns)[0][1]))

    def test_full_budget_and_empty(self):
        x=[F(j,7) for j in range(7)]
        a=I.fiber(x,[F(0)]*7,7)
        self.assertEqual(a["tail"],(0,0))
        with self.assertRaises(ValueError):I.fiber([],[],1)
        for b in (0,-1):
            with self.assertRaises(ValueError):I.source_certificate(b)
    def test_receipt(self):
        self.assertEqual(probe.encode(probe.run())+b"\n",(P/"receipt.json").read_bytes())

if __name__=="__main__":unittest.main()
