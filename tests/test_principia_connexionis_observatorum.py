import sys,unittest
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_connexionis_observatorum"
sys.path.insert(0,str(P))
import connection as C
class Connexionis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows,cls.null,cls.births,cls.v=C.recover(144)
    def test_exact_gamma_path_counts(self):
        for s in (F(1,2),F(1),F(3,2),F(10)):
            for d in range(1,8):C.bridge_stats(s,d)
    def test_single_rail_flat(self):
        for aff in (True,False):
            for l in C.compositions(5):
                for W in ("P","Q"):
                    r=C.transport(self.v,40,l,[W]*len(l),aff)
                    self.assertEqual(r["output"],C.step(self.v,40,45,W,aff))
    def test_counterexample_frame_switch(self):
        v=self.v
        bad=C.transport(v,40,[1,2],["P","Q"],True,v[40]["P"])
        good=C.corrected_route(v,40,[1,2],["P","Q"],True)
        self.assertEqual(good["output"],v[43]["P"])
        self.assertNotEqual(bad["output"],good["output"])
    def test_gauge(self):
        for seed in (F(1,7),-F(2,9)):
            C.gauge_controls(self.v,30,[1,2,1],["P","Q","P"],seed)
            z=C.source_defects(self.v,C.shifted(self.v,seed))
            self.assertEqual(z["anchor"],seed);self.assertFalse(any(z["defects"]))
    def test_early_edit(self):
        b=next(x for x in self.births if x["t"]>20)
        ed=C.SUP.E.admission(self.rows,self.null,b,(b["d"]+1)%b["p"],144)
        z=C.source_defects(self.v,C.late_edit(self.v,b["t"],ed["delta"]))
        self.assertEqual(z["anchor"],0);self.assertEqual(sum(bool(x) for x in z["defects"]),1)
        self.assertFalse(ed["literal_range"])
    def test_affine_contrast(self):
        p=C.step(self.v,40,41,"P",True);q=C.step(self.v,40,41,"Q",True)
        self.assertEqual(p-q,self.null[40]["null_force"])
        self.assertEqual(C.edge_contrast(self.v,40,41,-3,True,43),-3*16**2*(p-q))
    def test_rigidity_log_horizon(self):
        for n,h in ((64,1),(100,-1),(128,2)):
            hb=C.horizon_bound(self.v,n,h);i=hb["start"]
            paths=C.path_bank(self.v,i,hb["d"],h,hb["s"],True,self.v[i]["P"])
            self.assertLessEqual(C.phase_box(paths)[1],hb["modulus_squared_upper"])
            self.assertLess(hb["modulus_upper"],1)
    def test_ordinary_nearly_flat_but_affine_different(self):
        n=128;h=1;z=C.horizon_bound(self.v,n,h);i=z["start"];d=z["d"]
        ordinary=C.phase_box(C.path_bank(self.v,i,d,h,z["s"]))
        affine=C.phase_box(C.path_bank(self.v,i,d,h,z["s"],True,self.v[i]["P"]))
        self.assertGreater(ordinary[0],affine[1])
    def test_all_corrections(self):
        for l in C.compositions(4):
            for labels in C.product(("P","Q"),repeat=len(l)):
                for aff in (False,True):
                    for off in (F(0),F(2,7)):
                        z=C.corrected_route(self.v,30,l,labels,aff,off)
                        self.assertEqual(z["output"],z["expected"])
                        self.assertEqual(z["output"],self.v[34]["P"]+(16**4 if aff else 1)*off)
    def test_independent_dynamic_bridge(self):
        for aff in (False,True):
            r=C.path_bank(self.v,80,5,-2,F(7,3),aff,self.v[80]["P"])
            self.assertEqual(C.aggregated_paths(r),C.dynamic_bridge(self.v,80,5,-2,F(7,3),aff,self.v[80]["P"]))
    def test_negative(self):
        with self.assertRaises(ValueError):C.step(self.v,40,39,"P")
        with self.assertRaises(ValueError):C.horizon(2,100)
        with self.assertRaises(ValueError):C.transport(self.v,2,[1,1],["P"])
if __name__=="__main__":unittest.main()
