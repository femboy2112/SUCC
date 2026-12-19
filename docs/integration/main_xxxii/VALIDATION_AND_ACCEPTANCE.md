# VALIDATION_AND_ACCEPTANCE

## 1. Baseline measured in the audit container (2026-12-19)

Environment: Python 3.13.18, stdlib only (mpmath, numpy, sympy, scipy not installed; installing the repo's `[test]` extra was not authorized in the audit phase); no Lean toolchain. Logs: `validation/`.

| Check | main 58fc90ef | stack tip c5085e61 | rehearsed integration result (after B8) |
|---|---|---|---|
| `scripts/verify_provenance.py` | PASS | PASS | PASS |
| `scripts/observer_foundations_probe.py` | PASS | PASS | PASS |
| `scripts/ordinal_succ_report_probe.py` | NOT RUN (mpmath) | NOT RUN | NOT RUN |
| `scripts/verify_math_memory_graph.py` | PASS (57/66) | PASS | PASS |
| `scripts/build_math_memory.py --check` | PASS | STALE (expected; refreshed in B6.2) | PASS |
| `docs/principia/registry.py --check` | PASS (284 origins) | PASS | PASS (325 origins, 13,587 locators) |
| `unittest discover -s tests` | 14,283 tests, 248 errors, 37 skipped, **0 FAIL** | 14,414 tests, 249 errors, 37 skipped, **0 FAIL** | 14,457 tests, 249 errors, 37 skipped, **0 FAIL** (same environmental causes) |

Every error at both heads is environmental: 204 missing mpmath, 43–44 missing sympy, 10 mpmath-required guards, and one subprocess probe that cannot import `observational_succ` unless the package is installed (it passes in CI, where `pip install -e ".[test]"` runs). **These are not passes.** The executing session reruns everything with the extras installed (B0.6).

New research-packet tests at the tip (B1 run, stdlib): 23 OK; 4 error only for sympy/mpmath (principia_chemiae, oleo_chemiae, materiae, dynamica_causalis). New `tests/` files: 30 OK, 1 sympy error (`test_affine_parity_hodge`).

## 2. Validation methods available in the repository

1,080 `tests/test_*.py` (160 need the heavy extras); 231 `research/**/test_*.py` (not collected by `discover -s tests`; run per directory); 386 probes; 1,366 receipt JSONs; 124 Lean files (v4.14.0 + mathlib 4bbdccd9c5, one v4.19.0 outlier); 143 workflows (74 install heavy extras, 29 use Lean). Detail: `investigators/B1/validation_inventory.md`.

## 3. Per-batch acceptance (also in INTEGRATION_BATCH_MANIFEST.json)

| Batch | Must hold |
|---|---|
| B0 | origin/main = 58fc90ef; every source SHA present; venv installs `.[test]`; baseline recorded |
| B1–B5 | `git rev-parse HEAD^{tree}` equals the rehearsed tree after **every** step; only #935 conflicts, only in `docs/CLAIM_LEDGER.md`, and the resolver prints blob `ccfd9c1f382f022d963b0d9a9d556054dcdb0ab7`; `git diff --diff-filter=D --name-only origin/main HEAD` is empty |
| end of B5 | ledger blob `af90402e7447337890577319b87e0567ffe30103`; tree `63de8b482873f416af96b78ca2fd1ec54e6e0f5f`; `verify_provenance` PASS; unittest has no FAIL lines and no errors beyond the B0 baseline; every new research-packet test directory passes (list below) |
| B6 | registry `--check` prints `325 packets; 5168 file appearances; 4912 distinct path/blob pairs; 13587 locators`; no line of the old SOURCES.tsv/SOURCE_INDEX.jsonl/PACKETS.md lost; catalog `--check` PASS; trees 9777b149… and 508d55ae… |
| B7 | tree b69a62af…; registry JSON parses |
| B8 | tree cc1239dc…; catalog rows 2,251, 0 DUPLICATE warnings, 9 UNDER-CATALOGUED warnings; `tests.test_math_memory` and `tests.test_math_memory_graph` OK |
| B9 | B9.1 adds files only under `docs/integration/main_xxxii/`; B9.2 touches only the six files named in the manifest; catalog `--check` PASS after B9.3 |
| B10 | all checks in §4 pass with extras installed; CI green on the draft PR |

New research-packet test directories (run each with `python -m unittest discover -s <dir> -p "test_*.py"`): every `research/2026-12-1[5-7]/principia_*` directory containing `test_*.py` (27 at the tip plus those on the #934 tail and #933/#944).

## 4. Final consolidated acceptance (before asking Leah to merge, B10/B11)

1. No unexplained loss: `git diff --diff-filter=D origin/main HEAD` empty; every off-main commit is an ancestor of HEAD (`for s in $(git rev-list --all ^origin/main); do git merge-base --is-ancestor $s HEAD || echo MISSING $s; done` prints only the parked WIP fa498a61 and the four PF3 lane commits, which are deliberately not imported).
2. Provenance: `verify_provenance.py`, `registry.py --check`, `build_math_memory.py --check`, `verify_math_memory_graph.py` PASS.
3. No duplicate canonical IDs: catalog has 0 DUPLICATE warnings; every off-main collision appears in `CLAIM_AUDIT.md`.
4. Cross-references: link check over live docs (excluding `docs/archive/**` and `docs/integration/main_xxvii/{historical,source_variants}/**`) reports 0 broken file links and 0 broken anchors.
5. Accounting: `AUDIT_COVERAGE_MANIFEST.json` lists every PR with an integration status; B12 writes dispositions for the 50 PRs without one.
6. Statuses: no status promoted by the integration; overlay rows only.
7. Tests: full unittest with extras: 0 FAIL, 0 errors not explained by an unavailable external tool; every research-packet test directory passes.
8. CI on the draft PR: green.
9. Lean: if a Lean toolchain is available on the executing machine, `lake build` for the v4.14.0 tree; otherwise record NOT RUN (the integration adds no Lean files).

If any check times out or a tool is missing, record it as NOT RUN with the reason; never as a pass.
