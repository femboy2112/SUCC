import unittest
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_retrograde_resonance import *
from observational_succ.talisman_retrograde_compensation import backwards_native
from observational_succ.talisman_primitive_compensation import alias


def uncapped(x):
    a,y=odd_arrow(x)
    if x<=1 or x%3==0 or y==1:return None
    eta=-1 if x%3==1 else 1;sig=1 if a%2 else -1
    c=vp(x+eta,3);U=vp(y+sig,3)-1-c
    if U<1:return None
    return eta,a,c,U


class RetrogradeResonance(unittest.TestCase):
    def test_exact_cylinder_count_and_six_lifts(self):
        for eta,c,s in product(SIGNS,range(1,4),range(1,4)):
            a=(1 if eta==1 else 2)+3**c
            C=resonance_cylinder(eta,a,s);R=six_refinement(C)
            self.assertEqual(C["c"],c);self.assertEqual(C["odd_density"],F(1,2**a*3**(c+s)))
            for child in R["children"]:
                x=child["residue"]+child["modulus"] # live, not zero target
                d=uncapped(x);self.assertIsNotNone(d)
                self.assertEqual(d[:3],(eta,a,c));self.assertGreaterEqual(d[3],s)
                self.assertEqual(d[3]>=s+1,child["deeper_revelation"])
            self.assertEqual(sum(z["relative_mass"] for z in R["children"]),1)
        for lo,hi in ((1,2048),(1729,8192),(8192,16384)):
            vals=[v for x in range(lo|1,hi,2) if (v:=uncapped(x)) is not None]
            for r,s in product((1,2,3),range(1,5)):
                self.assertEqual(cylinder_count(lo,hi,r,s)["count"],sum(v[2]>=r and v[3]>=s for v in vals))
        self.assertEqual(zeta_scalar_bridge()["joint_refinement_mass"],F(1,6))
        self.assertEqual(zeta_scalar_bridge()["euler_product_2_3"],F(3,2))

    def test_density_tail_and_mutations(self):
        for r,s in product(range(1,4),range(1,5)):
            d=density_certificate(r,s,3);D=resonance_tail(r,s);J=D["first_shell"]
            self.assertLessEqual(d["lower"],d["upper"]);self.assertLessEqual(d["upper"],d["coarse"])
            self.assertLessEqual(d["coarse"]/2,F(1,2**J))
            actual=F(0)
            for j in range(max(J-1,1),min(J+7,22)):
                N=cylinder_count(2**j,2**(j+1),r,s)["count"]
                if j<J:self.assertEqual(N,0)
                actual+=F(min(N,shell_bound(j)["cap"]),2**j)
            self.assertLessEqual(actual,D["harmonic_cap"])
        C=resonance_cylinder(1,4,2)
        for shift in (C["binary_modulus"],2*C["ternary_modulus"]):
            x=C["residue"]+C["modulus"]+shift
            self.assertNotEqual(x%C["modulus"],C["residue"])
            d=uncapped(x);self.assertFalse(d and d[:3]==(1,4,1) and d[3]>=2)

    def test_residual_lifetime_and_hostile_families(self):
        for c,eta in product((1,2,3),SIGNS):
            a=(1 if eta==1 else 2)+3**c;k=c+7;y=1+2*3**k if a%2==0 else 2*3**k-1
            B=backwards_native(y,k,a);T=resonance_trace(B["origin"],k);r=T["rows"][-1]
            self.assertTrue(r["live_revelation"]);self.assertEqual(r["residual"]["ternary_depth"],c)
            self.assertEqual(r["formal_unlock"],k-c-1)
            self.assertEqual(r["charge"],2**((3**c-1)//2+k-c-1))
            self.assertEqual(r["residual"]["signed_residual"],2**r["residual"]["binary_depth"]*r["residual"]["primitive"]+r["residual"]["offset_unit"])
            for h in r["lifetime"]:self.assertLessEqual(k,h["deadline"])
        for x in range(1,128,2):
            T=resonance_trace(x,32)
            for r in T["rows"]:
                for h in r["lifetime"]:
                    self.assertLessEqual(r["parent"]["clock"]+1,h["deadline"])
                if r["live_revelation"]:
                    C=r["cylinder"];d=uncapped(r["parent"]["parent_source"]["state"])
                    self.assertGreaterEqual(d[3],r["formal_unlock"])
                    self.assertEqual(d[2],C["c"])
        root=resonance_trace(1,24);self.assertEqual(root["primitive_moment"],0)
        m=resonance_trace(27,48)
        self.assertTrue(any(r["residual"] and r["residual"]["zero_residual"] and not r["live_revelation"] and r["formal_unlock"]>0 for r in m["rows"]))

    def test_marked_charge_zappa_and_source_alias(self):
        for x,n,M in ((1,6,6),(27,12,18),(18207,24,6),(23679,32,18)):
            T=resonance_history(x,n);Z=resonance_zappa(T,M);w=Z["weights"]
            reports=Z["native"]["native"]["native"]["native"]["native"]["native"]["native"]["native"]["reports"]
            if x in (18207,23679):self.assertGreaterEqual(sum(bool(sum(t)) for t in w),2)
            for l,(a,b) in enumerate(product((0,1),repeat=2)):
                for k in range(3):
                    f=lambda i:reports[i] if k==2 else reports[i][k]
                    old=new=fr=F(0)
                    for i,j in product(range(n),repeat=2):
                        if i==j:continue
                        u=w[i][a]*w[j][b];v=w[i+1][a]*w[j+1][b];I=int(f(i)==f(j));J=int(f(i+1)==f(j+1))
                        old+=u*I;new+=v*J;fr+=u*(J-I)
                    L=Z["spectra"][0]
                    self.assertEqual((old,new,fr),(L["before"][l][k],L["after"][l][k],L["frozen"][l][k]))
        A=alias(18207,8,6,3);R,S=resonance_trace(18207,8),resonance_trace(A["alias"],8)
        self.assertEqual(tuple(r["formal_unlock"] for r in R["rows"]),tuple(r["formal_unlock"] for r in S["rows"]))
        self.assertNotEqual(R["weights"],S["weights"])

if __name__=="__main__":unittest.main()
