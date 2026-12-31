import unittest
from itertools import product
from math import gcd,lcm
from fractions import Fraction as Q

from observational_succ.spectral_completion import *
from observational_succ.bipolar_decoder import merge_pair, paired_pp, structural_aperture, rebase
from observational_succ.talisman_riemann_zappa import native_atlas


class SpectralCompletion(unittest.TestCase):
    def test_bezout_and_signed_rail(self):
        self.assertEqual(bezout((192,108))[0],12)
        for xs in product(range(-3,4),repeat=3):
            g,c=bezout(xs);self.assertEqual(g,gcd(*xs));self.assertEqual(sum(a*b for a,b in zip(xs,c)),g)
        for M in (1,2,4,9):
            A=((0,Q(1,3)),(4,-2),(11,3));B=((1,2),(3,-1),(8,0))
            R=rail_product(A,B,M);brute=[Q(0)]*M
            for i,a in A:
                for j,b in B:brute[(i+j)%M]+=a*b
            self.assertEqual(dict(R["cyclic"]),{i:v for i,v in enumerate(brute) if v})
            for r in R["wrap"]:self.assertEqual(r["exponent"],r["winding"]*M+r["residue"])

    def test_exact_mixed_modulus_character_certificate(self):
        for M,N in ((4,6),(8,9),(6,10),(1,7)):
            P=lcm(M,N)
            for a,b,h in product((-3,0,2,5),(-2,0,3),(0,1,5)):
                rr=(AffineReport(1,3,a,(3+a*h)%M,M),AffineReport(2,-2,b,(-2+b*h)%N,N))
                B=compile_bank(rr)
                if h==0:
                    A=quotient_audit(rr,P);self.assertEqual(A["rank"],B["period"])
                candidates=[x for x in range(P) if all((r.constant+r.slope*x)%r.modulus==r.value for r in rr)]
                self.assertEqual(candidates,list(range(B["residue"],P,B["period"])))
                for K,c in product((1,4,6,9,11),(-5,0,1,6)):
                    T=synthesize(B,7,c,K)
                    actual={ (7+c*x)%K for x in range(lcm(P,K)) if all((r.constant+r.slope*x)%r.modulus==r.value for r in rr)}
                    self.assertEqual(T["rank"],len(actual))
                    if len(actual)==1:
                        self.assertEqual(T["value"],next(iter(actual)))
                        C=T["certificate"];I=C["ideal"]
                        self.assertEqual(C["coefficients"][0]*I["conductor"]+sum(k*r["slope"] for k,r in zip(C["coefficients"][1:],I["rows"])),C["target_frequency"])
                    else:self.assertNotEqual(T["witnesses"][0][1],T["witnesses"][1][1])
        with self.assertRaises(Inconsistent):compile_bank((AffineReport(0,0,1,0,4),AffineReport(1,0,1,2,4)))
        with self.assertRaises(Inconsistent):compile_bank((AffineReport(0,0,2,1,4),))
        with self.assertRaises(Inconsistent):compile_bank((AffineReport(0,0,1,2),AffineReport(1,0,1,1,4)))
        with self.assertRaises(Inconsistent):compile_bank((AffineReport(0,0,2,-2),))

    def test_native_pair_bank_and_clock_factor(self):
        p=merge_pair((1,3,3),(2,4,1))
        for h in (0,1,11,73,1009):
            t=paired_pp(p,h)["tape"]
            # exact synthesis, including primitive signed coefficient
            r=tuple(ChiralReport(i,i,"state",t["state"][i]) for i in (1,2))
            D=pair_bank(p,r)["bank"]
            self.assertEqual(D["exact"],h);self.assertEqual(D["exact_generator"]["gcd"],12)
            self.assertEqual(D["exact_generator"]["centered"],12*h)
            future=exact_replay(D,p,24,81)
            self.assertEqual(future["initial"],11+54*h)
            self.assertEqual(actual_word(11+54*h,24),(future["word"],future["terminal"]))
            for mod in (0,256,81):
                g=gamma_synthesize(p,tuple(ChiralReport(20+i,i,"delta",v%mod if mod else v,mod) for i,v in enumerate(t["delta"])))
                self.assertEqual(g["state_bank"]["exact"],h if not mod else None)
            rr=(ChiralReport(1,1,"state",t["state"][1]%256,256),
                ChiralReport(2,1,"delta",t["delta"][1]%81,81))
            l=(Report(3,0,"state",3,4,t["left"][0]%81),)
            z=(Report(4,1,"delta",2,9,(t["right"][1]-t["right"][2])%512),)
            D=pair_bank(p,rr,l,z)["bank"]
            self.assertEqual((h-D["residue"])%D["period"],0)
            self.assertEqual(synthesize(D,0,1,D["period"])["value"],h%D["period"])
            a,_=actual_step(t["left"][-1])
            old=pair_bank(p,rr,l,z);new=rebase(old["native"],a)
            j,k=new["affine"];S=rebase_bank(D,j,k)["new"]
            self.assertEqual((S["residue"],S["period"],S["exact"]),(new["direct"]["residue"],new["direct"]["step"],new["direct"]["exact"]))
            with self.assertRaises(ValueError):exact_replay(D,p,1,8)
        for i in range(4):self.assertEqual(slope_rail(p,i)["evaluation"],p["state"][1][i])
        q=merge_pair((2,4,1),(1,3,3))
        for i in range(4):self.assertEqual(slope_rail(q,i)["evaluation"],-slope_rail(p,i)["evaluation"])

    def test_precision_forecast_and_paid_branch(self):
        for base in range(1,60,2):
            for stride in range(2,66,2):
                f=next_fibre(base,stride);k=valuation(stride)
                letters={actual_step(base+stride*j)[0] for j in range(32)}
                if f["status"]=="determined":
                    self.assertEqual(letters,{f["letter"]})
                    a=f["letter"];nb,ns=f["next"]
                    for j in range(4):self.assertEqual(actual_step(base+stride*j),(a,nb+ns*j))
                else:
                    self.assertGreater(len(letters),1)
                    for a in range(k,k+5):
                        R=condition_step(base,stride,a);j,P=R["index"];nb,ns=R["next"]
                        self.assertEqual(valuation(ns),1)
                        for q in range(3):self.assertEqual(actual_step(base+stride*(j+P*q)),(a,nb+ns*q))
                    if k>1:
                        with self.assertRaises(Inconsistent):condition_step(base,stride,k-1)
                F=forecast(base,stride,k+3)
                self.assertEqual(F["frontier"]["status"],"unresolved")
                self.assertLessEqual(F["consumed"],k-1)
        for x in (1,3,27,703,10087,99991):
            w,_=actual_word(x,30)
            P=precision_budget(x,2**5,w)
            self.assertEqual(P["total_purchase"],P["total_valuation"]+P["final_dyadic"]-5)
            self.assertEqual(P["terminal"][0],actual_word(x,30)[1])
            for i,R in enumerate(P["rows"]):
                a=R["letter"];t=character_step(R["before"][0],a,2**7)
                self.assertEqual(t["output"],t["output_winding"]*2**7+t["output_residue"])
                self.assertEqual(phase_descent(t["input_residue"],a,2**7)["output_residue"],t["output_residue"])
        with self.assertRaises(Inconsistent):phase_descent(1,1,8)

    def test_rz_horizon_closure_and_correlated_cuts(self):
        for a,b,r,L in product((-3,0,1,5),(-4,0,2,7),(0,1,2),(3,4,6)):
            B=compile_bank((AffineReport(1,0,1,r,L),))
            depth=4;M=2**depth
            P=horizon_profile(B,a,b,depth)
            direct={first_split((a+b*(r+L*j))%M,0,depth) for j in range(M)}
            self.assertEqual({c["cut"] for c in P["cases"]},direct)
            self.assertEqual(P["shells"],tuple(tuple(sorted({shell_weight(c,i,depth) for c in direct})) for i in range(1,depth+1)))
        B=compile_bank(())
        J=joint_horizon(B,((0,1),(1,1)),2)
        self.assertTrue(all(not (r["cuts"][0]>1 and r["cuts"][1]>1) for r in J["rows"]))
        # Equality-known, residue-unknown counterexample.
        B=compile_bank((AffineReport(1,0,1,0,2),))
        self.assertEqual(synthesize(B,1,1,4)["status"],"unresolved")
        self.assertTrue(horizon_profile(B,1,1,2)["constant_cut"])
        self.assertEqual(joint_horizon(B,((0,1),),12,limit=2)["status"],"unmaterialized")

    def test_native_rz_recombination(self):
        A=native_atlas(5)
        for atlas in (A.raw,A.real):
            R=recycle_rz(atlas)
            self.assertEqual(R["signed"],atlas.lag_shells())
            self.assertEqual(R["variation"],atlas.lag_variation())
            self.assertEqual(len(R["marks"]),len(atlas.pairs))


if __name__=="__main__":unittest.main()
