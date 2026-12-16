"""Scoped exact regressions for PRINCIPIA PISOT ADELICI."""
import importlib.util
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/"research/2026-12-16/principia_pisot_adelici"
spec=importlib.util.spec_from_file_location("adelic_pisot_probe",DIR/"probe.py")
p=importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
receipt=json.loads((DIR/"probe.json").read_text())

class AdelicPisotTests(unittest.TestCase):
    def test_anchor_activation(self):
        self.assertEqual(p.anchor_probe(),receipt["activation"])
    def test_rational_cycles(self):
        self.assertEqual(p.rational_cycles(),receipt["rational_cycle_packets"])
    def test_exact_codec(self):
        observed=p.sphere_probe()
        # Floating roundtrip diagnostic is not an exact certificate.
        self.assertLess(observed.pop("hopf_float_roundtrip_max_diagnostic"),1e-12)
        expect=dict(receipt["sphere"])
        expect.pop("hopf_float_roundtrip_max_diagnostic")
        self.assertEqual(observed,expect)
    def test_constant_and_unmixed_controls(self):
        Q=p.Q
        self.assertEqual(p.anchor_lattice([Q(5,7)]),(7,0))
        self.assertEqual(p.transformed_denom([Q(5,7)],Q(2,3),Q(4,9)),9)
        xs,_=p.trajectory(16,n=2)
        self.assertEqual(p.transformed_denom(xs,Q(1,4)),1)
        xs,_=p.trajectory(16,n=5)
        self.assertEqual(p.transformed_denom(xs,Q(1,4)),4)
    def test_mixed_rational_not_cycle(self):
        Q=p.Q
        xs,bs=p.trajectory(Q(4,7),n=3)
        self.assertEqual(set(bs),{0,1})
        self.assertEqual(p.anchor_lattice(xs),(7,1))
        self.assertEqual(p.transformed_denom(xs,Q(2,3)),21)

if __name__=="__main__":unittest.main()
