# Reading source status

Start with the [five frontier pages](../frontiers/README.md) for open
obligations and the [source status index](STATUS.json) for individual claims.
An audit verdict, donor label and operative reading can all differ.

```sh
python scripts/build_math_memory.py --lookup 'research/2026-12-13/principia_gandalf/CUCC_RESONANCE.md GA-19'
python scripts/build_math_memory.py --lookup 'research/2026-12-17/principia_rigiditatis_mahler_radialis/MANUSCRIPT.md MR-04'
python scripts/build_math_memory.py --status --check
```

The first lookup shows the imported Bourgain–Chang and PE-05/06 dependencies.
The second joins two audit records for the same source. Read the original
statement, conditions, proof summary and limits under `registry_records`.
The flux identity and the unproved upper bound have different scopes.
`incoming` reverses resolved audit edges. Read each edge's type and the
zero-based `graph_index` in the [underlying graph](../integration/main_xxxii/MATHEMATICAL_DEPENDENCY_GRAPH.json)
before calling it a proof dependency. No transitive closure is inferred.
Bare `RP-05` fails with candidate paths because the name is ambiguous.

## Following relations in schema 0.3

All 650 Main XXXII edges remain traceable by their original zero-based
`graph_index`. These are four disjoint groups.

| Edges | Location | Meaning |
|---:|---|---|
| 540 | `rows[].relations` | 533 existing registry links plus seven exact file-and-fragment links to status rows |
| 16 | `rows[].locator_relations` | Original source locations without a matching status row |
| 66 | `concept_relations` | Descriptive links from the [memory graph](../math_memory/RELATION_GRAPH.json) with a null proof flag |
| 28 | `unresolved_graph_indices` | 17 local shorthand, five unsupported fragments, two other main references and four external citations |

Try these queries in order.

```sh
python scripts/build_math_memory.py --lookup 'research/2026-12-07/principia_talisman_conductor/SIGNED_INNOVATIONS.md LC-07'
python scripts/build_math_memory.py --lookup 'research/2026-12-07/interferentia_talisman/FRESH_RIGIDITY.md TF-01'
python scripts/build_math_memory.py --lookup 'math_memory:MM-O-022'
```

The first returns a claim with incoming edges 558 and 574. Their reported
proof flags differ. The second returns a location at line 5 of origin 748
with incoming edge 567. Both existing bare TF-01 candidates lead elsewhere.
The third returns a discovery concept. Only the first has a claim row.
A `does_not_imply` link remains directional, with no transferred proof or
status. The 66 concept links retain their original graph index and a second
`memory_index` into the memory graph.

For the 23 new source links the builder matches the full path and current
Git blob to a unique exact label and line from the Principia source index.
It checks the cited donor text against the locator and keeps all matching
origins. This resolves CH-02 despite three bare candidates. It leaves
the composite PS-04/SP3 and the manually abbreviated XXVII-SP1 unjoined.
The immutable graph digest pins the edition used for offsets, evidence
and flags. A changed edition needs explicit review of the mapping.
Run `python -m unittest discover -s tests -p 'test_b14_relations.py'` for
coverage, rejected swaps, stale donor and ambiguous provenance tests.

## Authority and provenance

- A key is the complete **file path, one space, local ID**. A donor can cite a
  claim in several files. Keep those locations distinct until a human checks
  equivalence. One file with two audit entries at different lines keeps both
  registry IDs and locators. Repeated IDs within one file's tables retain
  `table_lines` and a null donor status.
- `donor_status` is an explicit table cell, including any conditions or prose.
  Single-ID rows need one recognizable verdict header and consistent cell count.
  Multiple IDs, indirect prose and malformed cells can be missed. The parser
  also indexes the supplement catalog and the [audit registry](../integration/main_xxxii/MASTER_THEOREM_REGISTRY.json).
  A missing label is unknown. The registry's own reported labels and
  examinations are separate fields.
- `operative_status` defaults to `UNREVIEWED` in this **index**. It says
  nothing about whether humans have examined the donor. Only path-bound,
  explicitly selected [Main XXX operative readings](../integration/main_xxx/CLAIM_AUDIT.md#corrections-of-status-and-wording)
  replace that marker. The full reading is copied from its original cell.
  Competing readings must explicitly supersede the preceding source locator.
  A [Main XXXII recommendation](../integration/main_xxxii/CLAIM_AUDIT.md#status-overlay)
  remains advisory because that edition reserves the decision for review.
  `supersedes` holds resolved mathematical relations from the graph.
  `superseded_readings` is reserved for changes of operative interpretation.
- `sha256` identifies the whole current file. `matching_origins` lists only
  exact path **and** Git blob matches in the [source index](../principia/SOURCE_INDEX.jsonl).
  An empty list leaves attribution unresolved. Several origins can share
  bytes. A match does not establish originality or independent support.
  `heading_line` gives a unique ID-led heading where available. `line` is a
  table or inherited locator. Check `locator` for indirect citations,
  repeated rows or file-only references. None certifies a proof.
- [FRONTIERS.json](FRONTIERS.json) is the reviewed routing input. Each
  flagship keeps a source anchor, scoped status and outstanding obligation.
  The generator checks anchor uniqueness, expected status vocabulary,
  source files and path-qualified claim references. It does not interpret
  arbitrary prose in old frontiers or the separate wiki.

## Reproduction and current coverage

```sh
python scripts/build_math_memory.py --check
python docs/principia/registry.py --check
python scripts/build_math_memory.py --status --write
python scripts/build_math_memory.py --status --check
python -m unittest discover -s tests -p 'test_source_status.py' -v
```

Use a full clone for the Principia check. The original catalog and this
index have separate write modes. After adding sources under research,
refresh the catalog with `python scripts/build_math_memory.py --write`
before rebuilding status. Status defaults to a read-only coverage summary.
The focused test and `--status --check` compare generated data and pages.
No workflow changes, moves, archive rewrites or status promotions are required.

At the B14 pilot cut, 2,881 registry records include four without a
current file. They remain listed under `unresolved_registry`. All 2,251
supplement records enter the scan. The result has 7,732 file-qualified
records from 810 files, 6,709 parsed donor cells, 935 ambiguous bare IDs,
112 recommendations, five selected operative readings and 533 of 650
graph edges matched at both endpoints. Unresolved edge indices are
preserved. The frozen [triangle ledger](../../research/2026-11-06/triangle_signed_return/CLAIM_LEDGER.md)
uses TS-09 through TS-11 twice with different claims. This is a concrete
case where even a file path and ID cannot safely choose a status.
The corpus still needs explicit claim-level reconciliation.

For the 187 inherited catalog warnings see the [donor-by-donor review](WARNING_AUDIT.md).
