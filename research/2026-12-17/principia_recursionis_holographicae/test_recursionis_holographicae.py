import unittest
from fractions import Fraction as F
from itertools import product
from probe import (wc,do,hi,ar,pl,folded_gram,partition,sums,rect,
    meanenergy,gram_action,temporal,squared_root_gap_leq,radial,
    late_birth)

class Recursive(unittest.TestCase):
    def test_exact_folded_gram(self):
        for z in ([F(1,3),F(2,17),F(3,8)],hi.phase_rows(8)[2]):
            G,D=folded_gram(z)
            for n,m in product(range(len(z)),repeat=2):
                val=sum((pl.k(s*z[n]-t*z[m]) for s,t in product((1,2,4,8),repeat=2)),F())
                self.assertEqual(F(G[n][m],D),val)
            self.assertEqual(gram_action(sums(G),D),wc.action(z))

    def test_oriented_scalar_detail(self):
        # Independent exact scalar vector primitive (including odd lengths).
        for B in (3,4,7,8,15):
            v=[F((i*i+2*i)%7-3,5) for i in range(B)]
            D=25
            G=[[int(x*y*D) for y in v] for x in v]
            P=sums(G)
            for L in range(5):
                mean=v[:]
                for a,b in partition(B,L):
                    z=sum(v[a:b])/(b-a)
                    mean[a:b]=[z]*(b-a)
                h=[x-y for x,y in zip(v,mean)]
                d=sum((sum(h[:j])**2 for j in range(1,B+1)),F())/B**3
                rev=sum((sum(h[j:])**2 for j in range(B)),F())/B**3
                coarse=sum((sum(mean[:j])**2 for j in range(1,B+1)),F())/B**3
                got,resid,rin,ell=temporal(P,D,L)
                self.assertEqual(got,coarse)
                self.assertEqual(resid,d)
                self.assertEqual(resid,rev)
                self.assertLessEqual(d,F(ell,B)**2*rin)
                self.assertEqual(sum(h),0)

    def test_tree_budget(self):
        z=hi.phase_rows(16)[2]
        G,D=folded_gram(z);P=sums(G)
        for a,b in partition(len(z),2):
            c=(a+b)//2;alpha=F(c-a,b-a)
            left=meanenergy(P,D,a,c);right=meanenergy(P,D,c,b)
            root=meanenergy(P,D,a,b)
            cross=F(rect(P,a,c,c,b),D*(c-a)*(b-c))
            self.assertEqual(root+alpha*(1-alpha)*(left+right-2*cross),
                             alpha*left+(1-alpha)*right)
            self.assertEqual(root-alpha**2*left-(1-alpha)**2*right,
                             2*alpha*(1-alpha)*cross)

    def test_selected_radial(self):
        for B in (8,16,32):
            _,_,z,s=hi.phase_rows(B)
            for xs in (z,s,[F()]*B):
                radial(xs,3)
        # Constant orbit exactly saturates contraction with nonzero primitive root.
        x=radial([F()]*8,2)
        self.assertEqual(x[0]['inherited_energy_floor_ppb'],10**9//6)
        self.assertEqual(x[1]['inherited_energy_floor_ppb'],10**9//(6*256))

    def test_radical_gap(self):
        self.assertTrue(squared_root_gap_leq(F(4),F(1),F(1)))
        self.assertFalse(squared_root_gap_leq(F(4),F(1),F(1,2)))

    def test_reference_half_energy(self):
        B=2
        total=[F(),F(),F(),F()]
        for w in range(16**B):
            G,D=folded_gram(wc.word_rows(B,w));P=sums(G)
            x=meanenergy(P,D,0,2)
            y=meanenergy(P,D,0,1);z=meanenergy(P,D,1,2)
            total[0]+=x;total[1]+=y;total[2]+=z;total[3]+=x-(y+z)/4
        self.assertEqual([x/16**B for x in total],[F(1,2),F(1),F(1),F()])

    def test_reference_conditioned_defect(self):
        R=16**2;ps=(5,7,11);a=7
        bank=[0]*R
        for j in range(5*7*11):
            if all(j%p for p in ps):
                bank[(a-j)*pow(5*7*11,-1,R)%R]+=1
        total=F();phi=(5-1)*(7-1)*(11-1)
        for w,c in enumerate(bank):
            G,D=folded_gram(wc.word_rows(2,w));P=sums(G)
            defect=meanenergy(P,D,0,2)-(meanenergy(P,D,0,1)+meanenergy(P,D,1,2))/4
            total+=c*defect/phi
        self.assertLessEqual(abs(total),4*wc.tv_bound(R,ps))

    def test_late_birth_actual_average(self):
        B=8;t=16;p=31;N=2*B
        rows=[]
        for j in range(p):
            data=wc.history(B,{t:(j,p)})
            z=[(data[7][n+1]/16)%1 for n in range(B,N)]
            rows.append(z)
        self.assertTrue(all(z[:-1]==rows[0][:-1] for z in rows))
        vals=[wc.action(z) for z in rows]
        mean=sum(vals,F())/p
        self.assertTrue(all(abs(x-mean)<=F(16,B*B) for x in vals))
        for n in (8,16,32):
            late_birth(n)

    def test_single_digit_sensitivity(self):
        for B,w,j,v in product((2,3,4),(0,1,7,21),range(2),(1,7,15)):
            w2=w-w//16**j%16*16**j+v*16**j
            a=wc.action(wc.word_rows(B,w));b=wc.action(wc.word_rows(B,w2))
            self.assertTrue(squared_root_gap_leq(a,b,F(14**2,B**2)))

    def test_hostile_coarse_mode(self):
        B=64
        _,_,z,shadow=hi.phase_rows(B)
        G,D=folded_gram(shadow);P=sums(G)
        f=gram_action(P,D)
        coarse,resid,_,_=temporal(P,D,4)
        self.assertGreater(f,F(1,4))
        self.assertGreater(coarse,F(1,4))
        self.assertTrue(squared_root_gap_leq(f,coarse,resid))
        radial(shadow,3)


if __name__=='__main__':
    unittest.main()
