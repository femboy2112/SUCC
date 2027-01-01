import unittest
from itertools import product
from fractions import Fraction as F
from observational_succ.talisman_adelic_convergence import *


def direct(x,n):
    xs=[x];w=[]
    for i in range(n):
        y=3*x+1;a=0
        while y%2==0:y//=2;a+=1
        w.append(a);xs.append(y);x=y
    return tuple(xs),tuple(w)


class AdelicConvergence(unittest.TestCase):
    def test_bipolar_endpoint_rank_exact(self):
        for n in range(5):
            for w in product((1,2,3,4),repeat=n):
                B=bipolar_word(w);r,s=B["source_residue"],B["target_residue"];P,H=B["source_modulus"],B["target_modulus"]
                self.assertTrue(0<r<P and 0<s<H)
                for k in (-3,-1,0,1,4):
                    xs,v=direct(r+P*k,n)
                    self.assertEqual(v,w);self.assertEqual(xs[-1],s+H*k)
                    if k>=0:
                        D=bipolar_word(w,r+P*k)
                        self.assertEqual(D["target"],xs[-1])
                        if n:self.assertEqual(D["rows"][-1]["rank"],k)
        for x in range(1,1024,2):
            xs,w=direct(x,14);T=bipolar_word(w,x)
            for j,r in enumerate(T["rows"],1):
                self.assertEqual(x//r["parent"]["modulus"],xs[j]//r["target_modulus"])
                self.assertEqual(r["ternary_carry"],2*r["H"]*r["source_digit"])

    def test_native_local_products_and_signed_channels(self):
        for x,n in product((1,3,7,27,233,703,6171,837799),(8,24)):
            A=adelic_history(x,n);xs,w=direct(x,n)
            q=F(1);left=F(0);right=F(0)
            for i,r in enumerate(A["rows"]):
                Q=q*F(2**w[i],3)
                self.assertEqual(r["normalized_height"]["primitive"],xs[i+1])
                self.assertEqual(r["gamma_partial"]["value"],Q*xs[i+1]-x)
                self.assertEqual(r["antisymmetric"],2*(Q-1))
                self.assertEqual(r["symmetric"],2*(Q*xs[i+1]-x))
                left+=Q*(xs[i+1]-1)-q*(xs[i]-1)
                right+=Q*(xs[i+1]+1)-q*(xs[i]+1)
                self.assertEqual(r["cumulative"],(left,right))
                q=Q
            self.assertEqual(A["sums"],(left,right))
        self.assertIsNone(local_product(0)["v2"])
        self.assertEqual(local_product(F(-40,27))["primitive"],5)

    def test_static_countermodel_and_sparse_dynamic(self):
        for x,W,start in ((1,F(7,3),12),(27,30,14),(703,F(4221,6),24)):
            A=static_adelic_model(x,W,start,12)
            self.assertFalse(A["native"])
            self.assertTrue(all(z["gamma_recurrence_defect"]>0 for z in A["rows"][1:]))
            self.assertTrue(all(z["source_rank"]==z["target_rank"]==0 for z in A["rows"]))
            self.assertTrue(all(a["height"]<b["height"]<W for a,b in zip(A["rows"],A["rows"][1:])))
        with self.assertRaises(ValueError):static_adelic_model(27,30,1,2)
        for n in (8,32,64,128):
            A=sparse_convergent_language(n)
            self.assertEqual(A["marker_count"],n.bit_length())
            self.assertEqual(direct(A["rows"][-1]["source"],n)[1],A["word"])
            self.assertTrue(all(z["source"]>z["previous_source"] for z in A["rows"] if z["marker"]))
            q=F(1);s=F(0)
            for a in A["word"]:s+=q/3;q*=F(2**a,3)
            self.assertEqual(s,A["real_partial"])
            B=sparse_convergent_language(2*n)
            self.assertEqual(B["word"][:n],A["word"])
            self.assertLess(B["real_partial"]-s,A["real_tail_cap"])

    def test_polynomial_diagonal_and_marked_pair_products(self):
        for x in (1,3,27,703,6171):
            A=adelic_history(x,16);Z=signed_rail_zappa(A,18)
            pol=polynomial_channel(A,((2,0,1),(0,2,-1)))
            self.assertTrue(pol["universal_compatible"])
            self.assertFalse(polynomial_channel(A,((1,1,1),))["universal_compatible"])
            const=polynomial_channel(A,((2,0,1),(1,1,-2),(0,2,1),(0,0,7)))
            self.assertEqual(const["diagonal"],{0:F(7)})
            self.assertEqual(Z["antisymmetric_square"],A["rows"][-1]["antisymmetric"]**2)
            reports=Z["native"]["native"]["native"]["native"]["reports"]
            weights=tuple(tuple(z["value"] for z in r["signed_increments"]) for r in A["rows"])
            for l,(a,b) in enumerate(Z["labels"]):
                for k in range(3):
                    idx=lambda t:reports[t] if k==2 else reports[t][k]
                    v=sum((weights[i][a]*weights[j][b]*(int(idx(i+1)==idx(j+1))-int(idx(i)==idx(j)))
                          for i,j in product(range(16),repeat=2) if i!=j),F(0))
                    self.assertEqual(v,Z["spectra"][0]["current"][l][k])

if __name__=="__main__":unittest.main()
