from pathlib import Path
import sys,unittest
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_immunitatis_causalis"))
import immunity as M

class ImmunityTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows,cls.null,cls.births=M.E.recover(322)
        cls.bank=M.cover(2,2,F(3,5))
        cls.report=M.shell(cls.rows,64,96,1,cls.bank)
    def test_all_clock_cocycle(self):
        s=self.report
        self.assertEqual(s["missing"],s["M"]-1)
        self.assertTrue(all(M.overlap(r["canonical_energy"],(
            max(F(),r["chronological_energy"][0]-14*M.B**(s["M"]-1)*M.SRC.tail_budget(r["n"])),
            min(F(1),r["chronological_energy"][1]+14*M.B**(s["M"]-1)*M.SRC.tail_budget(r["n"]))))
            for r in s["records"] if r["chronological_energy"] is not None))
    def test_phase_cover(self):
        b=self.bank;self.assertLess(b["margin"],b["v"]/2)
        self.assertTrue(set(b["inner"])<=set(b["outer"]))
        for k in (0,1,17,63,127,255):
            for d in (F(0),F(1,3),F(999,1000)):
                x=(k+d)/b["q"];z=M.energy(x,b["weights"])
                self.assertTrue(M.overlap(z,b["certificates"][k]["whole"]))
    def test_delayed_novelty(self):
        s=self.report
        for i,r in enumerate(s["records"]):
            past={p["cell"] for p in s["records"][:max(0,i-s["M"]+1)] if p["candidate_hit"]}
            self.assertEqual(past,set(r["pre_memory"]))
        self.assertLessEqual(s["novel"],s["novelty_cap"])
        self.assertEqual(s["novel"]+s["repeat"],sum(r["candidate_hit"] for r in s["records"]))
    def test_transport_rank_and_return(self):
        q=self.bank["q"]
        short=[M.transit(self.rows,n,1,1,q) for n in range(64,80)]
        self.assertTrue(all(s["selected_in_aperture"] for s in short))
        self.assertTrue(any(not s["recurrence_allowed"] for s in short))
        self.assertEqual(M.transit(self.rows,64,2,1,q)["rank"],q)
    def test_shifted_grid(self):
        b=max((b for b in self.births if b["t"]<=64),key=lambda b:b["t"])
        s=M.fibre(self.rows,b,64,1,self.bank)
        self.assertEqual(s["records"][0]["e"],b["d"])
        self.assertLessEqual(abs(s["comparison_fraction"]-s["haar_fraction"]),s["grid_error"])
    def test_signed_mask_and_carry(self):
        p=[F(1,4),F(1,4),F(1,2)]
        a=M.attention(p,[F(1),F(-2),F(3)],[({1},F(1,2)),({2},F(1))])
        self.assertEqual(a["live_readout"]+a["cemetery_readout"],a["original_readout"])
        self.assertTrue(all(sum(s["delta"])==0 for s in a["steps"]))
    def test_point_lock(self):
        self.assertIsNone(M.controls(self.bank)["lock"]["steps"][-1]["posterior"])
    def test_adaptive_far_identity(self):
        for adaptive in (False,True):
            a=M.far_ledger(self.report,self.bank,4,adaptive)
            self.assertEqual(a["diag"]+a["near"]+a["far"],a["debt"])
            self.assertLessEqual((a["capture"]-a["alpha"])**2,a["debt"]*a["var"])
    def test_avoidance_word_count(self):
        a=M.controls(self.bank)
        self.assertEqual(a["word_count"][:3],[1,4,16])
        self.assertEqual(a["word_count"][3],63)
        self.assertGreater(a["word_count"][-1],0)

if __name__=="__main__":unittest.main()
