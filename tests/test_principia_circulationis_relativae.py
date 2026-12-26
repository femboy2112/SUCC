import gzip,hashlib,json,unittest
from fractions import Fraction as F
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
ROOT=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_circulationis_relativae"
spec=spec_from_file_location("cr_probe",ROOT/"probe.py");P=module_from_spec(spec);spec.loader.exec_module(P)
class Geometry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.geo=P.geo_bank(720);cls.bbp=P.bbp_bank(280)
        cls.IG=cls.geo[550]["G"];cls.IB=cls.bbp[259]["B"]
    def test_sqrt_bounds(self):
        a,b=P.sqrtI((F(2),F(2)),12);self.assertLessEqual(a*a,2);self.assertGreaterEqual(b*b,2)
    def test_sqrt_exact(self):self.assertEqual(P.sqrtI((F(1,4),F(1,4)),8),(F(1,2),F(1,2)))
    def test_anti_bbp_nested(self):
        self.assertTrue(all(P.subset(y["G"],x["G"]) for x,y in zip(self.geo,self.geo[1:])))
    def test_width(self):
        for r in self.geo:self.assertLessEqual(P.width(r["G"]),F(128,r["M"]**2))
    def test_independent(self):
        self.assertTrue(P.overlap(self.IG,self.IB))
        for n in [2,3,8,16,23,32]:self.assertTrue(P.subset(self.IG,P.rational_polygon(n)))
    def test_rational_transgression(self):
        u=F(2,3);f=4/(1+(1-u)**2)-4*u/(2-u*u)-4*(u-1)/(1+(1-u)**2)
        self.assertEqual(f,(4-2*u**3-u**4-u**5)/(1-u**8/16))
        self.assertNotEqual(f,(4+2*u**3-u**4-u**5)/(1-u**8/16))
    def test_true_first_exit(self):
        for m in range(50):self.assertEqual(P.first_escape(m,self.geo,self.IG,self.IB)["j"],m//2)
    def test_tail_interval(self):
        for n in [1,8,32,128]:
            for s in [0,1,10]:
                I=P.tail(n,s);B=P.scale(self.IB,16**(n-1));raw=self.bbp[n-1]["S"]*16**(n-1)
                self.assertTrue(P.subset(P.sub(B,P.point(raw)),I))
    def test_bank_escape(self):
        rows=P.bank_escape([F(22,7),F(157,50),F(355,113),P.ref(4,self.geo)], [2,24,67,123],self.IG,self.IB)
        self.assertTrue(all(x["j"]>x["start"] for x in rows))
    def test_rails(self):
        a=P.rails([4]*25,self.geo,self.IG,self.IB);b=P.rails([2*n+6 for n in range(25)],self.geo,self.IG,self.IB)
        self.assertFalse(a["locked"]);self.assertTrue(b["locked"])
        self.assertTrue(any(s["ell"] for s in a["seams"]))
    def test_future_seam_mutation(self):
        a=P.rails([4]*25,self.geo,self.IG,self.IB);j=next(i for i,s in enumerate(a["seams"]) if s["ell"])
        s=a["seams"][j];x=a["coeff"][j];y=a["coeff"][j+1]
        self.assertNotEqual(y[1],16*x[1]-s["c"])
    def test_ap_plateau_bound(self):
        r=P.ap_verify(1,0,8,self.geo,self.bbp)
        self.assertTrue(any(x["f"]==0 and x["bound"][0]>0 for x in r["rows"]))
    def test_selected_cofactor(self):
        rows=P.IC.lc(64)
        for n in [8,16,32,64]:
            x=P.cofactor(rows[n-1],self.geo,self.bbp);self.assertEqual(x["joint"]["deck"]["count"],1)
            self.assertTrue(P.contains_k(x["joint"]["deck"],rows[n-1]["k"]))
    def test_geometry_only_debt(self):
        x=P.cofactor(P.IC.lc(32)[-1],self.geo,self.bbp)
        self.assertGreater(x["geometry_only"]["deck"]["count"],10**18)
        self.assertEqual((x["m"],x["s"]),(105,16))
    def test_digit_wrap_control(self):
        self.assertEqual(P.floor(F(99,100)+F(2,100)),1)
    def test_rational_periodic(self):
        for j in range(10):self.assertEqual(P.dist(P.point(F(16**j,17))),(F(1,17),F(1,17)))
    def test_sparse_control(self):
        self.assertEqual(P.controls(self.geo,self.bbp)["sparse"],[1,2,6,24,120,720])
class Aperture(unittest.TestCase):
    def test_closed_endpoint(self):
        c=P.deck_count((F(1,5),F(2,5)),F(0),5)
        self.assertEqual(c["count"],2)
    def test_wrapped(self):
        c=P.deck_count((F(9,10),F(11,10)),F(0),10)
        self.assertEqual(c["count"],3);self.assertTrue(all(P.contains_k(c,k) for k in [9,0,1]))
    def test_full_circle(self):self.assertEqual(P.deck_count((F(-1,2),F(3,2)),F(1,99),33)["count"],33)
    def test_constraint_divisor(self):
        c=P.deck_count((F(0),F(1,2)),F(0),12,3,1)
        self.assertEqual(c["count"],2);self.assertFalse(P.contains_k(c,2))
    def test_open_prefix(self):
        c=P.bitprefix((F(1,16),F(3,16)),1);self.assertEqual((c["lo"],c["hi"],c["K"],c["bits"]),(1,2,2,1))
    def test_rate_count(self):self.assertEqual(P.bitprefix((F(0),F(1,4)),3)["bits"],10)
    def test_no_free_winding(self):self.assertIsNone(P.floor_cert((F(99,100),F(101,100))))
    def test_receipt(self):
        m=json.loads((ROOT/"RECEIPT_MANIFEST.json").read_text());bs=[]
        for r in m["parts"]:
            b=(ROOT/r["name"]).read_bytes();self.assertEqual(len(b),r["bytes"]);self.assertEqual(hashlib.sha256(b).hexdigest(),r["sha256"]);bs.append(b)
        data=b"".join(bs);self.assertEqual(hashlib.sha256(data).hexdigest(),m["sha256"]);raw=gzip.decompress(data);self.assertEqual(hashlib.sha256(raw).hexdigest(),m["raw_sha256"]);self.assertEqual(len(json.loads(raw)["dual"]),14)
