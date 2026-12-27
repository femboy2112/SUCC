# Ascensio integration record

Start at main `08c107e1c8d963841d947a23213c4764640798c1` (#1014). The [DAG](DAG.json)
pins every open research PR in the intake (#1015–1133) by object ID. `parents` is the
transitive reduction on PR heads in Git. `base` pins the actual comparison,
`comparison_pr=0` denotes main. The [source index](../../principia/SOURCES.tsv)
gives titles, comparisons and donor locators. Search with
`python docs/principia/registry.py --pr 1133 RC-01`. A citation is a separate
edge from Git ancestry. A paper can cite a sister outside its stack.

## Disposition and validation contract

All 119 pins enter as **research records** with source and tests. Preserve author
labels verbatim, including appended ledger sections. Their integration status is
**UNREVIEWED** unless an explicit path-qualified review says otherwise.
Do not import any donor conclusion into a proof from a title, draft status, passed
example, catalog match or this graph. Keep open premises conditional and use the
[prior audit](../main_xxxii/CLAIM_AUDIT.md) for prior overrides. The five
[frontier summaries](../../frontiers/README.md) remain source-specific. The B14
index reports 28 unresolved edges and four unresolved registry entries.
The 187 [catalog warnings](../../status/WARNING_AUDIT.md) predate this wave.

| Joined through | Ancestor PRs including tip | Merge | Review boundary and next check |
|---|---:|---|---|
| #1020 | 5 | 24391254 | #1018 already joins #1016 and #1017. Use the later debt tests. Separate optimal designs from performed observations. |
| #1021 | 3 | 197a86d0 | Positive moment rivals share #1015. Require signed cross terms. |
| #1061 | 1 | 014d54cc | Multi-packet Scalae branch. Random subseries estimates do not control the fixed original-zero source. |
| #1059 | 14 | 5f8476b2 | Common #1029 fork. Compare primary coherence to actual occupation. |
| #1078 | 24 | 50c1038c | Includes #1072. Check ramified charts at the bad place before importing field formulas. |
| #1120 | 42 | a9838283 | Pascal #1107 → #1110 → Macaroni Press #1113/14/16/20. The late merger estimate still needs the selected seed. |
| #1129 | 50 | 726399e8 | #1093 to #1119, then fermionic and epistemic branches. Reference evidence needs selected-source coupling. |
| #1132 | 52 | 4e5d246d | #1121/23/25 and the compensation, budget and entropy branch. Verify domain and anomaly before any infinite trace. |
| #1133 | 52 | ee217d2f | Same #1125, then #1128/30/33. Seed-relative reserve requires a uniform exclusion. |

Counts overlap. The nine maximal tips span 193 distinct non-main commits.
The five remaining remote-only commits are historical parked work
(`fa498a61`, `35a7ce61`, `cae35ef9`, `4862a913`, `c8fc7ad9`).
Retain the [parked note](../../PARKED_WORK_NOTE_2026-12-18.md) and
[prior plan](../main_xxxii/INTEGRATION_PLAN.md). Reopen only with a separate
review of the incomplete work and the relevant proof or build obligation.
No donor branch was edited. A later push requires a new comparison.

## Reconciliation

Each merge uses the pinned tip as second parent. The shared ledger changes were
append-only. At each join keep the previous text then append the incoming suffix
after its merge base exactly once. Compared with intake, 967 lines added and
none removed. Conflicting generated catalogs were rebuilt after the last join.
The resulting index commit is `82d4c8e5b1e0e5534f825ead083f683da1eb8e7b`.
There are 482 origins, 6,891 file appearances and 17,905 locators. Donor
source and test blobs match the final source of each path, including #1018's
extension to #1017. All 554 listed digests in 53 SHA256SUMS verify with
packet-relative or repository-relative paths. No inference about unlisted
files follows from those manifests. Recheck with a full-history clone.

~~~sh
python docs/integration/ascensio/verify.py
python docs/principia/registry.py --check
python scripts/build_math_memory.py --check
python scripts/source_status.py --check
python scripts/verify_math_memory_graph.py
~~~

Run the four [mandatory gates](../../../AGENTS.md) in addition.
The integration PR is the acceptance unit for the nine dependent joins.
Use a merge commit to retain all ancestors. A red gate blocks promotion.

The October 28 Lonely Runner and Carry–Pólya manifests both lock the builder
to SHA256 `e4bffeea5ae0133275db3e37d1fc6e4c9c44d29d14a8988c8fc2c90684d46818`.
Initial CI on 35d43b61 rejected the #1017 CLI extension. Keep the historical
builder intact. The [status CLI](../../../scripts/source_status.py) exposes
the same lookup and status modes independently. Neither source receipt changed.

The joined test run exposed ten wrong-module errors. #1108 and #1109 each
have a distinct `pingpong.py`. Loading #1117 first selects the reciprocal one
in Python's import cache. Select #1108 by absolute file and a qualified module
name in its **test harness only**. The original harness remains pinned in
the DAG and at the index commit. No assertion or research file changed.
All 28 tests of #1108, #1109 and #1117 passed in both import orders.
On e0fac3ce the local source replays passed 36 and 25 commands respectively.

The final receipt in the first combined replay also hit a cached `vacuum`
from #1129 instead of the #1026 endpoint module. Load #1129 by its own
qualified path. Both import orders passed all 18 tests. The first run's
status check observed a different generated CLI string across the in-flight
repair. Repeat discovery on the settled tree, never combine those runs into
a synthetic pass.

On 56aa9afa full discovery additionally selected the November 4 observer
bridge's `coherence` module for the December 25 cyclotomic harness.
This produced 15 errors. An incoming-only run cannot see the bridge.
The integration harness now loads the cyclotomic module from its own
path. Both orders passed all 29 bridge and cyclotomic tests together.
The [original test](https://github.com/femboy2112/SUCC/blob/5695bdb55578794656185543757dddce5185b969/tests/test_principia_cohaerentiae_cyclotomicae.py)
and original packet manifest remain pinned. That manifest authenticates
the **donor tree**. Its harness checksum is intentionally different
from the live harness. The verifier checks all donor digests on the
archive tree and separately compares the unchanged test definitions
on all three adapted harnesses. No source or assertion was substituted.
