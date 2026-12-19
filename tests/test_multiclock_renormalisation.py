"""RM-01–06: exact geometry, certificate receipts, hostile affine phase."""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import json
import sys
import unittest
PACKET=Path(__file__).resolve().parents[1]/"research/2026-12-16/principia_renormalisationis_multiclock"
spec=importlib.util.spec_from_file_location("renorm_test_transport",PACKET/"transport_probe.py")
T=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=T
spec.loader.exec_module(T)
C=T.C

class MulticlockRenormalisation(unittest.TestCase):
    def test_rank_one_flow_rational_control(self):
        self.assertTrue(T.exact_rank_update()["rank_one_derivative_exact"])

    def test_exact_winding_geometry_and_factorial(self):
        d=T.wavefront()
        self.assertEqual(len(d["endpoints_formal"]),14)
        self.assertEqual(d["fiber_nodes"],[0,2,4,6,8,10,12])
        self.assertEqual(d["all_eight_fifth_trace_unit_weights"]["111"],50)
        self.assertEqual(d["all_eight_fifth_trace_unit_weights"]["101"],30)
        self.assertEqual(len(d["all_eight_fifth_trace_unit_weights"]),8)

    def test_collatz_crt_hostile_pair(self):
        d=T.collatz()
        self.assertEqual(d["CRT_checks"],230425)
        w=d["hostile_descent_pair"]
        self.assertEqual(w["q"],108)
        self.assertTrue(w["opposite_block_descent"])
        self.assertEqual(w["sources"],[6390,18])
        self.assertEqual(w["outputs"],[6068,20])

    def test_tail_and_source(self):
        self.assertLess(C.tail_bound().hi,C.I.of(C.ETA).lo)
        marks=C.M.marks_for(C.LENGTH)
        self.assertEqual({(p,k) for p,k,_,_ in marks},{(2,1),(2,2),(3,1)})
        self.assertGreater((C.gamma(C.N)-2*sum((w for _,_,_,w in marks),C.I.of(0))).lo,C.I.of(C.ALPHA).hi)
        for n in [0,7]:
            u,v=C.gamma(n),C.M.gamma(2*n)
            self.assertLessEqual(u.lo,v.hi)
            self.assertLessEqual(v.lo,u.hi)

    def test_residual_receipt_and_negative_mutation(self):
        d=json.loads((PACKET/"certificate.json").read_text())
        for parity,size in [("even",337),("odd",340)]:
            self.assertEqual(d[parity]["dimension"],size)
            self.assertLess(Q(d[parity]["max_residual_row_sum"]),Q(d[parity]["delta"]))
            self.assertTrue(d[parity+"_zero_witness_rejected"])
        self.assertLess(Q(d["one_image_negative_schur_rayleigh_interval"][1]),0)
        I=C.I
        G=[[I.of(1),I.of(Q(1,3))],[I.of(Q(1,3)),I.of(1)]]
        self.assertTrue(C.verify(G)["certified"])
        self.assertFalse(C.verify(G,mutation=True)["certified"])

if __name__=="__main__":unittest.main()
