import sys,unittest
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_maximitatis_causalis'))
import maximitas as m

class Maximitas(unittest.TestCase):
    def test_signed_replay(self):
        for x in range(-201,202,2):
            w,xs=m.trace(x,8);n,A,C=m.du.mark(w)
            self.assertEqual(m.boundary(xs[-1],n,A,C),(x,w,xs))
            _,_,q,y=m.canonical(x,w)
            self.assertEqual(q<0,x<0);self.assertEqual(y,xs[-1])
        self.assertEqual(m.trace(-5,2)[1],[-5,-7,-5])
        self.assertEqual(m.trace(-1,10)[1],[-1]*11)
        self.assertEqual(m.trace(1,10)[1],[1]*11)
    def test_unit_inverse(self):
        for y in range(-499,500,2):
            if y%3:
                for n in (1,2,6):
                    x,w=m.unit_inverse(y,n)
                    self.assertLessEqual(sum(w),4*n-2)
                    self.assertEqual(m.trace(x,n)[1][-1],y)
    def test_complete_table(self):
        rows=m.dp(4,22)
        self.assertEqual(m.dp(4,12),m.brute(4,12))
        for n in range(1,5):
            g,s=m.table(n,rows[n]);H=3**n
            for y0 in g:
                for q in (-5,-2,-1,0,1,7):
                    y=y0+2*H*q;o=m.optimum(y,n,g)
                    self.assertEqual(m.trace(o['x'],n)[1][-1],y)
                    self.assertLessEqual(o['A'],6*n-2)
                    if n<=3:self.assertEqual((abs(o['x']),o['A']),m.brute_opt(y,n,6*n-2)[:2])
        self.assertEqual(m.table(1,rows[1])[1]['excluded_density'],'1/4')
    def test_clock_mutation(self):
        w,x=m.trace(251,22)
        self.assertEqual((x[-1],sum(w)),(1,43))
        self.assertEqual(sum(m.trace(1,22)[0]),44)
        with self.assertRaises(ValueError):m.boundary(3,22,sum(w),m.du.mark(w)[2])
    def test_section_and_cocycle(self):
        g=(F(-7,12),F(11,9),F(-10,3));s,d=m.section(g)
        self.assertEqual(tuple(v+d for v in s),g)
        u=(1,2,3);v=(2,1)
        t,e,k=m.lift(g,u);t2,e2,k2=m.lift(tuple(i+e for i in t),v)
        self.assertEqual((t2,e2,m.F(3**len(v),2**sum(v))*k+k2),m.lift(g,u+v))
        self.assertEqual(m.character((F(-5),)*3,F(7,6)),0)
        self.assertEqual(m.character(g,F(7,6)),m.character(tuple(v+F(11,6) for v in g),F(7,6)))
    def test_ring(self):
        self.assertEqual(m.mul(m.AL,m.conjugate(m.AL)),m.ring(2))
        self.assertEqual(m.mul(m.BE,m.conjugate(m.BE)),m.ring(3))
        self.assertEqual(m.scale(m.power(m.AL,2),3),m.scale(m.mul(m.power(m.Z,5),m.power(m.BE,2)),2))
        for w in ((1,2,5),(4,3),(1,)*9):
            P,H,C=m.ring_mark(w);n,A,c=m.du.mark(w)
            self.assertEqual((P,H,C),(m.ring(2**A),m.ring(3**n),m.ring(c)))
    def test_signed_gamma(self):
        _,R,D,_,_=list(m.cc.talisman_rows(100))[-1]
        for x in (-7,-1,1,27):
            w,_=m.trace(x,6);r=m.mask_tape(x,w,R,D)
            self.assertEqual(r['states'][0],x)
            self.assertEqual(len(r['ramified']),5)
            self.assertEqual(len(r['phase_rows']),6)
