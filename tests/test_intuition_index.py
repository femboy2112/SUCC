"""Offline integrity tests and small, exact replays of indexed distinctions."""
import copy
from fractions import Fraction as Q
import itertools
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest

from scripts import intuition_index as idx


class TestIntuitionIndex(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = idx.read_data()

    def test_archive_and_markdown(self):
        idx.validate(self.db)
        idx.generate(self.db)
        ids = set(idx.card_map(self.db))
        self.assertTrue(idx.MATRIX <= ids)
        self.assertEqual({e["id"] for e in self.db["events"] if e["family"] == "register"},
                         {f"U{n:02}" for n in range(1, 43)})
        self.assertTrue(any(e["day"] == "2026-04-21" for e in self.db["events"]))
        self.assertGreaterEqual(sum(e["day"].startswith("2026-09") for e in self.db["events"]), 25)

    def test_every_local_target(self):
        for page in idx.HOME.glob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                if link.startswith("https://"):
                    continue
                path, _, fragment = link.partition("#")
                target = page.parent / path
                self.assertTrue(target.is_file(), (page.name, path))
                if fragment:
                    headings = re.findall(r"^#{2,3} ([\w-]+)$", target.read_text(encoding="utf-8"), re.M)
                    self.assertIn(fragment, [h.lower() for h in headings], (page.name, link))

    def test_search_in_both_directions(self):
        for term, expected in [
            ("Reimann antenna", "multiplicative-antenna"), ("Riemann antenna", "multiplicative-antenna"),
            ("Dirac J⋆0", "zero-tangents"), ("U32", "gamma-sheet"), ("U32", "dirac-clock"),
            ("7<->11", "four-sector-rail"), ("7↔11", "chiral-clock"), ("22:22", "chiral-clock"),
            ("NP-02", "period-order"), ("Oily Macaroni", "clock-drift"),
            ("unit_unit_differential", "two-steps"), ("Tuvok", "talisman-compass"),
            ("Voyager", "voyager-profile"), ("log(2pi)", "log-clock"), ("picasso", "picasso"),
            ("pinbed", "obs-05"), ("Plinko", "pinball"), ("φ⁻¹−γ", "decompression"),
        ]:
            with self.subTest(term=term):
                self.assertIn(expected, {c["id"] for c in idx.select(self.db, term)})
        self.assertEqual(idx.select(self.db, "unrecordedxyz"), [])

    def test_occurrence_month_and_shared_sources(self):
        hits = idx.select(self.db, "Reimann", month="2026-09", family="register")
        self.assertEqual([e["id"] for e in hits[0]["events"]], ["U06"])
        self.assertEqual(idx.select(self.db, "U32", month="2026-09"), [])
        a = idx.select(self.db, "picasso", family="paint", month="2026-10")
        self.assertIn("paint-17", {e["id"] for c in a for e in c["events"]})
        self.assertEqual(idx.select(self.db, "Tuvok", family="paint"), [])

    def test_corruptions_are_rejected(self):
        for change in [
            lambda d: d["cards"].append(d["cards"][0]),
            lambda d: d["cards"][0].update(limit=" "),
            lambda d: d["cards"][0].update(sources=[]),
            lambda d: d["cards"][0]["sources"][0].update(url="https://example.org/main"),
            lambda d: d["events"][0].update(cards=["does-not-exist"]),
            lambda d: d["events"].pop(0),
            lambda d: next(e for e in d["events"] if e["id"] == "U06").update(text="corrected spelling"),
            lambda d: next(e for e in d["events"] if e["family"] == "lead").update(kind="R/Q"),
            lambda d: d["trails"][0]["cards"].append("unrouted"),
        ]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                data = copy.deepcopy(self.db)
                change(data)
                idx.validate(data)

    def test_stale_view(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            idx.generate(self.db, True, folder)
            (folder / "timeline.md").write_text("truncated", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "stale"):
                idx.generate(self.db, folder=folder)

    def test_offline_html_escapes_record_text(self):
        db = copy.deepcopy(self.db)
        db["cards"][0]["title"] = "</script><script>alert(1)</script>"
        output = idx.offline(db)
        payload = output.split('id="archive">', 1)[1].split("</script>", 1)[0]
        self.assertNotIn("<", payload)
        self.assertEqual(json.loads(payload)["cards"], db["cards"])


class TestDistinctions(unittest.TestCase):
    def test_chiral_quantities(self):
        self.assertEqual((3 * 7 + 1) // 2, 11)
        difference = -Q(1, 22) + Q(1, 21)
        ratio = -Q(1, 16**2 * 22) / -Q(1, 16 * 14)
        self.assertEqual((difference, ratio, difference / 16**2), (Q(1, 462), Q(7, 176), Q(1, 118272)))
        for n in range(8):
            self.assertEqual(3 * sum(4**j for j in range(n)), 4**n - 1)

    def test_word_and_shear_order(self):
        def carry(word):
            return sum(2**i * 3**word[i + 1:].count("1") for i, bit in enumerate(word) if bit == "1")
        self.assertEqual((carry("01"), carry("10")), (2, 1))
        for word in map("".join, itertools.product("01", repeat=5)):
            for i in range(6):
                a, b = word[:i], word[i:]
                self.assertEqual(carry(word), 3**b.count("1") * carry(a) + 2**i * carry(b))

        def product(a, b):
            return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]
        a = [[1, 1, 0], [0, 1, 0], [0, 0, 1]]
        b = [[1, 0, 0], [0, 1, 1], [0, 0, 1]]
        ab, ba = product(a, b), product(b, a)
        self.assertEqual([[m[0][1], m[1][2], m[0][2]] for m in [ab, ba]], [[1, 1, 1], [1, 1, 0]])

    def test_mirror_control_and_gaussian_shell(self):
        x, y = Q(3, 5), Q(4, 5)
        self.assertEqual(x*x + y*y, 1)
        for a, c, target in [(0, 1, -Q(48, 25)), (-1, 0, 0)]:
            # Real part after squaring and multiplying by a+ic.
            values = [a*(x*x - v*v) - 2*c*x*v for v in (y, -y)]
            self.assertEqual(values[0] - values[1], target)
        for power, expected in [(4, (256, 64)), (2, (0, 16))]:
            # Gaussian integer arithmetic with integer components only.
            channels = []
            for a, b in itertools.product((-1, 1), repeat=2):
                x, y = 1, 0
                for _ in range(power):
                    x, y = a*x - b*y, b*x + a*y
                channels.append(y if power == 2 else x)
            self.assertEqual((sum(channels)**2, sum(t*t for t in channels)), expected)

    def test_balanced_horizon_change(self):
        def same_pairs(labels):
            return {(i, j) for i, j in itertools.combinations(range(3), 2) if labels[i] == labels[j]}
        a, b = same_pairs("001"), same_pairs("011")
        self.assertEqual(len(a) - len(b), 0)
        self.assertEqual(len(a ^ b), 2)
        self.assertEqual(a ^ same_pairs("XXY"), set())
