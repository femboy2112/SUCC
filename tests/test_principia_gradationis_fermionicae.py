import unittest,sys,json
from pathlib import Path
from fractions import Fraction as F
base=Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_gradationis_fermionicae'
sys.path.insert(0,str(base))
import fermionica as gf

class FermionicaTests(unittest.TestCase):
    def test_replay_receipt(self):
        actual=json.loads(json.dumps(gf.run(),default=str))
        self.assertEqual(actual,json.loads((base/'receipt.json').read_text()))
    def test_small_cube(self):
        self.assertEqual(gf.word(5,(1,3)),(1,2,2))
        self.assertEqual(gf.anti((),(1,True),(2,True)),{})
        self.assertNotEqual(gf.chain((),(1,True),(2,True)),gf.chain((),(2,True),(1,True)))
        self.assertEqual(gf.anti((1,),(1,True),(1,False)),{(1,):1})
        self.assertEqual(gf.debt(5,(1,3))-gf.debt(5,(1,)),55)
    def test_fib_gamma(self):
        c=gf.fib_coeff(F(1),F(2,3),8)
        self.assertEqual([c[i]/F(2,3)**i for i in range(8)],[1,1,2,3,5,8,13,21])
        self.assertEqual(gf.conv(gf.fib_coeff(F(-1,2),F(1,3),8),gf.fib_coeff(F(1,2),F(1,3),8)),[1]+[0]*7)
    def test_projection_and_vacuums(self):
        keep={S for S in gf.cube(3) if gf.cycle(3,S) is not None}
        self.assertEqual(gf.anti((2,),(1,True),(2,False),keep),{(1,):-1})
        self.assertEqual(gf.cycle(2,()),1)
        self.assertEqual(gf.cycle(1,()),-1)
        self.assertEqual(gf.debt(2,()),-13)
        self.assertEqual(gf.debt(1,()),21)

if __name__=='__main__':unittest.main()
