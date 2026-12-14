# Main XXX validation

Every result below was produced by a command that was actually run during Main XXX. Exit codes and counts are quoted from the logs in [receipts/](receipts/). The environment was Linux x86-64 with Python 3.12.3 in a virtual environment (mpmath 1.4.1, NumPy 2.5.0, SciPy 1.18.0, SymPy 1.12), Node v22.23.1, and Lean 4.14.0 at commit 410fab728470. Every Python run set `PYTHONPATH` to the checkout and `OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=1`, and none used `python -I`.

## Required gates

| Tree | Provenance | Foundations probe | Ordinal probe | Full suite |
|---|---|---|---|---|
| Baseline Main XXIX `4f36fefe` | rc 0 | rc 0 | rc 0 | rc 0, 15,162 tests OK, 2,653.9 s |
| Donor merge `cc3c78c8` (thirteen donors) | rc 0 | rc 0 | rc 0 | rc 0, 15,162 tests OK, 2,624.8 s ([summary](receipts/gates_cc3c78c8_summary.txt)) |
| **Frozen content head `8fd12c39`** | rc 0, `SOURCE_PROVENANCE_VERIFIED` | rc 0 | rc 0 | **rc 0, 15,162 tests OK, 2,585.4 s, no skips** ([summary](receipts/gates_8fd12c39/summary.txt)) |

The frozen-head run used a clean detached checkout of `8fd12c390afc84fdcffad47c18ae91c6f579fb79`. The tree was clean before and after the run. The test count is unchanged from Main XXIX because Main XXX adds research packets and documents, not tests or modules. No file under `formal/`, `scripts/`, `observational_succ/`, `tests/`, `.github/` or `pyproject.toml` differs from Main XXIX. This file and the receipts were added after the frozen head and contain no executable change.

## Integration checks

| Check | Result |
|---|---|
| `python docs/integration/main_xxx/verify.py` | `OK: 14 donors, 320 donor files (additive, byte-identical at …), maximal heads #914, #915, #920, #921, #922, #923, #924, #925, #926` |
| `python docs/integration/main_xxix/verify.py` | rc 0 in 19 s. Refreshed refs, 49 first-merge dispositions, 53 donor PRs, the supplement and all indexed heads verified ([output](receipts/main_xxix_verify.out)) |
| `python docs/principia/registry.py --check` | `280 packets; 4348 file appearances; 4294 distinct path/blob pairs; 11259 locators`. The registry was rebuilt only through `--rebuild` |
| `python scripts/build_math_memory.py --check` (after `--write`, run last) | rc 0. 5,148 source documents, 216 claim files. The 178 warnings are identical to Main XXIX's 178 |
| `python scripts/verify_math_memory_graph.py` | `PASS: 57 typed nodes, 66 typed edges; proofs NOT independently checked` |
| Registry-dependent tests (`test_eodcs_carrier_receipt`, `test_math_memory`, `test_math_memory_graph`, `test_claim_namespace_collisions`, `test_academic_vii_namespaces`) | 29 tests OK after each registry change |
| `python docs/integration/main_xxx/wiki.py ../SUCC-wiki-xxx` | `57 pages, 1026 navigation links, 388 historical references, 288 registered entries`. Rendering into `docs/wiki` was reproduced |
| SMPTeX `math_guard.py --strict-portable` | 0 issues on every Markdown file added or changed in the repository and on every changed wiki page |
| Relative links in changed documents | all resolve |
| `git diff --check` | clean for documents. Two receipt-hashed files in REDITUS keep trailing whitespace (see the packet commit) |

## Formal checks

| Script | Result |
|---|---|
| `scripts/check_principia_lean.py` | rc 0 |
| `scripts/check_observatoris_lean.py` | rc 0, `KERNEL_CHECKED` |
| `scripts/verify_institute_lean.py` | rc 0 |
| `scripts/verify_round2_operators_lean.py` | rc 0 |
| `scripts/round2/verify_causal_lean.py` | rc 0 |
| `scripts/check_source_faithful_carry_lean.py` | rc 1 on the first run, then rc 0 with 22 declarations and 5 rejected mutations |
| `scripts/check_selected_phase_lean.py --dependency-project <Mathlib project> --output <dir>` | rc 0, `KERNEL_CHECKED 8 theorems; 3 paired controls`. All three positive controls were accepted and all three mutants rejected |

The first carry run failed with `failed to read …/toolchains/stable/lib/lean/Init/…olean`. The script checks the version at the repository root, where `lean-toolchain` pins v4.14.0, but it compiles in a temporary directory, where elan's default toolchain applies. The rerun set the documented `LEAN_BIN` to the v4.14.0 binary. Both logs are kept ([lean/](receipts/lean/)). The dependency project was an existing Mathlib build whose `lake-manifest.json` package revisions match `formal/mathlib_bridge/lake-manifest.json` exactly. These checks certify the finite Lean statements only. No analytic transfer is certified.

## Research reproduction

| Packet | Command | Result |
|---|---|---|
| REDITUS Collatz | `bash research/2026-12-14/principia_reditus/collatz/run_all.sh` | rc 0, 225 s. `all_checks_pass = true` |
| REDITUS PONTIS | `bash …/pontis/run_all.sh` | rc 0, 312 s. 42/42 probe checks, 20/20 claim maps |
| REDITUS BBP | `bash …/bbp/run_all.sh` | rc 0, 68 s. `ALL_PASS` 34 + 13 checks, `ALL_MUTANTS_KILLED` |
| UNITATIS (#926), 14 probes | [tolerant replay](receipts/unitatis_tolerant_replay.py) with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 | 12 byte-identical. `native_delay.py` max deviation 2.86e-11 and `phase_coefficient.py` max 8.47e-9, numeric only ([output](receipts/unitatis_tolerant_replay.out)) |
| TRANSDUCTIONIS channel probe | `channel_probe.py` (blob e45d248e) | rc 0. It corrects the receipt's E16 value ([errata](errata/transductionis_channel_probe_rerun.json)) |

The REDITUS receipts were regenerated in place by the committed scripts. Relative to the scratch run before commit ([summary](receipts/reditus_rerun_summary.txt)), the only differences are file hashes, working directories, wall times and timestamps, plus at most 5.8e-15 in Collatz's NUMERICAL `C2_float` rows. Every exact and certified field is identical. The donor family probes were replayed by the audit readers. The outcomes are summarised per family in the [claim audit](CLAIM_AUDIT.md#verdict-by-family), and the raw maps are in [audits/](audits/).

With the default environment (SymPy 1.12) the UNITATIS replay stopped at `ehhs_response.py`. The only difference was the recorded SymPy version string. This is why the pinned environment was used.

## Final reconciliation

The cutoff was 2026-12-14T19:58:16Z. `git fetch --prune` left `main` at `4f36fefefd779962d8dd1f76a36e103bd8972408`. The remote had 926 branch heads, and none has a commit outside the integration head. There were fourteen open PRs. Their heads are exactly the fourteen donor heads in [DONORS.tsv](DONORS.tsv). No newer work was excluded. A later change on the remote would need its own integration.

## What this validation does not establish

- Same-model agents audited the mathematics. That is a consistency check, not blind human review.
- Floating-point probes are numerical evidence unless their manuscripts give rigorous bounds.
- Hosted CI on the integration PR is separate evidence, recorded on the PR.
- The external RH proof was not replayed.
