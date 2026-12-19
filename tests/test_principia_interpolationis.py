import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-17/principia_interpolationis"
spec=importlib.util.spec_from_file_location("ip_probe",P/"probe.py")
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)

class InterpolationTests(unittest.TestCase):
    def test_uniform_grid(self):
        for n in range(1,20):
            q=p.bank([F(i,n) for i in range(n)])
            f,g,w,_=p.gaps(q)
            self.assertEqual(f,F(1,6*n*n))
            self.assertEqual(g,0)
            self.assertEqual(w,q)
    def test_atom(self):
        self.assertEqual(p.compare({F(0):F(1)},16),(F(1,6),F(255,1536)))
    def test_weighted_geometry(self):
        q={F(1,10):F(1,7),F(3,10):F(2,7),F(4,5):F(4,7)}
        floor,bulk,v,_=p.gaps(q)
        self.assertGreater(bulk,0)
        self.assertEqual(p.green(v),floor)
        self.assertEqual(p.green(q,v),floor)
    def test_reflected_tent(self):
        for b in (2,3,16):
            for k in range(37):
                x=F(k,37);a=F(1,b)
                self.assertEqual(p.tent(x,b),b*b*(p.b2(x)-(p.b2(x+a)+p.b2(x-a))/2))
    def test_receipt(self):
        self.assertEqual(p.receipt(),json.loads((P/"probe.json").read_text()))
    def test_hostile(self):
        c=p.hostile()
        self.assertLess(c[-2]["max_gap_ppm"],c[0]["max_gap_ppm"])
        self.assertGreater(c[-2]["green_ppm"],30000)

if __name__=="__main__":unittest.main()
