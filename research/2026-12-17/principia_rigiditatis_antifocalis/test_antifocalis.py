import unittest
from probe import *


class Antifocalis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw,cls.corr,cls.anchors=rw.sew(1100)

    def test_two_rate_stencil(self):
        for A,C in ((1,2),(4,6),(32,12),(12,32),(4,4)):
            for u,v in ((1,2),(2,3),(1,5)):
                off,c=stencil(A,C,u,v)
                for D in (A,C):
                    self.assertEqual(sum(k*16**(D*j) for j,k in zip(off,c)),0)
                self.assertGreaterEqual(abs(c[0]),6*sum(abs(k) for k in c[1:]))

    def test_native_curvature(self):
        for A,C,n,m in ((4,6,180,275),(32,12,580,220),(12,32,220,580),
                         (4,4,180,275),(8,8,600,400)):
            for u,v in ((1,2),(1,3),(2,3)):
                for folded in (False,True):
                    lhs,mid,err=curvature(n,m,A,C,u,v,self.raw,
                        self.corr if folded else None,self.anchors if folded else None)
                    self.assertGreater(abs(mid),err)
                    self.assertNotEqual(lhs,0)

    def test_higher_order_annihilator(self):
        for steps in ((1,2,3),(2,4,6,8),(1,1,2,3),(1,2,3,4,5,6)):
            c=annihilator(steps)
            self.assertEqual(len(c)-1,len(set(steps)))
            for A in steps:self.assertEqual(sum(k*16**(A*j) for j,k in enumerate(c)),0)
            legs=[(100+50*i,A,(-1)**i*(i+1)) for i,A in enumerate(steps)]
            lhs,mid,err=higher_curvature(legs,self.raw)
            self.assertGreater(abs(mid),err)
            self.assertNotEqual(lhs,0)

    def test_bright_polynomial(self):
        for phases,signs in (([F(0),F(1,3),F(1,7),F(1,3)],[-1,-1,1,1]),
                              ([self.raw[n]%1 for n in (2,3,5,7)],[-1,1,-1,1])):
            for K in (1,2,4):
                for v in (-3,0,2):
                    self.assertEqual(tagged_polynomial(phases,signs,v,K),
                                     gate_polynomial(phases,signs,v,K))

    def test_infinite_twist_and_order(self):
        phases={n:self.raw[n]%1 for n in range(1,60)}
        q=F(5,17)
        for hist in ({1:1},{2:1,3:-1},{2:3,7:-4,12:2},
                     {n:(-1)**n*n for n in range(1,50)}):
            p=twist(hist,q,phases)
            self.assertEqual(twist(hist,p,phases,True),q)
            seq=q
            for n,v in hist.items():seq=twist({n:v},seq,phases)
            self.assertEqual(seq,p)
            self.assertEqual(theta(hist,phases).denominator%2,1)
        self.assertEqual(fold_probability([F(1,3),F(1,3),F(1,5),F(1,7)],[-1,1,-1,1]),F(1,8))

    def test_native_conductor_inclusions(self):
        L=mg.lcms(8*60)
        for N in range(1,59):
            D=16**(N+1)*mg.odd(L[8*(N+1)-3])
            self.assertEqual(D%self.raw[N].denominator,0)
            self.assertEqual(D%(self.corr[N+1]/16).denominator,0)
            NN=16**(N+2)*mg.odd(L[8*(N+2)-3])
            self.assertEqual(NN%D,0)

    def test_exact_rational_centers(self):
        for x in (F(1,7),F(3,11),F(27,35),F(0)):
            for Q in range(1,8):
                d=distance_centers(x,Q)
                brute=min(mg.dist(x-F(a,b)) for b in range(1,Q+1) for a in range(b))
                self.assertEqual(d,brute)

    def test_single_edit_isolation(self):
        for lo,hi in ((92,365),(547,821)):
            rows=rw.cohort(lo,hi,(3,2))
            # Choose the disjoint tail where the target clocks precede source.
            if max(r[1] for r in rows)+6>=min(r[0] for r in rows):continue
            fn,W,edit=alien_edit(rows,self.raw)
            self.assertNotEqual(edit,0)
            self.assertLess(W,F(-9))
            for N,M,_,_ in rows:
                self.assertLess(mg.dist(fn(N)),F(1,1000))
                self.assertLess(mg.dist(fn(M)-F(1,15)),F(1,1000))
            # The infinite recording port still has essentially only diagonal
            # contribution; this is not a cure for the unmarked work.
            phases=[fn(n)%1 for row in rows for n in row[:2]]
            self.assertLessEqual(fold_probability(phases,[-1,1]*len(rows)),F(1,len(rows)))


if __name__=="__main__":unittest.main()
