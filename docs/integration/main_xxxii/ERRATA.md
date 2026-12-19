# ERRATA recorded by the Bibliotheca audit (Main XXXII)

These notes correct records without editing frozen files.

1. `docs/BRANCH_ARCHIVE_MANIFEST_2026-10-14.json:871` records `research/suzuki-weil-finite-to-global-2026-10-13` at tip `183f262a5ee4` (KEEP_ACTIVE). No commit with that prefix exists among the repository's 6,674 commits. The branch's surviving tip is `34bdfef82631` (2026-10-14 00:46), an ancestor of main, preserved as `historical/variants/34bdfef82631`. The recorded tip is unrecoverable locally.
2. `docs/integration/main_xxviii/PR_DISPOSITIONS.tsv` has 180 rows for the 2026-12-10 closure of 177 PRs; the three extra rows are the merged PRs #751, #752 and #760, which the file does not flag.
3. Recorded heads that are earlier snapshots of the final PR heads: #600 (+13 commits) and #601 (+6) in the SUCC_MAIN_XXV manifest; #900 (+14) and #906 (+13) in Main XXIX.
4. PR #465 advertises no `refs/pull/465/head`; its head `70f4146d` is in main (already recorded by Main XXVII as a missing advertised head).
5. The TRANSDUCTIONIS E16 certificate value stored in its donor receipt is exactly 100 times too small (investigator A6 confirmed the ratio). The donor receipt is unchanged.
6. `main_xxxi/CLAIM_AUDIT.md:139` named the "RN-71 guard"; the root-only guard is RN-20 (fixed in batch B7, as the 2026-12-18 parked note recorded).
7. The SX-02 split (89.22 / 2.21 / 8.57 %) in `exact_gate_probe.py:101-131` counts events along the whole orbit, including after it has dropped below n, so it does not measure the "growth wall" it is described as measuring.
