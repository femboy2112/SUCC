# Validation inventory — SUCC main 58fc90ef (B1)

Environment of this audit: Python 3.13.18 stdlib only; numpy, sympy, mpmath, scipy NOT installed; no Lean/elan/lake. Nothing was installed.
Dependency counts below are a static import closure (direct imports plus imports through `observational_succ` modules); a file that guards an import with try/except is still counted, so these are upper bounds on hard failures.

## 1. Provenance and bookkeeping verifiers (all stdlib + git)

| Method | Command | Result at 58fc90ef | At 4 open heads | Notes |
|---|---|---|---|---|
| Import blob provenance | `python scripts/verify_provenance.py` | PASS (72 items: 55 namespaced, 17 verbatim) | PASS at c5085e61, 40399ba0, b80f9994, 677b123a | Does not check `original_git_blob_sha` of the 55 translated files; B1 reverse-translation check (observational_succ→actualization) reproduces all 72 original blob SHAs. |
| Math-memory relation graph | `python scripts/verify_math_memory_graph.py` | PASS 57 nodes / 66 edges | PASS at all 4 | Lint only. B1 additionally confirmed all 41 github_pr pins equal final PR heads and all paths exist. |
| Math-memory catalog | `python scripts/build_math_memory.py --check` | PASS (byte-identical rebuild) | STALE at all 4 heads (+151 / +58 / +17 / +4 source documents) | Run in CI only by carry-polya-source, lonely-referee, lonely-runner (path-filtered); ci.yml never runs it. 178 warnings on main. |
| Principia source index | `python docs/principia/registry.py --check` | PASS, 284 packets, 4759 file rows, 12440 locators, byte-identical (≈2.5 min) | PASS at all 4 heads and at the merged simulation | Not run by any workflow or test. Passing at the heads only means SOURCES.tsv was not touched: the 59 new packets are not indexed. |
| Main XXX donor inventory | `python docs/integration/main_xxx/verify.py` | OK 14 donors, 320 files | — | |
| Main XXXI donor inventory | `python docs/integration/main_xxxi/verify.py` | OK 3 donors, 202 files | — | |
| Main XXIX coverage | `python docs/integration/main_xxix/verify.py` | rc=0 ("Verified refreshed refs and 49 first-merge dispositions") | — | |
| Main XXVII census | `python docs/integration/main_xxvii/check_census.py` | rc=0: 731 PRs, 833 distinct source heads, 5635 commits, 118 maximal tips, 173 merge results; coverage at 58fc90ef | — | |
| Cambrian bundle | decode base64 + `git bundle verify` | sha256 of encoded and decoded bytes match BUNDLE_MANIFEST.json; bundle verifies | — | The 15 bundle heads are not objects in the repository; history lives only in the bundle. |
| Namespace/registry unit tests | `python -m unittest tests.test_claim_namespace_collisions tests.test_math_memory tests.test_provenance_manifest tests.test_round2_registry tests.test_academic_vii_namespaces` | 31 OK | 31 OK at all 4 heads and in the merged simulation | Guard covers CLAIM_SUPPLEMENT bare prefixes only, not Principia packet IDs. |

## 2. Unit tests

- `tests/test_*.py`: 1080 files (the "~1081" figure). Static dependency closure: stdlib_only: 920, mpmath: 108, sympy: 19, mpmath+sympy: 13, numpy+sympy: 8, mpmath+numpy: 7, numpy: 2, mpmath+numpy+sympy: 1, numpy+scipy: 1, mpmath+numpy+scipy: 1. So 160 files need at least one missing package; 920 are stdlib-only.
- Canonical command (AGENTS.md, ci.yml): `python -m unittest discover -s tests -p 'test_*.py'`; CI installs `.[test]` = mpmath, numpy, sympy, scipy (pyproject.toml). Full-suite run NOT done by B1 (heavy deps absent; another lane owns full replay).
- `research/**/test_*.py`: 231 files outside `tests/`, never collected by `discover -s tests`; dependency closure: stdlib_only: 204, mpmath: 18, sympy: 4, mpmath+numpy: 3, mpmath+sympy: 2. They run only if a packet workflow or a human runs them from the packet directory (`cd <packet> && python -m unittest -v test_x`).
- Open stack adds 31 files under `tests/` (all from #934's first 13 commits / tail) and 27 under `research/2026-12-1[67]/**`. In the merged simulation: tests/ 30 OK, 1 error (`test_affine_parity_hodge`: sympy); research tests 23 OK, 4 error (chemiae, oleo_chemiae, materiae, dynamica_causalis: sympy/mpmath).

## 3. Probes and scripts

- `scripts/`: 533 entries, 386 `*probe*.py`, 35 `check_*`/`verify_*`. Static dependency closure over scripts/*.py: stdlib_only: 450, mpmath: 49, sympy: 16, mpmath+numpy+scipy: 5, mpmath+sympy: 4, numpy+scipy: 3, numpy+sympy: 2, numpy: 1.
- AGENTS.md required probes: `scripts/observer_foundations_probe.py`, `scripts/ordinal_succ_report_probe.py` (stdlib).
- Packet probes `research/**/probe.py` + `receipt.json` (byte-replay convention: `python probe.py > /tmp/x.json; cmp receipt.json`), certificates `*certificate*.json` (19).
- Receipts: 1366 files matching `*receipt*.json`.

## 4. Lean

- Root `lean-toolchain`: leanprover/lean4:v4.14.0. Lake projects under `formal/`: cloud_schur, duck_pi, exterior_rigidity, mathlib_bridge, slope_rigidity, swarm_topology (all v4.14.0, mathlib rev 4bbdccd9c5 in every lake-manifest.json); `formal/obstruction_synthesis` pins **v4.19.0** and has **no lake-manifest.json/lakefile** (inconsistent pin).
- 124 `.lean` files (88 under formal/, 60 top-level formal/*.lean; others in research/). Static scan: no `sorry` term and no `axiom` declaration (the two textual hits are inside doc comments: formal/ObservatorisQuantale.lean:23, research/2026-11-08/chronology_carry/CarryPoisson.lean:11).
- 29 workflows install Lean (elan/lake/lean-action). NOT RUN here (no toolchain).

## 5. CI workflows (.github/workflows, 143 files)

- 138 trigger on pull_request, 134 of them path-filtered; 2 push to main; 89 have workflow_dispatch; 5 have no PR trigger (bbp-twisted-pair.yml, categorical-synthesis.yml, cloud-schur.yml, integer-bbp-carrier.yml, minimal-genesis.yml).
- 74 install `.[test]`/`.[research]` (need numpy/sympy/mpmath/scipy); 112 run `unittest discover`; 96 run `verify_provenance.py`; 3 run `build_math_memory.py --check`; 29 use Lean.
- Unfiltered `ci.yml` (push to main and research/**, every pull_request): verify_provenance, academic gates, many probe replays and the full unittest discover. It does not run the math-memory catalog check, `docs/principia/registry.py --check`, or `research/**/test_*.py`.

## 6. Methods requiring missing dependencies (NOT RUN by B1)

- 160 tests/ files and 27 research test files (static), 80 scripts (static), all `.[test]`-installing workflows' full replays, all 29 Lean workflows, and anything that calls `scripts/suzuki_schur_independent_oracle.py` (sympy) or Black Sun numerics (numpy).
