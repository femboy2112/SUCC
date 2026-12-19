# B1 — Provenance and integration archaeology (OPERATION BIBLIOTHECA ALEXANDRINA)

Universe: origin/main `58fc90ef24ef75d0dd070b023979db06a1524b5d`; off-main heads c5085e61 (stack tip #973), 40399ba0 (#934), b80f9994 (#933), 677b123a (#944). All commands were run in my own worktrees `/home/claude/scratch/B1/wt_{main,tip,frob,obj,gram}` and a merge-simulation clone `/home/claude/scratch/B1/sim`. Nothing was written to the repo, the read-only worktrees or GitHub. This lane audits provenance only. It makes no claim about mathematical truth.

## 1. Provenance infrastructure on main

### 1.1 What passes, and whether builds reproduce

| Verifier / builder | Result | Reproducible? |
|---|---|---|
| `scripts/verify_provenance.py` | `SOURCE_PROVENANCE_VERIFIED`, 72 items (55 namespaced + 17 verbatim) | yes |
| B1 extra: reverse the `observational_succ→actualization` translation and recompute the git blob hash | **72/72 reproduce `original_git_blob_sha`; 0 size mismatches** | — |
| `scripts/verify_math_memory_graph.py` | PASS, 57 nodes / 66 edges | — |
| B1 extra: RELATION_GRAPH provenance pins | all 41 `github_pr` pins equal the final GitHub head; every pinned path exists at its pin; all 18 main-path sources exist | — |
| `scripts/build_math_memory.py --check` | PASS | **byte-identical** (`--stdout` vs committed CLAIM_CATALOG.json) |
| `docs/principia/registry.py --check` | PASS: 284 packets, 4759 file rows, 4503 path/blob pairs, 12440 locators (≈2.5 min) | **byte-identical** (SOURCE_INDEX.jsonl and PACKETS.md) |
| SOURCES.tsv pins | 279 numeric origins plus 5 named (DIS, FQR, ML, REDITUS, SYNTHESIS_XXXI). Every head and comparison is an ancestor of main, and every numeric pin equals the PR's final head | — |
| `docs/integration/main_xxx/verify.py`, `main_xxxi/verify.py` | OK: 14 donors / 320 files; 3 donors / 202 files | — |
| `docs/integration/main_xxix/verify.py` | rc=0 ("Verified refreshed refs and 49 first-merge dispositions") | — |
| `docs/integration/main_xxvii/check_census.py` | rc=0 (731 PRs, 833 heads, 5635 commits, 118 maximal tips) | — |
| Cambrian bundle (`provenance/cambrian`) | the encoded and decoded sha256 values match BUNDLE_MANIFEST; `git bundle verify` is okay | — |

What `verify_provenance.py` actually checks: the destination blob SHAs of all 72 files; `original == destination` for the 17 verbatim files; exact counts 55/17. For the 55 translated files it does **not** check the original SHA. My reverse-translation check closes that gap, and it passes.

### 1.2 Defects and gaps (with repairs)

**P1. 44 of the 216 claim supplements are unregistered**, so the catalogue raises 178 warnings: 44 `UNREGISTERED CLAIM SUPPLEMENT` and 134 `NO EXACT NAMESPACE`.
- The 134 rows come from 13 unregistered prefixes: CPS, C, GS, HTS, IO, LS, LRF, LRN, P7R, SB, SCB, B7, WPI. None of them clashes with a registered bare prefix.
- Repair: add 13 namespace entries with fq_prefix equal to the bare prefix. `C` (GAMMA_COMPLETION) should get a tagged fq_prefix such as `C.GCOMP`, because a single letter is collision-prone.
- The other 31 unregistered supplements have no rows that the builder can parse.
- The full list is in `/home/claude/scratch/B1/cat_main.json` (warnings).

**P2. The catalogue silently misses 244 declared claim IDs in 22 *registered* namespaces.**
- Affected namespaces include ABC-CLK, CLOUD-ABC, ABC-EFF, AR, BS, CLRD, CH, CU, CBCW, FL, GPK, GKR, IGC, MSN, MC, NG, OR, PSC, PC, CG, TBF and UPS. In each, the registry `id_count` is greater than 0 but the builder finds 0 rows.
- Cause 1: `CLAIM_ROW = ^\|\s*([A-Z][A-Z0-9]*-(\d{1,4}[A-Z]?))\s*\|` cannot match hyphenated bare prefixes (ABC-CLK-01), alphanumeric suffixes (AR-PW-01, BS-A0, NG-D), IDs followed by a title in the same cell (`| OR-01 finite CNF … |`) or bold IDs.
- Another 9 IDs are missed in WA, API, TSF, WB4 and OD.
- No warning is emitted, so `claim_rows_found=2063` overstates coverage.
- Repair: (a) emit `REGISTERED NAMESPACE WITH ZERO CATALOGUED ROWS` whenever `id_count > rows`; (b) widen CLAIM_ROW to `^\|\s*(?:\*\*)?(<bare>-[0-9A-Z]+…)\b`, keyed per namespace from `bare_prefix`; (c) extend `fqid_scheme` beyond numeric NN, or register these families as addressable only by locator.

**P3. Broken anchor in live docs.** `docs/CLAIM_LEDGER.md:7` and `docs/principia/REGISTRY.md:18` link to `integration/main_xxxi/CLAIM_AUDIT.md#identifier-collisions`. The heading at `CLAIM_AUDIT.md:156` is "Identifier collisions (resolve by packet path; no renumbering)", so GitHub's slug differs. The registry JSON quotes the same anchor. Repair: rename the heading to `## Identifier collisions`, as Main XXX does. This fixes all three references.

**P4. Stale pointer.** `docs/CLAIM_INDEX.md:5` says "[Main XXIX ledger](CLAIM_LEDGER.md) governs", but the ledger head section is Main XXXI. CLAIM_INDEX names only 81 of the 216 supplements. 130 supplements are reachable from neither CLAIM_INDEX nor CLAIM_LEDGER; the registry is the only index for them.

**P5. Link check** (`link_check.json`). It covered 602 md files and 11,320 links, 3,292 of them external and not fetched.
- 2,579 broken relative links. 2,578 are inside frozen archive copies (`docs/archive/**` 1,119; `docs/integration/main_xxvii/{historical,source_variants}/**` 1,459). These are expected and must not be edited.
- Live docs have 0 broken file links. The one checker hit is `docs/CARRIER_ATLAS.md:44`, where `F[…](ξ)` in maths renders as a dead link.
- 2 broken anchors (P3).
- After the full merge simulation: 0 new broken links.

**P6. Gaps in verifier coverage.**
- `registry.py --check` is run by no workflow or test.
- `build_math_memory.py --check` runs only in 3 path-filtered workflows (carry-polya-source, lonely-referee, lonely-runner), never in ci.yml.
- The collision guard `tests/test_claim_namespace_collisions.py` covers supplement bare prefixes only, not Principia packet IDs.
- Repair: add both `--check` commands to ci.yml, and add a Principia prefix-collision lint over packet CLAIMS/README tables, keyed by `SOURCE_INDEX` origin.

**P7. A Branch Archive Manifest tip is missing from the object store.**
- `docs/BRANCH_ARCHIVE_MANIFEST_2026-10-14.json:871` records `research/suzuki-weil-finite-to-global-2026-10-13` with tip `183f262a5ee4` (KEEP_ACTIVE).
- No commit with that prefix exists in the 6,674-commit object set. The branch now points to `34bdfef82631`, committed 2026-10-14 00:46 and an ancestor of main, preserved as `historical/variants/34bdfef82631`.
- The other 161 records check out: 154 archive refs exist with matching tips; 7 refs are absent but their tips are in main.
- Repair: add an erratum noting the recorded tip is unrecoverable locally and that 34bdfef8 is the surviving tip.

**P8. Cambrian original history exists only inside the base64 bundle.** None of the 15 bundle heads (for example 5677e9c7, 98d8e0f0) are objects in the repo. Keep the bundle; it is the only copy.

**P9. Lean pin inconsistency.** `formal/obstruction_synthesis/lean-toolchain` = v4.19.0 with no lake manifest; everything else is v4.14.0 with mathlib `4bbdccd9c5`. Not run (no Lean here).

Duplicate canonical IDs: none.
- Registry: 0 duplicate namespace names and 0 duplicate fq_prefixes. All 6 shared bare prefixes (PB, PH, SM, TS, WA, MP) are recorded in `resolved_collisions`, with matching namespace sets and tagged fq_prefixes.
- Catalogue: 0 duplicate keys and 0 duplicate bare IDs within one file.
- Data anomaly: 6 supplement files carry 2–3 namespaces each (PERIODIC_TAIL, ACADEMIC_MAIN_VII, EXTERIOR_ASCENT, OBSERVER_SCHUR, PRIME_JET_GENESIS, TATE_CARRIER_WEIL). This is by design (multi-prefix files).

## 2. Off-main heads (75 commits)

75 = 52 (main..c5085e61) + 8 (#934 tail 320a0b24..40399ba0) + 7 (#933) + 1 (#944) + 7 parked/side commits (5a1751c9, fa498a61, 4× pf3, 343f95e5).

### 2.1 Verifiers at each head

| Head | verify_provenance | graph | catalog `--check` | registry `--check` | 5 registry/namespace test modules (31 tests) |
|---|---|---|---|---|---|
| c5085e61 | PASS (+72/72 reverse) | PASS | **STALE** (+151 source docs) | PASS | OK |
| 40399ba0 | PASS | PASS | **STALE** (+58) | PASS | OK |
| b80f9994 | PASS | PASS | **STALE** (+17) | PASS | OK |
| 677b123a | PASS | PASS | **STALE** (+4) | PASS | OK |

The catalogue is stale only in `source_documents`; no supplement changed, so the warnings are identical.

The registry check passes only because none of the heads touches SOURCES.tsv. **No head updates the namespace registry, SOURCES.tsv, SOURCE_INDEX.jsonl or any supplement.** Only c5085e61 and 40399ba0 edit `docs/CLAIM_LEDGER.md` (+451 and +329 lines against main).

### 2.2 Packets and minted prefixes (`collisions.json`)

- 59 new packet directories: 49 at the tip, 19 at #934 (11 shared with the tip, 8 only in the #934 tail), 1 in #933 and 1 in #944.
- 52 packets mint IDs. 7 mint none: pascalis, rigiditatis_{antifocalis, cohaerentiae, inclusionis, mangoldtianae, operis_relativi, originis}.
- **35 of the 52 primary prefixes collide** with a prefix already used on main or in the registry.
  - Registry-level collisions: AS (ADELIC_SOLENOID_POISSON), HM (HIDDEN_MEMORY_SCHUR), PC (PRIME_COMPLETION_OBSTRUCTIONS), AR ×3 (ARITHMETIC_RESONANCE), CR (TATE_CARRIER_WEIL_CR), RP (REALITY_PIN) and TF (TATE_CARRIER_WEIL_TF).
  - Notable main-Principia collisions: PA (vs #928 acuum, observatoris), VA (vs principia_vacui ×2), TA (vs #929 TA/talisman), CV, RR, IT, TR, TD, DU, DY, MA, CM, NC, RS.
- **Internal collisions within the open stack:**
  - `AR` is minted by three distinct packets: rigiditatis_adjunctae (#934 part), rank_adelici (#951) and rigiditatis_acquisitionis (#965).
  - `AQ` is minted by two: quanti_causalis (#943) and rigiditatis_quadraticae_adelicae (#962).
- **Duplicate packet pair:** #934-tail `principia_triadis_adjoint` (TF-01–07, "TRIADIS ADIUNCTAE") and #935 `principia_triadis_adjunctae` (TA-01–07, "TRIADIS ADJUNCTAE") have the same title and two prefixes. Both enter the ledger after the merge. A maintainer must choose which is canonical, or record the later one as superseding.
- Collisions resolve like Main XXX/XXXI, by path and origin, which needs **59 new SOURCES.tsv origin rows** (933, 934, 935–973 plus tail packets) before `registry.py --rebuild`.

Ledger coverage: 30 of 59 packets have a CLAIM_LEDGER entry (tip 22/49; #934 19/19). The 29 without one are every packet added by #948–#973 (27 packets, from pascalis and pascalis_long_range through the rigiditatis_* series) and both #933 and #944. Full list: `/home/claude/scratch/B1/ledger_cov.json`.

### 2.3 The CLAIM_LEDGER conflict between 40399ba0 and c5085e61

- `git merge-tree --write-tree c5085e61 40399ba0` gives a CONFLICT in `docs/CLAIM_LEDGER.md` only; the merge base is `3e93efce`.
- Both sides only **append** after base line 1782 (`[Validation](../research/2026-12-17/principia_rigiditatis_adjunctae/VALIDATION.md).`):
  - #934 tail: +92 lines (TF-01–07 TRIADIS ADIUNCTAE; CRST-01–09 FILORUM CAUSALIUM).
  - Tip: +214 lines (TA-01–07, TEX-01–07, TENACITATIS, INTERPOLATIONIS).
- **Resolution:** base + #934-tail block + tip block, in PR order (934 before 935). The result is 2,088 lines with blob `af90402e7447337890577319b87e0567ffe30103`. Patch against the tip's version: `ledger_resolution_on_c5085e61.patch`. The tip-first alternative would be blob 814bf77c…; it is not recommended.
- Merged simulation (58fc90ef ⊕ 40399ba0 ⊕ c5085e61 with this resolution ⊕ b80f9994 ⊕ 677b123a), tree `c07a4a4a`, 398 files, +90,709 lines:
  - No other conflicts. All other pairwise merge-trees are clean.
  - verify_provenance and graph PASS; registry `--check` PASS; catalog STALE (must run `--write`); 31 namespace tests OK; 0 new broken links.
  - New `tests/` files: 30 OK, 1 sympy error (`test_affine_parity_hodge`).
  - New research packet tests: 23 OK, 4 sympy/mpmath errors (chemiae, oleo_chemiae, materiae, dynamica_causalis).

### 2.4 Bases and merge-order constraints

- #933, #934 and #944 fork exactly at current main and are mutually independent.
- #935's base is #934's branch, but it **forks mid-#934 at 3e93efce**: it contains #934's first 13 commits, not its 8-commit tail.
- #936 through #943 each contain their parent head exactly. **#945's base is #943, not #944.** #946 through #973 continue the chain linearly, one commit each except #948 (two).
- Required order: #934 (or at least 3e93efce) → #935 → … → #943 → #945 → … → #973. The ledger resolution above applies at #935 when #934 lands first.
- #933 and #944 can land at any point.
- Merging #935 alone retargeted to main would import #934's first 13 commits without its tail.

## 3. History accounting (`pr_accounting.json`)

**PR states:** 955 PRs: 41 open, 259 merged, 655 closed without merge. Numbers 2, 3, 4, 215, 216, 217, 228, 230, 360–364, 545, 548, 578, 580 and 590 are not PRs.

**Reachability:**
- **Every closed head (914 = 259 merged + 655 closed-unmerged) is reachable from main.** Only the 41 open heads are not.
- PR #465 has no `refs/pull/465/head` in the clone (main_xxvii already records it as `missing_advertised_pr_heads`). Its head 70f4146d is still in main.

**Recorded dispositions** come from 13 structured sources. Main XXIX `PR_DISPOSITIONS.tsv` alone covers 888 PRs. 905 of the 914 closed PRs have a structured disposition.

**No recorded disposition:**
- 907, 910, 911 (closed unmerged). They are mentioned only in main_xxix README, PR_REFRESH and CURRENT_DONORS.
- 908, 909, 913, 927, 931, 932 (merged; mostly integration PRs). #931 and #932 are mentioned in no doc in docs/.
- All 41 open PRs (933–973), none mentioned anywhere on main.

**Recorded heads that differ from the final GitHub head** (each recorded head is an ancestor of the final head, i.e. a stale snapshot):
- #600 and #601 in the SUCC_MAIN_XXV manifest (+13 and +6 commits later).
- #900 and #906 in Main XXIX (+14 and +13).

**Dec 10 closure:**
- Reality: 177 PRs closed without merge on 2026-12-10, all with heads in main.
- `docs/integration/main_xxviii/PR_DISPOSITIONS.tsv` has 180 rows: 156 INHERITED, 23 INTEGRATED-TIP, 1 SUPERSEDED. The extra 3 rows are merged PRs #751, #752 and #760.
- The report `OPERATION_PRINCIPIA_ENCYCLOPAEDIA_REPORT.md:14-17` says 177 with 154/22/1. That is consistent once the 3 merged rows are removed (2 INHERITED + 1 INTEGRATED-TIP among them), but the TSV does not flag them.

**Absent paths:**
- All 452 `exact_latest_in_main` rows re-verified byte-exact. 388 are under `docs/integration/main_xxvii/historical/tree/<original path>`, 63 are other relocations (for example `research/2026-10-15/proof-teeth-workflow.yml` and `docs/archive/**`) and 1 is in `source_variants/`.
- Archive convention: `historical/tree/<path>` holds the latest blob of a removed path; `historical/variants/<12-hex tip>/<path>` and `source_variants/<12-hex>/<path>` hold conflicting versions; `docs/archive/` holds superseded editorial copies.
- The 7 absent files are still in git history, but no tree on main holds their blobs:
  - 3 `.claude/worktrees/wf_97b7b3b8-19c-{1,2,3}` gitlinks from #856. These were accidental agent worktree pointers; dropping them is correct.
  - `.github/workflows/bbp-minimal-path.yml` and `scripts/bbp_minimal_path_probe.py` from #261 (commit 1e58c623). These are **still referenced** by `research/2026-10-24/BBP_MINIMAL_PATH_GALOIS_SELECTION.md`, `BBP_MINIMAL_PATH_GAUGE_AND_MISSING_PRIME.md` and `handoffs/CLAUDE_COHERENT_MAIN_AND_CLEANUP_2026-10-24.md`, so those references dangle. Repair: restore both under `historical/tree/`.
  - `docs/FRAMEWORK_CONSOLIDATION_MANIFEST.md` from #750's ancestry (6283ff68), referenced by `docs/SUCC_MAIN_XXII_INTEGRATION_MANIFEST_2026-11-09.json`.
  - `scripts/mobius_matrix_probe.py` from #299.
  - All 4 blob IDs appear in `main_xxvii/pr_deltas.json.gz` or `source_index.json.gz` and in `main_xxix/CHANGES.tsv.gz`, but `path_dispositions.tsv` gives them no destination.
- The 404 `outside_main_only` rows are files of the open/parked commits, not losses.

## 4. Validation inventory

See `validation_inventory.md`. In summary:
- 1,080 `tests/test_*.py` files; 160 of them statically need numpy, sympy, mpmath or scipy.
- 231 `research/**/test_*.py` files (27 need those packages). None of these are collected by `discover -s tests`.
- 386 probes; 1,366 receipt JSONs.
- 124 Lean files. Root pin v4.14.0, plus one v4.19.0 outlier. NOT RUN.
- 143 workflows: 74 install heavy extras, 29 use Lean.

## Open questions for the maintainer
1. Which of TF (#934 tail, triadis_adjoint) and TA (#935, triadis_adjunctae) is canonical?
2. Should the integration that lands the stack mint SOURCES.tsv origins 933–973 and record AR/AQ intra-stack collisions in `resolved_collisions`?
3. Should `183f262a5ee4` be recorded as an unrecoverable recorded tip?
