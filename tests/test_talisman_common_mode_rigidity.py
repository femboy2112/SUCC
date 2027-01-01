import unittest
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_common_mode_rigidity import *


def plus(x,n):
    xs=[x];w=[]
    for i in range(n):
        y=3*x+1;a=0
        while y%2==0:y//=2;a+=1
        w.append(a);xs.append(y);x=y
    return tuple(xs),tuple(w)


def minus(z,n):
    z=F(z);xs=[z];w=[]
    for _ in range(n):
        y=3*z-1
        if not y or y.denominator%2==0:raise ValueError("not odd rational")
        a=0
        while y.numerator%2==0:y/=2;a+=1
        if not a:raise ValueError("not odd rational")
        w.append(a);xs.append(y);z=y
    return tuple(xs),tuple(w)


class CommonModeRigidity(unittest.TestCase):
    def test_exact_dual_fibers_and_lock(self):
        for x in range(1,256,2):
            xs,w=plus(x,8);G=gamma_word(w);P,H=G["P"],G["H"]
            # Positive integer complement: choose k larger than source quotient.
            k=x//(2*P)+1
            T=lattice_shadow(x,w,k,1)
            zs,v=minus(T["source"],8);self.assertEqual(v,w)
            self.assertEqual(zs[-1],2*H*k-xs[-1])
            self.assertEqual(T["trace"]["shadow_states"],zs)
            self.assertEqual(rational_lock(x,w,T["source"])["matched"],8)
            for z in (F(1),F(3,5),F(5,7),F(1,2),F(2)):
                R=rational_lock(x,w,z)
                if R["screen"]["odd_2adic"]:
                    i=0;u=z
                    for a in w:
                        v=3*u-1
                        if not v:break
                        b=0
                        while v.numerator%2==0:v/=2;b+=1
                        if b!=a:break
                        i+=1;u=v
                    self.assertEqual(i,R["matched"])
        with self.assertRaises(ValueError):lattice_shadow(27,(1,),1,1)

    def test_integer_terminal_anchors_and_denominator(self):
        for x in (1,3,7,27,233,703,6171,837799):
            xs,w=plus(x,24)
            for n in (1,4,12,24):
                for t in (-1,1,3,5):
                    T=terminal_anchor(x,w[:n],t)
                    zs,v=minus(T["source"],n)
                    self.assertEqual(v,w[:n]);self.assertEqual(zs[-1],t)
                    self.assertEqual(T["denominator"],3**n//gcd(3**n,xs[n]+t))
                    if t>0:self.assertTrue(all(z>0 for z in zs))
                self.assertEqual(terminal_anchor(x,w[:n],3)["denominator"],3**n)
            A=common_mode_history(x,24)
            for i,row in enumerate(A["rows"],1):
                self.assertEqual(max(z["denominator"] for z in row["shadows"]),3**i)
                for z in row["shadows"]:
                    if not z["zero"]:self.assertGreaterEqual(z["denominator"],F(2**i,x+1))
        A=common_mode_history(1,12)
        self.assertEqual(tuple(r["shadows"][1]["denominator"] for r in A["rows"]),tuple(3**i for i in range(1,13)))

    def test_bounded_near_threshold_shadow_and_price(self):
        for x in (1,3,27,233,703,6171,837799):
            xs,w=plus(x,32);G=gamma_word(w);S=F(G["C"],G["H"])
            R=bounded_shadow(x,w,S+1)
            if R["status"]=="compatible":
                q=R["denominator"];z=R["source"]
                self.assertEqual(gcd(q,6),1)
                self.assertTrue(0<R["error"]<=1)
                self.assertEqual(R["lattice"]["diagonal_product_price"],1)
                self.assertEqual(R["lattice"]["common_local"]["primitive"],F(1,q))
                self.assertGreaterEqual(q*(x+z),2*G["P"])
                self.assertEqual(minus(z,32)[1],w)
                self.assertTrue(rational_lock(x,w,z)["screen"]["positive_compatible"])
        # fixed actual prefix, near-minimal positive terminal <1/3
        xs,w=plus(27,24);G=gamma_word(w);R=bounded_shadow(27,w,F(G["C"],G["H"])+1)
        self.assertEqual(R["status"],"compatible")
        self.assertLessEqual(R["terminal"],F(1,3))
        self.assertFalse(R["real_next_positive"])
        self.assertEqual(bounded_shadow(27,(1,),1)["status"],"no_k1")

    def test_marked_denominator_product_and_steady_control(self):
        for x,n,M in product((1,3,27,703),(8,16),(6,18)):
            A=common_mode_history(x,n);Z=denominator_zappa(A,M)
            reports=Z["native"]["native"]["native"]["native"]["native"]["reports"];weights=Z["weights"]
            for l,(a,b) in enumerate(((0,0),(0,1),(1,0),(1,1))):
                for k in range(3):
                    idx=lambda i:reports[i] if k==2 else reports[i][k]
                    bef=aft=f=F(0)
                    for i,j in product(range(n),repeat=2):
                        if i==j:continue
                        u=weights[i][a]*weights[j][b];v=weights[i+1][a]*weights[j+1][b]
                        old=int(idx(i)==idx(j));new=int(idx(i+1)==idx(j+1))
                        bef+=u*old;aft+=v*new;f+=u*(new-old)
                    L=Z["spectra"][0]
                    self.assertEqual((bef,aft,f),(L["before"][l][k],L["after"][l][k],L["frozen"][l][k]))
        R=denominator_zappa(common_mode_history(1,12),6)
        self.assertEqual(R["weights"][-1][1],F(1,3**12))

if __name__=="__main__":unittest.main()
