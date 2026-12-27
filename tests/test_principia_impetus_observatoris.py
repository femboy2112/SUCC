import sys,unittest
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_impetus_observatoris"
sys.path.insert(0,str(P))
import impetus as I
class Impetus(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows,cls.null,cls.births=I.E.recover(256)
        cls.bank=I.null_rows(cls.rows,cls.null)
    def test_exact_lift_and_null(self):
        for a,b in zip(self.bank[63:],self.bank[64:]):
            self.assertGreater(a["delta"],b["delta"])
            self.assertEqual(a["mid"]+a["delta"]/2,a["P"])
            self.assertEqual(a["mid"]-a["delta"]/2,a["Q"])
    def test_signed_orthogonal(self):
        z=I.exact_edge_control()
        self.assertEqual(z["total"],z["kinetic"]+z["geometry"])
        self.assertGreater(z["geometry"],0)
        edge=I.source_edge(self.bank,64,71,-3,(F(1),F(1,2)),(F(-2,3),F(1,4)))
        self.assertTrue(I.overlaps(edge["direct"],edge["split"]))
    def test_stationary_midpoint_transduces(self):
        z=I.source_edge(self.bank,64,65,1,(F(1),F()),(F(1),F()))
        self.assertEqual(z["relative_kinetic"],(0,0))
        self.assertGreater(z["geometric"][0],0)
        self.assertTrue(I.overlaps(z["direct"],z["geometric"]))
    def test_gap_and_wrap_control(self):
        for h in (1,-3):
            a=I.cap_shell(self.bank,128,h); b=I.cap_shell(self.bank,128,h,cyclic=True)
            for z in (a,b):
                self.assertGreater(z["ground"][0],0)
                self.assertLessEqual(z["ground"][0],z["ground"][1])
                self.assertGreater(z["nearest_min_chord"],0)
                self.assertGreater(z["scaled_ground"][0],F(4,5)*z["limiting_constant"][1])
                self.assertLess(z["scaled_ground"][1],F(6,5)*z["limiting_constant"][0])
            self.assertGreater(b["ground"][0],a["ground"][1])
    def test_dropped_rail_mutation(self):
        # Identical rail phases (Delta=0) lose the entire midpoint-induced potential.
        same=[dict(a,delta=F()) for a in self.bank]
        z=I.cap_shell(same,64,1)
        self.assertEqual(z["ground"],(0,0))
    def test_seed_shift_invariance(self):
        c=F(1,13)
        for a in self.bank[63:70]:
            shift=I.B**a["n"]*c
            self.assertEqual((a["P"]+shift)-(a["Q"]+shift),a["delta"])
        z=I.lock_control(self.bank,128,1)
        self.assertGreater(z["lock_return_modulus_lower"],F(9,10))
    def test_native_response_and_cell_carry(self):
        b=I.IM.cover(2,1,F(3,5))
        for x,h in ((64,1),(128,-3)):
            rep=I.IM.shell(self.rows,x,48,h,b)
            for adapt in (False,True):
                w=I.observer_work(rep,b,adapt);f=I.fourier_bridge(self.rows,rep,b,h,adapt)
                self.assertEqual(w["debt"],f["exact"])
                self.assertEqual(w["records"][0]["new_debt"],b["q"]-1)
                self.assertTrue(all(a["finite_work"]>=0 for a in w["records"]))
    def test_degenerate_h(self):
        with self.assertRaises(ValueError):I.cap_shell(self.bank,64,0)
if __name__=="__main__":unittest.main()
