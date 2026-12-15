# Main XXXI validation

All commands run from a full checkout at the integration head with
`PYTHONPATH=<repo>` and the pinned venv (Python 3.12.3, mpmath 1.4.1, numpy
2.5.0, scipy 1.18.0, sympy 1.12). Lean checks use the v4.14.0 toolchain.

## Donor integrity

| Gate | Result |
|---|---|
| Donor containment and byte-identity ([verify.py](verify.py)) | OK: 3 donors, 202 donor files, additive, byte-identical; maximal heads #928, #929, #930 |
| Donor path overlap | zero mutual overlap; three disjoint add-only strands under `research/2026-12-14/` |
| `SHA256SUMS` manifests (11 donor packets) | all verify, 80 entries, 0 failures |
| Donor probe reproduction (52 standalone probes) | all exit rc 0 on the integration tree; slowest 19.9 s; see [probe_sweep_summary.tsv](receipts/probe_sweep_summary.tsv) |

## Claim audit

| Gate | Result |
|---|---|
| Per-packet adversarial audit (21 independent reviewers + verifier pass) | 21/21 ledger-matches-theorems; 0 overclaim flags; 0 caution flags; see [audit digest](audits/per_packet_audit_digest.json) |
| Five central results re-derived by hand | RN-68–74 gate, OR-01/04 cycle capacity, DI-04/05 BBP criterion, PX arithmetic bridge, PV/PA RH reachability — all PROVED LOCAL/CONDITIONAL with headline problems OPEN |
| Caution compliance | Collatz / rational-vs-integer / π / RH / ER=EPR cautions all respected; see [claim audit](CLAIM_AUDIT.md#caution-compliance-explicit) |
| New research round (SYNTHESIS XXXI) | SX-01 exact-transport gate: closed form = iteration (0 mismatches); 0 dominance violations over 10,566,359 deep events; [SX receipt](receipts/synthesis_xxxi_SX_receipt.txt) |

## Registry, namespace and memory

| Gate | Result |
|---|---|
| `registry.py --rebuild` then `--check` | agree: 284 origins, 4759 file appearances, 4503 distinct path/blob pairs, 12440 locators |
| Namespace collisions | 16 reused prefixes recorded by packet path; 6 collision-free; `test_claim_namespace_collisions` OK (15 tests) |
| `build_math_memory.py --write` then `--check` | rc 0; warning_count 178 (identical to the Main XXX baseline); 0 warnings from any Main XXXI packet; 5233 source documents; see [receipt](receipts/math_memory_check.json) |
| `verify_math_memory_graph.py` | PASS: 57 typed nodes, 66 typed edges |
| Doc-sensitive tests on the content head (`test_eodcs_carrier_receipt`, `test_math_memory`, `test_claim_namespace_collisions`) | OK, 21 tests |

## Documentation

| Gate | Result |
|---|---|
| SMPTeX `math_guard.py --strict-portable` on all changed docs and the dossier | 0 issues on every file |
| GFM table-column integrity (no code-span pipes in table rows) | clean |
| Edition reconciliation | top-level README and ROADMAP brought from the stale "Main XXIX/XXX" headers to Main XXXI |

## Lean

The donors and the research round change no `formal/` or `.lean` file; the Lean
tree is byte-identical to the Main XXX validated base `4830c1ee`, so the kernel
checks (check_principia, check_observatoris, verify_institute,
verify_round2_operators, round2/verify_causal, carry with the v4.14.0 pin,
selected_phase) are inherited green. A confirmatory single kernel check is
recorded in [receipts/lean/](receipts/).

## Root validation (AGENTS.md) on the content head

~~~sh
python scripts/verify_provenance.py
python -m unittest discover -s tests -p 'test_*.py'
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
~~~

| Gate | Result |
|---|---|
| `verify_provenance.py` | rc 0 (SOURCE_PROVENANCE_VERIFIED) |
| `observer_foundations_probe.py` | rc 0 |
| `ordinal_succ_report_probe.py` | rc 0 |
| `unittest discover -s tests` | rc 0 — `Ran 15162 tests in 2593.474s` → `OK` (0 failures, 0 errors), 2601 s wall; run on content head `fd3a9e64` (tested-equals-deployed; same 15162 count as the Main XXX base, as `tests/` is byte-identical to `4830c1ee`); see [gates summary](receipts/gates_fd3a9e64/summary.txt) and [unittest verdict](receipts/gates_fd3a9e64/unittest_verdict.txt) |

The donors and documentation change no code under `observational_succ/`,
`tests/` or `scripts/`; the only tests whose real inputs changed are the three
doc-sensitive tests above (all OK). The full suite is nonetheless run on the
exact content head as the tested-equals-deployed gate, and its result is filled
in here from the recorded receipt.
