import sys,unittest
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_dualitatis_observatoris'))
import duality as d

class Duality(unittest.TestCase):
    def test_rail(self):
        for y in (1,5,7,11,13,53):
            for k in range(12):
                x=d.compose(y,k);self.assertEqual(d.decompose(x),(y,k))
                self.assertEqual(d.compose(y,k+1),4*x+1)
        with self.assertRaises(ValueError):d.compose(3,0)
        self.assertEqual(d.cutoff_count(16383,1),7)
    def test_boundary(self):
        self.assertEqual(d.boundary(1,2,10,7)[:2],(113,(2,8)))
        self.assertEqual(d.boundary(1,2,10,259)[:2],(85,(8,2)))
        with self.assertRaises(ValueError):d.boundary(3,2,10,7)
        with self.assertRaises(ValueError):d.boundary(1,2,10,8)
    def test_prefix_sharpness(self):
        for n in range(2,6):
            for A in range(n+1,13):
                w=(1,)*(n-2)+(A-n,2);v=(1,)*(n-2)+(A-n+1,1)
                a=d.mark(w)[2];b=d.mark(v)[2]
                self.assertEqual(d.cc.valuation(a-b),A-2)
                if A>=3:self.assertEqual(a%2**(A-2),b%2**(A-2))
                self.assertNotEqual(a%2**(A-1),b%2**(A-1))
    def test_dp(self):
        b=d.dp_bank(5,15);self.assertEqual(b,d.brute_bank(5,15))
        for q in (0,1,2**80):
            a=d.merge((2,8),b,q)
            self.assertEqual(a['x']-a['z'],28)
        self.assertGreater(d.density(b,15)[-1]['excluded_float'],0)
    def test_local_exchange(self):
        for j in range(1,5):
            a=2*3**j;w=(1,)*j+(a+1,)+(2,);v=(1,)*(j-1)+(a+1,1,2)
            n,A,C=d.mark(w);m,B,D=d.mark(v)
            self.assertEqual((n,A),(m,B))
            self.assertGreater(D,C);self.assertEqual((D-C)%3**n,0)
    def test_projection(self):
        p=d.quotient_projection(list(range(1,256,2)),9)
        e=list(map(F,p['energies']));z=list(map(F,p['increments']))
        self.assertEqual(e[0]-e[-1],sum(z))
        self.assertGreater(e[0],e[-1])
    def test_gamma_talisman(self):
        _,R,D,_,_=list(d.cc.talisman_rows(100))[-1]
        w,_=d.cc.itinerary(113,4)
        z=d.aperture(w,113,R,D)
        self.assertEqual(z['raw_states'][0],113)
        self.assertEqual(z['word'],w)
