import unittest,json,sys
from pathlib import Path
from fractions import Fraction as F
base=Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_electrodynamices_arithmeticae'
sys.path.insert(0,str(base))
import electrodynamics as ed

class ElectrodynamicsTests(unittest.TestCase):
    def test_full_receipt(self):
        self.assertEqual(json.loads(json.dumps(ed.run(),default=str)),json.loads((base/'receipt.json').read_text()))
    def test_flat_and_nonflat(self):
        _,R,D,_,_=list(ed.cc.talisman_rows(100))[-1]
        self.assertEqual(ed.square(3,(),1,2,R,243,{1:1,2:1}),0)
        self.assertEqual(ed.square(3,(),1,2,R,243,{1:1,2:2}),F(8,243))
        self.assertEqual(ed.square(3,(),1,2,R,243,{1:2,2:1}),F(-8,243)%1)
    def test_quantized_gap(self):
        r=ed.integer_green(3,[(0,1),(0,2),(1,2)],[1,-1,0])
        self.assertEqual(F(r['green']),F(1,3));self.assertEqual(F(r['rounded_energy']),F(1,2))
        with self.assertRaises(ValueError):ed.green(2,[(0,1)],[1,1])
    def test_birth(self):
        for m in range(1,8):
            j=ed.birth(m);self.assertLessEqual(j,2*3**(m+1))
            self.assertEqual(ed.cc.valuation(sum(ed.cc.poles(j)).denominator,3),m)

if __name__=='__main__':unittest.main()
