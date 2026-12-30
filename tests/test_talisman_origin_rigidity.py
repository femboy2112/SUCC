import unittest
from fractions import Fraction as F
from dataclasses import replace
from math import floor,lcm
from observational_succ.talisman_origin_rigidity import *

class OriginRigidityTests(unittest.TestCase):
    def test_word_gate_and_full_carry(self):
        K=2;M=word_aperture(K);N=8;L=4
        values=(F(0),F(1,M),F(0),F(2,M),F(-1,M),F(0),F(-1,M),F(0))
        words=tuple(raw_word(i,v.denominator,v.numerator,M) for i,v in enumerate(values))
        done=tuple(w.quotient+(i%2) for i,w in enumerate(words))
        r=count_atlas(words,done,L,K,H=1,pair_marks=True)
        brute=sum(a.residue==b.residue for j in range(0,N,L)
                  for a in words[j:j+L] for b in words[j:j+L])
        self.assertEqual(r["raw_sq"],brute)
        self.assertEqual(r["raw_charge"],r["diag_charge"]+r["short_charge"]+r["long_charge"])
        self.assertEqual(r["carry_count"],4)
        with self.assertRaises(ValueError):count_atlas(words,done[:-1]+(done[-1]+2,),L,K)
        # All hot, distinct, and terminal wrap.
        for vals in ([0]*8,list(range(8)),[M-1,0]*4):
            w=tuple(raw_word(n,M,z,M) for n,z in enumerate(vals))
            c=tuple(x.quotient+1 for x in w)
            r=count_atlas(w,c,L,K)
            self.assertEqual(r["raw_sq"],r["completed_sq"])

    def test_gamma_quotient_exact_and_mutation(self):
        T=conductor_tower(60);M=256
        W=tuple(raw_word(r.n,r.D,r.scaled,M) for r in T)
        for a,b,r in zip(W,W[1:],T[1:]):
            c=quotient_step(a,b,r.force)
            self.assertEqual((16*a.quotient+c)%M,b.residue)
            with self.assertRaises(ValueError):quotient_step(a,b,r.force+1)
        self.assertEqual(floor_bracket((F(3,8),F(4,8)),8),None)
        self.assertEqual(floor_bracket((F(3,8),F(31,80)),8),3)

    def test_lag_congruence_and_root_controls(self):
        T=conductor_tower(48);K=4;M=word_aperture(K)
        W=tuple(raw_word(r.n,r.D,r.scaled,M) for r in T)
        for i in range(2,36):
            for d in (1,2,5,9):
                fs=tuple(t.force for t in T[i+1:i+d+1])
                _,_,diff,match=lag_collision(W[i],W[i+d],fs)
                self.assertEqual(diff,W[i+d].quotient-W[i].quotient)
                self.assertEqual(match,W[i].residue==W[i+d].residue)
                with self.assertRaises(ValueError):lag_collision(W[i],W[i+d],fs[:-1]+(fs[-1]+1,))
        # Exact discrete roots: for uniform Q roots, first K energy=floor(K/Q).
        for Q in (1,2,4,8,16):
            K=8;M=word_aperture(K)
            W=tuple(raw_word(j,Q,j,M) for j in range(Q))
            r=count_atlas(W,tuple(w.quotient for w in W),Q,K)
            lo,hi=spectral_collision_bounds(r["completed_charge"])
            self.assertLessEqual(lo,1+K//Q)
            self.assertGreaterEqual(hi,1+K//Q)

    def test_flat_source_prefix_consistency(self):
        T=conductor_tower(240)
        a,x=flat_source(T,32,60)
        b,y=flat_source(T,32,100)
        self.assertEqual(a,b);self.assertEqual(x,y[:60])
        self.assertTrue(any(r.correction for r in y))
        self.assertTrue(all(not r.correction for r in y[:31]))
        for prev,r,t in zip((None,)+y[:-1],y,T[1:]):
            u=0 if prev is None else F(prev.scaled,prev.D)
            self.assertEqual(F(r.scaled,r.D),16*u+t.force+r.correction)
            self.assertEqual(r.D,t.D)
            if r.n>=32:self.assertLessEqual(max(map(abs,r.residual_interval)),F(1,16**r.n*r.correction_grid))

    def test_jet_rigidity_finite(self):
        p,q=native_rational()
        j=jet(p,q,8);self.assertEqual(j[:2],(0,0))
        for n in range(1,20):
            self.assertEqual(sum(F(c)*n**i for i,c in enumerate(p))/
                             sum(c*n**i for i,c in enumerate(q)),forcing(n))
        for i in range(len(p)):
            v=list(p);v[i]+=1
            self.assertNotEqual(jet(v,q,8),j)
        for i in range(len(q)):
            v=list(q);v[i]+=1
            self.assertNotEqual(jet(p,v,8),j)
        self.assertEqual(jet(tuple(2*x for x in p),tuple(2*x for x in q),8),j)
        for e in (F(1,225),F(-1,1000),F(2,17)):
            a,b,x,y,_=sharp_jet_alias(e)
            self.assertEqual(x[:8],y[:8])
            self.assertNotEqual(x[8],y[8])

    def test_flat_verified_positive_at_explicit_cut(self):
        T=conductor_tower(300)
        _,v=flat_source(T,128,180)
        self.assertGreater(T[15].D,544*(8*13001)**2)
        self.assertTrue(all(r.modified_force>0 for r in v))
        # New top prime exponent mark is unchanged at each birth.
        from observational_succ.talisman_overlap import prime
        from observational_succ.talisman_composition import p_unit
        for r,t,prev in zip(v,T[1:],T):
            for p in range(3,8*r.n+1,2):
                if t.ratio%p or not prime(p):continue
                e=1;d=t.D
                while d%p==0:d//=p;e*=p
                self.assertEqual(p_unit(e*F(r.scaled,r.D),p),p_unit(e*F(t.scaled,t.D),p))
