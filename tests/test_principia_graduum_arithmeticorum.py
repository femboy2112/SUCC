import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_graduum_arithmeticorum/rank_probe.py'
spec=importlib.util.spec_from_file_location('rank_probe',p)
r=importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
class FractionalRank(unittest.TestCase):
    def test_atomic(self): self.assertEqual(r.atomic(24,12)['seeds'],24)
    def test_shells(self): self.assertEqual(r.shells(),45)
    def test_runways(self): self.assertEqual(r.runways(),128)
    def test_cubes(self): self.assertEqual(r.cubes(),24)
    def test_talisman(self): self.assertEqual(r.talisman(),3239)
    def test_spectral(self): self.assertEqual(r.spectral()[2],108)
    def test_jordan(self): self.assertEqual(r.jordan(),255)
    def test_aperture(self): self.assertEqual(r.aperture(),820)
