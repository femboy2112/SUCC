# PROVENANCE_AUDIT — provenance state, defects, repairs and archival requirements

Primary source: investigator B1 (`investigators/B1/report.md`, `pr_accounting.json`, `collisions.json`, `link_check.json`), with the reconciler's own inventory (`raw/`). All checks ran in private worktrees; nothing was written to the repository during the audit.

## 1. What holds

| Check | Result |
|---|---|
| `scripts/verify_provenance.py` on main, on every open head, and on the rehearsed integration result | PASS (72 imports: 55 namespaced + 17 verbatim) |
| Reverse-translation of the 55 namespaced imports to their original git blob hashes (B1 extra; the verifier itself does not check this) | 72/72 reproduce `original_git_blob_sha` |
| `docs/principia/registry.py --check` | PASS, byte-identical rebuild (284 origins on main; 325 after batch B6) |
| `scripts/build_math_memory.py --check` | PASS, byte-identical rebuild |
| Main XXVII census, Main XXIX/XXX/XXXI donor verifiers | PASS |
| Cambrian bundle | hashes match; `git bundle verify` OK; it is the only copy of 15 historical heads, so keep it |
| Closed PR heads (914) | every one reachable from main |
| Files removed from main over time (459) | 452 survive byte-exact in archives (388 under `docs/integration/main_xxvii/historical/tree/<path>`); 7 do not (§3) |
| Duplicate canonical claim IDs (registry or catalog) | none |

## 2. Defects and repairs

| # | Defect | Repair | Batch |
|---|---|---|---|
| P1 | 44 of 216 claim supplements unregistered; 134 rows under 13 prefixes (CPS, C, GS, HTS, IO, LS, LRF, LRN, P7R, SB, SCB, B7, WPI) | register the 13 prefixes; give `C` a tagged fq_prefix (`C.GCOMP`) | proposed, maintainer decision (UNRESOLVED Q9) |
| P2 | Catalog silently missed 244 IDs in 22 registered namespaces (hyphenated prefixes, alphanumeric suffixes, titles in the ID cell, bold IDs) | widened fallback regex restricted to each file's registered prefixes, plus an UNDER-CATALOGUED warning: rows 2,063 → 2,251, 0 duplicates, the 9 remaining shortfalls now visible | B8 (rehearsed) |
| P3 | Broken anchor `integration/main_xxxi/CLAIM_AUDIT.md#identifier-collisions` in CLAIM_LEDGER.md:7, principia/REGISTRY.md:18 and the registry JSON | point to the actual slug `#identifier-collisions-resolve-by-packet-path-no-renumbering` | B7 |
| P4 | CLAIM_INDEX.md:5 says the Main XXIX ledger governs; 130 supplements reachable only via the registry | pointer fixed (B7); generated index is part of the architecture proposal (B14) | B7 / B14 |
| P5 | Live docs: 0 broken file links; 2,578 broken relative links live inside frozen archive copies (expected; must not be edited) | none; exclude archives from link checks | — |
| P6 | `registry.py --check` runs in no workflow; catalog check only in three path-filtered workflows | both added to `ci.yml` (fetch-depth is already 0) | B8 |
| P7 | BRANCH_ARCHIVE_MANIFEST records tip `183f262a5ee4`, which exists nowhere | erratum in `docs/integration/main_xxxii/ERRATA.md`; surviving tip is 34bdfef8 | B9 (packet) |
| P8 | Cambrian history only inside the base64 bundle | keep; never delete | — |
| P9 | `formal/obstruction_synthesis` pins Lean v4.19.0 with no lake manifest; all else v4.14.0 + mathlib 4bbdccd9c5 | maintainer decision | UNRESOLVED Q10 |
| P10 | `main_xxxi/CLAIM_AUDIT.md:139` says "RN-71 guard"; the root-only guard is RN-20 (recorded in the 2026-12-18 parked note) | one-word fix | B7 |
| P11 | No ID-collision lint covers Principia packet prefixes | propose a lint keyed by SOURCE_INDEX origin | B14 |

## 3. The seven files that exist only in history

