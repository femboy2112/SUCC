"""Exact discriminating probes. Native iteration is validation only."""
import itertools
import unittest
from fractions import Fraction as F
from observational_succ import talisman_ternary_convergence as t
from observational_succ.talisman_ternary_intertextion import construct
from observational_succ.talisman_origin_geodesic import budget_tape
from observational_succ.talisman_primitive_compensation import edge

def direct_micro(x,L):
    E=[]
    for i in range(L):
        if x%2:E.append(i);x=(3*x+1)//2
        else:x//=2
    return tuple(E),x

class CT(unittest.TestCase):
    def test_coherent_windows(self):
        for x in range(1,129):
            for L in (0,1,2,3,7,8,9,15,16,19):
                expected=direct_micro(x,L)
                for width in (1,3,8):
                    r=t.carrier_prefix(x,L,width)
                    self.assertEqual((r["positions"],r["endpoint"]),expected)
                    self.assertEqual(r["residual"],-3*expected[1])
        for x in (1,7,27,871,2**80+1):
            a=t.carrier_prefix(x,41,8)
            for l in range(42):
                b=t.carrier_prefix(x,l,3)
                self.assertEqual(b["positions"],tuple(e for e in a["positions"] if e<l))
            # homogeneous extension h(S)=h(S_left)+2^L*3^-m*h(S_right)
            u=t.carrier_prefix(x,13);v=t.carrier_prefix(u["endpoint"],28)
            p,h,c=u["gamma"];P,H,C=v["gamma"]
            self.assertEqual(a["gamma"],(p*P,h*H,H*c+p*C))

    def test_linear_horizon_native(self):
        for x in (*range(1,128,2),257,871,1023,2**64-1):
            for n in (0,1,3,12):
                got=t.virtual_ledger(x,n,forms=False)
                if n:
                    expected=budget_tape(x,n)
                    self.assertEqual(got["word"],tuple(r["a"] for r in expected["rows"]))
                    for a,b in zip(got["states"],expected["states"]):
                        self.assertEqual((a["x"],a["Q"],a["B"],a["rank_quotient"]),(b["x"],b["Q"],b["B"],b["q"]))
                    for a,b in zip(got["rows"],expected["rows"]):
                        self.assertEqual((a["source_digit"],a["source_purchase"],a["minus"]),(b["d"],b["buy"],b["delta"]))
                self.assertLess(got["states"][-1]["micro"],got["window_horizon"])

    def test_terminal_static_join(self):
        for x,n in [(1,0),(3,2),(7,5),(27,41),(871,65)]:
            g=t.virtual_ledger(x,n)
            r=construct(x,n,5000,4)
            self.assertEqual(r["status"],"FOUND")
            self.assertEqual(g["word"],r["chain"]["word"])
            self.assertEqual(g["first_root"],n)
            self.assertEqual(g["states"][-1]["normalized_rank_carry"],-F(x-1,2))
            for st in g["states"]:
                self.assertEqual(st["target_aperture"]["atom"]["value"],int(st["rank_quotient"]==0))
        g=t.virtual_ledger(7,2)
        self.assertEqual(g["source_exhaustion"],2)
        self.assertIsNone(g["first_root"])
        self.assertGreater(g["states"][-1]["rank"],0)

    def test_root_aperture_alias_and_cap(self):
        for K in (1,2,8,32):
            L=(8*K).bit_length()
            for x in range(1,8*K+2,2):
                r=t.root_aperture(x,K)
                if r["cap_holds"]:self.assertEqual(r["match"],x==1)
            r=t.root_aperture(1+2**L,K)
            self.assertTrue(r["match"]);self.assertFalse(r["cap_holds"]);self.assertFalse(r["root"])
        # Arbitrarily deep root-like words, but nonterminal endpoint.
        for m in range(1,11):
            x=1+2**(2*m+1);g=t.virtual_ledger(x,m,forms=False)
            self.assertEqual(g["word"],(2,)*m)
            self.assertEqual(g["states"][-1]["x"],1+2*3**m)

    def test_capped_graph(self):
        for K in (1,4,16,64,256):
            g=t.capped_graph(K)
            self.assertEqual(sum(g["counts"].values()),4*K+1)
            for r in g["outcomes"]:
                y=r["origin"];path=[]
                while y!=1 and y not in path:
                    a=edge(y)
                    if a["pair_max"]>K:break
                    path.append(y);y=a["target"]["x"]
                kind="ROOT" if y==1 else "CYCLE" if y in path else "CAP_EXIT"
                self.assertEqual((r["kind"],r["boundary"],r["path"]),(kind,y,tuple(path)))
            self.assertLessEqual(g["exact_horizon"],g["coarse_horizon"])
        # Synthetic cycle control does not use native positive Collatz.
        v={3:dict(allowed=True,target=5),5:dict(allowed=True,target=3)}
        self.assertEqual(t.classify_cap(3,v,5)["cycle"],(3,5))
        v[5]["allowed"]=False
        self.assertEqual(t.classify_cap(3,v,5)["kind"],"CAP_EXIT")
        v[5]=dict(allowed=True,target=1)
        self.assertEqual(t.classify_cap(3,v,5)["kind"],"ROOT")

    def test_adelic_rank(self):
        got=t.virtual_ledger(27,41,forms=False)
        for st in got["states"]:
            for r in st["residuals"]:
                self.assertEqual(r["real"]*r["norm2"]*r["norm3"],r["primitive"])
            self.assertEqual(st["residuals"][0]["real"],st["B"]/2)
            self.assertEqual(st["residuals"][1]["real"]-st["residuals"][0]["real"],st["Q"])
        for i,row in enumerate(got["rows"]):
            self.assertEqual(row["pair_max"],max(r["primitive"] for st in got["states"][i:i+2] for r in st["residuals"]))
        self.assertEqual(got["states"][-1]["residuals"][0]["primitive"],0)
        self.assertEqual(got["states"][-1]["residuals"][1]["primitive"],1)

    def test_falsifiers_for_naive_horizon(self):
        g=t.virtual_ledger(27,41,forms=False)
        self.assertEqual(g["source_exhaustion"],3)
        self.assertEqual(g["first_root"],41)
        self.assertGreater(max(r["pair_max"] for r in g["rows"]),27**2)
        self.assertGreater(max(s["normalized_rank_carry"] for s in g["states"]),0)
        self.assertEqual(g["states"][-1]["normalized_rank_carry"],-13)
        self.assertEqual(t.capped_graph(729)["outcomes"][(27-1)//2]["kind"],"CAP_EXIT")
        self.assertEqual(t.capped_graph(1025)["outcomes"][(27-1)//2]["kind"],"ROOT")

if __name__=="__main__":unittest.main()
