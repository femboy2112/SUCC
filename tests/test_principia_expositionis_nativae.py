import sys,unittest
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_expositionis_nativae"
sys.path.insert(0,str(P))
import exposure as A
class Exposure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows,cls.null,cls.births=A.E.recover(280)
        cls.bank=A.IM.cover(2,2,F(3,5))
    def test_exact_positive_negative_seam(self):
        for s in (1,-1):
            q=256;t=F(1,4096)
            xi=(1-t/32) if s>0 else t/32
            xs=[xi/q];fs=[s*t/q]*80
            for f in fs:xs.append(16*xs[-1]+f)
            path=A.RA.native_path(xs,fs,q)
            ledger=A.seam_ledger(path)
            self.assertEqual(ledger["seams"][0],1);self.assertGreater(ledger["gap_lower"],1)
    def test_cone_with_full_interval_and_alias(self):
        z=dict(cell=255,lo=F(1,7),hi=F(3,5))
        for r in (1,2):
            c=A.cone(z,F(-13,9),r,256)
            self.assertEqual(sum(c["weights"].values()),1)
        b=A.cone(dict(cell=0,lo=F(),hi=F(1)),F(),2,256)
        self.assertEqual(set(b["weights"]),set(range(256)))
        self.assertTrue(all(v==F(1,256) for v in b["weights"].values()))
    def test_actual_holdouts(self):
        for X,h in ((64,1),(192,-3)):
            p=A.RA.source_path(self.rows,X,32,h,256)
            s=A.seam_ledger(p)
            self.assertGreater(s["clean_overlap_checks"],0)
            report=A.IM.shell(self.rows,X,32,h,self.bank)
            c=A.cone_case(p,self.bank,[r["pre_memory"] for r in report["records"]],(1,))
            self.assertEqual(len(c["records"]),31)
    def test_periodic_horizon_antiderivative(self):
        q=256;z=dict(cell=255,lo=F(1,7),hi=F(3,5));mask=[0,1,7,255]
        for r in (1,2,3):
            c=A.cone(z,F(-13,9),r,q)
            self.assertEqual(A.mask_risk(c["left"],c["right"],q,mask),sum((v for a,v in c["weights"].items() if a in mask),F()))
        self.assertEqual(A.mask_risk(F(-1,3),F(256)-F(1,3),q,mask),F(1,64))
    def test_cone_stiffness_bound(self):
        w=A.IM.V.crew_prior(8)["weights"]
        self.assertGreater(A.oscillation(w,8,2),A.oscillation(w,8,1))
        self.assertIsInstance(A.oscillation(w,10,1),F)
        with self.assertRaises(ValueError):A.oscillation(w,7,1)
    def test_lift_both_harmonics(self):
        with self.assertRaises(ValueError):A.lift_setup(self.rows,64,32,0)
        for h in (1,-3):
            lift=A.lift_setup(self.rows,64,32,h)
            self.assertTrue(all(A.IO.overlaps(x["phase_interval"],x["transported_interval"]) for x in lift))
            self.assertTrue(all(64**4<=abs(x["q"])<16*64**4 for x in lift))
    def test_ridge_and_lock(self):
        w=A.IM.V.crew_prior(8)["weights"];m=A.IM.V.crew_prior(3)["weights"]
        lift=A.lift_setup(self.rows,192,48,-3)
        z=A.ridge(lift,w,4,m)
        lock=A.ridge(lift,w,4,m,True)
        self.assertGreater(lock["heat"],z["heat"])
        self.assertAlmostEqual(lock["heat"],float(sum(w))**2,places=9)
        self.assertGreater(lock["ridge_mass"],z["ridge_mass"])
    def test_predecessor_mutation(self):
        z=dict(cell=8,lo=F(),hi=F(1))
        c=A.cone(z,F(),1,256);d=A.cone(z,F(1,2),1,256)
        self.assertEqual(len(c["weights"]),16);self.assertEqual(len(d["weights"]),17)
        self.assertNotEqual(c["weights"],d["weights"])
if __name__=="__main__":unittest.main()