| Path | Last blob commit | Verdict |
|---|---|---|
| `.claude/worktrees/wf_97b7b3b8-19c-{1,2,3}` | 39145c89 | accidental agent worktree gitlinks; dropping them was correct (their untracked contents were verified byte-identical to pushed Targets A/B/C) |
| `.github/workflows/bbp-minimal-path.yml`, `scripts/bbp_minimal_path_probe.py` | 1e58c623 (#261) | substance survives renamed (`bbp_minimal_path_births*`), but live docs link the old paths → restore under `historical/tree/` (B1.3) |
| `scripts/mobius_matrix_probe.py` | 1d5df450 (#299) | survives as `mobius_signed_contrasts_probe.py` (engine byte-identical) → restore under `historical/tree/` |
| `docs/FRAMEWORK_CONSOLIDATION_MANIFEST.md` | 6283ff68 | no mathematics; referenced by the Main XXII manifest → restore under `historical/tree/` |

## 4. Off-main provenance (the 59 new packets)

- None of the 41 open heads updates the namespace registry, SOURCES.tsv, SOURCE_INDEX.jsonl or any supplement; only #934 and the stack touch `docs/CLAIM_LEDGER.md`.
- 52 of 59 packets mint IDs; 35 of those prefixes collide with main or the registry; inside the stack, AR is minted by 3 packets and AQ by 2. Collisions resolve by path, exactly as Main XXX/XXXI did; the full table is in `CLAIM_AUDIT.md`.
- 29 of 59 packets have no ledger entry (every packet from #948 to #973, plus #933 and #944). The Main XXXII ledger head (B9.2) points to the overlay and the registry rather than writing 29 donor-voice entries.
- Batch B6 adds 41 SOURCES.tsv origins (933–973; #934's row covers its 8-commit tail; #935's comparison is the fork point 3e93efce). Rehearsed: 325 origins, 13,587 locators, no line of the old index lost.
- Merge constraints: #933, #934, #944 fork at main and are independent. #935 forks mid-#934 at 3e93efce. #945's base is #943, not #944. The only conflict anywhere is docs/CLAIM_LEDGER.md at #935: both sides only append after base line 1782; the deterministic resolution (earlier PR's block first) gives blob `ccfd9c1f` at #935 and the final ledger blob `af90402e`, identical to B1's independent resolution.
- Citation hazard: #937 cites side-tail packets by pinned URL at 3157ae35; #942, #943, #945 cite 40399ba0; #945 cites grammatica at 677b123a; #935 cites #933's OB results. Landing #933, #934 (full) and #944 before the stack makes every citation resolve in-tree.

## 5. Pull-request accounting

- 955 PRs: 41 open, 259 merged, 655 closed unmerged. Numbers 2, 3, 4, 215–217, 228, 230, 360–364, 545, 548, 578, 580, 590 are issues, not PRs.
- 905 of 914 closed PRs have a structured disposition. Missing: #907, #910, #911 (closed unmerged) and #908, #909, #913, #927, #931, #932 (merged). All 41 open PRs are unmentioned on main. Batch B12 records all 50.
- Stale recorded heads: #600, #601 (SUCC_MAIN_XXV manifest), #900, #906 (Main XXIX) are ancestors of the final heads.
- The Dec 10 closure: 177 PRs closed, all reachable; the TSV's 180 rows include merged #751, #752, #760 without flagging them.
- PR #465 has no `refs/pull/465/head` advertised; its head 70f4146d is in main.

## 6. Archival requirements for the integration

1. Never edit files under `docs/integration/main_xxvii/historical/**`, `source_variants/**`, `docs/archive/**`, or any donor packet directory.
2. Keep every research branch, including the PF3 lanes and the parked atlas WIP; the plan deletes nothing.
3. Land every PR as a `--no-ff` merge of its exact head SHA, so each head stays an ancestor with its own merge commit.
4. Restored blobs go under `historical/tree/<original path>`, following the existing convention.
5. Corrections live in overlays (`docs/integration/main_xxxii/CLAIM_AUDIT.md`, ledger head), never inside donors.
