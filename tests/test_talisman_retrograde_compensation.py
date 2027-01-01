import unittest
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_retrograde_compensation import *
from observational_succ.talisman_primitive_compensation import alias


def inverse_integer_count(word,t):
    q=t;k=0
    for a in reversed(word):
        num=2**a*q+1
        if num%3:break
        q=num//3;k+=1
    return k


class Retrograde(unittest.TestCase):
    def test_anchor_distance_and_overlap(self):
        for eta,a in product((-1,1),range(1,129)):
            d=anchor_offset(eta,a);t=d["rebased_anchor"];sig=d["new_sign"]
            self.assertEqual(3*t,1+sig*2**a)
            self.assertEqual(d["depth"],None if t==eta else vp(t-eta,3))
            if t!=eta:
                wrong=2 if eta==1 else 1
                # At multiples of the correct threshold resonance, the wrong offset fails.
                if d["depth"]>0:self.assertNotEqual(vp(a-wrong,3) if a!=wrong else None,d["depth"])
        for x in range(1,128,2):
            T=retrograde_trace(x,16);w=T["native"]["word"]
            for i,r in enumerate(T["transitions"]):
                c=0 if i==0 else inverse_integer_count(w[:i],r["old_sign"])
                cn=inverse_integer_count(w[:i+1],r["new_sign"])
                self.assertEqual((c,cn),(r["old_credit"],r["new_credit"]))
                self.assertEqual(len(r["shared_clocks"]),min(c,cn-1))
                self.assertEqual(cn-c,1+len(r["unlocked_clocks"])-len(r["retired_clocks"]))
                if r["cross_overlap"]:self.assertGreaterEqual(abs(r["letter"]-r["offset"]["threshold"]),3**r["cross_overlap"])

    def test_hostile_resonance_and_steady(self):
        for k in (3,8,16,32):
            for a,y in ((4,1+2*3**k),(7,2*3**k-1)):
                B=backwards_native(y,k,a);T=retrograde_trace(B["origin"],k)
                r=T["transitions"][-1]
                self.assertEqual(T["native"]["word"],B["word"])
                self.assertEqual((r["old_credit"],r["new_credit"],len(r["shared_clocks"]),len(r["unlocked_clocks"])),(1,k,1,k-2))
                self.assertEqual(r["cross_overlap"],int(a==4))
                self.assertTrue(all(t["old"]!=t["new"] for t in r["overlap_witnesses"]))
        T=retrograde_trace(1,24)
        self.assertEqual(T["primitive_variation"],0);self.assertEqual(T["primitive_traffic"],0)
        self.assertEqual(tuple(r["new_credit"] for r in T["transitions"]),tuple(range(1,25)))
        T=retrograde_trace(27,64)
        self.assertTrue(any(r["parent_target"]["state"]==1 for r in T["transitions"]))
        self.assertTrue(all(r["variation"]==0 for r in T["transitions"] if r["parent_source"]["state"]==1))
        for k in (4,12,32):
            T=retrograde_trace(2**(k+1)-1,k);self.assertEqual(T["native"]["word"],(1,)*k)
            self.assertTrue(all(r["case"]=="homogeneous" for r in T["transitions"][1:]))
            self.assertTrue(all(r["cross_overlap"]==0 for r in T["transitions"]))

    def test_path_green_lag_and_tail(self):
        for m in range(1,25):
            P=path_spectrum(m);D=[[F(abs(i-j)) for j in range(m)] for i in range(m)]
            means=[sum(r)/m for r in D];grand=sum(means)/m
            G=[[-(D[i][j]-means[i]-means[j]+grand)/2 for j in range(m)] for i in range(m)]
            self.assertEqual(sum(G[i][i] for i in range(m)),P["green_trace"])
            self.assertEqual(P["normalized_trace"],F(m*m-1,6*m*m))
            for i,j in product(range(m),repeat=2):
                neigh=[q for q in (i-1,i+1) if 0<=q<m]
                self.assertEqual(sum(G[i][j]-G[q][j] for q in neigh),F(int(i==j))-F(1,m))
            self.assertEqual(path_spectrum(m+1)["rz2"]-2*P["rz2"]+path_spectrum(m-1)["rz2"],F(1,m*m))
        for M in (0,1,4,12):
            partial=sum((F(2*j+3,2**j)*shell_bound(j)["cap"] for j in range(5*M,5*M+50)),F(0))
            self.assertGreaterEqual(retrograde_tail(M),partial)
            self.assertGreater(retrograde_tail(M),retrograde_tail(M+1))

    def test_marked_credit_zappa_and_alias(self):
        for x,n,M in product((1,27,703),(6,12),(6,18)):
            T=retrograde_history(x,n);Z=retrograde_zappa(T,M)
            reports=Z["native"]["native"]["native"]["native"]["native"]["native"]["native"]["reports"];w=Z["weights"]
            for l,(a,b) in enumerate(((0,0),(0,1),(1,0),(1,1))):
                for k in range(3):
                    f=lambda i:reports[i] if k==2 else reports[i][k]
                    old=new=fr=F(0)
                    for i,j in product(range(n),repeat=2):
                        if i==j:continue
                        u=w[i][a]*w[j][b];v=w[i+1][a]*w[j+1][b]
                        I=int(f(i)==f(j));J=int(f(i+1)==f(j+1))
                        old+=u*I;new+=v*J;fr+=u*(J-I)
                    L=Z["spectra"][0];self.assertEqual((old,new,fr),(L["before"][l][k],L["after"][l][k],L["frozen"][l][k]))
                    if x==1:self.assertEqual((old,new,fr),(0,0,0))
        A=alias(27,8,6,3);R,S=retrograde_trace(27,8),retrograde_trace(A["alias"],8)
        self.assertEqual(tuple(r["shared_clocks"] for r in R["transitions"]),tuple(r["shared_clocks"] for r in S["transitions"]))
        self.assertNotEqual(R["weights"],S["weights"])

if __name__=="__main__":unittest.main()
