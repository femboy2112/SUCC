import gzip, hashlib, json, unittest
from fractions import Fraction as F
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
ROOT=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_ramificationis_eisensteinianae"
spec=spec_from_file_location("re_probe",ROOT/"probe.py");P=module_from_spec(spec);spec.loader.exec_module(P)

class Metric(unittest.TestCase):
    def test_gaussian(self):self.assertEqual(P.norm(0,(3,4)),25)
    def test_eisenstein(self):self.assertEqual(P.norm(1,(3,4)),13)
    def test_rotors_not_conjugate(self):
        self.assertEqual(P.mm(P.J,P.J),((-1,0),(0,-1)))
        self.assertEqual(P.mm(P.mm(P.M,P.M),P.M),P.I)
    def test_marked_transport(self):self.assertEqual(len(P.charts()),25)
    def test_dual_wrong_transport(self):
        A=P.chart(F(1,4));x=(1,2);l=(2,3)
        self.assertNotEqual(P.dot(P.mv(A,l),P.mv(A,x)),P.dot(l,x))
    def test_area_shape(self):self.assertEqual(P.shape(P.compose(F(1),F(1))),9)
    def test_fractional_order_obstruction_witness(self):self.assertEqual(P.mul(F(1,2),(0,1),(0,1)),(-1,F(-1,2)))
    def test_order_checks(self):self.assertEqual(len(P.order_rows()),7)
    def test_order_discriminant(self):
        self.assertEqual(P.roots(0,1,2),(1,));self.assertEqual(P.roots(1,1,3),(1,))
    def test_index_not_repaired_by_mod_p(self):
        self.assertEqual(P.roots(1,2,2),(0,1));self.assertNotEqual(P.mul(F(1,2),(0,1),(0,1))[1]%1,0)

class Deck(unittest.TestCase):
    def test_exact_seam(self):
        p=[(F(1,2),F(1,3)),(F(3,2),F(-2,3))]
        d=P.deck(p,[2,3,6]);self.assertEqual(d["seams"],[(1,-1)])
    def test_static_loop(self):
        p=[(F(0),F(0)),(F(2),F(3))]
        d=P.deck(p,[2,3,6]);self.assertEqual(d["base"][0],d["base"][1]);self.assertNotEqual(d["projections"][6][0],d["projections"][6][1])
    def test_hidden_bank(self):self.assertEqual(P.deck([(F(0),F(0))],[2,3,7])["Q"],42)
    def test_cyclotomic(self):self.assertEqual(P.cyclo(3,2)[0],3)
    def test_prefix(self):self.assertEqual(P.cyclo_pairs(5,3,[1,26]),[(1,26,2,5,F(1,4))])
    def test_equal_center(self):self.assertEqual(P.cyclo_pairs(5,2,[3,28]),[(3,28,2,1,None)])

class Arithmetic(unittest.TestCase):
    def test_counts(self):self.assertEqual(len(P.lattice_counts(1200)),1200)
    def test_empty_fibres(self):
        self.assertEqual((P.fibre({2:1})["g"],P.fibre({2:1})["e"]),(1,0))
        self.assertEqual((P.fibre({3:1})["g"],P.fibre({3:1})["e"]),(0,1))
    def test_split_both(self):self.assertEqual(P.fibre({13:2})["joint"],9)
    def test_inert_both(self):self.assertEqual(P.fibre({11:2})["joint"],1)
    def test_euler(self):self.assertEqual(P.euler()["graded"],[1,0,2,4,13,20,53])
    def test_completion(self):self.assertEqual(len(P.completion_tests(200)),200)
    def test_completion_cocycle(self):
        a=P.completion({3:1});b=P.completion({3:2});self.assertEqual(a["K"]**2//9,b["K"])
        self.assertEqual(a["K"],b["K"]);self.assertNotEqual(a["b"],b["b"])
    def test_completion_no_false_fix(self):
        self.assertEqual(P.completion({13:1,2:1,3:2,5:3})["b"],10)
    def test_gamma(self):
        rows=P.raw_gamma();self.assertEqual(len(rows),6)
        for r in rows:
            self.assertEqual(r["fibre"]["joint"],0)
            self.assertGreater(r["completion"]["completed_fibre"]["joint"],0)
    def test_receipt(self):
        m=json.loads((ROOT/"RECEIPT_MANIFEST.json").read_text())
        bs=[]
        for p in m["parts"]:
            b=(ROOT/p["name"]).read_bytes();self.assertEqual(len(b),p["bytes"])
            self.assertEqual(hashlib.sha256(b).hexdigest(),p["sha256"]);bs.append(b)
        raw=b"".join(bs);self.assertEqual(hashlib.sha256(raw).hexdigest(),m["sha256"])
        r=gzip.decompress(raw);self.assertEqual(hashlib.sha256(r).hexdigest(),m["raw_sha256"])
        self.assertEqual(len(json.loads(r)["lattice"]),1200)
