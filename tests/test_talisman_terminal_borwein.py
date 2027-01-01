import ast
from fractions import Fraction as F
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from observational_succ import talisman_terminal_borwein as air
from observational_succ.talisman_origin_geodesic import budget_tape,borwein_selector,cdf_uniform_sum

def direct_verify(x,cap):
    """Independent forward oracle, used ONLY after construction."""
    y=x;w=[]
    for i in range(cap+1):
        if y==1:return tuple(w),i
        if i==cap:break
        z=3*y+1;a=0
        while z%2==0:z//=2;a+=1
        y=z;w.append(a)
    return tuple(w),None

class TestTerminalBorwein(unittest.TestCase):
    def test_static_spectrum_and_reverse(self):
        for n in range(1,6):
            for b in range(n,n+6):
                S=air.carrier_spectrum(n,b)
                self.assertEqual(len(S),__import__("math").comb(b-1,n-1))
                lo,hi=air.carry_bounds(n,b)
                self.assertEqual((min(S),max(S)),(lo,hi))
                for C,E in S.items():
                    self.assertEqual(air.reverse_coefficient(n,b,C)["exps"],E)
                    self.assertEqual(air.low_coefficient(n,b,C)["exps"],E)
                for C in (lo-1,hi+1,lo+2,hi-2):
                    r=air.reverse_coefficient(n,b,C);d=air.low_coefficient(n,b,C)
                    self.assertEqual(r["exps"],S.get(C))
                    self.assertEqual(d["exps"],S.get(C))

    def test_split_polynomial(self):
        for n in range(2,6):
            for A in range(n,n+5):
                for k in range(1,n):
                    out={}
                    for B in range(k,A-(n-k)+1):
                        for c,u in air.carrier_spectrum(k,B).items():
                            for d,v in air.carrier_spectrum(n-k,A-B).items():
                                C=3**(n-k)*c+2**B*d
                                self.assertNotIn(C,out)
                                out[C]=u+tuple(B+e for e in v)
                    self.assertEqual(out,air.carrier_spectrum(n,A))

    def test_terminal_catalog_and_padding(self):
        seen={}
        for n in range(0,5):
            for A in range(0,16):
                for x,E in air.terminal_catalog(n,A).items():
                    self.assertNotIn(x,seen)
                    seen[x]=(n,A)
                    c=air.certificate(x,n,A,E)
                    # Oracle only AFTER catalog selection and certification.
                    w,k=direct_verify(x,n)
                    self.assertEqual((c["word"],n),(w,k))
        self.assertEqual(seen[1],(0,0))
        self.assertEqual(seen[5],(1,4))
        # 5->1->1 has (4,2), a real raw terminal word but not first hit.
        self.assertIn(19,air.carrier_spectrum(2,6))
        self.assertNotIn(5,air.terminal_catalog(2,6))

    def test_origin_only_cohort_and_budget(self):
        cohort=[air.construct(x,45,100000) for x in range(1,64,2)]
        for r in cohort:
            self.assertEqual(r["status"],"FOUND")
            c=r["certificate"];x=c["origin"];n=c["n"]
            w,k=direct_verify(x,45)
            self.assertEqual((c["word"],n),(w,k))
            if n:
                self.assertIn(c["A"],air.candidate_exponents(x,n)["exponents"])
                native=budget_tape(x,n)
                for a,b in zip(c["states"],native["states"]):
                    self.assertEqual((a["x"],a["B"],a["Q"],a["q"]),(b["x"],b["B"],b["Q"],b["q"]))
                self.assertEqual(c["first_exhaustion"],native["first_exhaustion"])
                for i,(a,b) in enumerate(zip(c["rows"],native["rows"])):
                    self.assertEqual((a["a"],a["digit"],a["minus"],a["buy"]),(b["a"],b["d"],b["delta"],b["buy"]))
                    self.assertEqual((a["pair_max"],a["Y"],a["E"],a["plus"]),(native["pressure"]["native"]["rows"][i]["raw"]["pair_max"],native["states"][i]["Y"],native["states"][i]["E"],native["pressure"]["rows"][i]["plus"]))
                self.assertEqual(c["forms"][-1]["atom"],1)

    def test_borwein_delta_and_terminal_form(self):
        for n in (0,1,3,7):
            widths=tuple(F(1,2**(j+1)) for j in range(n))+(F(1,2**n),)
            self.assertEqual(sum(widths),1)
            # Shifted uniform convolution CDF: kernel selects integer 0 only.
            for k in (-2,-1,0,1,2):
                self.assertEqual(cdf_uniform_sum(1-k,widths)-cdf_uniform_sum(-k,widths),int(k==0))
        for x in (7,27,41,97):
            r=air.construct(x,45,250000);c=r["certificate"]
            self.assertEqual(r["status"],"FOUND")
            for i in (0,c["first_exhaustion"],c["n"]):
                B=borwein_selector(x,c["word"][:i])
                D=c["forms"][i]
                self.assertEqual((D["r"],D["phase"],D["atom"],D["widths"]),(B["aperture"]["r"],B["cylinder"]["phase"],B["atom"]["value"],B["widths"]))
                self.assertEqual(B["first_hit_selector"],int(i==c["n"]))

    def test_subprocess_isolation_and_caps(self):
        path=Path(air.__file__)
        tree=ast.parse(path.read_text())
        allowed={"fractions","functools","itertools","math","json","sys"}
        for node in ast.walk(tree):
            if isinstance(node,ast.Import):
                self.assertTrue(all(a.name in allowed for a in node.names))
            if isinstance(node,ast.ImportFrom):self.assertIn(node.module,allowed)
        with tempfile.TemporaryDirectory() as d:
            script=Path(d)/"airgap.py";shutil.copyfile(path,script)
            proc=subprocess.run([sys.executable,"-I","-S",str(script)],cwd=d,
                input=json.dumps(dict(x=27,max_clock=45,max_nodes=100000)),
                text=True,capture_output=True,check=True)
            r=json.loads(proc.stdout)
            self.assertEqual((r["status"],r["certificate"]["n"],r["certificate"]["A"]),("FOUND",41,70))
        self.assertEqual(air.construct(27,2)["status"],"NO_HIT_BY_CAP")
        self.assertEqual(air.construct(27,45,1)["status"],"UNRESOLVED")
        self.assertEqual(air.construct(27,45,1)["certificate"],None)

    def test_low_end_distinguished_and_hard_holdout(self):
        # Same predeclared bounded horizon; reverse fails resource budget,
        # low-end target carries recover a certificate, but are equivalent
        # to forward valuation selection on true words.
        r=air.construct(871,72,1000,"reverse")
        self.assertEqual(r["status"],"UNRESOLVED")
        d=air.construct(871,72,1000,"low")
        self.assertEqual((d["status"],d["certificate"]["n"],d["certificate"]["A"]),("FOUND",65,113))
        self.assertEqual(d["certificate"]["word"],direct_verify(871,72)[0])
        for x in (27,31,41,97):
            r=air.construct(x,45,250000);d=air.construct(x,45,250000,"low")
            self.assertEqual(r["certificate"],d["certificate"])

if __name__=="__main__":unittest.main()
