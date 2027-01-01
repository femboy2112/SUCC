import unittest
from random import Random
from fractions import Fraction as F
from observational_succ.talisman_aperture import *
from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_extension import literal_force_lock

class ApertureTest(unittest.TestCase):
    def test_transfer_and_wavefront(self):
        rng=Random(20261229)
        for m in (2,3,7,16,31):
            for _ in range(20):
                y=F(rng.randrange(301),301)
                self.assertEqual(sum(saw((y+j)/m) for j in range(m))/m,transfer_saw(m,y))
                for j in range(m):
                    d,i,c=wavefront(m,(y+j)/m)
                    self.assertEqual((d,i),(j,saw(y)/m))
            contrasts=tuple(wavefront(m,F(j,m))[2] for j in range(m))
            self.assertEqual(sum(contrasts),0)
            self.assertEqual(sum(c*c for c in contrasts)/m,F(m*m-1,12*m*m))
        self.assertEqual(bernoulli_overlap(16**3,16**8),F(1,12*16**5))

    def test_bernoulli_signed_four_corners(self):
        rng=Random(1818)
        for _ in range(180):
            a,b=rng.randrange(1,20),rng.randrange(1,20)
            A=Mask(a,F(rng.randrange(1,20),43),F(rng.randrange(-40,40),37))
            B=Mask(b,F(rng.randrange(1,20),43),F(rng.randrange(-40,40),37))
            m,c=overlap(A,B)
            self.assertEqual(m,independent_seam(A,B))
            self.assertLessEqual(abs(c),covariance_bound(A,B))
        A=Mask(7,F(1,12),F(1,5))
        self.assertEqual(overlap(A,A)[0],F(1,6))
        self.assertNotEqual(overlap(A,A)[0],F(1,36))
        self.assertEqual(overlap(Mask(1,F(1,8)),Mask(1,F(1,8),F(1,2)))[0],0)

    def test_sewing_nonindependence(self):
        a=Cut(0,1,3);b=Cut(2,1,3)
        M=sew((a,b))[0][0]
        self.assertEqual(M,Cut(0,1,5))
        self.assertEqual(overlap(a.mask(),b.mask())[0],2*M.mask().alpha)
        self.assertNotEqual(overlap(a.mask(),b.mask())[0],4*a.mask().alpha*b.mask().alpha)
        self.assertEqual(len(sew((a,Cut(3,1,3)))),2)
        self.assertEqual(len(sew((a,Cut(1,2,3)))),2)

    def test_aligned_and_hostile(self):
        A=Mask(12,F(1,200));B=Mask(18,F(1,180));C=Mask(30,F(1,250))
        self.assertIsNotNone(aligned_intersection((A,B,C)))
        M=aligned_intersection((A,B,C))
        self.assertEqual(M.a,6)
        for j in range(5000):
            x=F(j,5000)
            self.assertEqual(M.inside(x),all(y.inside(x) for y in (A,B,C)))
        self.assertIsNone(aligned_intersection((Mask(2,F(2,5)),Mask(3,F(2,5)))))
        self.assertRaises(ValueError,aligned_intersection,(Mask(2,F(1,4),F(1,3)),))

    def test_grid_counts_exact(self):
        rng=Random(279)
        for _ in range(180):
            Q=rng.randrange(1,8);D=Q*rng.randrange(1,60);b=rng.randrange(Q)
            M=Mask(rng.randrange(1,55),F(rng.randrange(1,13),29),F(rng.randrange(-12,12),17))
            x=F(rng.randrange(-60,60),67)
            q=grid_screen(D,Q,b,M,(x,x))
            count=sum(M.inside(F(z,D)+x) for z in range(b,D,Q))
            self.assertEqual((q["possible"],q["certain"]),(count,count))
            self.assertLessEqual(count,q["uniform_upper"])
            r=grid_screen(D,Q,b,M,(x-F(1,1000),x+F(1,1000)))
            self.assertLessEqual(r["certain"],count)
            self.assertGreaterEqual(r["possible"],count)

    def test_moderate_grid_and_null(self):
        # Two-term mean-square >= 1/2 iff ||15y|| <= 1/4.
        for Lc in (31,75,211):
            for h in (1,4,15,16):
                M=Mask(15*h,F(1,4))
                count=sum(M.inside(F(j,Lc)) for j in range(Lc))
                bound=moderate_grid(Lc,h,2,F(1,2))
                self.assertLessEqual(F(count,Lc),bound["upper"])
                self.assertEqual(bound["distinct"],Lc//gcd(Lc,h))
        m=moderate_grid(10**200+1,16**3,128,F(3,4))
        self.assertLess(m["upper"],F(1,1000))
        # A point at zero resonates for all time; positive exceptional budget.
        self.assertGreater(m["upper"],0)

    def test_native_joint_and_moderate(self):
        o=Overlap.replay(certified_bank(1472));B=o.start
        lock=literal_force_lock(o,16,20)
        cuts=(Cut(2,1,7),Cut(3,1,7),Cut(2,2,7))
        a=native_joint(o,B,cuts)
        b=native_joint(o,B,cuts,lock.scaled)
        self.assertEqual(a["joint"],b["joint"])
        self.assertEqual(b["selected"]["certain"],1)
        self.assertEqual(len(b["joint"]["groups"]),2)
        self.assertNotEqual(a["entry"],b["entry"])
        m=native_moderate(o,B,17,2,2,7,scaled=lock.scaled)
        self.assertTrue(all(z[3]>F(3,4) for z in m["records"]))
        self.assertEqual(m["records"][-1][1],17)
        self.assertEqual(m["Lc"]%(m["P"]),0)

if __name__=="__main__":unittest.main()
