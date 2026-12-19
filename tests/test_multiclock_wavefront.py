"""AM-01–05: genuine exact phases, arithmetic activation, and all-mode bound."""
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import sys
import unittest

PACKET=Path(__file__).resolve().parents[1]/"research/2026-12-16/principia_activationis_multiclock"
spec=importlib.util.spec_from_file_location("test_activationis_multiclock_probe",PACKET/"probe.py")
m=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=m
spec.loader.exec_module(m)


class MulticlockWavefront(unittest.TestCase):
    def test_exact_source_registry_and_cells(self):
        self.assertEqual(m.factorial_fan(),[2,3,4,5,7,8,9,11])
        self.assertEqual([(p,k) for p,k,_,_ in m.marks_for(m.LENGTH)],[(2,1),(3,1)])
        self.assertEqual(m.wavefront_cells()["formal_cell_edges"],{2:[[0,4],[1,5],[2,6]],3:[[0,6]]})
        self.assertNotIn(6,[p for p,_,_,_ in m.marks_for(Q(9,5))])
        self.assertIn(6,[p for p,_,_,_ in m.marks_for(Q(9,5),fake6=True)])

    def test_wrap_tail_and_trig_enclosures(self):
        self.assertLess(m.wrap_bound().hi,m.I.of(m.ETA).lo)
        self.assertGreater((m.gamma(m.N)-2*sum((w for _,_,_,w in m.marks_for(m.LENGTH)),
                                                m.I.of(0))).lo,m.I.of(m.ALPHA).hi)
        for q,s,c in [(Q(0),0,1),(Q(1,4),1,0),(Q(1,2),0,-1),(Q(3,4),-1,0)]:
            sn,cs=m.trig_turn(q)
            self.assertLessEqual(sn.lo,s*m.S)
            self.assertGreaterEqual(sn.hi,s*m.S)
            self.assertLessEqual(cs.lo,c*m.S)
            self.assertGreaterEqual(cs.hi,c*m.S)
        # A full turn is transport identity, not a shifted mesh index.
        s0,c0=m.trig_turn(Q(1,7))
        s1,c1=m.trig_turn(Q(1,7)+19)
        self.assertEqual((s0,c0),(s1,c1))

    def test_recorded_certificate_exact_residual_inequalities(self):
        # Full matrix generator/checker is exercised by the packet's standalone
        # probe. This fast test checks the durable receipt, not a substitute for
        # replay of that certificate.
        data=json.loads((PACKET/"probe.json").read_text())
        self.assertEqual(Q(data["length"]),m.LENGTH)
        self.assertEqual(Q(data["gap"]),m.GAP)
        self.assertEqual(data["source_marks"],[[2,1],[3,1]])
        for parity in ["even","odd"]:
            self.assertEqual(data[parity]["dimension"],436)
            self.assertLess(Q(data[parity]["max_residual_row_sum"]),Q(data[parity]["delta"]))
            self.assertTrue(data[parity+"_zero_witness_rejected"])

    def test_small_matrix_witness_verification_and_negative_control(self):
        I=m.I
        G=[[I.of(1),I.of(Q(1,3))],[I.of(Q(1,3)),I.of(1)]]
        self.assertTrue(m.verify_cholesky(G)["certified"])
        self.assertFalse(m.verify_cholesky(G,mutation=True)["certified"])

if __name__=="__main__":
    unittest.main()
