import unittest,json,gzip,hashlib
from pathlib import Path
from functools import lru_cache
from unittest.mock import patch
from importlib.util import spec_from_file_location,module_from_spec
ROOT=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_nuclei_primitivi"
spec=spec_from_file_location("np_probe",ROOT/"probe.py")
P=module_from_spec(spec);spec.loader.exec_module(P)

class Nucleus(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shells,cls.births,cls.w=P.build(7)
        cls.ranks,cls.edges,cls.reject=P.rank_build(10)
        cls.bank={n:s for g in cls.shells for n,s in g.items()}
    def test_root(self):self.assertEqual(P.decode(""),1);self.assertEqual(P.decode("()"),2)
    def test_shape_collision(self):
        a,b=self.bank[7],self.bank[9]
        self.assertNotEqual(a,b);self.assertEqual((P.leaves(a),P.nodes(a)),(P.leaves(b),P.nodes(b)))
    def test_composite_rejected(self):
        with self.assertRaises(ValueError):P.decode("((()))")
        with self.assertRaises(ValueError):P.decode("(()()())") # 8+1=9
    def test_malformed(self):
        for s in ("(",")","()a","()(())"):
            with self.assertRaises(ValueError):P.decode(s)
    def test_no_primality_oracle_in_builders(self):
        with patch.object(P,"isprime",side_effect=AssertionError("external oracle")),patch.object(P,"decode",side_effect=AssertionError("external decoder")):
            self.assertEqual(P.build(4)[0],self.shells[:5]);self.assertEqual(P.rank_build(5)[0],self.ranks[:6])
    def test_shells(self):
        self.assertEqual([len(g) for g in self.shells],[1,2,5,11,26,59,137,312])
        self.assertEqual(sorted(self.shells[2]),[4,5,6,7,9])
    def test_rank_layers(self):
        self.assertEqual([len(g) for g in self.ranks],[1,1,2,3,5,9,13,23,36,65,100])
        self.assertEqual(sorted(self.ranks[2]),[3,4])
    def test_rank_guard_witness(self):
        for k,n,d,p,q in self.reject:
            self.assertEqual(p%q,0);self.assertTrue(P.isprime(q))
            self.assertLessEqual(P.nodes(self.bank[q]),k)
    def test_shell_guard_witness(self):
        for h,x,p,q in self.w:
            if q:self.assertEqual(p%q,0);self.assertLess(P.leaves(self.bank[q]),h)
            else:self.assertTrue(P.isprime(p))
    def test_independent(self):
        spf,hs,ls,cs=P.independent(7)
        self.assertEqual(set(self.bank),{n for n in range(1,len(hs)) if hs[n]<=7})
        for n,s in self.bank.items():self.assertEqual((s,P.leaves(s),P.nodes(s)),(cs[n],hs[n],ls[n]))
        for k,g in enumerate(self.ranks):self.assertEqual(set(g),{n for n in range(1,2**k+1) if ls[n]==k})
    def test_multiplicity(self):
        self.assertEqual(P.value(P.join(self.bank[7],self.bank[9])),63)
        self.assertEqual(P.decode(P.phi_forest(self.bank[9])),6)
    def test_root_edge_reverse(self):
        for k,n,d,m in self.edges:
            code=self.ranks[k+1][m];s=self.ranks[k][n]
            self.assertIn(s,[P.unfold(code,i) for i in range(len(P.parts(code)))])
            self.assertEqual(m,n//d*(d+1))
    def test_all_paths_rank(self):
        for n,s in self.bank.items():
            L=P.nodes(s)
            while s:s=P.unfold(s,0);L-=1
            self.assertEqual(L,0)
    def test_labeled_schedule_count(self):
        def enumerate_schedule(code):
            parents=[]
            def visit(t,parent):
                i=len(parents);parents.append(parent)
                for c in P.parts(t[1:-1]):visit(c,i)
            for t in P.parts(code):visit(t,-1)
            @lru_cache(None)
            def count(mask):
                if mask==(1<<len(parents))-1:return 1
                return sum(count(mask|(1<<i)) for i,p in enumerate(parents) if not mask>>i&1 and (p==-1 or mask>>p&1))
            return count(0)
        for n in (1,4,7,9,13,27,43):self.assertEqual(P.schedules(self.bank[n]),enumerate_schedule(self.bank[n]))
    def test_extremal_rank(self):
        self.assertEqual(P.nodes(self.bank[43]),2*P.leaves(self.bank[43]))
        self.assertEqual(P.nodes(self.bank[128]),P.leaves(self.bank[128]))
    def test_causal_square(self):
        for n,m in ((7,9),(6,6),(3,5),(1,43),(27,41)):
            a,b=self.bank[n],self.bank[m]
            joint=P.join(a,b)
            self.assertEqual(P.decode(joint),n*m)
            self.assertEqual(P.nodes(joint),P.nodes(a)+P.nodes(b))
            for retained,removed in ((a,b),(b,a)):
                c=removed
                for step in range(P.nodes(removed)):
                    previous=P.join(retained,c);t=P.parts(c)[0];c=P.unfold(c,0)
                    self.assertIn(P.join(retained,c),[P.unfold(previous,i) for i,r in enumerate(P.parts(previous)) if r==t])
                self.assertEqual(c,"")
    def test_collatz_bridge_coprime(self):
        from math import gcd
        for n in (1,3,5,7,9,27):
            r=P.collatz_record(n,self.bank[n],self.bank)
            self.assertEqual(gcd(n,r[5]),1)
            self.assertEqual(P.nodes(r[3]),r[4]+P.nodes(r[6]))
            self.assertEqual(P.leaves(r[3]),r[4]+P.leaves(r[6]))
    def test_collatz_root(self):
        self.assertEqual(P.collatz_record(1,"",self.bank)[4:6],[2,1])
    def test_collatz_rank_nonmonotone(self):
        r=P.collatz_record(27,self.bank[27],self.bank)
        self.assertEqual(r[5],41)
        self.assertGreater(P.nodes(r[6]),P.nodes(r[1]));self.assertGreater(P.leaves(r[6]),P.leaves(r[1]))
    def test_internal_leaves_not_divided(self):
        r=P.collatz_record(3,self.bank[3],self.bank)
        self.assertEqual(r[4:6],[1,5]);self.assertEqual(P.leaves(r[6]),2)
    def test_receipt(self):
        m=json.loads((ROOT/"RECEIPT_MANIFEST.json").read_text()); raw=b""
        for part in m["parts"]:
            chunk=(ROOT/part["file"]).read_bytes();self.assertEqual(hashlib.sha256(chunk).hexdigest(),part["sha256"]);raw+=chunk
        self.assertEqual(hashlib.sha256(raw).hexdigest(),m["sha256"])
        d=json.loads(gzip.decompress(raw));self.assertEqual(sum(len(g) for g in d["shells"]),6739)
        self.assertEqual(sum(len(g) for g in d["rank_layers"]),1936)
