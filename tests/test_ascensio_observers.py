"""Independent finite controls for docs/ascensio/OBSERVERS.md."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb, factorial, lcm
import unittest

from observational_succ.ascensio_observers import (
    JointFamily, affine_orders, decode_signed, effective_depths, first_birth, first_separation, gamma,
    gamma_input_depths, gamma_shape_depth, gamma_window, isolate_column, joint_column, masked_family,
    talisman_history, talisman_turn, ternary_column,
)
from observational_succ.cucc import Context
from observational_succ.marked_affine import Affine23


def raw(n):
    return Q(4, 8*n-7) - Q(2, 8*n-4) - Q(1, 8*n-3) - Q(1, 8*n-2)


class JointTests(unittest.TestCase):
    def test_pairwise_independence_hides_one_constraint(self):
        c = Context("same source", "v1", "bits")
        a = JointFamily(c, ("x", "y", "z"), tuple(
            ((x, y), (x, y, x ^ y)) for x, y in product(range(2), repeat=2)
        ))
        for i, j in (("x", "y"), ("x", "z"), ("y", "z")):
            self.assertEqual(a.pair(i, j).edges, frozenset(product(range(2), repeat=2)))
        self.assertEqual(len(a.image), 4)
        self.assertNotIn((0, 0, 1), a.image)
        self.assertEqual(a.restrict().image, frozenset({()}))
        self.assertEqual(a.restrict("x").join(a.restrict("y", "z")), a)
        target = {w: str(w) for w, v in a.rows}
        self.assertEqual(len(a.descend(target)), 4)
        with self.assertRaises(ValueError):
            a.restrict("y").descend(target)
        self.assertEqual(a.paths(target, "recover both bits", 2).game.rank(), 2)
        self.assertIsNone(a.restrict("x").paths(target, "recover both bits", 2).game.rank())

    def test_marked_join(self):
        a = masked_family(3, ((11, 1),), {"one": 5})
        for b in (masked_family(4, ((13, 1),), {"one": 5}),
                  masked_family(3, ((13, 1),), {"one": 6}), a):
            with self.assertRaises(ValueError):
                a.join(b)
        b = masked_family(3, ((13, 1),), {"one": 5})
        self.assertEqual(a.join(b), masked_family(3, ((11, 1), (13, 1)), {"one": 5}))

    def test_refinement_keeps_all_marked_witnesses(self):
        family = JointFamily(Context("finite fixture", "v1", "tokens"), ("q",),
                             ((0, ("a",)), (1, ("a",)), (2, ("b",)), (3, ("a",))))
        self.assertEqual(family.lifts(("a",)), (0, 1, 3))
        self.assertEqual(family.lifts(("unknown",)), ())
        with self.assertRaises(ValueError):
            family.lifts(("a", "b"))
        with self.assertRaises(ValueError):
            family.refine({0: "enabled"})
        target = {0: "enabled", 1: "unavailable", 2: "unavailable", 3: "enabled"}
        left, right = family.refine(target)
        self.assertEqual(left.classes, (("enabled", (0, 3)), ("unavailable", (1,))))
        self.assertEqual(left.collision, (0, 1))
        self.assertIsNone(right.collision)
        for fiber in (left, right):
            for value, worlds in fiber.classes:
                self.assertTrue(all(target[w] == value for w in worlds))


class GammaTests(unittest.TestCase):
    def test_original_zero_and_signed_reciprocal_boundary(self):
        for start, steps in ((0, 0), (0, 6), (4, 5)):
            w = gamma_window(start, steps)
            self.assertEqual(w.states[0], sum(16**(start-i)*raw(i) for i in range(1, start+1))
                             + raw(start + 1)/15)
            self.assertNotEqual(w.states[0], 0)
            for i, row in enumerate(w.lanes, start):
                self.assertEqual(sum(row), (raw(i+1)-raw(i+2))/15)
                self.assertEqual(tuple(x > 0 for x in row), (True, False, False, False))
            self.assertEqual(gamma(w.past, 1, 16), w.states)
            self.assertEqual(gamma(w.future, 1, Q(1, 16), future=True), w.states)
            delta = gamma(w.future[:-1] + (w.future[-1]+1,), 1, Q(1, 16), future=True)
            self.assertEqual(delta[0] - w.states[0], Q(1, 16**steps))

    def test_group_restriction_and_moving_frame(self):
        x = (1, -3, 7, Q(-1, 2), 8)
        s, t, q = Q(1, 3), Q(-2, 7), Q(1, 16)

        def gauge(y):
            return tuple(q**(2*i) * v for i, v in enumerate(y))[::-1]

        self.assertEqual(gauge(gamma(x, s, 16)), gamma(gauge(x), s, q, future=True))
        for future, rho in ((False, 16), (True, q)):
            y = gamma(x, s, rho, future=future)
            self.assertEqual(gamma(y, -s, rho, future=future), x)
            self.assertEqual(gamma(y, t, rho, future=future), gamma(x, s+t, rho, future=future))
            keep = slice(2, None) if future else slice(None, 3)
            self.assertEqual(y[keep], gamma(x[keep], s, rho, future=future))
        self.assertNotEqual(gamma((0, 1), 1, q, future=True)[0] % 1, 0)
        self.assertNotEqual(gamma(x, 1, 16)[::2], gamma(x[::2], 1, 16**2))
        with self.assertRaises(ValueError):
            gamma((0.1,), 1, 16)

    def test_gamma_descent_against_integer_binomials(self):
        # Independent kernel inclusion via all columns of the full lifted matrix.
        for p in (2, 3, 5):
            for d in combinations_with_replacement(range(3), 6):
                power = p**gamma_shape_depth(d, p)
                for s in {*range(9), power, -power, power-1}:
                    a = [comb(s+k-1, k) if s > 0 else (-1)**k * comb(-s, k)
                         for k in range(len(d))]
                    direct = all((a[i-j] * p**d[j]) % (p**d[i]) == 0
                                 for i in range(len(d)) for j in range(i+1))
                    self.assertEqual(direct, s % power == 0, (d, s, p))
                    self.assertEqual(direct, gamma_input_depths(d, p, s, 1) == d)
                    self.assertEqual(gamma_input_depths(d, p, s, 1, future=True), d)

    def test_lawful_hidden_word_column_isolation(self):
        for p, j, e in product((5, 7, 11, 13, 17, 19, 23), range(5), range(3)):
            a, b = isolate_column(p, 4, j, e, 3)
            diff = tuple(int(y.arch - x.arch) for x, y in zip(a.replay(), b.replay()))
            self.assertEqual(diff[j] % p**e, 0)
            self.assertNotEqual(diff[j] % p**(e+1), 0)
            self.assertTrue(all(v % p**3 == 0 for i, v in enumerate(diff) if j != i))
        with self.assertRaises(ValueError):
            isolate_column(1093, 4, 1, 1, 3)
        with self.assertRaises(ValueError):
            isolate_column(17, 4, 1, 3, 4, max_bits=128)

    def test_first_bad_column_on_joint_legal_tapes(self):
        # At 5 use depths (0,1,2), and at 7 use depth one throughout.
        a, b = joint_column(5, 2, 1, 1, 25*7)
        x, y = (tuple(int(v.arch) for v in w.replay()) for w in (a, b))
        self.assertEqual((x, y), ((575, 863, 1295), (2395, 3593, 2695)))
        self.assertTrue(all((u-v) % m == 0 for u, v, m in zip(x, y, (7, 35, 175))))
        self.assertNotEqual((25*x[0]+x[1]) % 25, (25*y[0]+y[1]) % 25)
        for p, j, d in product((5, 11, 1093), range(5), range(3)):
            a, b = joint_column(p, 4, j, d, 7**2*13*p**3)
            diff = tuple(int(y.arch-x.arch) for x, y in zip(a.replay(), b.replay()))
            self.assertTrue(all(v % (7**2*13) == 0 for v in diff))
            self.assertTrue(all(v % p**d == 0 and v % p**(d+1) for v in diff[:j+1]))
            self.assertTrue(all(v % p**3 == 0 for v in diff[j+1:]))
        with self.assertRaises(ValueError):
            joint_column(5, 2, 1, 1, 25*3)
        with self.assertRaises(ValueError):
            joint_column(5, 2, 1, 1, 5*7)

    def test_gamma_obstruction_on_legal_tapes(self):
        # TL admits 7 at tick 2. Through tick 8, e_1=0, e_8=2 and lag 7
        # charges a third power of 7. All source probes agree across the pair.
        d = tuple(sum(m % (7**a) == 0 for a in (1, 2)) for _, m in talisman_history(8))
        self.assertEqual(gamma_shape_depth(d, 7), 3)
        def away_from_three(m):
            while m % 3 == 0:
                m //= 3
            return m

        bank = tuple(away_from_three(m) for _, m in talisman_history(8))
        a, b = joint_column(7, 8, 1, 0, bank[-1])
        x, y = (tuple(int(v.arch) for v in w.replay()) for w in (a, b))
        self.assertTrue(all((u-v) % m == 0 for u, v, m in zip(x, y, bank)))

        def report(z):
            return tuple(t % (7**e) for t, e in zip(z, d))

        self.assertEqual(report(x), report(y))
        self.assertNotEqual(report(gamma(x, 49, 16)), report(gamma(y, 49, 16)))
        self.assertEqual(report(gamma(x, 343, 16)), report(gamma(y, 343, 16)))
        self.assertNotEqual(a.labels, b.labels)

    def test_ternary_latest_column_and_hidden_precision(self):
        d = (0, 0, 1, 1, 2, 2, 3)
        m = 5**2 * 7 * 11
        for j in range(len(d)):
            a, b = ternary_column(j, d, m)
            diff = tuple(int(y.arch-x.arch) for x, y in zip(a.replay(), b.replay()))
            self.assertTrue(all(v % m == 0 for v in diff))
            self.assertTrue(all(v % 3**e == 0 for v, e in zip(diff, d)))
            self.assertTrue(all(v % 3**4 == 0 for v in diff[:j]))
            self.assertNotEqual(diff[j] % 3**(d[j]+1), 0)
        # ord_9(2)=6 and 7 divides 2^6-1, so ternary information reveals a
        # previously hidden digit of 7, once the final digit at 7 is given.
        self.assertEqual(effective_depths(7, (0,)*6+(1,), d), (0, 0, 0, 1, 1, 1, 1))
        with self.assertRaises(ValueError):
            joint_column(7, 6, 3, 0, m, ternary=d)
        a, b = joint_column(7, 6, 3, 1, 7*m, ternary=d)
        diff = tuple(int(y.arch-x.arch) for x, y in zip(a.replay(), b.replay()))
        self.assertTrue(all(v % 3**e == 0 for v, e in zip(diff, d)))
        self.assertNotEqual(diff[3] % 49, 0)
        self.assertEqual(diff[4] % 49, 0)

    def test_full_tl_bank_nonadditive_shape_set(self):
        p, n = 2593, 325
        bank = tuple(m for _, m in talisman_history(n))
        self.assertEqual(first_birth(p), n)
        self.assertEqual(first_birth(3, 5), 92)
        self.assertGreater(first_birth(3, 6), n)
        self.assertEqual(affine_orders(p)[0], 81)
        self.assertEqual(next(k for k in range(1, 244) if pow(2, k, 243) == 1), 162)
        d = tuple(sum(m % 3**k == 0 for k in range(1, 6)) for m in bank)
        self.assertEqual(effective_depths(p, (0,)*n+(1,), d), (0,)*91+(1,)*235)
        # All other prime-power reports see identity through the whole window.
        scale = (bank[-1] // p) * factorial(n)
        s = scale * (-pow(scale, -1, p) % p)
        self.assertEqual(s % p, p-1)

        def coefficients(order):
            c = [1]
            for k in range(1, n+1):
                c.append(c[-1] * 16 * (order+k-1) * pow(k, -1, p) % p)
            return c

        c = coefficients(s)
        self.assertEqual(c, [1, p-16]+[0]*(n-1))
        a, b = joint_column(p, n, 0, 0, bank[-1]//243, ternary=d)
        diff = tuple(int(y.arch-x.arch) for x, y in zip(a.replay(), b.replay()))
        self.assertTrue(all(v % m == 0 for v, m in zip(diff, bank)))
        self.assertEqual(sum(v*w for v, w in zip(reversed(diff), c)) % p, 0)
        bad = coefficients((p-1)*s)
        self.assertNotEqual(sum(v*w for v, w in zip(reversed(diff), bad)) % p, 0)

    def test_real_birth_extra_shape_cost_and_least_repair(self):
        # 3 is first admitted at TL tick 2. At tick 3 the length-three term
        # forces an extra factor 3 even though the conductor has not grown at 3.
        d = tuple(int(m % 3 == 0) for r, m in talisman_history(3))
        self.assertEqual(d, (0, 0, 1, 1))
        self.assertEqual(gamma_shape_depth(d, 3), 2)
        self.assertEqual(gamma_input_depths(d, 3, 3), (1, 0, 1, 1))
        self.assertEqual(gamma_input_depths(d, 3, 9), d)
        self.assertEqual(gamma_input_depths(d, 3, 1), (1, 1, 1, 1))
        self.assertEqual(gamma_input_depths(d, 3, 1, Q(1, 16), future=True), d)
        self.assertEqual(gamma_input_depths(d, 3, 1, 3), d)
        with self.assertRaises(ValueError):
            gamma_input_depths(d, 3, Q(1, 3))
        with self.assertRaises(ValueError):
            gamma_shape_depth((1, 0), 3)


class TalismanTests(unittest.TestCase):
    def test_first_birth_and_scaling_against_four_poles(self):
        r, d, m = Q(), 1, 1
        for n, row in enumerate(talisman_history(90)):
            if n:
                r = 16*r + 15*raw(n)
                d = lcm(d, (15*raw(n)).denominator)
                m = lcm(m, raw(n).denominator)
            self.assertEqual(row, (r, d))
            for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
                for k in (1, 2, 3, 4):
                    self.assertEqual(m % p**k == 0, first_birth(p, k, scaled=False) <= n)
                    self.assertEqual(d % p**k == 0, first_birth(p, k) <= n)
        self.assertEqual(first_birth(3, 4), 61)
        with self.assertRaises(ValueError):
            first_birth(25)
        with self.assertRaises(ValueError):
            masked_family(3, ((5, 1),), {0: 8})

    def test_corrected_angles_blindness_and_signed_masks(self):
        for x, d in product((Q(5, 9), Q(-2, 5), 1), (1, 3, 6, 32, 80)):
            self.assertEqual((12*talisman_turn(x, 12*d)) % 1, talisman_turn(x, d))
            self.assertEqual((talisman_turn(x+3, d)-talisman_turn(x, d)) % 1,
                             talisman_turn(3, d))
        self.assertEqual(talisman_turn(1, 16), 0)
        self.assertEqual(talisman_turn(1, 13), Q(1, 13))
        lanes = {j: x for j, x in enumerate((-10224, -1, 0, 10224))}
        a = masked_family(22, ((11, 2), (13, 2)), lanes)
        for (j, x), (u, v) in a.rows:
            self.assertEqual(decode_signed(((121, u), (169, v)), 10224), x)
        with self.assertRaises(ValueError):
            decode_signed(((121, u), (169, v)), 10225)
        with self.assertRaises(ValueError):
            decode_signed(((121, u), (11, Q())), 10)
        with self.assertRaises(ValueError):
            decode_signed(((11, Q(5, 11)),), 3)

    def test_common_history_not_independent_and_lost_carry(self):
        # Direct BFS on the two affine maps, independent of the subgroup formula.
        for m in (11, 13, 25, 143):
            seen, todo = {(1, 0)}, [(1, 0)]
            while todo:
                h, c = todo.pop()
                for a in (1, 2):
                    u = pow(2**a, -1, m)
                    y = (3*u*h % m, u*(3*c+1) % m)
                    if y not in seen:
                        seen.add(y)
                        todo.append(y)
            self.assertEqual(len(seen), affine_orders(m)[2])
        self.assertEqual(affine_orders(143), (60, 1, 8580))
        self.assertEqual(affine_orders(143*17), (120, 8, 2333760))
        self.assertEqual(affine_orders(143*17*19), (360, 8, 133024320))
        self.assertEqual(affine_orders(143*17*19*23), (3960, 8, 33655152960))
        self.assertEqual(affine_orders(5*7*143*17*19*23), (3960, 24, 3533791060800))
        a, b = (Affine23.word(word) for word in ((8, 128), (128, 8)))
        self.assertEqual(a.longitudes, b.longitudes)

        def family(bank):
            return masked_family(3, bank, {"a": int(a.C), "b": int(b.C)})

        pair = family(((11, 1), (13, 1)))
        self.assertNotEqual(a.C, b.C)
        self.assertEqual(len(pair.image), 1)
        self.assertEqual(len(pair.join(family(((7, 1),))).image), 1)
        x, y = int(a.C), int(b.C)
        menu = (5, 7, 11, 13, 17, 19, 23)
        self.assertEqual(first_separation(x, y, menu), (5, ((19, 1),)))
        self.assertEqual(first_separation(x, y, menu+(3, 29)), (4, ((29, 1),)))
        self.assertEqual(first_separation(x, y, (11, 13)), (16, ((11, 2),)))
        self.assertEqual(len(masked_family(4, ((29, 1),), {0: x, 1: y}).image), 2)
        self.assertEqual((x-y) % talisman_history(3)[-1][1], 0)
        with self.assertRaises(ValueError):
            affine_orders(33)

    def test_inert_split_and_signed_frobenius(self):
        # (a,b) means a+b*u with u^2=d. In both charts eta^2=-i*omega.
        for p, d, eta, z in ((11, -1, (3, 1), (8, 6)), (13, 2, (0, 1), (2, 0))):
            powers = [(1, 0)]
            for _ in range(24):
                a, b = powers[-1]
                c, e = eta
                powers.append(((a*c + d*b*e) % p, (a*e + b*c) % p))
            self.assertEqual(len(set(powers)), 24)
            self.assertEqual(powers[24], powers[0])
            self.assertEqual(powers[2], z)
            self.assertEqual(powers[2*p % 24], powers[-3] if p == 11 else z)
            signed = -1 if p == 11 else 1
            self.assertEqual(powers[p], tuple(-u % p for u in powers[signed % 24]))
