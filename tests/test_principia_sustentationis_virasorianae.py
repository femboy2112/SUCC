import unittest
import json
from pathlib import Path
import sys
from dataclasses import replace
from fractions import Fraction as F
P=Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_sustentationis_virasorianae"
sys.path.insert(0,str(P))
import sustentatio as s
import sv_probe
sys.path.pop(0)

class Sustentationis(unittest.TestCase):
    def test_exact_probe(self):
        z=sv_probe.run()["counts"]
        self.assertEqual(z["typed_full_carry_words"],16383)
        self.assertEqual(z["born_rows"],256)
        self.assertEqual(z["born_signed_apertures"],768)
        self.assertEqual(z["signed_literal_histories"],72)
        self.assertEqual(z["fibonacci_budget_steps"],25)
        self.assertEqual(z["finite_root_cover_seeds"],500)
        self.assertEqual(z["fibonacci_exponential_height"],9)
    def test_mutate_full_carry_and_prefix_q(self):
        e=s.D.event((8,16),-1);f=s.D.event((16,8),-1)
        with self.assertRaises(ValueError):s.raw_budget(replace(e,C=f.C))
        with self.assertRaises(ValueError):s.port_event(replace(e,q=0))
    def test_small_source_and_width_mutations(self):
        row=next(s.CC.talisman_rows(1))
        with self.assertRaises(ValueError):s.DB.masked_seam(5,5,row,1,3)
        with self.assertRaises(ValueError):s.typed_decode(4,2,1,2)
        # rank (4,2) can have C mod8 = 5,7,3 only, not 1.
        with self.assertRaises(ValueError):s.typed_decode(4,2,1,3)
    def test_root_terminal_discount(self):
        e=s.from_seed(5,10);a=s.gamma_budget(e,1,F(1,3));b=s.gamma_budget(e,1,1)
        self.assertEqual(a["raw"]["T"][-1],10)
        self.assertLess(a["gamma_energy"],F(100)*F(9,8))
        self.assertEqual(b["gamma_energy"],1000)
    def test_positive_floor_domain(self):
        with self.assertRaises(ValueError):s.floor_envelope(s.from_seed(27,2))
        with self.assertRaises(ValueError):s.floor_envelope(s.from_seed(5,2))
        z=s.floor_envelope(s.from_seed(41,3))
        self.assertGreaterEqual(z["d"],z["distinct_lower_debt"])
    def test_native_fibonacci_credit(self):
        t=s.fibonacci_budget((1,3),5)
        self.assertEqual(t[0]["d"],0)
        self.assertEqual(t[1]["B"],10)
        self.assertTrue(all(t[j]["B"]==5*t[j-2]["event"].n for j in range(2,len(t))))
    def test_gamma_parameter_mutations(self):
        e=s.D.event((1,3),0)
        with self.assertRaises(ValueError):s.gamma_budget(e,0,F(1,3))
        with self.assertRaises(ValueError):s.gamma_budget(e,1,F(4,3))
    def test_root_cover_mutation(self):
        rows=s.root_cover();self.assertTrue(s.verify_cover(1001,rows))
        doc=json.loads((P/"root_cover.json").read_text())
        self.assertEqual(doc,s.cover_document())
        self.assertEqual(rows,{x:(r,a,y) for x,r,a,y in doc["edges"]})
        r,a,y=rows[5];rows[5]=(r+1,a,y)
        self.assertFalse(s.verify_cover(1001,rows))
    def test_ceil_log_negative_and_exact(self):
        self.assertEqual([s.ceil_log2(t) for t in (F(1,8),F(1,7),F(1),F(2),F(5,4))],[-3,-2,0,1,1])

if __name__=="__main__":unittest.main()
