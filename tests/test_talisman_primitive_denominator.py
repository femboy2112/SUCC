import unittest
from fractions import Fraction as F
from itertools import product
from math import gcd
from observational_succ.talisman_primitive_denominator import *
from observational_succ.talisman_causal_machine import cylinder
from observational_succ.talisman_primitive_compensation import alias


class PrimitiveDenominator(unittest.TestCase):
    def test_reverse_integer_suffix(self):
        for n in range(1,5):
            for w in product((1,2,3,4),repeat=n):
                G=gamma_word(w);x=cylinder(G)["residue"];y=check_word(x,w)[-1]
                for t in (-1,1,3):
                    r=reverse_capacity(w,t);q=G["H"]//gcd(G["H"],y+t)
                    self.assertEqual(r["denominator"],q)
                    self.assertEqual(r["source"],F(G["C"]+G["P"]*t,G["H"]))
                    self.assertEqual(r["integer_suffix"],n-vp(q,3))
                    if r["first_fraction"] is not None:
                        self.assertTrue(all(z["denominator"]==3**(i+1) for i,z in enumerate(r["rows"][r["integer_suffix"]:])))
        with self.assertRaises(ValueError):reverse_capacity((1,),2)

    def test_group_extension_and_relative_price(self):
        for x in range(1,128,2):
            r=capacity_trace(x,16)
            for i,row in enumerate(r["rows"]):
                H=row["H"];u,v=row["rails"];P=row["P"];pi=row["primitive_max"]
                self.assertEqual(gcd(H,gcd(u["residue"],v["residue"])),1)
                self.assertEqual(u["residue"],(P*(row["state"]-1))%H)
                self.assertEqual(v["residue"],(P*(row["state"]+1))%H)
                self.assertEqual(row["normalized_full_pole"],row["Q"]*pi)
                if i:
                    tr=row["transition"];p=r["rows"][i-1]
                    for j,d in enumerate(tr["extensions"]):
                        self.assertEqual(d["new_residue"],(3*p["rails"][j]["residue"]+p["P"]*d["carry"])%H)
                        wrong=(4-2**(tr["letter"]+1),2**(tr["letter"]+1)-2)[j]
                        self.assertNotEqual(d["quotient_trit"],p["P"]*wrong%3)
                    self.assertEqual(sum(t["quotient_trit"]!=0 for t in tr["extensions"]),1)
            self.assertTrue(all(s<=3*(x+1)**2 for s in r["sums"]))
        # Same terminal and capacity from distinct valuation words.
        a,b=capacity_trace(3,1),capacity_trace(13,1)
        self.assertNotEqual(a["word"],b["word"])
        self.assertEqual(a["rows"][-1]["state"],b["rows"][-1]["state"])
        self.assertEqual(tuple(z["residue"] for z in a["rows"][-1]["rails"]),tuple(z["residue"] for z in b["rows"][-1]["rails"]))
        self.assertNotEqual(a["rows"][-1]["normalized_full_pole"],b["rows"][-1]["normalized_full_pole"])

    def test_steady_moving_source_and_price(self):
        r=capacity_trace(1,24)
        self.assertEqual(tuple(t["full_pole_ratio"] for t in r["rows"]),tuple(F(1,3**i) for i in range(25)))
        for k in (1,4,12,32):
            x=2**(k+1)-1;r=capacity_trace(x,k)
            self.assertEqual(r["word"],(1,)*k)
            self.assertTrue(all(t["rails"][1]["denominator"]==1 for t in r["rows"]))
            self.assertEqual(r["reverse"][1]["integer_suffix"],k)
        for x in (27,703,6171,837799):
            r=capacity_trace(x,24);B=F(r["rows"][-1]["C"],r["rows"][-1]["H"])+1
            L=bounded_relative_price(r,B)
            if L["lattice_slice"]["status"]=="compatible":
                self.assertLessEqual(F(r["rows"][-1]["primitive_max"],L["lattice_slice"]["denominator"]),L["uniform_ratio_cap"])
        a=alias(27,8,6,3)
        r,s=capacity_trace(27,8),capacity_trace(a["alias"],8)
        self.assertEqual(r["word"],s["word"])
        self.assertEqual(tuple(tuple(q["residue"] for q in t["rails"]) for t in r["rows"]),tuple(tuple(q["residue"] for q in t["rails"]) for t in s["rows"]))
        self.assertNotEqual(r["weights"],s["weights"])

    def test_absolute_pair_motion(self):
        for x,n,M in product((1,27,703),(6,12),(6,18)):
            T=denominator_capacity_history(x,n);Z=capacity_zappa(T,M)
            reports=Z["native"]["native"]["native"]["native"]["native"]["native"]["reports"]
            w=Z["weights"]
            for l,(a,b) in enumerate(((0,0),(0,1),(1,0),(1,1))):
                for k in range(3):
                    f=lambda i:reports[i] if k==2 else reports[i][k]
                    old=new=fr=so=sn=F(0)
                    for i,j in product(range(n),repeat=2):
                        if i==j:continue
                        u=w[i][a]*w[j][b];v=w[i+1][a]*w[j+1][b]
                        I=int(f(i)==f(j));J=int(f(i+1)==f(j+1))
                        old+=u*I;new+=v*J;fr+=u*(J-I)
                        rows=T["trace"]["rows"];r0=rows[i];r1=rows[j];s0=rows[i+1];s1=rows[j+1]
                        def independent(r,a,s,b):
                            p,q=r["rails"][a],s["rails"][b]
                            return not(p["zero"] or q["zero"]) and (F(p["numerator"],r["H"])-F(q["numerator"],s["H"])).denominator==1
                        so+=u*I*independent(r0,a,r1,b);sn+=v*J*independent(s0,a,s1,b)
                    L=Z["spectra"][0]
                    self.assertEqual((old,new,fr),(L["before"][l][k],L["after"][l][k],L["frozen"][l][k]))
                    U=Z["screened_spectra"][0]
                    self.assertEqual((so,sn),(U["before"][l][k],U["after"][l][k]))
                    if x==1:self.assertEqual((so,sn),(0,0))

if __name__=="__main__":unittest.main()
