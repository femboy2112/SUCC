import sys,unittest
from pathlib import Path
from fractions import Fraction as F
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_fractalis_adelici'))
import fractal as f

class FractalTests(unittest.TestCase):
    def test_vacuum_and_filter(self):
        for n in range(1,6):
            self.assertEqual(f.defect((2,)*n),0)
            for w in product(range(1,5),repeat=n):
                C=f.defect(w)
                self.assertEqual(C,f.defect_sum(w))
                self.assertEqual(C==0,w==(2,)*n)
                x=f.cylinder(w)[0];y=f.apply(w,x)
                self.assertEqual(2**sum(w)*(y-1),3**n*(x-1)+C)
                q,L=list(f.filter_rows(w))[-1]
                self.assertEqual(L-q,F(C,4**n))
                self.assertEqual(q*y,L+F(3,4)**n*(x-1))
                if C<=0 and x>1:self.assertLess(y,x)
                if C:
                    r=next(i for i,a in enumerate(w) if a!=2)
                    self.assertEqual(f.valuation(C),2*r+min(w[r],2))

    def test_padding(self):
        u=(1,1,1);v=(3,)
        for r in range(10):
            self.assertEqual(F(f.defect(u+(2,)*r+v),4**r),114*F(3,4)**r-32)
        self.assertGreater(f.defect(u+(2,)*4+v),0)
        self.assertLess(f.defect(u+(2,)*5+v),0)
        for w in [(),(1,),(1,1,2),(3,2,4)]:
            for r in range(5):
                self.assertEqual(f.defect((2,)*r+w),4**r*f.defect(w))
                self.assertEqual(f.defect(w+(2,)*r),3**r*f.defect(w))

    def test_renorm_and_periodic(self):
        for n in range(1,5):
            for w in product(range(1,5),repeat=n):
                self.assertEqual(f.real_word(w,F(123,17)),f.apply(w,F(123,17)))
                for j in range(n+1):self.assertEqual(f.ren_compose(w[:j],w[j:]),f.ren(w))
                x=f.periodic(w);z=x
                for a in w:
                    z,k=f.rational_step(z);self.assertEqual(k,a)
                self.assertEqual(x,z)
        self.assertEqual(f.periodic((1,1,3)),F(19,5))
        self.assertEqual(f.rational_step(F(19,5)),(F(31,5),1))

    def test_binary_and_ternary_nesting(self):
        for n in range(1,5):
            for w in product(range(1,5),repeat=n):
                x,m=f.cylinder(w);y,N=f.target_class(w)
                self.assertEqual(f.apply(w,x)%N,y)
                for j in range(n+1):
                    a,b=f.cylinder(w[:j])
                    self.assertEqual(x%b,a)
                    a,b=f.target_class(w[j:])
                    self.assertEqual(y%b,a)
                self.assertTrue(all(0<=t<=1 for t in f.plot_projection(w)[:2]))
        for n in range(1,20):
            self.assertEqual(f.cylinder((1,)*n)[0],2**(n+1)-1)
            self.assertEqual(f.periodic((1,)*n),-1)

    def test_local_transport_and_interval(self):
        for w in [(),(1,),(2,),(3,),(1,1,2),(4,1,3,2,2)]:
            x,dx,y,dy=f.lattice(w);A=sum(w);n=len(w)
            for k in [0,2,123]:
                s=x+dx*k;t=y+dy*k
                for b3 in [0,1,5]:
                    depths={2:A+3,3:b3,5:2,7:1,23:2,29:1}
                    r=f.make_report(s,depths)
                    out=f.local_transport(w,r,A+3,b3)
                    self.assertEqual(out,f.make_report(t,{2:3,3:b3+n,5:2,7:1,23:2,29:1}))
                    self.assertEqual(f.local_inverse(w,out),r)
                    a,M=f.fold_report(r);z,N=f.fold_report(out)
                    self.assertEqual(F(N,M),F(3**n,2**A))
                    lo,hi=s-F(M-1,2),s+F(M-1,2)
                    self.assertEqual(f.fold_interval(a,M,lo,hi),s)
                    self.assertEqual(f.fold_interval(z,N,f.apply(w,lo),f.apply(w,hi)),t)
        with self.assertRaises(ValueError):f.fold_interval(0,5,0,5)
        with self.assertRaises(ValueError):f.fold_interval(1,9,2,3)

    def test_mutation_and_odd_blind_fiber(self):
        w=(1,1,2);r=f.make_report(7,{2:6,3:2,5:1,7:1})
        out=f.local_transport(w,r,6,2)
        mutated=dict(r);mutated[5]=((r[5][0]+1)%5,1)
        other=f.local_transport(w,mutated,6,2)
        self.assertNotEqual(out[5],other[5])
        self.assertEqual(out[2],other[2]);self.assertEqual(out[3],other[3])
        bad=dict(r);bad[2]=((r[2][0]+2**sum(w))%2**6,6)
        with self.assertRaises(ValueError):f.local_transport(w,bad,6,2)
        bad=dict(out);bad[3]=((out[3][0]+1)%3**out[3][1],out[3][1])
        with self.assertRaises(ValueError):f.local_inverse(w,bad)

    def test_native_prime_admission(self):
        w=(1,1,2)
        j,R,D,K,lanes,r=f.native_admission(7,w,0,32000000)
        self.assertEqual(j,4);self.assertEqual(D,7402395)
        self.assertEqual(f.fold_interval(*f.fold_report(r),0,32000000),7)
        out=f.local_transport(w,r,r[2][1],r[3][1])
        self.assertEqual(f.fold_interval(*f.fold_report(out),f.apply(w,0),f.apply(w,32000000)),13)
        with self.assertRaises(ValueError):f.native_admission(7,w,0,32000000,max_rows=3)
        with self.assertRaises(ValueError):f.native_admission(15,(1,1,1,1),0,32000000)

if __name__=='__main__':unittest.main()
