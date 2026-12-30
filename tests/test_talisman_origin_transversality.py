import unittest
from collections import Counter
from fractions import Fraction as F
from math import floor,prod
from observational_succ.talisman_origin_transversality import *
from observational_succ.talisman_congruence_exhaustion import Readout,native_fiber,translated_words
from observational_succ.talisman_transcendence import conductor_tower
from observational_succ.talisman_chronological import epoch
from observational_succ.talisman_origin_rigidity import word_aperture

class OriginTransversalityTests(unittest.TestCase):
    def test_exact_reverse_branch_mean(self):
        hist={0:7,1:2,15:5}
        for y,g in ((F(0),F(0)),(F(4,13),F(-31,7)),(F(1,2),F(33,2))):
            rows=reverse_branches(y,g,16)
            self.assertEqual(sorted(w for j,x,k,w in rows),list(range(16)))
            self.assertTrue(all((16*x+g)%1==y for j,x,k,w in rows))
            vals=[hist.get(w,0) for _,_,_,w in rows]
            mu,var=branch_scores(hist,16)
            self.assertEqual(sum(map(F,vals))/16,mu)
            self.assertEqual(sum((v-mu)**2 for v in vals)/16,var)
            self.assertEqual(sum(F(16*(10+v),160+sum(hist.values())) for v in vals)/16,1)

    def test_odd_grid_coarse_and_singleton(self):
        S=127;offset=F(3,19);g=F(-11,13);M=16
        for lo,hi in ((F(0),F(1)),(F(1,3),F(7,8)),(F(0),F(3,7))):
            r=coarse_branch_census(lo,hi,g,M,S,offset)
            brute=Counter()
            for j in range(S):
                x=offset+F(j,S);y=(M*x+g)%1
                if lo<=y<hi:brute[floor(M*x)%M]+=1
            self.assertEqual(r["hist"],tuple(brute[w] for w in range(M)))
        x=offset+F(7,S);y=(M*x+g)%1
        lo=y;hi=min(F(1),y+F(1,2*S))
        self.assertEqual(coarse_branch_census(lo,hi,g,M,S,offset)["count"],1)

    def test_exact_historical_inverse_and_mutation(self):
        M=256;T=conductor_tower(100)
        W=tuple(raw_word(t.n,t.D,t.scaled,M) for t in T)
        seen=[]
        for i in range(1,98):
            g=16*T[i+2].ratio*T[i+1].increment+T[i+2].increment
            a=historical_branch(W[i],W[i+2],g)
            self.assertEqual(a.word,W[i].residue)
            self.assertEqual(a.selected_numerator,T[i].scaled%T[i].D)
            self.assertEqual(a.selected_numerator,(pow(M,-1,a.D)*a.t)%a.D)
            self.assertEqual(a.branch,a.winding%M)
            self.assertEqual(F(M*a.selected_numerator,a.D)+F(a.segment,a.next_D),
                             F(a.descendant,a.next_D)+a.winding)
            with self.assertRaises(ValueError):historical_branch(W[i],W[i+2],g+1)
            seen.append(a.branch)
        self.assertGreater(len(set(seen)),1)

    def test_exact_capital_and_rank_zero(self):
        W=(1,2,1,1,2,3,3,2)*2;L=8;M=16;H=1
        r=atlas_capital(W,L,M,H)
        pairs=sum(W[i]==W[j] for c in range(0,len(W),L) for i in range(c,c+L)
                  for j in range(i+H+1,c+L))
        self.assertEqual(r["matches"],pairs)
        self.assertEqual(r["capital"],prod(v[-1] for v in r["marks"]))
        self.assertEqual(r["charge"],F(2*M*pairs,len(W)*L))
        self.assertEqual(floor_log2(F(1,3)),-2)
        self.assertEqual(floor_log2(F(9,2)),2)
        self.assertEqual(tail_exponent(64,8,16,1,3),3)

    def test_exact_haar_capital_integral(self):
        # Calibrated finite piecewise constant integral, unrelated rational affine offsets.
        R=tuple(Readout(i,F(2*i-3,7),16) for i in range(3))
        cuts=sorted({F(0),F(1),*(z for r in R for z in r.breaks())})
        for lam in (F(1),F(3,7),F(-1,2)):
            val=F(0)
            for a,b in zip(cuts,cuts[1:]):
                labels=tuple(r.label(a) for r in R)
                val+=(b-a)*atlas_capital(labels,3,16,1,lam)["capital"]
            self.assertEqual(val,1)
        p,e=centered_tail_exponent(64,8,16,1,F(1,2))
        self.assertTrue(0<p<1 and e>0)
        p,e=centered_tail_exponent(64,8,16,1,F(1,2),lower=True)
        self.assertTrue(F(-1,2)<=p<0 and e>0)

    def test_dyadic_native_convolution_and_shells(self):
        T=conductor_tower(60);M=256;H=2;L=8
        W=tuple(raw_word(t.n,t.D,t.scaled,M) for t in T[16:48])
        V=[w.residue for w in W]
        for i in range(len(W)-L):
            a=W[i];future=W[i+H+1:i+L];hist=Counter(b.residue for b in future)
            rows=dyadic_current(hist,a.D,a.remainder,M,L,F(-1,2))
            self.assertEqual(rows[-1][2],a.residue)
            for j,q,u,before,after,shell,factor in rows:
                # Independent native 2-primary determinant congruence.
                self.assertEqual(after,sum((b.D*a.remainder-a.D*b.remainder)%q==0 for b in future))
        vals,inc,exact=dyadic_atlas(V,L,M,H)
        self.assertEqual(vals[-1],atlas_capital(V,L,M,H)["charge"])
        self.assertEqual(vals[0],atlas_capital(V,L,M,H)["mu"])
        for j,val in enumerate(vals):
            self.assertEqual(val,F(2*(2**j),len(V)*L)*sum(
                (V[a]-V[b])%(2**j)==0 for c in range(0,len(V),L)
                for a in range(c,c+L) for b in range(a+H+1,c+L)))

    def test_tagged_no_repeat_and_hot(self):
        B=4096;h=2;M=16**h;L=64;digits,k,P=tagged_digits(B+h+1,h)
        self.assertTrue(all(1<=d<=15 for d in digits))
        blocks=[digits[i:i+2*P] for i in range(len(digits)-2*P+1)]
        self.assertEqual(len(set(blocks)),len(blocks))
        W=code_word_labels(digits,M,B)
        self.assertLess(max_ridge(W,L)[0]+h-1,2*P)
        self.assertGreater(atlas_capital(W,L,M,h)["charge"],2)
        self.assertGreater(atlas_capital(W,L,M,h)["capital"],1)

    def test_tagged_same_force_native_grid(self):
        B,L,K=epoch(8);M=word_aperture(K);h=radix_depth(M);T=conductor_tower(2*B+h+12)
        D,E,S,P,Q=native_fiber(T,B,K,L)
        R=T[-1];lo=F(R.scaled,R.D*16**(R.n-B));hi=lo+source_tail_budget(R.n)/16**(R.n-B)
        digits,k,p=tagged_digits(B+h+1,h)
        x,j,iv=code_shift(lo,hi,S,digits)
        self.assertNotEqual(x%1,0);self.assertEqual((D*x)%E,0)
        self.assertLess(M*source_tail_budget(B),F(1,16))
        Ws=translated_words(T,B,M,x)
        self.assertEqual(tuple(w.residue for w in Ws),code_word_labels(digits,M,B))
        with self.assertRaises(ValueError):code_shift(lo,hi,1,digits)
