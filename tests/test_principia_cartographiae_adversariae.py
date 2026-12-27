"""Exact controls for finite disclosure, reconstruction and historical aliases."""
import importlib.util
from itertools import product
from pathlib import Path
from random import Random
import unittest

PATH = Path(__file__).resolve().parents[1] / "research/2026-12-24/principia_cartographiae_adversariae/probe.py"
SPEC = importlib.util.spec_from_file_location("cartography_probe",PATH)
P = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(P)


class AdversarialCartography(unittest.TestCase):
    def test_blind_count_exhaustive_words(self):
        for n in (2,3):
            actual = [1]
            for length in range(1,3*n+2):
                actual.append(sum(all(w.count(i)<4 for i in range(n))
                                  for w in product(range(n),repeat=length)))
            self.assertEqual(P.blind_counts(n),actual)
        for n in range(2,7):
            self.assertGreater(P.blind_counts(n)[-2],0)
            self.assertEqual(P.blind_counts(n)[-1],0)

    def test_geometry_independent_of_ring_counter(self):
        # Exhaustive 2-row adversary words; geometry vs scalar counts.
        for w in product(range(2),repeat=7):
            cube = P.Cube(2)
            for t,i in enumerate(w):
                cube.turn(1,i,blind=True)
                hit = w[:t+1].count(i)==4
                self.assertEqual(bool(cube.read()),hit)
                if hit:
                    self.assertEqual(len(cube.read()),2)
                    break
            else:
                self.fail("no disclosure")

    def test_permutations_have_inverse_and_order_four(self):
        for n in (2,3,5):
            for a,i in product(range(3),range(n)):
                p,q = P.permutation(n,a,i),P.permutation(n,a,i,-1)
                for x in P.sites(n):
                    self.assertEqual(q[p[x]],x)
                    self.assertEqual(p[p[p[p[x]]]],x)

    def test_holdout_scrambles_and_adversary_orders(self):
        rng = Random(536721)
        for n in (2,3,4,8,9):
            for trial in range(3):
                c = P.Cube(n,[(rng.randrange(3),rng.randrange(n),rng.choice((-1,1)))
                              for _ in range(43)],colours=bool(trial%2))
                while not c.read():
                    c.turn(1,rng.randrange(n),blind=True)
                self.assertLessEqual(len(c.actions),3*n+1)
                anchor = dict(c.signal)
                out,steps = P.scan(c.read,c.turn)
                self.assertEqual(out,anchor)
                self.assertEqual(c.signal,anchor)
                self.assertEqual(len(c.touched),6*n*n)
                self.assertEqual(steps,18*n)

    def test_unaddressable_and_forgetting(self):
        c = P.Cube(3)
        with self.assertRaises(ValueError):
            c.turn(1,1)
        c = P.Cube(3,forget=True)
        for _ in range(64):
            c.turn(1,1,blind=True)
            self.assertEqual(c.read(),{})

    def test_history_alias(self):
        x,y = P.Cube(2),P.Cube(2)
        reports = []
        for c,w in ((x,(0,0,0,1,1,0)),(y,(1,0,1,0,0,0))):
            r=[]
            for i in w:
                c.turn(1,i,blind=True)
                r.append(c.read())
            reports.append(r)
        self.assertEqual(reports[0],reports[1])
        self.assertEqual(x.origin,y.origin)
        self.assertEqual(x.touched,y.touched)
        self.assertNotEqual(x.actions,y.actions)

    def test_any_policy_fresh_interior_holdout(self):
        rng=Random(17502)
        for n in (7,8,11,16):
            for _ in range(10):
                word=[(rng.randrange(2),rng.choice((-1,1))) for _ in range(n-2)]
                self.assertEqual(P.fresh_interior(n,word),n-2)

    def test_native_reference_holdout(self):
        for a,b in [(0,1),(1,7),(4,5)]:
            self.assertEqual(P.native_receipt(a,b)["R"],2**a*b)

    def test_native_radix_speed_plateau_holdout(self):
        out=P.plateau_receipt(4,1024,23,7)
        self.assertEqual(out["first_full_rank"],out["plateaus"][1])
        self.assertLessEqual(out["final_debt"],0)

    def test_native_stride_lock_mutation(self):
        a,b=3,3
        R=2**a*b
        self.assertEqual(len({P.native_label(2*t,a,b) for t in range(R)}),R//2)


if __name__ == "__main__":
    unittest.main()
