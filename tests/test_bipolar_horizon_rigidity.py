import importlib.util
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random
import sys
import unittest

path=Path(__file__).resolve().parents[1]/"research/2026-12-30/principia_renormalizationis_horizontis_bipolaris/horizons.py"
s=importlib.util.spec_from_file_location("bipolar_horizon_rigidity",path)
h=importlib.util.module_from_spec(s);sys.modules[s.name]=h;s.loader.exec_module(h)


def literal(x):
    z=3*x+1;a=0
    while z%2==0:z//=2;a+=1
    return z,a


def v(x,p):
    if x==0:return None
    k=0
    while x%p==0:x//=p;k+=1
    return k


class BipolarHorizons(unittest.TestCase):
    def test_character_projectors_and_temporal_change(self):
        for p,d in ((2,6),(3,4)):
            for x in range(-95,96):
                z=h.shells(x,p,d)
                a=[p**j*int(x%p**j==0)-1 for j in range(d+1)]
                self.assertEqual(z,tuple(b-c for c,b in zip(a,a[1:])))
                n=v(x,p)
                if n is not None and n<d:self.assertEqual(sum(map(abs,z)),2*p**n-1)
                else:self.assertEqual(sum(map(abs,z)),p**d-1)
            for x,y in product(range(-16,17),repeat=2):
                t=h.temporal_current(x,y,p,d)
                self.assertEqual(t,tuple(p**j*(int(y%p**j==0)-int(x%p**j==0)) for j in range(1,d+1)))

    def test_actual_pair_arithmetic(self):
        counts=[0]*5
        for x,y in product(range(1,114,2),repeat=2):
            if x==y:continue
            e=h.crossing(x,y);X,a=literal(x);Y,b=literal(y)
            self.assertEqual((e.X,e.Y,e.left["a"],e.right["a"]),(X,Y,a,b))
            self.assertEqual((e.binary,e.ternary,e.next_binary,e.next_ternary),
                             (v(x-y,2),v(x-y,3),v(X-Y,2),v(X-Y,3)))
            K=(2**b-2**min(a,b))*Y-(2**a-2**min(a,b))*X
            self.assertEqual(e.carry,K)
            self.assertEqual(e.correction,F(2**min(a,b)*(X-Y),3*(x-y)))
            if a==b:counts[0]+=1
            else:
                counts[1]+=1
                if not X-Y:counts[2]+=1
                elif (e.ternary+1)==e.ternary_lte:counts[3]+=1
                else:counts[4]+=1
        self.assertTrue(all(counts))

    def test_hostile_joint_recharge_and_merger(self):
        for k,j in product((1,2,7,25,60),(1,2,5,14)):
            x=3+2**(k+1)*3**(j-1);y=13
            e=h.crossing(x,y)
            self.assertEqual((e.left["a"],e.right["a"]),(1,3))
            self.assertEqual((e.binary,e.next_binary,e.next_ternary),(1,k,j))
            self.assertEqual(e.carry,
                             (2**3-2)*e.Y)
        e=h.crossing(3,13)
        self.assertTrue(e.merged)
        self.assertEqual(e.correction,0)
        self.assertIsNone(e.binary_recharge)
        a=h.comparison(3,13,6)
        self.assertEqual((a.stopped,a.prefix_nonmerge,a.correction_product),(1,0,1))
        with self.assertRaises(ValueError):h.crossing(5,5)

    def test_single_source_and_independent_gamma(self):
        rng=Random(732093)
        cases=[(27,1,40),(703,1,45),(10087,1,60),(1,1,10)]
        cases += [(2*rng.randrange(1,2**40)+1,rng.randrange(1,5),30) for _ in range(96)]
        for x,lag,n in cases:
            a=h.self_lag(x,lag,n)
            ys=[x];aa=[]
            for _ in range(n+lag):
                z,k=literal(ys[-1]);ys.append(z);aa.append(k)
            self.assertEqual(tuple(f.x for f in a.chronological_frames),tuple(ys))
            stop=next((j for j in range(n+1) if ys[j]==ys[j+lag]),None)
            self.assertEqual(a.stopped,stop)
            N=n if stop is None else max(0,stop-1)
            self.assertEqual(a.prefix_nonmerge,N)
            c=b=0;P=Q=1
            self.assertEqual(a.C_delta[0],0);self.assertEqual(a.B_delta[0],0)
            for j in range(n):
                c=3*c+P-Q
                b=3*b+P*(2-2**(aa[j]-1))-Q*(2-2**(aa[j+lag]-1))
                P*=2**aa[j];Q*=2**aa[j+lag]
                self.assertEqual((a.C_delta[j+1],a.B_delta[j+1]),(c,b))
            if x!=ys[lag]:
                delta0=x-ys[lag];delta=ys[N]-ys[N+lag]
                u,v0=v(delta0,2),v(delta0,3)
                U,V=v(delta,2),v(delta,3)
                C=sum(min(aa[j],aa[j+lag]) for j in range(N))
                self.assertEqual(a.recharge2,U-u+C)
                self.assertEqual(a.signed_loss3,v0+N-V)
                self.assertEqual(a.correction_product,F(delta*2**C,delta0*3**N))
                self.assertLessEqual(2**(a.recharge2+u),4**N*max(x,ys[lag]))
                self.assertGreater(F(max(x,ys[lag])+1)*F(3)**a.signed_loss3,
                                   3**v0*2**(N+U))
                p=h.shared_prefix(a)
                if p["resolved"]:self.assertEqual(p["rank"]+p["crossing_rank"],u)
            self.assertEqual(h.dirichlet(a,0),a.recharge2)
            self.assertEqual(h.dirichlet(a,0,channel="ternary"),a.signed_loss3)
            self.assertEqual(h.dirichlet(a,0,channel="ternary_positive"),a.positive_loss3)
            self.assertGreaterEqual(h.dirichlet(a,1),0)

    def test_recharge_after_primary_exhaustion(self):
        for x,k,cost,stop in ((27,3,46,41),(703,7,63,62),(10087,11,88,81)):
            a=h.self_lag(x,1,96)
            self.assertEqual(next(i for i,f in enumerate(a.left_frames) if not f.q),k)
            self.assertTrue(all(f.binary_birth==0 for f in a.left_frames[k+1:]))
            self.assertEqual(sum(e.binary_recharge for i,e in enumerate(a.steps)
                                 if i>=k and not e.merged),cost)
            self.assertEqual(a.stopped,stop)

    def test_repeated_blocks_and_first_mismatch(self):
        for labels in ((1,),(2,),(3,),(1,3),(2,1,4)):
            for r in (1,2,7,18):
                w=h.PP.word(labels*r)
                x=2*w.source(1)+1
                a=h.repeated_block(x,labels,r)
                self.assertFalse(a["cycle"])
                self.assertGreaterEqual(a["cut"],r*sum(labels)+1)
                self.assertEqual(v(a["reserves"][-1],3),v(a["E"],3)+r*len(labels))
                # Distinct sources in the same cylinder share the exact word.
                q=2*w.source(2)+1
                pair=h.comparison(x,q,len(labels)*r+10)
                first=h.shared_prefix(pair)
                self.assertTrue(first["resolved"])
                self.assertEqual(first["rank"]+first["crossing_rank"],v(x-q,2))
        self.assertTrue(h.repeated_block(1,(2,),8)["cycle"])
        with self.assertRaises(ValueError):h.repeated_block(3,(2,),2)

    def test_talisman_paid_censored_and_mutation(self):
        from dataclasses import replace
        for x,y in ((3,13),(3,7),(7,11),(3+2**8*3**4,13),(31,63)):
            e=h.crossing(x,y)
            for b,d in ((3,1),(5,3),(0,0),(8,4)):
                ep=h.first_birth(3,d) if d else 0
                r=h.paid_aperture(e,b,d,ep)
                self.assertTrue(r["binary_external"])
                for label,z,p,d0 in (("before2",e.delta,2,b),("after2",e.next_delta,2,b),
                                      ("before3",e.delta,3,d),("after3",e.next_delta,3,d)):
                    k=v(z,p)
                    self.assertEqual(r[label]["censored"],k is None or k>=d0)
                    self.assertEqual(r[label]["depth"],d0 if k is None else min(k,d0))
                if d:
                    with self.assertRaises(ValueError):h.paid_aperture(e,b,d,ep-1)
            with self.assertRaises(ValueError):h.paid_aperture(replace(e,carry=e.carry+1),3,2,h.first_birth(3,2))
        # Full finite residues cannot authenticate a merger in a hostile pair.
        e=h.crossing(3+2**9*3**5,13)
        r=h.paid_aperture(e,5,3,h.first_birth(3,3))
        self.assertTrue(r["after2"]["censored"] and r["after3"]["censored"])
        self.assertFalse(r["authenticated_merger"])

if __name__=="__main__":unittest.main()
