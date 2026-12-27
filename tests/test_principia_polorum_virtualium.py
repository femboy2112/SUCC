import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_polorum_virtualium'))
import poles as p

class VirtualPoles(unittest.TestCase):
    def test_root_and_anchor(self):
        self.assertEqual(p.chart(1,5),(2,242))
        self.assertEqual(p.anchor(1,1),(21,6,2))
        self.assertEqual(p.anchor(1,2),(87381,18,8))
        self.assertEqual(p.anchor_bridge(1,6),(21,2,0))
        with self.assertRaises(ValueError):p.chart(3,5)
    def test_direct_logs(self):
        for m in range(1,6):
            for k in range(3**m):
                u=pow(4,k,3**(m+1))
                self.assertEqual(p.log4(u,m)[0],k)
        with self.assertRaises(ValueError):p.log4(2,5)
    def test_mutation(self):
        for x in range(1,600,2):
            r=p.transport(x,5);a,t,y=r['a'],r['theta'],r['y']
            self.assertEqual(p.reconstruct(a,t,5),y%3**6)
            self.assertNotEqual(p.reconstruct(a,(t+1)%3**5,5),y%3**6)
            p.anchor_bridge(y,5)
    def test_payload(self):
        for x in (7,15,27,31,6171):
            w,_=p.cc.itinerary(x,4)
            for n in range(1,5):
                for m in range(0,6):
                    for j in (0,1,3,9):
                        xw,_,_,_,A,_=p.rc.ball(w[:n],x)
                        k,h,r=p.payload(w[:n],xw+2*2**A*j,m)
                        self.assertEqual(k,j)
                        self.assertEqual(r,j%3**h)
    def test_thresholds(self):
        self.assertEqual(p.threshold(1),(4,48,2))
        self.assertEqual(p.threshold(2),(11,18432,6))
        self.assertEqual(p.threshold(3),(31,57982058496,18))
        for h in range(1,5):
            z=p.hostile(h)
            self.assertGreater(z['y'],z['x'])
            self.assertEqual((z['x']+1)%3**h,0)
            self.assertEqual((z['y']+1)%3**h,0)
    def test_pole_and_nonpole_edges(self):
        for x in range(1,5000,2):
            y,a=p.cc.step(x)
            for h in range(1,4):
                q=3**h
                if x%q==y%q:
                    if (x+1)%q:self.assertLessEqual(4*(y-1),3*(x-1))
                    else:self.assertEqual((a-1)%(2*3**(h-1)),0)
                if (x+1)%q==0:p.trapped_branch(x,h)
    def test_native_gamma_talisman(self):
        q=p.gamma_lift(27,8,5)
        self.assertEqual(len(q['seams']),9)
        _,R,D,_,_=list(p.cc.talisman_rows(100))[-1]
        w,_=p.cc.itinerary(27,2)
        z=p.phase_mask(w,27,3,R,D)
        self.assertNotEqual(z['k'],z['alias'])
