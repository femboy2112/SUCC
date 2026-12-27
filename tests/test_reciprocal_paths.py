"""Full finite controls on witnesses, formal paths, application and descent."""
from itertools import permutations, product
import unittest

from observational_succ.ascensio_observers import JointFamily
from observational_succ.cucc import Context
from observational_succ.marked_affine import Affine23
from observational_succ.operational_yoneda_descent import forget_observation_history
from observational_succ.reciprocal_paths import Zigzag, best_lift, natural
from observational_succ.yoneda import Arrow


def chart():
    family = JointFamily(Context("world", "edition", "bit"), ("s", "f"),
                         ((0, (0, 0)), (1, (1, 1))))
    return family.paths({0: "a", 1: "b"}, "which", 2)


class LocalizationTests(unittest.TestCase):
    def test_parallel_paths_and_nontrivial_holonomy(self):
        c = chart()
        forget = forget_observation_history(c)
        forget.verify()
        self.assertFalse(forget.hom_faithfulness()["faithful"])
        a, b = next(c.hom(0, i)[:2] for i in c.objects if len(c.hom(0, i)) >= 2)
        x, y = (Zigzag.include(c, 7, f) for f in (a, b))
        loop = x.then(y.converse())
        self.assertTrue(loop.reduced().letters)
        back = loop.then(loop.converse())
        self.assertEqual(back.reduced(), Zigzag(c, 7, 0))
        with self.assertRaises(ValueError):
            back.forward()
        for after in (Zigzag(chart(), 7, x.target), Zigzag(c, 8, x.target)):
            with self.assertRaises(ValueError):
                x.then(after)
        with self.assertRaises(ValueError):
            Zigzag(c, 7, x.target, (x.letters[0], -x.letters[0]))
        with self.assertRaises(ValueError):
            Zigzag.include(c, 7, Arrow(0, 0, x.letters))

    def test_gauge_change_and_functoriality(self):
        c = chart()
        f = {k: Affine23.word((k,)) for k in c.edge_labels}
        eta = {a: Affine23.word((1, -2, a+1)) for a in c.objects}
        g = {k: eta[a].inverse().then(f[k]).then(eta[b])
             for a, row in c.edges.items() for k, b in row}
        self.assertTrue(natural(c, f, g, eta))
        for a, b, d in product(c.objects, repeat=3):
            for u, v in product(c.hom(a, b), c.hom(b, d)):
                x, y = (Zigzag.include(c, 0, arrow) for arrow in (u, v))
                p = x.then(y)
                self.assertEqual(p.forward(), c.compose(v, u))
                self.assertEqual(p.affine(f), x.affine(f).then(y.affine(f)))
                z = p.converse().then(x)
                self.assertEqual(z.affine(f), z.reduced().affine(f))
                self.assertEqual(z.affine(f).then(eta[b]), eta[d].then(z.affine(g)))
        with self.assertRaises(ValueError):
            natural(c, {float(k): v for k, v in f.items()}, g, eta)
        with self.assertRaises(ValueError):
            natural(c, f, g, {float(k): v for k, v in eta.items()})
        g[1] = g[1].then(Affine23.word((1,)))
        self.assertFalse(natural(c, f, g, eta))

    def test_lift_against_every_permutation(self):
        for n in range(4):
            for bits in product((0, 1), repeat=n*n):
                rows = tuple(frozenset(j for j in range(n) if bits[n*i+j]) for i in range(n))
                result = best_lift(rows)
                optimal = max(sum(j in row for j, row in zip(p, rows))
                              for p in permutations(range(n)))
                self.assertEqual(result.deficit, n-optimal)
                self.assertEqual(result.neighbors, frozenset().union(*(rows[i] for i in result.cut)))
                used = [j for j in result.image if j is not None]
                self.assertEqual(len(set(used)), optimal)
                self.assertEqual(len(used), optimal)
                self.assertTrue(all(j is None or j in rows[i] for i, j in enumerate(result.image)))
        self.assertEqual(best_lift(tuple(map(frozenset, ({0}, {0}, {1, 2})))).deficit, 1)
        with self.assertRaises(ValueError):
            best_lift((frozenset({1}),))
