"""Exact signed Mellin, conductor and finite-virtual-flux holdouts."""
import importlib.util
import unittest
import json
from fractions import Fraction as Q
from pathlib import Path

P=Path(__file__).resolve().parents[1]/"research/2026-12-23/principia_aperturae_criticae"
S=importlib.util.spec_from_file_location("criticae",P/"probe.py")
D=importlib.util.module_from_spec(S);S.loader.exec_module(D)

class Criticae(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tab=D.TP.rows(345)
        cls.g,cls.cl,cls.marks=D.TP.compile_apertures(cls.tab)
        cls.logs=D.CO.prefix_logs(cls.marks)
    def test_zero_and_first_moment_with_fractional_boundary(self):
        for X in (37,111,345):
            for q in (2,3,7):
                a=D.boundary_receipt(self.logs,X,q)
                self.assertTrue(D.intersects(a["zero"],a["zero_boundary"]))
                self.assertTrue(D.intersects(a["first"],a["first_boundary"]))
    def test_preorigin(self):
        self.assertEqual(D.energy(self.logs,2,2),(D.CO.SCALE,D.CO.SCALE))
        self.assertEqual(D.coefficients(self.logs,1,3),((Q(0),Q(0)),1))
    def test_independent_boxes(self):
        for q in (2,5):
            a=D.energy(self.logs,71,q);b=D.energy_box(self.logs,71,q,32)
            self.assertTrue(b[0]<=a[0]<=a[1]<=b[1])
    def test_signed_gram_reconstruction(self):
        for X,q in ((82,2),(141,3),(345,5)):
            a=D.signed_gram(self.logs,X,q)
            self.assertTrue(D.intersects(a["direct"],a["reconstructed"]))
    def test_fine_square_block(self):
        for q in (2,3,5):
            a=D.square_block_residual(self.logs,345,q)
            self.assertGreaterEqual(a[0],0)
            self.assertGreaterEqual(a[1],a[0])
    def test_sister_conductor_and_literal_source(self):
        r=D.sister_receipt(self.cl,42)
        self.assertEqual(r[-1]["n"],42)
        for item in r:
            self.assertLess(Q(item["width_error"]),1/Q(item["H"]))
    def test_finite_virtual_flux_mutation(self):
        for L,J in ((3,2),(8,9),(12,11)):
            r=D.flux_receipt(L,J)
            for a,v0,v1,e in r["rows"]:
                self.assertGreater(Q(e),0)
                self.assertGreaterEqual(Q(a)/16**J,Q(e))
    def test_fake_six(self):
        a=self.logs;b=D.CO.prefix_logs(self.marks,fake_at=6)
        self.assertTrue(D.intersects(D.moments(a,1,6,2),D.moments(b,1,6,2)))
        self.assertFalse(D.intersects(D.moments(a,1,7,2),D.moments(b,1,7,2)))
    def test_receipt_replay(self):
        self.assertEqual(json.loads(json.dumps(D.receipt())),json.loads((P/"RESULTS.json").read_text()))
if __name__=="__main__":unittest.main()
