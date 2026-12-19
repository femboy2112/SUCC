"""Exact, dependency-free finite-field CUCC regressions."""
import importlib.util
import json
from pathlib import Path
import unittest

PACKET = Path(__file__).resolve().parents[1] / "research/2026-12-16/principia_assimilatio_frobenii"
SPEC = importlib.util.spec_from_file_location("frobenii_probe", PACKET / "probe.py")
P = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(P)


class FrobeniiTests(unittest.TestCase):
    def test_full_receipt(self):
        self.assertEqual(P.run(), json.loads((PACKET / "probe.json").read_text()))

    def test_prime_field_enumeration_independent(self):
        # Direct double loop, not square histogram nor trace recurrence.
        for prime, coeff in [(3,[0,-1,0,1]), (5,[0,-1,0,1]),
                             (7,[1,0,1,0,0,1]), (11,[1,0,1,0,0,1])]:
            n = 1 + sum((y*y-sum(a*x**k for k,a in enumerate(coeff))) % prime == 0
                        for x in range(prime) for y in range(prime))
            self.assertEqual(P.point_count(prime,1,coeff)[0], n)

    def test_singular_source_rejected(self):
        with self.assertRaises(AssertionError):
            P.point_count(7,1,[1,1,0,0,0,1])

    def test_rational_inertia_controls(self):
        for a,expected in [([[0,1],[1,0]],[1,1,0]),
                           ([[0,0],[0,0]],[0,0,2]),
                           ([[1,2],[2,4]],[1,0,1]),
                           ([[2,10],[10,32]],[1,1,0]),
                           ([[2,10],[10,512]],[2,0,0])]:
            self.assertEqual(P.inertia(a), expected)


if __name__ == "__main__":
    unittest.main()
