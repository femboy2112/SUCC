import sys,unittest
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_supportus_causalis"
sys.path.insert(0,str(P))
import support as S
class Supportus(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows,cls.null,cls.births,cls.rails,cls.d=S.source(144)
        cls.a=S.moments(cls.d);cls.b=S.mixed(cls.a);cls.dt=S.differences(cls.d)
    def test_origin_and_mass(self):
        self.assertEqual(self.a[0],F(4,105))
        self.assertEqual([self.dt[k][0] for k in range(1,5)],[-F(4,105),-F(472,9009),-F(309616,5148297),-F(293618325632,4512611027925)])
    def test_all_flux(self):
        for k,r in enumerate(self.dt):
            for n,v in enumerate(r):self.assertEqual(S.flux(self.a,n,k,self.b),v)
    def test_positive_and_reflection(self):
        self.assertTrue(all(z>0 for r in self.b for z in r))
        reflect=[self.b[j][0] for j in range(20)]
        self.assertEqual([r[0] for r in S.mixed(reflect)],self.a[:20])
        self.assertTrue(all(x>0 for x in S.hankel_pivots(self.a,7)))
    def test_grid(self):
        for N in (3,16,40):
            g=S.bernstein(self.a,N)
            self.assertEqual(g["mass"],self.a[0]);self.assertEqual(g["mean"],self.a[1])
            self.assertEqual(g["second"],self.a[2]+(self.a[1]-self.a[2])/N)
            self.assertTrue(all(w>0 for w in g["weights"]))
    def test_independent_integral(self):
        p=S.kernel_poly(24)
        for n,k in [(0,0),(0,4),(1,57),(2,126),(17,7),(41,19)]:
            lo,hi=S.null_interval(n,k,24,p);self.assertLessEqual(lo,self.dt[k][n]);self.assertLessEqual(self.dt[k][n],hi)
        lo,hi=S.null_interval(0,1,24,p)
        self.assertFalse(lo<=-self.dt[1][0]<=hi)
        self.assertFalse(lo<=0<=hi)
    def test_sign_crossing(self):
        self.assertEqual([r["first_negative"] for r in S.sign_crossings(self.dt,[0,1,2])],[1,57,126])
        for n in (0,1,2):
            r=[x[n] for x in self.dt if n<len(x)]
            hit=next(i for i,x in enumerate(r) if x<0)
            self.assertTrue(all(x<0 for x in r[hit:]))
    def test_finite_moment_mutation(self):
        for N in (0,3,8):
            p=S.finite_mutation(N);self.assertEqual(p["moments"][:-1],[0]*(N+1));self.assertNotEqual(p["moments"][-1],0)
    def test_null_only_source_controls(self):
        c=S.source_controls(self.rows,self.null,self.births,self.rails,self.d)
        self.assertEqual(c["lock"][-1]["P"],0)
        self.assertEqual([r["delta"] for r in c["lock"]],self.d[1:])
        self.assertEqual([r["delta"] for r in c["late"]],self.d[1:])
        self.assertFalse(c["late_birth"]["literal_range"])
    def test_negative_controls(self):
        with self.assertRaises(ValueError):S.moments([F(1),F(2)])
        with self.assertRaises(ValueError):S.bernstein([F(1),F(2)],1)
        with self.assertRaises(ValueError):S.hankel_pivots([F(1),F(2),F(1)],2)
        with self.assertRaises(ValueError):S.flux([F(1)],2,1)
if __name__=="__main__":unittest.main()
