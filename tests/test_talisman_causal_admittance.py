import unittest
from fractions import Fraction as F
from itertools import product
from math import comb
from observational_succ.talisman_causal_admittance import *


def direct(x,n):
    xs=[x];w=[]
    for _ in range(n):
        y=3*x+1;a=0
        while y%2==0:y//=2;a+=1
        w.append(a);xs.append(y);x=y
    return tuple(xs),tuple(w)


class CausalAdmittance(unittest.TestCase):
    def test_exact_full_aperture_count(self):
        # Independent raw iteration on complete small dyadic apertures.
        for j in (0,4,5,6,9,10,11,12,13,14):
            B=shell_bound(j);k=B["clock"];m=B["m"];low=0;outputs=set()
            for x in range(1,B["aperture"],2):
                xs,w=direct(x,k)
                if sum(w)<=5*m:low+=1
                else:
                    self.assertLessEqual(xs[-1],B["high_roof"])
                    outputs.add(xs[-1])
            self.assertEqual(low,B["low"])
            self.assertLessEqual(len(outputs),B["high"])
        for m in range(1,7):
            # Direct composition count, sum 2^-A.
            self.assertEqual(low_mass(m),sum((F(comb(a-1,3*m-1),2**a)
                              for a in range(3*m,5*m+1)),F(0)))
        self.assertEqual(direct(3,1)[0][-1],direct(13,1)[0][-1])

    def test_harmonic_shell_and_tail(self):
        self.assertEqual(harmonic_tail(),F(171954853,2150997))
        self.assertLess(harmonic_tail(),80)
        self.assertLess(BETA**8,F(1,2));self.assertLess(ALPHA**8,F(1,2))
        for M in (0,1,4,16,64):
            self.assertLess(harmonic_tail(M+1),harmonic_tail(M))
            # Exact partial geometric majorant bounded by closed tail.
            observed=sum((F(shell_bound(j)["major"],2**j) for j in range(5*M,5*M+20)),F(0))
            self.assertLessEqual(observed,harmonic_tail(M))
        for x in (1,3,7,27,233,703,6171,10087,837799,670617279):
            xs,_=direct(x,100);seen=set();pre=[]
            for y in xs:
                if y in seen:break
                seen.add(y);pre.append(y)
            for W in (pre,pre[len(pre)//2:]):
                T=native_window(W);self.assertEqual(T["harmonic"],sum(F(1,y) for y in W))
                self.assertEqual(sum(r["observed"] for r in T["rows"]),len(W))
        for xs in ((3,13),(1,1),(5,7),()):
            with self.assertRaises(ValueError):native_window(xs)

    def test_normalized_primitive_and_gamma(self):
        for x,n in product((1,3,27,703,6171,837799),(8,24)):
            A=primitive_admittance(x,n);xs,w=direct(x,n);q=F(1)
            for i,r in enumerate(A["rows"]):
                self.assertEqual(r["scale"],q)
                self.assertEqual(r["normalized_height"],q*xs[i])
                self.assertEqual(r["rails"],(q*(xs[i]-1),q*(xs[i]+1)))
                self.assertEqual(r["raw_admittance"],F(1,r["primitive"]))
                q*=F(2**w[i],3)
            self.assertEqual(A["distinct_mass"],3*x*(A["distinct_gain"]-1))
            self.assertLess(A["distinct_admittance"],960)
        self.assertEqual(primitive_admittance(1,12)["active_admittance"],0)

    def test_post_exhaustion_neutral_counterfamily(self):
        for r in range(1,9):
            A=zero_digit_neutral_family(r);k=A["k"];l=A["l"]
            xs,w=direct(A["origin"],k+l)
            self.assertEqual(w,(1,)*k+(2,)*l)
            self.assertEqual(xs,A["states"])
            self.assertEqual(A["mass"],sum(A["scales"]))
            self.assertTrue(all(z["quotient"]==0 for z in A["tower"]["rows"][k-1:]))
        self.assertLess(zero_digit_neutral_family(8)["mass"],F(1,10**30))

    def test_primitive_weighted_rz(self):
        for x,n,M in product((1,3,27,703),(8,16),(6,18)):
            A=primitive_admittance(x,n);Z=admittance_zappa(A,M)
            reports=Z["native"]["native"]["native"]["reports"];weights=Z["weights"]
            for l in range(3):
                idx=lambda i:reports[i] if l==2 else reports[i][l]
                bef=aft=frozen=F(0)
                for i,j in product(range(n),repeat=2):
                    if i==j:continue
                    old=int(idx(i)==idx(j));new=int(idx(i+1)==idx(j+1))
                    bef+=old*weights[i]*weights[j]
                    aft+=new*weights[i+1]*weights[j+1]
                    frozen+=(new-old)*weights[i]*weights[j]
                L=Z["spectra"][0]
                self.assertEqual((bef,aft,frozen),(L["before"][l],L["after"][l],L["frozen"][l]))
            self.assertEqual(Z["lookahead"]["source"]["x"],A["rows"][-1]["parent"]["target"])

if __name__=="__main__":unittest.main()
