import json, gzip, hashlib, unittest
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from math import prod
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_transitionis_gradatae"
spec=spec_from_file_location("tg_probe",ROOT/"probe.py")
P=module_from_spec(spec);spec.loader.exec_module(P)

class Addresses(unittest.TestCase):
    def test_tree_roundtrip(self):
        for n in (3,5,7,11,31,73,1093):self.assertEqual(P.untree(P.tree(n)),n)
    def test_tree_bad(self):
        for tree in ((0,()),(3,()),(1,(((1,()),0),))):
            with self.assertRaises(ValueError):P.untree(tree)
    def test_decode_mutations(self):
        for a in ((1,((7,1),)),(0,((3,1),)),(2,((3,1),(3,1))), (1,((9,1),))):
            with self.assertRaises(ValueError):P.decode(a)
    def test_full_address(self):
        for n in range(1,600):self.assertEqual(P.decode(P.addr(n)),n)
    def test_two_schedules(self):
        for n in range(1,600):self.assertEqual(P.addr(n),P.firing(n));self.assertEqual(P.addr(n),P.firing(n,True))
    def test_additive(self):
        for n in range(1,50):
            for m in (1,2,3,11,49):self.assertEqual(P.addr(n*m),P.add(P.addr(n),P.addr(m)))
    def test_totient_height(self):
        for n in range(1,700):self.assertEqual(P.phi_steps(n),P.addr(n)[0]+int(n>1 and n%2))
    def test_collision(self):
        self.assertEqual(P.phi(7),P.phi(9));self.assertEqual(P.addr(7)[0],P.addr(9)[0]);self.assertNotEqual(P.addr(7),P.addr(9));self.assertNotEqual(P.chi4(7),P.chi4(9))
    def test_euler_tail(self):
        for n in (1,2,3,7,11,24,125,729,2047):
            A=P.addr(n);h=A[0];l,u=P.euler_bounds(A,8);ll,uu=P.euler_bounds(A,18)
            self.assertLessEqual(l,ll);self.assertLessEqual(uu,u)
            a,b=P.log_bounds(n);c,d=P.log_bounds(2)
            self.assertLessEqual(l,b-h*c);self.assertGreaterEqual(u,a-h*d)
    def test_height_euler_product(self):
        self.assertEqual(P.height_counts(6),[1,2,5,11,26,59,137])
    def test_gamma_source(self):
        for row in P.raw_gamma():
            self.assertEqual(prod(p**e for p,e in row["source_factors"]),int(row["den"]))

class Switches(unittest.TestCase):
    def test_root_stop(self):
        with self.assertRaises(ValueError):P.macro(1)
        self.assertTrue(P.step(5)["root"])
    def test_pure_rails(self):
        self.assertEqual(P.step(7)["K"],(0,()));self.assertEqual(P.step(25)["K"],(0,()))
    def test_deep_carry(self):
        self.assertNotEqual(P.step(13)["K"],(0,()))
    def test_return(self):
        m=P.macro(27);self.assertEqual(m["mode"],"return");self.assertEqual(m["endpoint"],m["actual"])
    def test_capture(self):
        m=P.macro(5);self.assertEqual(m["mode"],"capture");self.assertEqual(m["endpoint"],1)
        m=P.macro(13);self.assertEqual(m["endpoint"],3);self.assertEqual(m["actual"],5)
    def test_roundtrip(self):
        for n in range(3,4000,2):self.assertEqual(P.invert(P.macro(n)),n)
    def test_bad_record(self):
        m=P.macro(7)
        for k in ("endpoint","actual","d","n","deep","count"):
            bad=dict(m);bad[k]+=2
            with self.assertRaises(ValueError):P.invert(bad)
    def test_step_balance(self):
        for n in range(3,1500,2):P.step(n)
    def test_block_balance(self):
        for n in range(3,1500,2):P.audit_macro(n)
    def test_large_skip(self):
        m=P.macro(2**501-1);self.assertEqual(m["r"],500);self.assertEqual(P.invert(m),2**501-1)
    def test_switch_debt(self):
        for t,h in enumerate((1,2,4,8),1):
            y=2*3**(2**t)-1;self.assertEqual(P.center(y)[0]-P.addr(y+1)[0],h)
    def test_residue_gate(self):
        for r in range(1,9):
            for d in range(1,9):
                u=(pow(3,-r,2**(d+1))*(1+2**d))%2**(d+1)
                m=P.macro(2**(r+1)*u-1)
                self.assertEqual((m["r"],m["d"]),(r,d))
    def test_hostile_windows(self):
        for m in (1,2,5,20,100):
            n,A,L=1,0,0
            for a in [1,2]*m+[1]:
                y=n
                for _ in range(L):y=P.T(y)[0]
                k=(pow(3,-L,2**a)*((2**a-3*y-1)//2)*pow(3,-1,2**a))%2**a
                n+=2**(A+1)*k;A+=a;L+=1
            # Reconstruct residue with exact lift; choose positive representative
            # and additionally force n=11 mod 35 without changing word.
            mod=2**(A+1);n+=mod*(((11-n)*pow(mod,-1,35))%35+35)
            self.assertEqual(n%35,11)
            for _ in range(m):
                q=P.macro(n);self.assertEqual((q["r"],q["d"],q["mode"]),(1,2,"return"));self.assertGreater(q["endpoint"],n);n=q["endpoint"]

class Receipt(unittest.TestCase):
    def test_hash(self):
        m=json.loads((ROOT/"RECEIPT_MANIFEST.json").read_text());chunks=[]
        for part in m["parts"]:
            b=(ROOT/part["file"]).read_bytes();self.assertEqual(hashlib.sha256(b).hexdigest(),part["sha256"]);chunks.append(b)
        b=b"".join(chunks);self.assertEqual(hashlib.sha256(b).hexdigest(),m["sha256"])
        data=json.loads(gzip.decompress(b));self.assertEqual(len(data["macros"]),3999)
