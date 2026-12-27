from collections import Counter
from importlib.util import spec_from_file_location, module_from_spec
from itertools import product
from math import prod
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_mergeris_causalis"
spec = spec_from_file_location("mc_merger", HERE/"merger.py")
mc = module_from_spec(spec)
spec.loader.exec_module(mc)


class CausalMerger(unittest.TestCase):
    def test_marks_and_fresh_quotients(self):
        for w in product(range(1, 5), repeat=4):
            p, h, c, u, v = mc.mark(w)
            # Direct reconstruction of all four prefix carries.
            self.assertEqual(c, sum(3**(3-i)*2**sum(w[:i]) for i in range(4)))
            for q in [0, 1, 2**70+129]:
                self.assertEqual(mc.replay(2*(p*q+u)+1, w), 2*(h*q+v)+1)

    def test_unrestricted_valuation_lag_search(self):
        # Forward bank, retaining least odd source at each endpoint/time.
        best = {}
        for x in range(1, 501, 2):
            z = x
            for i in range(12):
                best.setdefault((z, i), x)
                z = 3*z+1
                while z % 2 == 0:
                    z //= 2
        for x in range(1, 501, 2):
            y, w = x, ()
            for i in range(7):
                for lag in (0, 1, 5):
                    r = mc.witness(x, w, lag)
                    self.assertEqual(bool(r), any(best[y, j] < x for j in range(i+lag+1)
                                                  if (y, j) in best))
                    if r:
                        self.assertTrue(mc.verify(r))
                        self.assertLessEqual(len(r["right"]), i+lag)
                y, a = mc.step(y)
                w += (a,)

    def test_shadow_optimizer_full_ternary_table(self):
        # Exact coverage of all 729 residues with r=10, t=1.
        counts = [0]*4
        for j in range(729):
            b = 11 + 4*((j+1-11*1024)*pow(4096, -1, 729) % 729)
            x = 1024*b-1
            self.assertEqual(x % 729, j)
            for k,w in enumerate([(), (1,), (1,)*9, (1,)*9+(2,)]):
                r = mc.witness(x, w, 6)
                brute = mc.inverse_search(x, mc.replay(x,w), len(w)+6)
                self.assertEqual(bool(r), bool(brute))
                counts[k] += bool(r)
        self.assertEqual(counts, [335,337,337,337])

    def test_negative_orbit_bound(self):
        for b in range(1, 13):
            for h, tail in mc._shadows(b):
                self.assertLess(len(tail), 3*b)
                self.assertLessEqual(h, 2**b)
                self.assertEqual(sum(tail)-len(tail), b)
                for a in tail:
                    self.assertGreater(h, 1)
                    h, r = divmod(3*h-1, 2**a)
                    self.assertEqual((r,h%2), (0,1))
                self.assertEqual(h, 1)

    def test_unbounded_mergers_and_obstructions(self):
        for d in (0, 1, 5):
            r = 279 + d*486
            x = 2**r-1
            a = mc.witness(x, (1,)*(r-1), 6)
            self.assertEqual(a["q"], 0)
            self.assertEqual(a["alternative"], (512*x-569)//729)
            self.assertEqual(a["terminal"], 2*3**(r-1)-1)
            self.assertIsNone(mc.witness(x, (), 6))
            self.assertIsNone(mc.witness(x, (1,)*(r-1), 5))
            self.assertTrue(mc.verify(a))
            self.assertFalse(mc.verify(dict(a, q=1)))
            with self.assertRaises(ValueError):
                mc.verify(dict(a, right=(2,)+a["right"][1:]))
        r = 1+2*3**6
        x = 2**r-1
        for w in [(), (1,), (1,)*(r-1), (1,)*(r-1)+(2,)]:
            self.assertIsNone(mc.witness(x, w, 7))

    def test_rewrite_t_at_least_two(self):
        for r in range(2, 18):
            for core in range(1, 65, 2):
                y = 2**r*core-1
                t = mc.step(mc.replay(y, (1,)*(r-1)))[1]-1
                if t >= 2:
                    self.assertEqual(mc.replay(y,(1,)*(r-1)+(1+t,)),
                                     mc.replay((y-1)//2,(1,)*(r-2)+(2,t-1)))

    def test_uniform_crossing_by_integer_multiplicities(self):
        # Count binary residues independently of the optimizer. Each appears
        # once with terminal mod 3 = 1 and once with terminal mod 3 = 2.
        freqs = Counter()
        for j in range(1, 128, 2):
            a, r = 0, 0
            while (3*j+1) % 2**(a+1) == 0:
                a += 1
            while (j+1) % 2**(r+1) == 0:
                r += 1
            c = max(6, 2**(1+min(a, 7)))
            if 2 <= r <= 5 and ((3**r*(j+1))//2**r) % 4 == 1:
                c = 12
            freqs.update([c, max(c, 9)])
        self.assertEqual(freqs, {6:17,8:16,9:33,12:30,16:16,32:8,64:4,128:2,256:2})
        for b, p, q, active, expected in [(1,9,8,112,True),(25,3,2,128,True),
                                          (26,3,2,128,False)]:
            u, v, e, k, floors = mc.uniform_crossing_bound(7, b)
            self.assertEqual(k, active)
            ds = sorted(j*10**6-1154 for j in freqs.elements())[:active]
            self.assertEqual((u,v,e), ((sum(ds)+384*6*10**6*b)**k,
                                       k**k*prod(ds),1152))
            self.assertEqual(u*q**e <= v*p**e, expected)
        self.assertTrue(mc.crossing_obstruction(1000001,25000026,7))
        self.assertFalse(mc.crossing_obstruction(1000001,26000027,7))

    def test_controls(self):
        self.assertIsNone(mc.witness(1, (2,)*7, 4))
        self.assertEqual(mc.witness(5, (4,))["terminal"], 1)
        self.assertIsNone(mc.inverse_search(9, 15, 100))
        self.assertEqual(mc.mark((1,)*40)[3:], (2**40-1,3**40-1))
        for bad in [(2,(),0),(1,(1,),0),(7,(),-1),(7,(True,),1)]:
            with self.assertRaises(ValueError):
                mc.witness(*bad)
