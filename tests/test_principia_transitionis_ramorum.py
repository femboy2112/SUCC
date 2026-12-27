import importlib.util
import unittest
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_transitionis_ramorum/branch_probe.py'
spec=importlib.util.spec_from_file_location('branch_probe',p)
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
class Branches(unittest.TestCase):
    def test_induction(self):
        for x in range(1,128,2):r.check(x)
    def test_multi(self): self.assertEqual(r.multi(31,32)[-1][4],1)
    def test_talisman(self): self.assertGreater(r.talisman(),1000)
    def test_prime(self): self.assertEqual(len(r.prime_witnesses()),11)
    def test_clocks(self): self.assertEqual(r.clocks(),12)
    def test_mutations(self): self.assertEqual(r.controls(),512)
    def test_shells(self): self.assertEqual(r.finite_shell(),27)
