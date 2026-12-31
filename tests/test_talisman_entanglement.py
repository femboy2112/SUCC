from fractions import Fraction as F
from itertools import product
from random import Random
import unittest
from dataclasses import replace
from observational_succ.talisman_entanglement import *
from observational_succ.talisman_riemann_zappa import horizon_atlas, native_atlas


class PontiumTests(unittest.TestCase):
    def test_natural_marked_rail(self):
        for a,b in product(range(32),repeat=2):
            self.assertEqual(unpair_nat(pair_nat(a,b)),(a,b))
        for n in range(-100,101):
            self.assertEqual(unzigzag(zigzag(n)),n)
        for a in ((),(0,),(0,0),(2,19,200),(99,0,1)):
            self.assertEqual(decode_address(nat_address(a)),a)
        self.assertNotEqual(nat_address((0,)),nat_address((0,0)))
        c=native_bridge(1,27,range(5),(0,2,1,3,3),2)
        self.assertEqual(tuple(decode_address(m) for m in c.marks),
                         tuple((1,27,i) for i in range(5)))
        for x,y,q in product(range(-4,5),range(-4,5),(1,2,3,4,9,16)):
            p=neutral_pair(0,1,x,y,q)
            self.assertEqual(p["normalized"],q*p["at_zero"])
            self.assertEqual(p["normalized"],q*int((x-y)%q==0)-1)
            self.assertEqual(decode_address(p["address"]),(0,1))
            self.assertEqual(unzigzag(p["delta_code"]),x-y)

    def test_exhaustive_entropy_and_network(self):
        for w in product(range(4),repeat=4):
            c=MarkedBridge(tuple(range(4)),w,2)
            for j in range(3):
                direct=sum((a-b)%2**j==0 for a,b in product(w,repeat=2))
                self.assertEqual(c.purity(j),F(direct,16))
                self.assertLessEqual(1/c.purity(j),c.rank(j))
                if j:
                    self.assertEqual(c.imbalance(j),c.normalized_charge(j)-c.normalized_charge(j-1))
                    for r,_ in c.fibres(j-1):
                        self.assertEqual(sum(p for a,_,_,p in c.transitions(j) if a==r),1)
            for a in c.marks:self.assertEqual(c.path_probability(a),F(1,4))
            restored=restore_fibres(c.marks,c.cuts(),2)
            for j,groups in enumerate(restored):
                self.assertEqual({frozenset(g) for g in groups},
                                 {frozenset(g) for _,g in c.fibres(j)})
            for H in range(4):
                e=entropic_atlas(w,4,4,H)
                direct=tuple(F(2**j,16)*sum(abs(a-b)>H and (w[a]-w[b])%2**j==0
                       for a,b in product(range(4),repeat=2)) for j in range(3))
                self.assertEqual(e.long,direct)

    def test_nonidentifiability_and_incomplete_marks(self):
        a=(0,0,0,0,2,3,1,3);b=(0,0,0,1,1,3,1,3)
        for H in range(8):
            self.assertEqual(lag_counts(a,4,H),lag_counts(b,4,H))
            A=horizon_atlas(a,8,16,H);B=horizon_atlas(b,8,16,H)
            self.assertEqual((A.lag_shells(),A.lag_variation()),(B.lag_shells(),B.lag_variation()))
        A=MarkedBridge(tuple(range(8)),a,4);B=MarkedBridge(tuple(range(8)),b,4)
        self.assertEqual(tuple(A.purity(j) for j in range(5)),
                         tuple(B.purity(j) for j in range(5)))
        self.assertEqual((A.rank(4),B.rank(4)),(4,3))
        self.assertNotEqual(restore_fibres(A.marks,A.cuts(),4),restore_fibres(B.marks,B.cuts(),4))
        with self.assertRaises(ValueError):restore_fibres(A.marks,A.cuts()[1:],4)
        with self.assertRaises(ValueError):restore_fibres((0,1,2),((0,1,2),(1,2,2),(0,2,1)),1)
        with self.assertRaises(ValueError):MarkedBridge((1,1),(0,1),1)
        with self.assertRaises(ValueError):MarkedBridge((1,2),(0,4),2)

    def test_coherence_controls(self):
        plus=mc_diagnostics(mc_uniform(2));mix=mc_diagnostics(mc_uniform(2,dephased=True))
        minus=mc_diagnostics(mc_uniform(2,phases=(0,2)))
        imag=mc_diagnostics(mc_uniform(2,phases=(0,1)))
        for state in (mix,minus,imag):
            self.assertEqual(state["populations"],plus["populations"])
            self.assertEqual(state["purity"],plus["purity"])
        self.assertEqual([s["fourier_equal"] for s in (plus,mix,minus,imag)],[1,F(1,2),0,F(1,2)])
        self.assertEqual([s["entangled"] for s in (plus,mix,minus,imag)],[True,False,True,True])
        self.assertEqual(imag["quadratures"][0][2:],(0,-1,F(-1,4)))
        # Independent direct conjugate-Hadamard contraction, signs all real.
        for C in (mc_uniform(2),mc_uniform(2,dephased=True),mc_uniform(2,phases=(0,2))):
            direct=sum(F((-1)**((r+s)*(a+b)),4)*C[r][s][0]
                       for a,b,r,s in product(range(2),repeat=4) if a==b)
            self.assertEqual(mc_diagnostics(C)["fourier_equal"],direct)
        d=mc_diagnostics(mc_pure(((F(3,5),0),(0,F(4,5)))))
        self.assertEqual(d["quadratures"][0][-1],-F(144,625))
        self.assertTrue(d["entangled"])
        with self.assertRaises(ValueError):mc_pure(((1,0),(1,0)))

    def test_native_raw_completed_and_mask_debt(self):
        for m in (6,7,8):
            n=native_atlas(m)
            for h in (n.raw,n.real):
                e=entropic_atlas(h.labels,h.L,h.M,h.H,start=h.start)
                self.assertEqual(e.long,h.charges)
                self.assertEqual(e.signed_shells,h.signed)
                self.assertEqual(e.variation,h.total_variation)
                self.assertEqual(e.variation,h.depth+e.weighted_imbalance-e.debt_total)
                self.assertEqual(e.full_variation-e.debt_total,h.total_variation)
                for c in e.cells:
                    self.assertEqual(c.bonds(),tuple(len(set(w%2**j for w in c.words)) for j in range(c.depth+1)))
            self.assertEqual(tuple(w.residue for w in n.words),n.raw.labels)

    def test_bipolar_pairs_and_recharge(self):
        for seed in (1,3,5,13,27,703,10087):
            t=lag_one(seed,100)
            for e in t["edges"]:
                i,x,y,X,Y,a,b,K,d,D,u,v,U,V,r,loss,R=e
                self.assertEqual(K,2**min(a,b)*D-3*d)
                self.assertEqual(pair_profile(x,y,2,u+1),(1,)*u+(2,))
                self.assertEqual(pair_profile(x,y,3,v+1),(1,)*v+(2,))
                if D:
                    self.assertEqual(pair_profile(X,Y,2,U+1),(1,)*U+(2,))
                    self.assertEqual(pair_profile(X,Y,3,V+1),(1,)*V+(2,))
                    self.assertEqual(r, U if a!=b else 0)
                    self.assertEqual(loss,v+1-V)
                else:self.assertIsNone(r)
        self.assertEqual(joint_pair_rank(1,7,2,2),2)
        self.assertEqual(pair_rank(1,7,4)*pair_rank(1,7,9),4)
        for z in range(-100,101):
            self.assertEqual(signed_crt_lift(z%32,z%27,5,3,100),z)
        with self.assertRaises(ValueError):signed_crt_lift(0,0,2,2,100)
        with self.assertRaises(ValueError):signed_crt_lift(15,0,4,1,1)
        self.assertEqual(lag_one(27,100)["stopped"],41)

    def test_silent_unbounded_family_and_finite_caps(self):
        witnesses=[]
        for R in (2,3,4,5,8):
            L=silent_parameter(R); x=2**(L+1)-1;N=L+2+R
            t=lag_one(x,N)
            self.assertEqual(t["letters"][:N],(1,)*L+(2,2)+(1,)*R)
            e=t["edges"][L+1]
            self.assertEqual((e[5],e[6],e[10],e[11],e[12],e[13],e[14],e[15]),(2,1,1,1,R,0,R,2))
            if R>=4:
                witnesses.append(tuple(z%q for q in (16,81)
                               for z in e[1:5]+(e[7],e[8],e[9])))
        self.assertEqual(len(set(witnesses)),1)
        for R in (9,17,30,60):
            L=silent_parameter(R)
            self.assertEqual(pow(3,L+2,2**(R+5)),2**(R+4)-7)

    def test_fresh_holdout_and_alias_mutation(self):
        rng=Random(78192026)
        for _ in range(32):
            w=tuple(rng.randrange(16) for _ in range(48))
            H=rng.randrange(12)
            e=entropic_atlas(w,12,16,H);a=horizon_atlas(w,12,16,H)
            self.assertEqual(e.long,a.charges)
            self.assertEqual(e.variation,a.total_variation)
        for _ in range(64):
            x=rng.randrange(1,2**20)|1
            t=lag_one(x,64)
            self.assertEqual(t["recharge"],sum(e[14] for e in t["edges"] if e[9]))
        # Same finite rank-one report, incompatible lifted endpoints.
        self.assertEqual(pair_profile(1,1,2,8),pair_profile(1,257,2,8))
        self.assertIsNone(vp(0,2));self.assertEqual(vp(256,2),8)

if __name__=="__main__":unittest.main()
