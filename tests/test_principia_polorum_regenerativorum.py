"""Independent controls for the confined class, including held-out widths."""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import importlib.util
import json
import unittest

HERE = (Path(__file__).resolve().parents[1] /
        "research/2026-12-26/principia_polorum_regenerativorum")
spec = importlib.util.spec_from_file_location("press_ppr", HERE/"polecycle.py")
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)


def literal(x):
    terms = []
    while True:
        y, v = 3*x+1, 0
        while not y % 2:
            y //= 2
            v += 1
        terms.append((x, v, y))
        if v > 1:
            return terms
        x = y


def other_log(d, bits):
    # log(d/(d-1)) by summing 1/(n*d^n), tail < 2^-bits.
    scale = 1 << bits
    power, i, s = 1, 0, 0
    while power <= scale:
        power *= d
        i += 1
        s += scale//(power*i)
    return F(s, scale), F(s+i+1, scale)


def words(n, M):
    # Full zero tiles, then hockey-stick sum over short trailing zeros.
    ans = 0
    for r in range(n//M+1):
        u = n-M*r
        ans += comb(r+u+1, r+1)
        if u >= M:
            ans -= comb(r+u-M+1, r+1)
    return ans


class TestPoleRegeneration(unittest.TestCase):
    def test_selected_and_holdout(self):
        for start in list(range(1, 1024, 2))+[2**201+2*i+1 for i in range(47)]:
            x = start
            tape = p.pole_budget(x, 3, 2)
            for row in tape["rows"]:
                steps = literal(x)
                r = row["run"]
                self.assertEqual((r["before"][0], r["e"], r["terminal"]),
                                 (len(steps), steps[-1][1]-1, steps[-1][2]))
                x = steps[-1][2]
                z = row["rewind"]
                for _ in range(row["landing_depth"]):
                    self.assertEqual((3*z+1) % 4, 2)
                    z = (3*z+1)//2
                self.assertEqual(z, x)
                self.assertEqual(row["smaller"], row["rewind"] < start)
            self.assertLessEqual(tape["debt"], tape["ceiling"])
        r = p.pole_budget(141, 1, 1)["rows"][0]
        self.assertEqual((r["landing_depth"], r["charged_depth"]), (3, 1))

    def test_signed_wrap_anchor_and_alias(self):
        self.assertEqual(p.phase_mark(1, 4)["anchor"], 21)
        r = p.observer(55, 5)
        self.assertEqual(r["recovered"], 37)
        self.assertEqual((r["recovered"]+27) % 27, r["residue"])
        self.assertFalse((r["recovered"]+27) % r["p2"] == r["binary"])
        for row in r["phases"]:
            self.assertEqual(pow(4, row["phi"], 81), (3*row["x"]+1) % 81)
            self.assertEqual(row["winding"]-row["phi"],
                             row["theta"]+27*row["wrap"])

    def test_arbitrary_shadows(self):
        for h, count, spare in [(1, 7, 13), (2, 5, 25), (3, 2, 7), (4, 3, 1)]:
            w = p.hostile(h, count, 7, 5, spare)
            self.assertLess(w["shadow"], -1)
            self.assertGreater(w["surplus"], 0)
            self.assertEqual(len(set(x % w["aperture"] for x in w["xs"])), 1)
            self.assertEqual(len(set(w["xs"])), count+1)
            for x, y in zip(w["xs"], w["xs"][1:]):
                steps = literal(x)
                self.assertEqual((len(steps), steps[-1]),
                                 (w["a"], (steps[-1][0], w["e"]+1, y)))
                self.assertTrue(all((v+1) % 3**h == 0 for v, _, _ in steps))
            self.assertEqual(len({p.phase_mark(x, 4)["theta"] for x in w["xs"]}), 1)

    def test_tiling_and_tail(self):
        for M in [2, 6, 18]:
            for n in range(1, 12):
                raw = sum(all(len(run) % M == 0 for run in "".join(bits).split("1")[:-1])
                          for bits in product("01", repeat=n))
                self.assertEqual(raw, words(n, M))
                self.assertEqual(2**n*(p.word_tail(n, M)-p.word_tail(n+1, M)),
                                 words(n+1, M))
        # Alternating short internal zero runs are inadmissible for M>1.
        self.assertLess(words(4, 2), 2**4)

    def test_raw_period_certificates(self):
        receipt = json.loads((HERE/"receipt.json").read_text())
        self.assertEqual([r["h"] for r in receipt["cycles"]], list(range(1, 8)))
        for r in receipt["cycles"]:
            h, Q, w = r["h"], r["Q"], F(r["lower"])
            M, R, L = 2*3**(h-1), r["R"], r["L"]
            self.assertTrue(3**R > ((1 << R)-1)*2**M)
            self.assertTrue(3**(R-1) <= ((1 << (R-1))-1)*2**M)
            self.assertEqual(L, (1 << R)*3**h)
            bits = r["bits"]+24
            l, u = other_log(3, bits)
            v, t = other_log(2, bits)
            self.assertLessEqual(w, l/(M*t))
            b = p.floor_log3(1 << M)
            self.assertTrue(3**b <= 2**M < 3**(b+1))
            k = ((L-1)*3**b).bit_length()-b-1
            weighted = sum(words(i, M) << (k-i) for i in range(k+1))
            tail = 2*(F(4*(2**M-1), 2**M-2)-F(weighted, 1 << k))
            self.assertEqual(F(r["permanent"]), F(10, L)+tail)
            s = max(1, Q//M)
            B = p.floor_log3(s << M)
            self.assertTrue(3**B <= s << M < 3**(B+1))
            self.assertEqual(F(r["cap"]), (10+18*F(2)**(B-M))/L)
            eps = 2*min(F(r["permanent"]), F(r["cap"]))/M
            self.assertGreater(F(1, w.denominator)-Q*(u/(M*v)-w), eps)
            self.assertEqual(F(r["margin"]), p.guard_margin(h, Q, r["bits"], w))
            self.assertGreater(F(r["margin"]), 0)
            self.assertLess(p.guard_margin(h, Q << 100, r["bits"], w), 0)
        self.assertEqual(p.cycle_guard(3)["Q"], 2**32)

    def test_pack_and_mutants(self):
        xs = [x for x in range(100001, 105001, 2)
              if (x+1) % 3 == 0 and (literal(x)[-1][2]+1) % 3 == 0
              and literal(x)[-1][2] >= 47]
        self.assertGreater(len(xs), 100)
        r = p.pack(xs, 1)
        self.assertLess(r["mass"], r["bound"])
        with self.assertRaises(ValueError):
            p.pack(xs+[xs[0]], 1)
        with self.assertRaises(ValueError):
            p.pack([11], 1)
        with self.assertRaises(ValueError):
            p.guard_margin(4, 2, 100, F(1))
        with self.assertRaises(ValueError):
            p.hostile(1, 1, spare=6)
        with self.assertRaises(ValueError):
            p.phase_mark(2, 4)
        # A fixed residue ensures e>=M. The stronger M | e can fail.
        x = next(x for x in range(47, 1000, 6) if literal(x)[-1][1] == 4)
        self.assertEqual((x+1) % 3, 0)
        self.assertNotEqual((literal(x)[-1][2]+1) % 3, 0)


def defect_tail_by_placements(k, M, D):
    # Count m one-tiles, b full zero tiles and d marked defective tiles.
    # Each defective tile has length 2 plus an extra in [0,M-2].
    extras = [int(i < M) for i in range(k+1)]  # short suffix
    partial = 0
    for d in range(D+1):
        weighted = [extras[0]]
        for a in extras[1:]:
            weighted.append(2*weighted[-1]+a)
        for b in range((k-2*d)//M+1):
            for m in range(k-2*d-M*b+1):
                ways = comb(m+b+d, d)*comb(m+b, m)
                partial += ways*weighted[k-2*d-M*b-m]
        extras = [sum(extras[max(0, i-M+2):i+1]) for i in range(k+1)]
    total = F(4*(2**M-1)*(D+1), 2**M-2)
    return 2*(total-F(partial, 1 << k))


class TestDefects(unittest.TestCase):
    def test_bivariate_words(self):
        for M in [2, 6]:
            for D in range(4):
                for n in range(1, 11):
                    raw = 0
                    for bits in product("01", repeat=n+1):
                        runs = "".join(bits).split("1")[:-1]
                        raw += sum(len(run) % M != 0 for run in runs) <= D
                    mass = p.defect_word_tail(n, M, D)
                    self.assertEqual(mass, defect_tail_by_placements(n, M, D))
                    self.assertEqual(raw, (mass-p.defect_word_tail(n+1, M, D))*2**n)
                    if not D:
                        self.assertEqual(mass, p.word_tail(n, M))

    def test_exceptions(self):
        receipt = json.loads((HERE/"receipt.json").read_text())
        expected = {(4, 1): 27, (5, 1): 97, (5, 2): 48, (5, 3): 17,
                    (6, 1): 303, (6, 2): 153, (6, 3): 85}
        for row in receipt["exceptions"]:
            h, D = row["h"], row["defects"]
            Q, w = row["Q"], F(row["lower"])
            self.assertEqual(Q, 1 << expected.pop((h, D)))
            M = 2*3**(h-1)
            n = (M-1)*5**(D+1)//(8**(D+1)-5**(D+1))
            b = 0
            while 3**(b+1) <= 1 << M:
                b += 1
            k = ((2**n-1)*3**b).bit_length()-b-1
            cap = F(10+D, 2**n)+defect_tail_by_placements(k, M, 2*D)
            self.assertEqual(F(row["cap"]), cap)
            bits = row["bits"]+30
            l, u = other_log(3, bits)
            v, t = other_log(2, bits)
            self.assertLessEqual(w, l/t)
            self.assertGreater(F(1, w.denominator)-Q*(u/v-w), 2*cap)
            margin = p.guard_margin(h, Q, row["bits"], w, D)
            self.assertEqual(margin, F(row["margin"]))
            self.assertGreater(margin, 0)
        self.assertFalse(expected)
        with self.assertRaises(ValueError):
            p.defect_cap(1, 3)

    def test_discarded_source_phase(self):
        # A sequence of clean returns injects the pole depth even if initially absent.
        for h in (1, 2, 3):
            M = p.cost(h)
            for x in range(1, 10001, 2):
                edges = literal(x)
                a, e, y = len(edges), edges[-1][1]-1, edges[-1][2]
                b = p.PCC.val(x+1, 3)
                bp = p.PCC.val(y+1, 3)
                if not e % M:
                    self.assertGreaterEqual(bp, min(h, a+b))
                if b >= h:
                    self.assertEqual(bp >= h, not e % M)
