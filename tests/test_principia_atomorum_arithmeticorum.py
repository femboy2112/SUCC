import unittest,sys,json
from fractions import Fraction as F
from pathlib import Path
base=Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_atomorum_arithmeticorum'
sys.path.insert(0,str(base))
import atomorum as aa

class AtomorumTests(unittest.TestCase):
    def test_receipt(self):
        self.assertEqual(json.loads(json.dumps(aa.run(),default=str)),json.loads((base/'receipt.json').read_text()))
    def test_square_shells(self):
        self.assertEqual(aa.potential((2,4,7)),aa.base(3)+aa.excitation(aa.gaps((2,4,7))))
        self.assertEqual(aa.infinite_shell(2,8),[1,1,1,1,2,2,2,2,3])
        self.assertEqual(aa.shell_dp(2,2),{0:1})
    def test_exact_nonisospectral(self):
        a=aa.tri_spectrum(True);b=aa.tri_spectrum(False)
        self.assertEqual(b['phase'],F(4,243))
        self.assertTrue(all(x[1]<y[0] or y[1]<x[0] for x,y in zip(a['intervals'],b['intervals'])))
    def test_cutoff(self):
        self.assertGreater(aa.cutoff(2,12,F(9)),aa.cutoff(2,22,F(9)))
        with self.assertRaises(ValueError): aa.cutoff(2,2,F(10))
    def test_root_control(self):
        for N in range(1,6):
            self.assertEqual(aa.potential(tuple(range(2,2*N+1,2))),2*aa.base(N))

if __name__=='__main__':unittest.main()
