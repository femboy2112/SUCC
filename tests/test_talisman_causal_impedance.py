import unittest
from itertools import product
from fractions import Fraction as F
from math import prod
from observational_succ.talisman_causal_impedance import *


def direct(x,n):
    xs=[x];w=[]
    for i in range(n):
        y=3*x+1;a=0
        while y%2==0:y//=2;a+=1
        w.append(a);xs.append(y);x=y
    return tuple(xs),tuple(w)


class CausalImpedance(unittest.TestCase):
    def test_complete_language_and_origin_exhaustion(self):
        for n in range(5):
            for w in product((1,2,3),repeat=n):
                T=cylinder_tower(w);r=T["residue"];m=T["modulus"]
                self.assertEqual(direct(r,n)[1],w)
                for k in (0,2):
                    U=cylinder_tower(w,r+k*m)
                    self.assertEqual(U["exhausted"],k==0)
                if n<3:
                    self.assertEqual([x for x in range(1,m,2) if direct(x,n)[1]==w],[r])
        for x in range(1,1024,2):
            xs,w=direct(x,12);T=cylinder_tower(w,x)
            self.assertTrue(T["exhausted"])
            self.assertEqual(T["residue"],x)
            q=x//2
            for z in T["rows"]:
                self.assertEqual(q%2**z["letter"],z["digit"])
                q//=2**z["letter"]
                self.assertEqual(q,z["quotient"])
        with self.assertRaises(ValueError):cylinder_tower((1,),1)

    def test_infinite_completion_crucible(self):
        for n in (1,8,32,64):
            T=cylinder_tower((1,)*n)
            self.assertEqual(T["residue"],2**(n+1)-1)
            U=noninteger_language(n);R=U["tower"]
            self.assertEqual(direct(R["residue"],n)[1],R["gamma"]["word"])
            self.assertTrue(all(r["new_origin"]>r["rejected_origin"] for r in U["witness"]))
            self.assertEqual([i+1 for i,a in enumerate(R["gamma"]["word"]) if a>=3],
                             [2**i for i in range(n.bit_length()) if 2**i<=n])
        self.assertEqual(cylinder_tower((2,)*32)["residue"],1)

    def test_independent_rank_and_impedance(self):
        for L,m in product((1,2,11,100),(1,2,5,20)):
            for stride in (1,5):
                xs=tuple(2*(L+stride*j)+1 for j in range(m))
                R=rank_envelope(xs[::-1])
                self.assertEqual(R["area"],sum(x-1 for x in xs))
                self.assertLess(R["gain"]**6,R["gain6_upper"])
                if stride==1:self.assertEqual(R["telescope"],R["gain6_upper"])
        for x in (1,3,7,27,233,703,6171,10087,99991,837799):
            R=response_history(x,24);xs,w=direct(x,24)
            self.assertEqual(R["raw_sources"],xs[:-1])
            self.assertEqual(R["gain"],prod((F(3*y+1,3*y) for y in xs[:-1]),start=F(1)))
            self.assertEqual(R["normalized_drive"],F(2**sum(w)*xs[-1],3**24)-x)
            if R["rank"]:self.assertGreaterEqual(R["source"]["stopped_exposure"],R["rank"]["primitive_floor"])
        with self.assertRaises(ValueError):rank_envelope((7,7))
        with self.assertRaises(ValueError):rank_envelope((1,3))

    def test_adelic_rank_refinement(self):
        for m,n in product((0,1,4,20),(0,1,5,12)):
            for initial in ((),(3,),(27,)):
                xs=initial+tuple(5+6*j for j in range(m))+tuple(7+6*j for j in range(n))
                if not xs:continue
                A=adelic_rank(xs)
                self.assertEqual(A["rails"][-1]["count"],m)
                self.assertEqual(A["rails"][1]["count"],n)
                self.assertLessEqual(A["rank"]["gain"]**18,A["gain18_upper"])
                if m:self.assertEqual(A["rails"][-1]["cap"],1+3*m)
                if n:self.assertEqual(A["rails"][1]["cap"],1+F(3*n,2))
        with self.assertRaises(ValueError):adelic_rank((5,9,7))

    def test_gamma_pressure_and_cycle_screen(self):
        for x in (3,27,703,6171,837799):
            R=response_history(x,24);q=F(1);sc=[]
            for z in R["rows"][:R["rank"]["turns"]]:
                sc.append(q);q*=F(2**z["letter"],3)
            for epsilon in (F(1,100),F(1,3),F(1),F(3)):
                C=gamma_pressure(R,epsilon)
                self.assertEqual(C["scales"],tuple(sc))
                self.assertEqual(C["count"],sum(t>=epsilon for t in sc))
                self.assertEqual(C["mass"],sum(sc))
        self.assertFalse(cycle_rank_screen(1,1,3)["necessary"])
        self.assertFalse(cycle_rank_screen(1,2,3)["necessary"])
        self.assertFalse(cycle_rank_screen(5,8,1001)["necessary"])
        with self.assertRaises(ValueError):gamma_pressure(response_history(1,8),1)

    def test_weighted_zappa_and_native_alias(self):
        for x,n,M in product((1,3,27,703,6171),(8,16),(6,18)):
            R=response_history(x,n);Z=response_zappa(R,M)
            reports=Z["native"]["native"]["reports"];xs,_=direct(x,n)
            for l in range(3):
                idx=lambda i: reports[i] if l==2 else reports[i][l]
                f=t=b=F(0)
                for i,j in product(range(n),repeat=2):
                    if i==j:continue
                    old=int(idx(i)==idx(j));new=int(idx(i+1)==idx(j+1));h=(i-j)**2
                    f+=F(new-old,9*xs[i]*xs[j]*h)
                    b+=F(old,9*xs[i]*xs[j]*h)
                    t+=F(new,9*xs[i+1]*xs[j+1]*h)
                self.assertEqual((f,t,b),(Z["spectra"][2]["frozen"][l],
                                           Z["spectra"][2]["after"][l],Z["spectra"][2]["before"][l]))
        A=alias(27,12,6,2)
        R=response_history(27,12);S=response_history(A["alias"],12)
        Z=response_zappa(R,6);W=response_zappa(S,6)
        self.assertEqual(Z["native"]["native"]["reports"],W["native"]["native"]["reports"])
        self.assertEqual(R["source"]["gamma"],S["source"]["gamma"])
        self.assertNotEqual(R["raw_square"],S["raw_square"])
        self.assertNotEqual(R["gain"],S["gain"])
        self.assertEqual(response_history(1,12)["active_square"],0)

if __name__=="__main__":unittest.main()
