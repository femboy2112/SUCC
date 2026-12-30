import unittest
from fractions import Fraction as F
from itertools import product
from math import floor
from observational_succ.talisman_congruence_exhaustion import *
from observational_succ.talisman_transcendence import conductor_tower
from observational_succ.talisman_overlap import certified_bank,prime

class CongruenceExhaustionTests(unittest.TestCase):
    def test_exact_product_and_grid_offset(self):
        R=(Readout(0,F(-3,7),16),Readout(1,F(19,13),16),Readout(2,F(-23,17),16))
        for edges in ([(0,1)],[(0,1),(1,2)],[(0,1),(1,2),(2,0)],[]):
            pred=lambda labels: all(labels[a]==labels[b] for a,b in edges)
            S=1031;shift=F(-2,9)
            v,n,rows,atoms=interval_census(R,pred,S,shift)
            self.assertEqual(v,separated_probability(R,edges))
            self.assertEqual(n,sum(pred(tuple(r.label(shift+F(j,S)) for r in R)) for j in range(S)))
            self.assertLessEqual(abs(F(n,S)-v),F(atoms,S))
            self.assertEqual(n,sum(x[2] for x in rows))

    def test_arbitrary_fixed_labels_and_overlap_mutation(self):
        R=(Readout(0,F(1,16),16),Readout(1,F(1,3),16))
        for labels in ((0,0),(15,0),(0,15),(6,11)):
            v,n,_,_=interval_census(R,lambda x:x==labels,257)
            self.assertEqual(v,F(1,256))
        R=(Readout(0,F(0),256),Readout(1,F(0),256))
        self.assertEqual(interval_census(R,lambda x:x==(0,255),127)[0],0)
        with self.assertRaises(ValueError):separated_probability(R,[(0,1)])

    def test_half_open_seams(self):
        R=(Readout(0,F(0),16),)
        v,n,rows,_=interval_census(R,lambda w:w==(0,),16)
        self.assertEqual((v,n),(F(1,16),1))
        self.assertEqual(rows[0][:3],(F(0),F(1,16),1))
        self.assertEqual(interval_census(R,lambda w:w==(15,),16)[1],1)

    def test_odd_grid_rebase(self):
        S=97;shift=F(2,13);age=23
        local=(Readout(0,F(3,7),16),Readout(1,F(-5,13),16))
        pred=lambda w:w[0]==w[1]
        global_R=tuple(Readout(age+r.age,r.offset,r.M) for r in local)
        direct=sum(pred(tuple(r.label(shift+F(j,S)) for r in global_R)) for j in range(S))
        v,n,_,_=interval_census(local,pred,S,16**age*shift)
        self.assertEqual(n,direct)
        self.assertEqual(v,F(1,16))
        with self.assertRaises(ValueError):exceptional_grid_bound(4,4,16,4)

    def test_long_lag_moments(self):
        B=L=4;M=16;H=1;S=65537
        R=tuple(Readout(i,F(i,7),M) for i in range(B))
        cuts=sorted({F(0),F(1),*(u for r in R for u in r.breaks())})
        edges=tuple((a,b) for a in range(B) for b in range(a+H+1,B))
        first=second=F(0);m=long_lag_moments(B,L,M,H,S)
        for a,b in zip(cuts,cuts[1:]):
            labels=tuple(r.label(a) for r in R)
            f=F(2*M,B*L)*sum(labels[i]==labels[j] for i,j in edges)
            first+=(b-a)*f;second+=(b-a)*(f-m["mean"])**2
        self.assertEqual(first,m["mean"])
        # For h=1 every distinct edge pair has rank two.
        self.assertEqual(second,F(2*M,B*L)**2*len(edges)*F(1,M)*(1-F(1,M)))
        self.assertLessEqual(second,m["haar_variance"])
        with self.assertRaises(ValueError):long_lag_moments(8,4,256,1,S)

    def test_tail_threshold(self):
        h,s,t,p,q=occupation_threshold(2**20,2**12,16)
        self.assertEqual((h,s,t),(1,4096,1024))
        self.assertLess(p,F(1,10**20))
        self.assertLess(q,4)
        self.assertEqual(exceptional_grid_bound(4,4,16,3)["grid"],1)

    def test_native_same_force_lock_and_run(self):
        B,L,K=epoch(8);M=word_aperture(K);T=conductor_tower(2*B+10)
        D,E,S,P,Q=native_fiber(T,B,K,L,certified_bank(4*B))
        shift,k,err,cap,W=lock_entry(T,B,S,M)
        self.assertNotEqual(shift%1,0)
        self.assertEqual((D*shift)%E,0)
        self.assertTrue(all(x.residue==M-1 for x in W))
        self.assertEqual(collision_counts(W,L,1)["charge"],M)
        self.assertGreater(err[0],0)
        self.assertLess(err[1],cap[0]/16**(B-1))
        self.assertEqual(exceptional_grid_bound(B,L,M,S)["local_atom_bound"],1+M*(16**L-1)//15)
        self.assertEqual(len(native_carry_run(W,1)),B-1)
        self.assertNotEqual(W[0].scaled,T[B].scaled)
        for a,b in zip(W,W[1:]):
            self.assertEqual(b.scaled,16*(b.D//a.D)*a.scaled+T[b.clock].increment)
        A=translated_words(T,B,M)
        self.assertEqual(A[0].scaled,T[B].scaled)
        with self.assertRaises(ValueError):lock_entry(T,B,1,M)

    def test_native_ridge_and_force_gap(self):
        T=conductor_tower(512);M=256
        W=tuple(raw_word(t.n,t.D,t.scaled,M) for t in T[128:])
        seen=0
        for d in range(1,20):
            marks=native_carry_run(W,d)
            self.assertEqual(len(marks),sum(a.residue==b.residue for a,b in zip(W,W[d:])))
            seen+=len(marks)
        self.assertGreater(seen,0)

    def test_native_fresh_prime_not_integer(self):
        T=conductor_tower(128);M=256
        W=tuple(raw_word(t.n,t.D,t.scaled,M) for t in T)
        for n in range(12,90):
            for d in range(1,5):
                for birth in range(n+1,n+d+1):
                    p=8*birth-3
                    if not prime(p) or p<=4*(n+d):continue
                    _,_,unit,e=fresh_prime_mark(W[n],W[n+d],p,birth)
                    self.assertTrue(unit)
                    self.assertNotEqual(e,0)
                    with self.assertRaises(ValueError):fresh_prime_mark(W[n],W[n+d],p+2,birth)
