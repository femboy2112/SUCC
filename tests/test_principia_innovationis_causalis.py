import gzip,hashlib,json,unittest
from fractions import Fraction as F
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
ROOT=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_innovationis_causalis"
spec=spec_from_file_location("ic_probe",ROOT/"probe.py");P=module_from_spec(spec);spec.loader.exec_module(P)

class Native(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.rows=P.lc(192)
    def test_literal_boundary(self):self.assertEqual(P.literal(1)[0],F(47,15))
    def test_nine_clock(self):
        p,q,EP,EQ,g,gamma=P.literal(8);self.assertEqual(P.gcd(p.denominator,q.denominator),g//3)
    def test_lc_ticks(self):self.assertEqual(len(self.rows),192)
    def test_first_birth(self):
        self.assertEqual(self.rows[1]["delta"],1)
        self.assertEqual(self.rows[2]["delta"],5)
    def test_prime_power(self):
        r=self.rows[4];self.assertEqual(r["delta"],3);self.assertEqual(P.gcd(r["Hprev"],3),3)
    def test_source_singleton(self):self.assertTrue(all(r["allowed"]==[0] for r in self.rows))
    def test_birth_reset(self):self.assertTrue(all(r["d"]==r["k"]%r["delta"] for r in self.rows))
    def test_inverse(self):
        for r in self.rows:
            self.assertEqual((r["m"]+(r["d"]+r["v"])/r["delta"]-r["Hprev"]*r["gamma"])/16,r["oldv"])
    def test_wrong_origin(self):
        r=self.rows[19];self.assertNotEqual((r["k"]+1)%r["H"],r["k"])
    def test_dropped_integer_carry(self):
        r=next(r for r in self.rows if r["w"]>0)
        self.assertNotEqual(F(r["k"]-r["c"],16*r["delta"]),r["oldk"])
    def test_quantization(self):
        for r in self.rows:self.assertLess(abs(r["u"]-F(r["d"],r["delta"])),F(1,r["delta"]))
    def test_empirical_holdout(self):
        e=P.empirical(self.rows);self.assertEqual((e["train_N"],e["holdout_N"],e["train_hits"],e["holdout_hits"]),(41,33,16,6))
        self.assertEqual(e["holdout"]["full"]["debt"],3)
    def test_block_ledger(self):
        for lo,hi,q,E in [(1,96,1,F(59,288)),(97,192,16,F(22,9))]:
            b=P.block_response(self.rows,lo,hi,q);self.assertEqual(sum(b["parts"]),E);self.assertEqual(b["energy"],E)
    def test_ap(self):
        for k,j,t in [(1,0,12),(2,8,16),(5,80,16)]:
            r=P.ap(k,j,t)
            for y in r["rows"]:self.assertEqual(y["d"],(-y["force_numerator"])%y["R"])
    def test_ap_mutated_reset(self):
        r=next(y for y in P.ap(1,0,12)["rows"] if y["R"]>1)
        self.assertNotEqual((1-r["force_numerator"])%r["R"],r["d"])

class Conditional(unittest.TestCase):
    def test_crt(self):self.assertEqual(P.controls()["crt"]["defect"],0)
    def test_xor(self):self.assertEqual(P.controls()["xor"]["defect"],2)
    def test_full(self):self.assertEqual(P.controls()["full"]["debt"],4)
    def test_nonuniform(self):self.assertGreater(P.debt([0,0,1],2,lambda _:0,lambda x:x)["debt"],0)
    def test_non_coprime(self):self.assertEqual(P.shadow(9,27)["counts"],[(0,9),(1,9),(2,9)])
    def test_plateau(self):self.assertEqual(P.shadow(15,3)["delta"],1)
    def test_overlap_carry(self):self.assertEqual(P.shadow(9,27)["old"],9)
    def test_correlated_borwein(self):self.assertEqual(P.controls()["correlated_factorization"],[0,1])
    def test_linear_mark(self):self.assertEqual(len(P.controls()["linear"]),9)
    def test_known_lock(self):self.assertEqual(sum(a*b for a,b in P.controls()["known_lock"]),2)
    def test_chart_invariance(self):
        rows=list(P.product(range(3),range(5)));A=P.RE.chart(F(1,4))
        lift=[P.RE.mv(A,row) for row in rows]
        a=P.debt(rows,5,lambda x:x[0],lambda x:x[1]);b=P.debt(lift,5,lambda x:P.RE.mv(P.RE.inv(A),x)[0],lambda x:P.RE.mv(P.RE.inv(A),x)[1])
        self.assertEqual(a["debt"],b["debt"])
    def test_receipt(self):
        m=json.loads((ROOT/"RECEIPT_MANIFEST.json").read_text());bs=[]
        for r in m["parts"]:
            b=(ROOT/r["name"]).read_bytes();self.assertEqual(len(b),r["bytes"]);self.assertEqual(hashlib.sha256(b).hexdigest(),r["sha256"]);bs.append(b)
        data=b"".join(bs);self.assertEqual(hashlib.sha256(data).hexdigest(),m["sha256"]);raw=gzip.decompress(data);self.assertEqual(hashlib.sha256(raw).hexdigest(),m["raw_sha256"]);self.assertEqual(len(json.loads(raw)["lc"]),192)
