"""B14 current-tree checks and deliberate authority failures."""
from pathlib import Path
from unittest import TestCase
import json

from scripts.source_status import apply_readings, resolve, table_claims, build_status, frontier_pages
from scripts.build_math_memory import build


ROOT = Path(__file__).resolve().parents[1]


class SourceStatus(TestCase):
    def test_ambiguous_and_dangling(self):
        rows = {k: {} for k in ("a AA-01", "b AA-01", "b AA-02")}
        for name in ("AA-01", "AA-03", "a AA-02"):
            with self.assertRaises(ValueError):
                resolve(rows, name)
        self.assertEqual(resolve(rows, "AA-02"), "b AA-02")
        self.assertEqual(resolve(rows, "b AA-01"), "b AA-01")

    def test_verbatim_cells_only(self):
        lines = ["| ID | Scope | Verdict |", "|---|---|---|",
                 "| AA-01 | x \\| y | OPEN |", "| AA-02 | x | y | PROVED |",
                 "~~~", "| ID | Verdict |", "|---|---|", "| AA-03 | PROVED |", "~~~"]
        self.assertEqual(list(table_claims(lines)), [(3, "AA-01", "OPEN")])

    def test_no_unlinked_or_non_authoritative_override(self):
        target = "research/2026-12-13/principia_gandalf/CUCC_RESONANCE.md GA-20"
        rows = {target: {"operative_status": "UNREVIEWED", "operative_source": None}}
        first = {"claim": target, "source": "docs/integration/main_xxx/CLAIM_AUDIT.md",
                 "key": "GANDALF GA-19–22"}
        apply_readings(rows, [first], ROOT)
        self.assertIn("Bourgain", rows[target]["operative_status"])
        for bad in (first, dict(first, source="docs/CUCC.md"),
                    dict(first, key="PONTIS PD-02 ledger row"),
                    dict(first, claim="GA-20"), dict(first, key="GA-21")):
            with self.assertRaises(ValueError):
                apply_readings(rows, [bad], ROOT)

    def test_current_tree(self):
        result = build_status(ROOT, build(ROOT))
        self.assertEqual(result, json.loads((ROOT/"docs/status/STATUS.json").read_text()))
        rows = {r["fqid"]: r for r in result["rows"]}
        self.assertEqual(len(rows), len(result["rows"]))
        for path, expected in frontier_pages(result).items():
            self.assertEqual(expected.encode(), (ROOT/path).read_bytes())
        self.assertEqual(result["coverage"]["registry_entries"], 2881)
        self.assertEqual(sum(len(r["registry_ids"]) for r in rows.values())
                         + len(result["unresolved_registry"]), 2881)
        duplicate = "research/2026-11-06/triangle_signed_return/CLAIM_LEDGER.md TS-10"
        self.assertIn(duplicate, result["repeated_table_ids"])
        self.assertIsNone(rows[duplicate]["donor_status"])
        self.assertEqual(rows[duplicate]["locator"], "repeated_table_id")
        # The registry abbreviates XXVII-SP1 as SP1. The citation stays
        # available but that suffix alone is not a stand-alone label.
        suffix = rows["docs/principia/SELECTED_PAIR_ESTIMATE.md SP1"]
        self.assertEqual(suffix["locator"], "indirect")
        self.assertGreaterEqual(result["coverage"]["supplements"], 2251)
        with self.assertRaises(ValueError):
            resolve(rows, "RP-05")
        key = "research/2026-12-17/principia_rigiditatis_mahler_radialis/MANUSCRIPT.md MR-04"
        self.assertEqual(len(rows[key]["registry_ids"]), 2)
        self.assertEqual(rows[key]["heading_line"], 229)
        self.assertEqual(result["sources"][rows[key]["path"]]["matching_origins"], ["973"])
        self.assertEqual(rows[key]["operative_status"], "UNREVIEWED")
        key = "research/2026-12-13/principia_pontis_dynamica/README.md PD-02"
        self.assertEqual(rows[key]["donor_status"], "PROVED LOCAL")
        self.assertIn("conditional", rows[key]["operative_status"])
        self.assertEqual(result["flagships"]["PI_BASE_16_NORMALITY"]["status"], "OPEN")
