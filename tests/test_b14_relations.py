"""Cross-check every Main XXXII edge and challenge the new destination rules."""
import copy
import hashlib
import json
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from scripts.source_status import GRAPH, MEMORY, audit_edges, concept_links, lookup, path_location

ROOT = Path(__file__).resolve().parents[1]


class B14Relations(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph = json.loads((ROOT/GRAPH).read_text())["edges"]
        cls.memory = json.loads((ROOT/MEMORY).read_text())
        cls.status = json.loads((ROOT/"docs/status/STATUS.json").read_text())
        cls.rows = {r["fqid"]: r for r in cls.status["rows"]}
        cls.aliases = {alias: name for name, r in cls.rows.items() for alias in r["registry_ids"]}

    def test_disjoint_complete_partition_preserves_proof_flags(self):
        seen = list(self.status["unresolved_graph_indices"])
        self.assertEqual(len(seen), 28)
        self.assertTrue({35, 186, 217, 319, 328, 353, 557}.issubset(seen))
        direct, locator, registry = {}, {}, []
        for source, row in self.rows.items():
            for category in ("relations", "locator_relations"):
                for link in row.get(category, []):
                    i = link["graph_index"]
                    seen.append(i)
                    original = self.graph[i]
                    self.assertEqual(self.aliases[original["src"]], source)
                    self.assertEqual(link["type"], original["type"])
                    self.assertIs(link["reported_proved"], original["proved"])
                    if "location" not in link:
                        self.assertEqual(self.aliases[original["dst"]], link["target"])
                        registry.append(i)
                        continue
                    loc = link["location"]
                    self.assertEqual(original["dst"], f"main:{loc['path']}#{loc['label']}")
                    self.assertEqual(link["evidence"], original["evidence"])
                    target = f"{loc['path']} {loc['label']}"
                    if category == "relations":
                        self.assertIn(target, self.rows)
                        self.assertEqual(link["target"], target)
                        direct[i] = loc
                    else:
                        self.assertNotIn(target, self.rows)
                        self.assertNotIn("target", link)
                        locator[i] = loc
        self.assertEqual(len(registry), 533)
        self.assertEqual(set(direct), {348, 488, 558, 570, 574, 631, 638})
        self.assertEqual(direct[570]["line"], 15)
        self.assertEqual(direct[348]["origins"], ["928", "SYNTHESIS_XXXI"])
        self.assertEqual(set(locator), {143, 310, 340, 343, 344, 350, 354, 389,
                                        489, 498, 499, 561, 562, 566, 567, 629})
        # Both bare TF-01 candidates are wrong for edge 567.
        self.assertGreaterEqual(sum(k.endswith(" TF-01") for k in self.rows), 2)
        self.assertEqual(locator[567]["path"],
                         "research/2026-12-07/interferentia_talisman/FRESH_RIGIDITY.md")
        self.assertEqual(locator[567]["origins"], ["748"])
        for link in self.status["concept_relations"]:
            index = link["graph_index"]
            seen.append(index)
            mm = self.memory["edges"][link["memory_index"]]
            self.assertEqual(link["source"], "math_memory:" + mm["source"])
            self.assertEqual(link["target"], "math_memory:" + mm["target"])
            self.assertEqual(link["type"], "main_relation:" + mm["relation"])
            self.assertIsNone(link["reported_proved"])
            self.assertNotIn(link["source"], self.rows)
            self.assertNotIn(link["target"], self.rows)
        self.assertEqual(len(self.status["concept_relations"]), 66)
        self.assertEqual(sorted(seen), list(range(len(self.graph))))

    def test_lookup_does_not_create_status_or_merge_concepts(self):
        prefix = "research/2026-12-07/"
        locator = lookup(ROOT, self.status, prefix+"interferentia_talisman/FRESH_RIGIDITY.md TF-01")
        self.assertEqual(locator["kind"], "source_locator")
        self.assertEqual([e["graph_index"] for e in locator["incoming"]], [567])
        concept = lookup(ROOT, self.status, "math_memory:MM-O-022")
        self.assertEqual(concept["kind"], "memory_concept")
        self.assertEqual(len(concept["incoming"]), 21)
        for result in (concept, locator):
            self.assertNotIn("claim", result)
        direct = lookup(ROOT, self.status, prefix+"principia_talisman_conductor/SIGNED_INNOVATIONS.md LC-07")
        self.assertTrue({558, 574}.issubset(e["graph_index"] for e in direct["incoming"]))
        for unknown in ("TF-01", "math_memory:MM-not-found", "missing/FILE.md TF-01"):
            with self.assertRaises(ValueError):
                lookup(ROOT, self.status, unknown)

    def test_changed_graph_and_proof_flags_refused(self):
        raw = (ROOT/GRAPH).read_bytes()
        self.assertEqual(audit_edges(raw), self.graph)
        for before, after in [(b"#LC-07", b"#LC-06"), (b'"proved": true', b'"proved": false')]:
            mutant = raw.replace(before, after, 1)
            self.assertNotEqual(raw, mutant)
            with self.assertRaisesRegex(ValueError, "changed Main XXXII"):
                audit_edges(mutant)

    def test_no_concept_promotion_or_direction_swap(self):
        edges = copy.deepcopy(self.graph)
        e = next(r for r in edges if r["type"] == "main_relation:does_not_imply")
        e["proved"] = True
        with self.assertRaisesRegex(ValueError, "promoted"):
            concept_links(self.memory, edges)
        e["proved"] = None
        e["dst"], e["src"] = e["src"], e["dst"]
        with self.assertRaisesRegex(ValueError, "unmatched"):
            concept_links(self.memory, edges)

    def test_no_guessing_from_path_prefix_or_displaced_locator(self):
        path, label = "research/a/THEOREMS.md", "TF-01"
        target = f"main:{path}#{label}"
        content = b"## TF-01. A short proof\n## TF-01. A short proof\n"
        blob = hashlib.sha1(b"blob %d\0" % len(content) + content).hexdigest()
        hit = [1, "TF-01. A short proof"]
        index = {(path, blob): [("1", [hit])]}
        for bad in ("TF-01", "TF-01/02", "XXVII-SP1", "TF", "TF-01-extra"):
            value = bad if bad == label else f"main:{path}#{bad}"
            self.assertIsNone(path_location(ROOT, value, index))
        with patch.object(Path, "read_bytes", return_value=content):
            self.assertEqual(path_location(ROOT, target, index)["line"], 1)
            for wrong in (target.replace("/a/", "/b/"), target+"0"):
                with self.assertRaises(ValueError):
                    path_location(ROOT, wrong, index)
            for entries in ([hit, [2, hit[1]]], [[1, "TF-01. Other"]], [[0, hit[1]]]):
                wrong = {(path, blob): [("1", entries)]}
                with self.assertRaises(ValueError):
                    path_location(ROOT, target, wrong)
        with patch.object(Path, "read_bytes", return_value=content+b"changed\n"):
            with self.assertRaises(ValueError):
                path_location(ROOT, target, index)
