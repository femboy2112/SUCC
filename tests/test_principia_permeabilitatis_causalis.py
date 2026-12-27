"""Exact controls; no finite observation promoted to universal selected distribution."""
import gzip, hashlib, json, unittest
from fractions import Fraction as F
from itertools import product
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_permeabilitatis_causalis"
spec=spec_from_file_location("pc_test",ROOT/"probe.py")
P=module_from_spec(spec);spec.loader.exec_module(P)
class TestPermeability(unittest.TestCase):
    def test_first_prime(self):
        self.assertEqual(P.fibre(15,21,3)["R"],7)
    def test_power_leak(self):
        self.assertEqual(P.fibre(9,27,3)["R"],1)
    def test_complete_mark(self):
        self.assertEqual(P.fibre(21,35,35)["capture1"],1)
    def test_plateau(self):
        self.assertEqual(P.fibre(45,15,1)["R"],1)
    def test_crt_exhaustive(self):
        for H,g in product(range(1,16,2),repeat=2):
            for m in P.divisors(g):
                r=P.fibre(H,g,m,3)
                self.assertEqual(r["R"]*r["mult"]*m,g)
    def test_illegal_readout(self):
        with self.assertRaises(AssertionError):P.fibre(15,21,2)
    def test_adaptive_leaves(self):
        for H,g in [(3,9),(15,105),(9,105)]:
            x=P.adaptive_tree(H,g)
            self.assertLessEqual(x["capture1"],min(1,F(x["leaves"],x["delta"])))
    def test_interval_whole(self):
        self.assertEqual(P.aperture(11,(F(0),F(1)),F(3,11))["K"],11)
    def test_interval_exact_endpoint(self):
        x=P.aperture(5,(F(0),F(1,80)),F(0))
        self.assertEqual((x["first"],x["last"],x["K"]),(0,0,1))
    def test_interval_wrap(self):
        x=P.aperture(5,(F(0),F(1,40)),F(4,5))
        self.assertEqual((x["first"],x["last"],x["K"]),(4,5,2))
    def test_grid_exact(self):
        self.assertEqual(P.grid(3,4),(F(1,3),F(1,3),F(1,3),F(0)))
        for p,q in product(range(1,15),repeat=2):
            self.assertEqual(P.grid(p,q),tuple(F(sum(i*q//p==a for i in range(p)),p) for a in range(q)))
    def test_uniform(self):
        a=P.metrics([(i,0,i%4,4) for i in range(12)],4,1)
        self.assertEqual((a["debt"],a["oracle_support"]),(0,F(1,4)))
    def test_point(self):
        a=P.metrics([(i,0,0,4) for i in range(12)],4,1)
        self.assertEqual((a["debt"],a["oracle_support"]),(3,1))
    def test_all_bank_and_empty(self):
        rows=[(i,i%2,i%4,4) for i in range(8)]
        self.assertEqual(P.metrics(rows,4,0)["oracle_support"],0)
        self.assertEqual(P.metrics(rows,4,4)["oracle_support"],1)
    def test_centered_sharp(self):
        a=P.metrics([(i,0,x,4) for i,x in enumerate([0]*6+[1]*2+[2]*2+[3]*2)],4,1)
        self.assertEqual((a["oracle_support"]-F(1,4))**2,F(3,16)*a["debt"])
    def test_identity_leak(self):
        a=P.metrics([(i,i,i%4,7) for i in range(12)],4,1)
        self.assertEqual((a["debt"],a["diag"],a["near"],a["far"]),(3,3,0,0))
    def test_pair_mutation(self):
        a=P.metrics([(i,0,i%4,5) for i in range(8)],4,1)
        self.assertNotEqual(a["debt"],a["diag"]+a["near"]+a["far"]+1)
    def test_grid_bias_retained(self):
        a=P.metrics([(0,0,0,3),(1,0,1,3),(2,0,2,3)],4,1)
        self.assertEqual(a["centered_diag"]+a["centered_near"]+a["centered_far"],0)
        self.assertEqual(a["debt"],a["grid_drift"])
    def test_holdout_unseen(self):
        a=P.fit([(0,0,1,3)],[(1,1,0,3),(2,0,0,3)],4,1)
        self.assertEqual((a["unseen"],a["hits"]),(1,1))
    def test_periodic_control(self):
        a=P.periodic_limit([1,2,1,2,1,2],0,2)
        self.assertTrue(a["censored"])
    def test_periodic_escape(self):
        a=P.periodic_limit([1,2,1,2,3],0,2)
        self.assertEqual((a["match"],a["censored"]),(4,False))
    def test_periodic_reference(self):
        for s in product(range(2),repeat=6):
            for K in range(1,5):
                self.assertEqual(P.periodic_limit(s,0,K)["match"],P.periodic_limit_reference(s,0,K))
    def test_sparse_control(self):
        s=[0]*128
        for j in [2,6,24,120]:s[j]=1
        self.assertTrue(set(s)<= {0,1})
        self.assertEqual(sum(s),4)
    def test_native_replay(self):
        src,ds,w,b,h=P.source(16,0)
        self.assertEqual("".join(format(i,"x") for i in ds),"243f6a8885a308d3")
        self.assertEqual(len(h),16)
        self.assertTrue(all(r["allowed"]==[0] for r in src))
        for row,digest in zip(src,h):self.assertEqual(P.sha(row),digest)
    def test_receipt_integrity(self):
        m=json.loads((ROOT/"RECEIPT_MANIFEST.json").read_text())
        z=b""
        for part in m["parts"]:
            b=(ROOT/part["name"]).read_bytes()
            self.assertEqual(len(b),part["bytes"])
            self.assertEqual(hashlib.sha256(b).hexdigest(),part["sha256"])
            z+=b
        self.assertEqual(hashlib.sha256(z).hexdigest(),m["gzip_sha256"])
        raw=gzip.decompress(z);self.assertEqual(hashlib.sha256(raw).hexdigest(),m["raw_sha256"])
        r=json.loads(raw)
        self.assertEqual(len(r["source_row_sha256"]),256)
        self.assertEqual(len(r["hex_digits"]),320)
        self.assertEqual(len(r["periodic"]),1344)
        self.assertEqual(r["fibre_count"],1498)
        self.assertTrue(all(not c["censored"] for c in r["periodic"]))
if __name__=="__main__":unittest.main()
