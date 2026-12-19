import unittest
from itertools import product
from fractions import Fraction as F
from collections import Counter
import probe as p


class Origin(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw, cls.corr, cls.anchors = p.rw.sew(1100)

    def test_exact_prefix_and_holdout(self):
        code, j = p.prefix(self.raw.__getitem__, 16, 25)
        self.assertEqual(f"{code:016x}", "243f6a8885a308d3")
        deep, _ = p.prefix(self.raw.__getitem__, 80, 90)
        self.assertEqual(deep // 16**64, code)

    def test_ports(self):
        q = [F(0), F(1, 3), F(0), F(1, 4)]
        s = [-1, -1, 1, 1]
        for v in (-3, 0, 1, 12):
            co, mark, off = p.ports(q, s, v)
            self.assertEqual(co, p.raw_polynomial(q,s,v))
            for z in co.keys() | off.keys() | {F(0)}:
                self.assertEqual(co.get(z,0), off.get(z,0)+(mark if z==0 else 0))
        # Bare path compression is a block matrix. Its largest eigenvalue
        # equals the maximum class occupancy divided by L.
        classes = Counter(q)
        self.assertEqual(F(max(classes.values()),len(q)), F(1,2))
        self.assertEqual(p.ports(q,s,0)[0], {})
        self.assertGreater(p.ports(q,s,0)[1], 0)

    def test_fourier_transport(self):
        q = [F(0), F(1, 3), F(1, 4)]
        for h in range(12):
            raw = p.finite_fourier_labels(q, 12, 7, 0)
            tag = p.finite_fourier_labels(q, 12, 7, h)
            self.assertEqual([(a+int(12*h*x))%12 for a,x in zip(tag,q)],raw)

    def test_duplicate_address_cancellation(self):
        rows = [(1,2,3,1),(2,3,4,1)]
        self.assertEqual(p.signed_addresses(rows),{1:-1,3:1})

    def test_exhaustive_overlapping_blocks(self):
        # Two overlapping length-two digit windows share a digit. Their
        # signed difference has zero mean, not independent endpoints.
        rows = [(1,2,3,1)]
        values = [p.block_score(rows,i,3,2) for i in range(16**3)]
        self.assertEqual(sum(values),0)
        self.assertEqual((min(values),max(values)), (F(-53,16),F(15,4)))
        self.assertGreater(max(values),0)
        # Same-color windows are disjoint; verify joint histogram.
        pairs = Counter((p.word_at(i,4,1,2),p.word_at(i,4,3,2))
                        for i in range(16**4))
        self.assertEqual(len(pairs),16**4)
        self.assertEqual(set(pairs.values()),{1})

    def test_all_origin_certificates(self):
        out = p.receipt()
        self.assertEqual(len(out["cases"]),24)
        self.assertTrue(out["alien"]["block_below_minus_two"])

    def test_force_and_annihilator_origin_blindness(self):
        eta=F(7,31)
        for steps in ((1,), (1,3,5), (3,3,5,7)):
            c=p.af.annihilator(steps)
            for A in steps:
                self.assertEqual(sum(k*16**(A*j)*eta for j,k in enumerate(c)),0)
        j=12
        self.assertEqual((self.raw[j]+eta*16)-(self.raw[j-1]+eta)*16,p.cr.force(j))


if __name__ == "__main__":
    unittest.main()
