"""Exact cycle/Collatz controls, selected source receipts, no asymptotic inference."""
import gzip,hashlib,json,unittest
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from importlib.util import spec_from_file_location,module_from_spec
ROOT=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_collisionis_membranarum"
spec=spec_from_file_location("cm_test",ROOT/"probe.py");P=module_from_spec(spec);spec.loader.exec_module(P)
class Membrane(unittest.TestCase):
    def test_xor(self):
        r=P.controls()["xor"]
        self.assertEqual((r["debt"],r["synergy"],r["additive"]),(1,1,0))
    def test_tree(self):
        r=P.controls()["forest"]
        self.assertEqual((r["cycle_rank"],r["synergy"]),(0,0))
        self.assertIsInstance(r["debt"],F)
    def test_additive_cycle(self):
        self.assertEqual(P.controls()["additive"]["synergy"],0)
    def test_composite_crt(self):
        self.assertEqual(P.ctr(1,15,3,5)["synergy"],8)
    def test_prime_crt(self):
        self.assertEqual(P.ctr(15,21,3,7)["synergy"],0)
    def test_power_crt(self):
        self.assertEqual(P.ctr(9,27,3,9)["synergy"],0)
    def test_disconnected(self):
        rows=[(i,i%2,i%2,i%2,2) for i in range(4)]
        r=P.graph(rows,2)
        self.assertEqual((r["components"],r["common"],r["synergy"]),(2,1,0))
    def test_cycle_sign(self):
        r=P.controls()["xor"];C=r["cycles"][0]
        self.assertEqual(sorted(C),[-1,-1,1,1])
        self.assertEqual(sum(x for x in C),0)
    def test_weighted_cycle(self):
        rows=[(i,a,b,(a+b)%2,2) for i,(a,b) in enumerate([(0,0),(0,0),(0,1),(1,0),(1,1)])]
        r=P.graph(rows,2)
        self.assertEqual(r["debt"],r["common"]+r["additive"]+r["synergy"])
        self.assertEqual(r["synergy"],r["diag"]+r["near"]+r["far"])
    def test_grid_bias(self):
        rows=[(i,a,b,(a+b)%2,3+i) for i,(a,b) in enumerate(product(range(2),repeat=2))]
        r=P.graph(rows,2,True)
        self.assertEqual(r["synergy"],r["diag"]+r["near"]+r["far"])
    def test_mark_permutation(self):
        a=[(i,x,y,x^y,2) for i,(x,y) in enumerate(product(range(2),repeat=2))]
        b=[(i,1-x,1-y,z,p) for i,x,y,z,p in a]
        self.assertEqual(P.graph(a,2)["synergy"],P.graph(b,2)["synergy"])
    def test_pair_mutation(self):
        a=P.controls()["xor"]
        self.assertNotEqual(a["synergy"],a["diag"]+a["near"]+a["far"]+1)
    def test_exact_solver(self):
        self.assertEqual(P.solve([[2,1],[1,2]],[[1],[0]]),[[F(2,3)],[F(-1,3)]])
    def test_parity_branch(self):
        self.assertEqual(P.back(1),[(1,2),(5,4)])
        self.assertEqual(P.back(5),[(13,3),(53,5)])
    def test_all_units(self):
        for y in range(1,1000,2):
            if y%3:
                z=P.back(y)
                self.assertEqual(len(z),2)
                self.assertLessEqual(sum(a for _,a in z),10)
                for x,a in z:self.assertEqual(P.step(x),(y,a))
    def test_rejected_nonunit(self):
        with self.assertRaises(AssertionError):P.back(3)
    def test_residue_branch(self):
        for m in range(2,6):
            for y in range(1,3**m):
                if y%3:
                    for a,x in P.residue_back(y,m):
                        self.assertEqual((3*x+1-pow(2,a)*y)%3**m,0)
                        self.assertNotEqual(x%3,0)
    def test_binary_tree(self):
        b={1}
        for k in range(1,9):
            b={x for y in b for x,_ in P.back(y)}
            self.assertEqual(len(b),2**k)
    def test_all_ones_positive_finite(self):
        for k in range(1,6):
            A,B,x,y=P.cylinder([1]*k)
            self.assertEqual(x,2**(k+1)-1)
    def test_order_matters(self):
        self.assertNotEqual(P.cylinder([1,2])[1],P.cylinder([2,1])[1])
    def test_cylinder_and_three_code(self):
        for w in product(range(1,4),repeat=3):
            A,B,x,y=P.cylinder(w);u=x
            for a in w:u,b=P.step(u);self.assertEqual(a,b)
            self.assertEqual(u,y)
            self.assertEqual(y%27,P.three_code(w,3))
    def test_uniform_words(self):
        for m in range(1,6):
            r=P.finite_uniform(m)
            self.assertEqual(r["states"]*r["multiplicity"],r["words"])
    def test_geometric_not_uniform(self):
        r=P.geom_law(1)
        self.assertEqual(r["max"],F(2,3))
        self.assertNotEqual(r["max"],F(1,2))
    def test_geometric_bound(self):
        for m in range(1,4):self.assertLessEqual(P.geom_law(m)["max"],P.geom_law(m)["bound"])
    def test_lock_equation(self):
        for m in range(1,6):
            q=3**m
            for r in range(1,q):
                if r%3:self.assertEqual((2*r-3*r-1)%q==0,r==q-1)
    def test_rational_diagonal(self):
        self.assertEqual((3*F(1,5)+1)/8,F(1,5))
        self.assertEqual((3*F(-1)+1)/2,-1)
    def test_hostile_cycle(self):
        x=13
        for _ in range(3):x=(5*x+1)//2**P.v2(5*x+1)
        self.assertEqual(x,13)
    def test_receipt(self):
        m=json.loads((ROOT/"RECEIPT_MANIFEST.json").read_text());z=b""
        for p in m["parts"]:
            b=(ROOT/p["name"]).read_bytes()
            self.assertEqual(hashlib.sha256(b).hexdigest(),p["sha256"]);z+=b
        self.assertEqual(hashlib.sha256(z).hexdigest(),m["gzip_sha256"])
        raw=gzip.decompress(z)
        self.assertEqual(hashlib.sha256(raw).hexdigest(),m["raw_sha256"])
        r=json.loads(raw)
        self.assertEqual(len(r["source"]["row_sha"]),384)
        self.assertEqual(len(r["source"]["records"]),133)
        self.assertEqual(len(r["source"]["tables"]),12)
        self.assertEqual(r["collatz"]["uniform"][-1]["multiplicity"],384)
if __name__=="__main__":unittest.main()
