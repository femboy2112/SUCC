"""Exact source-only compensation; independent forward checks afterwards."""
import itertools
import unittest
from fractions import Fraction as F
from observational_succ import talisman_virtual_compensation as v
from observational_succ.talisman_ternary_convergence import carrier_prefix, virtual_ledger
from observational_succ.talisman_terminal_borwein import certificate
from observational_succ.talisman_primitive_compensation import edge

def oracle(x,L):
    q=F(1);out=[]
    for i in range(L+1):
        b=x%2;out.append((x,q,b,(x-1)//2))
        x=(3*x+1)//2 if b else x//2
        q*=F(2,3) if b else 2
    return tuple(out)

def vp(x,p):
    if not x:raise ValueError("zero")
    n,d=F(x).numerator,F(x).denominator
    n=abs(n);k=0
    while n%p==0:n//=p;k+=1
    while d%p==0:d//=p;k-=1
    return k

class VirtualCompensation(unittest.TestCase):
    def test_micro_oracle(self):
        for x in range(1,193):
            for L in (0,1,2,3,7,15,24):
                t=v.micro_ledger(x,L,3)
                got=tuple((st["value"],st["q"],st["bit"],st["rank"]) for st in t["states"])
                self.assertEqual(got,oracle(x,L))
                self.assertEqual(v.decode_signs(t["initial_pole"],t["signs"]),t["bits"])
                for a,b,row in zip(t["states"],t["states"][1:],t["rows"]):
                    self.assertEqual(row["signed"],b["R"]-a["R"])
                    self.assertEqual(row["omega"],b["q"]/2)
                    self.assertEqual(row["poles"],(a["bit"],b["bit"]))
                    if row["signal"]:
                        self.assertEqual(vp(row["signed"],2),row["micro"])
                        self.assertEqual(vp(row["signed"],3),-row["ternary_exponent"])
                        for p in (5,7,11):self.assertEqual(vp(row["signed"],p),0)

    def test_permutation_and_boundary(self):
        for L in range(9):
            signs=set()
            for x in range(1,2**(L+1),2):
                t=v.micro_ledger(x,L,4);signs.add(t["signs"])
                self.assertEqual(t["bits"],v.micro_ledger(x+2**(L+1),L,3)["bits"])
            self.assertEqual(len(signs),2**L)
        self.assertEqual(v.decode_signs(1,(0,0,0)),(1,0,1,0))
        self.assertEqual(v.decode_signs(0,(0,0,0)),(0,1,0,1))
        with self.assertRaises(ValueError):v.decode_signs(0,(1,))
        with self.assertRaises(ValueError):v.decode_signs(1,(-1,))
        # Even endpoint: omission of the paired boundary debit invents rank.
        t=v.micro_ledger(5,1);s=t["states"][-1]
        self.assertEqual((s["value"],s["rank"],s["boundary_debit"]),(8,3,F(1,3)))
        self.assertEqual(s["raw_discharge"],0)
        self.assertEqual(s["shifted_discharge"],F(1,3))
        self.assertEqual(t["signs"],(0,))

    def test_macro_controls(self):
        for x,n in ((1,5),(3,2),(7,5),(27,41),(31,39),(871,65),(255,25)):
            t=v.macro_compensation(x,n,forms=False)
            T=t["macro"]
            self.assertEqual(t["residual"],T["states"][-1]["B"]/2)
            for row,raw in zip(t["blocks"],T["rows"]):
                a=row["a"];p=raw["pressure"]
                self.assertEqual(row["net"],p*(2-2**(a-1)))
                self.assertEqual(row["words"],(1,) if a==1 else (0,)+(-1,)*(a-2)+(0,))
                self.assertEqual(row["neutral"],p if a>=2 else 0)
                self.assertEqual(row["primitive"],edge(row["source"])["pair_max"])
            self.assertEqual(t["activation"]-t["discharge"]+F(x-1,2),t["residual"])
            w=t["weighted"]
            self.assertEqual(w["final"]-w["initial"],w["positive"]-w["negative"]+w["transport"])
        # Padded physical root cycle: raw G,D grow, reduced support is unchanged.
        a=v.macro_compensation(27,41,forms=False);b=v.macro_compensation(27,45,forms=False)
        self.assertEqual((a["positive"],a["negative"]),(b["positive"],b["negative"]))
        self.assertGreater(b["activation"],a["activation"])
        self.assertEqual((b["activation"]-a["activation"]),(b["discharge"]-a["discharge"]))
        self.assertNotEqual(a["weighted"]["transport"],0)

    def test_renewal_and_primitive(self):
        for x in (*range(1,513),*(1+2**(k+1) for k in range(1,65)),2**80+2):
            r=v.renewal(x)
            if x<=2:self.assertEqual(r["kind"],"ROOT_PAIR");continue
            t=(x-1)//2;k=vp(t,2)
            self.assertEqual(r["offset"],k)
            bits=tuple(st[2] for st in oracle(x,k+1))
            signs=tuple(a+b-1 for a,b in zip(bits,bits[1:]))
            self.assertEqual(signs,(0,)*k+(r["sign"],))
            self.assertEqual(r["sign"],(2*(x%2)-1)*(-1)**k)
            if x%2:
                self.assertGreaterEqual(r["relative"],r["Y"]/12)
                self.assertGreaterEqual(r["weight"],F(x,27)*r["Y"])
                self.assertLessEqual(k,r["primitive_horizon"])
        self.assertEqual(v.renewal(9)["sign"],1)
        self.assertEqual(v.renewal(17)["sign"],-1)

    def test_pole_runs(self):
        for x in range(1,257):
            a=v.pole_run(x);r=(x-1)//2
            if not r:self.assertTrue(a["terminal"]);continue
            k=vp(r+1,2);b=x%2
            self.assertEqual(a["length"],k)
            self.assertEqual(a["endpoint_rank"],3**(b*k)*(r+1)//2**k-1)
            self.assertEqual(a["ledger"]["signs"],(2*b-1,)*k+(0,))
        # Negative block literally consumes binary trailing ones.
        for k in range(1,20):
            a=v.pole_run(2**(k+1))
            self.assertEqual(a["length"],k)
            self.assertTrue(a["terminal"])
        self.assertEqual(v.pole_run(7)["length"],2)

    def test_compensation_pairs(self):
        for x in range(1,256,2):
            t=v.compensation_pair(x)
            self.assertEqual(t["compensates"],t["negative_run"]>=t["threshold"])
            self.assertEqual(t["compensates"],t["mantissa"]%t["modulus"]==t["residue"])
        self.assertTrue(v.compensation_pair(3)["compensates"])
        self.assertFalse(v.compensation_pair(11)["compensates"])
        # Exact complete residue enumeration for each tested burst length.
        for k in range(1,11):
            sample=v.compensation_pair(2**(k+1)-1);M=sample["modulus"]
            hits=0
            for u in range(1,M,2):
                x=2**(k+1)*u-1
                hits+=v.compensation_pair(x)["compensates"]
            self.assertEqual(hits,1)

    def test_neutral_local_vs_terminal_and_dyadic_witness(self):
        # x=9 has a=2 but is not terminal. First nonzero after 2 microclocks.
        t=v.macro_compensation(9,1,forms=False)
        self.assertEqual(t["blocks"][0]["words"],(0,0))
        self.assertGreater(t["residual"],0)
        self.assertEqual(v.renewal(9)["offset"],2)
        for x in (7,27,871):
            t=v.micro_ledger(x,50)
            for st in t["states"]:
                y=st["value"];h=st["micro"];r=st["rank"]
                witness=v.renewal(y)
                if r:
                    self.assertEqual(witness["offset"],vp(r,2))
                    self.assertEqual(vp(st["R"],2),h+witness["offset"])
                    # Nonzero term in any odd place is never arbitrarily small.
                    q=st["q"]*witness["weight"]*witness["sign"]
                    self.assertEqual(vp(q,2),h+witness["offset"])
                    self.assertEqual(vp(q,5),0)
                    self.assertLessEqual(vp(q,3),0)

if __name__=="__main__":unittest.main()
