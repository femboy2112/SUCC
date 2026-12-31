import unittest
from collections import defaultdict
from fractions import Fraction
from itertools import product
from observational_succ.bipolar_decoder import *


class BipolarDecoder(unittest.TestCase):
    def test_clock_and_offset_gluing(self):
        for n in (1,3,6):
            for seed in (1,3,5,27,703,10087,6171,99991):
                tape=lag_one(seed,n)
                w=tape["letters"][:n]
                K=sum(w); C=offset_rail(w)["C"]
                g=joint_clock(n,K,C,K-1,tape["C_impulse_delta"],tape["B_impulse_delta"])
                self.assertEqual(tuple(x["letters"] for x in g["accepted"]),(tape["letters"],))
                # All-zero lag lane has no anchor by itself, but m,K pays it.
                if len(set(tape["letters"]))==1:self.assertIsNone(g["provisional"]["letters"])
        with self.assertRaises(ValueError):joint_clock(2,3,7,2,(0,0,1),(0,-5,1))

    def test_union_against_direct_small_seeds(self):
        for m,K in ((2,5),(3,7),(4,7)):
            words=tuple(compositions(m,K))
            for depth in (0,2,K-1):
                for C in sorted({offset_rail(w)["C"]%2**depth for w in words}):
                    for v in range(3):
                        rr=(Report(7,0,"state",3,1,v),)
                        D=cucc_decode(m,K,C,depth,rr)
                        P=2**(K+1)*3
                        actual={x for x in range(1,P,2) if (lambda w:sum(w)==K and offset_rail(w)["C"]%2**depth==C)(actual_word(x,m)[0]) and x%3==v}
                        predicted={r["origin_residue"]+j*r["origin_step"] for r in D["fibres"] for j in range(P//r["origin_step"])}
                        self.assertEqual(predicted,actual)

    def test_merger_and_chirality(self):
        p=merge_pair((1,3,3),(2,4,1))
        self.assertEqual(p["state"],((2,40,22,0),(0,192,108,0)))
        self.assertEqual(p["delta"],((-38,18,22),(-192,84,108)))
        q=merge_pair((2,4,1),(1,3,3))
        for h in (0,1,2,21,999):
            t=paired_pp(p,h)["tape"];s=paired_pp(q,h)["tape"]
            self.assertEqual(t["plus"],s["plus"])
            self.assertEqual(t["minus"],tuple(-x for x in s["minus"]))
            self.assertEqual(t["left"][-1],11+54*h)
            for i,b in enumerate(p["state"][1]):
                D=pull_chiral(p,(ChiralReport(2,i,"state",t["state"][i]),))
                self.assertEqual(D["exact"],h if b else None)
            for i,b in enumerate(p["delta"][1]):
                D=pull_chiral(p,(ChiralReport(2,i,"delta",t["delta"][i]),))
                self.assertEqual(D["exact"],h if b else None)
        self.assertEqual(sum(p["delta"][1]),0)
        self.assertEqual(structural_aperture(p,256)["rank"],64)
        self.assertEqual(structural_aperture(p,256)["gcd"],12)
        split=offset_bipolar(3,7,58,-27,6)
        self.assertEqual(split["left"]["fibres"][0]["letters"],(1,3,3))
        self.assertEqual(split["right"]["fibres"][0]["letters"],(2,4,1))
        with self.assertRaises(Inconsistent):pull_chiral(p,(ChiralReport(1,1,"state",41),))
        with self.assertRaises(Inconsistent):pull_chiral(p,(ChiralReport(1,3,"state",2),))
        with self.assertRaises(Inconsistent):pull_chiral(p,(ChiralReport(1,1,"state",40-192),))
        with self.assertRaises(Inconsistent):merge_pair((1,),(2,))

    def test_modular_rank_and_native_report_intersection(self):
        p=merge_pair((1,3,3),(2,4,1))
        for h in (0,1,5,11,77):
            t=realize(p,h)
            for M in (2,16,64,256,3,27,81,72,105):
                rr=tuple(ChiralReport(i,i,"state",t["state"][i]%M,M) for i in (1,2))
                D=pull_chiral(p,rr)
                brute=[j for j in range(M) if all((p["state"][0][r.clock]+j*p["state"][1][r.clock])%M==r.value for r in rr)]
                self.assertEqual(brute,list(range(D["residue"],M,D["step"])))
                for N in (64,81,96):
                    self.assertEqual(terminal_rank(D,N)["rank"],len({(p["terminal_base"]+p["terminal_stride"]*(D["residue"]+j*D["step"]))%N for j in range(N)}))
            l=(Report(10,1,"state",2,9,t["left"][1]%512),)
            r=(Report(11,1,"delta",3,5,(t["right"][1]-t["right"][2])%243),)
            rr=(ChiralReport(2,2,"state",t["state"][2]%256,256),)
            D=pull_chiral(p,rr,l,r)
            self.assertEqual((h-D["residue"])%D["step"],0)
            for j in range(D["residue"],D["residue"]+2*D["step"],D["step"]):
                u=realize(p,j)
                self.assertEqual(u["left"][1]%512,l[0].residue)
                self.assertEqual((u["right"][1]-u["right"][2])%243,r[0].residue)
                self.assertEqual(u["state"][2]%256,rr[0].value)

    def test_general_distinct_word_slope_and_rebase(self):
        buckets=defaultdict(list)
        for w in product(range(1,4),repeat=3):
            D=compile_history(w,())
            buckets[D["terminal_base"]%54].append(w)
        count=0
        for words in buckets.values():
            for w,z in product(words,repeat=2):
                p=merge_pair(w,z);count+=1
                self.assertEqual(any(p["state"][1]),w!=z)
                self.assertEqual(any(p["delta"][1]),w!=z)
                for h in (0,7,29):
                    t=paired_pp(p,h)["tape"]
                    structure=structural_aperture(p,256)
                    self.assertEqual(structure["merger_clock"],next(i for i,(x,y) in enumerate(zip(t["left"],t["right"])) if x==y))
                    rr=(ChiralReport(1,1,"delta",t["delta"][1]%32,32),)
                    D=pull_chiral(p,rr)
                    a,y=actual_step(t["left"][-1])
                    N=rebase(D,a)
                    j,k=N["affine"]
                    self.assertTrue(h>=j and (h-j)%k==0)
                    b=realize(N["direct"]["pair"],(h-j)//k)
                    self.assertEqual(b["left"],t["left"]+(y,))
                    self.assertEqual(b["right"],t["right"]+(y,))
        self.assertGreater(count,30)

    def test_full_union_and_no_free_aperture(self):
        D=merger_decode((3,7,0,0),(3,7,0,0))
        p=merge_pair((1,3,3),(2,4,1))
        self.assertIn((p["left"]["word"],p["right"]["word"]),[r["words"] for r in D["rows"] if r["decoder"] is not None])
        t=realize(p,11);c=ChiralReport(1,1,"state",t["state"][1])
        u=merger_decode((3,7,31,6),(3,7,85,6),(c,))
        self.assertEqual(len(u["fibres"]),1)
        self.assertEqual(u["fibres"][0]["exact"],11)
        for b in range(1,10):
            # 3y+1=2(17+81h); exact finite residue has ambiguous future
            h=(-17*pow(81,-1,2**b))%2**b
            r=(ChiralReport(1,1,"state",(40+192*h)%2**(b+6),2**(b+6)),)
            D=pull_chiral(p,r)
            self.assertEqual((D["residue"],D["step"]),(h,2**b))
            self.assertNotEqual(actual_step(11+54*h)[0],actual_step(11+54*(h+2**b))[0])
        S=sheet(p,range(13),16)
        self.assertEqual(sum(S["joint"].values()),1)
        self.assertEqual(len(S["sheet"].rows),13)


if __name__=="__main__":unittest.main()
