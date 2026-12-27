"""Read-only reconciliation of warning counts, overlaps and donor evidence."""
import json
from pathlib import Path
from unittest import TestCase

from scripts.audit_catalog_warnings import audit


ROOT = Path(__file__).resolve().parents[1]


class CatalogWarnings(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = json.loads((ROOT/"docs/math_memory/CLAIM_CATALOG.json").read_text())
        cls.result = audit(ROOT, cls.catalog)

    def test_file_and_row_warnings_overlap(self):
        files = self.result["unregistered_files"]
        rows = self.result["rows_without_exact_namespace"]
        self.assertEqual(self.result["warning_count"], 187)
        self.assertEqual((len(files), len(rows)), (44, 134))
        self.assertEqual({r["path"] for r in rows}, {f["path"] for f in files if f["missing_rows"]})
        self.assertEqual(len({r["path"] for r in rows}), 13)
        self.assertEqual(sum(not f["has_pipe_line"] for f in files), 7)
        self.assertTrue(all(r["matching_namespaces"] == 0 for r in rows))
        source = "docs/CLAIM_SUPPLEMENT_CARRY_POLYA_RESOLVENT.md"
        self.assertIn({"path": source, "line": 14, "id": "CPS-01", "matching_namespaces": 0}, rows)
        self.assertIn("Research-local", (ROOT/source).read_text().splitlines()[2])
        self.assertFalse(self.result["assigns_namespace_or_status"])

    def test_nine_namespace_gaps_and_first_cell_controls(self):
        gaps = self.result["under_catalogued"]
        self.assertEqual(len(gaps), 9)
        self.assertEqual(self.result["candidate_patterns"], {
            "no_hyphen": 43, "nested_prefix": 34, "colon_title": 10,
            "lowercase": 3, "long_suffix": 2,
        })
        for gap in gaps:
            self.assertEqual(len(gap["candidates"]), gap["declared"] - gap["indexed"])
        cells = {r["cell"]: r["pattern"] for g in gaps for r in g["candidates"]}
        self.assertEqual(cells["NG-PRIORITY"], "long_suffix")
        self.assertEqual(cells["BS-A5a"], "lowercase")
        self.assertEqual(cells["AR-PW-01"], "nested_prefix")
        self.assertEqual(cells["CH1"], "no_hyphen")
        self.assertNotIn("ALEX-CORR", cells)

    def test_unaccounted_warning_or_changed_row_fails(self):
        original = self.catalog["warnings"]
        for bad in (original[1:], original + [original[0]], original + ["unknown kind"]):
            with self.assertRaisesRegex(ValueError, "unclassified"):
                audit(ROOT, dict(self.catalog, warnings=bad))
        for field, altered, error in (("line", 1, "stale row"),
                                      ("namespace", "invented", "namespace mismatch")):
            changed = self.catalog["claims"].copy()
            changed[0] = dict(changed[0], **{field: altered})
            with self.assertRaisesRegex(ValueError, error):
                audit(ROOT, dict(self.catalog, claims=changed))
