import unittest
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_origin_geodesic import (
    aperture,next_digit,budget_tape,budget_chord,radical,cdf_uniform_sum,
    borwein_selector,budget_zappa,split_carry,split_intertwiner,
)
from observational_succ.talisman_intertextile_pressure import sparse_language

def direct(x,n):
    S=[x];word=[]
    for _ in range(n):
        y=3*x+1;a=0
        while y%2==0:y//=2;a+=1
        S.append(y);word.append(a);x=y
    return S,word

class TestOriginGeodesic(unittest.TestCase):
    def test_signed_aperture_and_digit_partition(self):
        for w in [()]+list(product(range(1,5),repeat=3)):
            A=aperture(w);G=A["gamma"];P,H=G["P"],G["H"]
            r,s=A["r"],A["s"]
            self.assertEqual(direct(r-2*P,len(w)),([v-2*(P//2**sum(w[:i]))*3**i for i,v in enumerate(direct(r,len(w))[0])],list(w)))
            for q in range(8):
                x=r+2*P*q
                self.assertEqual(direct(x,len(w))[0][-1],s+2*H*q)
                a=direct(s+2*H*q,1)[1][0]
                self.assertEqual(q%2**a,next_digit(s,H,a))
                self.assertEqual([k for k in range(1,a+4) if q%2**k==next_digit(s,H,k)],[a])

    def test_actual_source_and_budget(self):
        for seed in range(1,256,2):
            T=budget_tape(seed,10);xs,word=direct(seed,10)
            self.assertEqual([s["x"] for s in T["states"]],xs)
            self.assertEqual([r["a"] for r in T["rows"]],word)
            self.assertEqual(T["buys"],seed-1)
            self.assertLessEqual(T["first_exhaustion"],seed.bit_length()-1)
            for i,s in enumerate(T["states"]):
                self.assertEqual(s["q"],seed//2**(sum(word[:i])+1))
                if i:
                    self.assertEqual(s["q"],xs[i]//(2*3**i))
                    self.assertEqual(s["B"]==0,5*s["Q"]>s["W"])
                self.assertEqual(s["B"]==0,xs[i]==1)
                self.assertEqual(s["E"]==0,xs[i]==1)

    def test_stopping_vs_exhaustion_and_chord(self):
        for seed,e,n in ((1,0,0),(3,1,2),(7,2,5),(27,3,41),(31,4,39),(41,4,40),(871,8,65)):
            T=budget_tape(seed,max(1,n))
            self.assertEqual((T["first_exhaustion"],T["first_stop"]),(e,n))
            self.assertEqual(T["discharge"]-T["recharge"],seed-1)
            self.assertEqual(T["states"][-1]["B"],0)
            for i in range(min(n,5)):
                c=budget_chord(T,i,n)
                G=c["chord"]["gamma"]
                self.assertEqual(c["slope"],1-F(G["P"]-G["H"],G["C"]))
                self.assertEqual(c["budget_delta"],-T["states"][i]["B"])

    def test_borwein_calibrated_selectors(self):
        words=[()]+list(product((1,2,3),repeat=3))
        for w in words:
            A=aperture(w);r,P=A["r"],A["gamma"]["P"]
            for seed in (r,r+2*P,max(1,r-2) if P>1 else 3,27):
                C=borwein_selector(seed,w,True)
                self.assertEqual(C["cylinder"]["value"],int((seed-r)%(2*P)==0))
                self.assertEqual(C["atom"]["value"],int(seed==r))
                self.assertEqual(sum(C["widths"]),C["grid"])
                self.assertLessEqual(C["grid"],C["lambda_"])
        # Direct triangular convolution known values, off-support null.
        w=(F(1),F(1))
        self.assertEqual(cdf_uniform_sum(F(1,2),w),F(1,8))
        self.assertEqual(cdf_uniform_sum(F(3,2),w),F(7,8))
        self.assertEqual(cdf_uniform_sum(-1,w),0)
        self.assertEqual(cdf_uniform_sum(3,w),1)

    def test_first_hit_series_and_alias(self):
        for seed in (1,3,7,9,27,69):
            xs,w=direct(seed,50)
            sel=[borwein_selector(seed,w[:k])["first_hit_selector"] for k in range(51)]
            self.assertEqual(sum(sel),int(1 in xs))
            self.assertEqual(sel.index(1),xs.index(1))
            k=xs.index(1);A=aperture(w[:k])
            alias=seed+2*A["gamma"]["P"]
            b=borwein_selector(alias,w[:k])
            self.assertEqual(b["cylinder"]["value"],1)
            self.assertEqual(b["atom"]["value"],0)
            self.assertEqual(b["first_hit_selector"],0)
        # Root and 5 both have primitive Y=1; primitive admittance alone
        # cannot identify stopping (the E/B channels do).
        r,s=budget_tape(1,1),budget_tape(5,1)
        self.assertEqual(r["states"][0]["Y"],s["states"][0]["Y"])
        self.assertNotEqual(r["states"][0]["E"],s["states"][0]["E"])

    def test_origin_mutants_and_boundary_orientation(self):
        W=sparse_language(20)
        for a,b in zip(W,W[1:]):
            self.assertGreaterEqual(b["origin"],a["origin"])
        for k in range(1,15):
            # signed origin -3 follows (3,1,1,...) with s=-1.
            A=aperture((3,)+(1,)*(k-1));P=A["gamma"]["P"]
            self.assertEqual(A["r"],2*P-3)
            self.assertEqual(radical(A["rho"]),F(1,2)-F(1,P))
            self.assertEqual(radical(1),F(1,2))
            self.assertEqual(borwein_selector(3,A["gamma"]["word"])["cylinder"]["value"],0)
        # Fixed interval without source phase: same unshifted plateau
        # for wrong seed and matching seed.
        c=borwein_selector(3,(1,),True);d=borwein_selector(5,(1,),True)
        self.assertEqual(c["cylinder"]["value"],1)
        self.assertEqual(d["cylinder"]["value"],0)
        for v in (c,d):
            self.assertLessEqual(sum(v["widths"]),v["lambda_"])
            self.assertEqual(cdf_uniform_sum(v["grid"],v["widths"]),1)

    def test_split_intertwiner_and_radix_cocycle(self):
        for a,b,c in product((1,2,3),repeat=3):
            u,v,w=(a,),(b,),(c,)
            A=split_carry(u+v,w)
            self.assertEqual(A["carry"],split_carry(v,w)["carry"]+3*split_carry(u,v+w)["carry"])
            for seed in (A["composite"]["r"], A["composite"]["r"]+A["composite"]["modulus"],3,5):
                S=split_intertwiner(seed,u,v+w)
                self.assertEqual(S["whole"]["atom"]["value"],int(seed==A["composite"]["r"]))
        S=split_intertwiner(7,(1,),(1,))
        self.assertEqual(S["whole"]["atom"]["value"],1)
        self.assertEqual(S["tail"]["atom"]["value"],0)
        self.assertEqual(S["split"]["carry"],2)
        self.assertEqual(S["tail_rank"],2)

    def test_budget_zappa(self):
        for x in (1,5,27,69):
            Z=budget_zappa(x,5,12)
            self.assertEqual(len(Z["events"]),20)
            self.assertEqual(len(Z["diagonal"]),5)
            for E in Z["events"]:
                self.assertEqual(E["total"],tuple(a+b for a,b in zip(E["current"],E["transport"])))
            if x==1:
                self.assertTrue(all(not E["u"] and not E["v"] for E in Z["events"]))

if __name__=="__main__":unittest.main()
