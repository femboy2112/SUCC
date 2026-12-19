# A7 · Off-main side commits and collision-lost variants

## Method

Each artifact was compared against main 58fc90ef in two ways:

1. `git show <sha>:<path>` against `/home/claude/wt/main/<path>`.
2. The side blob against the integration commit that first brought the lane into main.

Ancestry was checked with `git merge-base --is-ancestor`. Lost paths were traced with `git log --full-history`.

## Proof Forge III lane commits (all unreachable from main)

All four lane commits are byte-identical, file by file, to the content main integrated through sibling commits:

- 35a7ce61 matches a104ae90;
- cae35ef9, 4862a913 and c8fc7ad9 match 5e02e555.

Main then added corrections on top. None of the four is a distinct derivation, and none holds results absent from main.

| Commit | Files | Main's version differs by | Verdict |
|---|---|---|---|
| 35a7ce61 (ABC, Part V) | abc_decomposition.py; ABC_CORRELATION_FRONTIER.md; test | 950e2aaf and 6a7f32d7 make four changes. (1) They remove the side's misattribution of an elementary exponent-layer identity to BBLT Lemma 2.2, renaming it `truncate_exponent_layers` and keeping `bblt_anatomy` as a deprecated alias. (2) Control: n=256, d=4 gives tail 256 > n^{1/d}. (3) They replace "passing t=1/2 requires BBLT Fourier machinery" with the main result CLOUD-ABC-01/05 (moment bound and mean for 0 ≤ t < 2/3, paper proofs), so the class-wide barrier is REFUTED. (4) They add a historical banner. | **SUPERSEDE / archive.** No loss. The side text contains a misattribution and an overclaimed method barrier. |
| cae35ef9 (operator space, Lane C) | operator_space_dict.py (identical); OPERATOR_SPACE_RECONCILIATION.md; test (identical) | Main adds a banner only: the fixed-interval no-gap inference of §§1.3–1.4 is refuted by Γ₀ ≥ 3I on L²([−1/2,1/2]) (ACADEMIC_VII_OPERATOR_AUDIT). R3 recheck: M=[[2,0,1],[0,1,0],[1,0,1/10]] with witness (1,0,−10) gives −8, so M is not PSD. The commit message's "true Schur [−8]" is the quadratic-form value; the Schur complement of the leading block is −2/5. | **SUPERSEDE.** No loss. |
| 4862a913 (Goldbach, Part VI) | goldbach_circle.py; GOLDBACH_MAJOR_ARCS.md (identical); test (identical) | Main fixes a **side bug**: at P=2 the side code raises P to 3, which silently multiplies the twin factor by 3/4. Main also corrects the docstring: 2C₂ is recovered *exactly* when N is a power of two, not "only in the limit". GC-03 is classical. The local-factor identity (1−1/(p−1)²)(p−1)/(p−2) = p/(p−1) was rechecked. | **SUPERSEDE.** The side version is strictly worse. |
| c8fc7ad9 (Lean bridge CI, Part VII) | mathlib_bridge.yml (149 lines, replaced by a 60-line main workflow); axiom_audit.json (identical); WrongSource.lean; MATHLIB_BRIDGE_CI.md | Main corrects the WrongSource comment arithmetic. For A=X, B=1, C=X+1, deg rad = 2, not 1. Main also renames the `schur_source_certificate` wording to `finite_schur_positivity` (MATH only, no source identification). The theorems are unchanged. Lean was not run by A7. | **SUPERSEDE.** No mathematical loss. |

## 343f95e5: swarm FULL_RECONCILIATION (branch origin/research/swm-parallel-audit-2026-10-13)

The three files (FULL_RECONCILIATION.md, .json and _probe.py) are **absent from main**. Main's `research/2026-10-13/SWARM_ATLAS/README.md:23` links to `comparisons/FULL_RECONCILIATION.md`, so main carries a dangling link.

Mathematical substance that exists nowhere else in main:

- **KAN-TAG.** Forgetting provenance tags preserves colimits and left Kan extensions. For nonempty connected J the limit comparison χ is bijective. A two-tag disconnected counterexample shows the tagged product is empty while the untagged product has one pair. The empty diagram gives χ: P→1, which is an isomorphism iff |P|=1. This is classical (Riehl; Mathlib `Over.createsLimitsOfShapeForgetOfIsConnected`). A7 checked the counterexample and the empty case by hand.
- **E40-DELAY.** G₁ = sG₀ − 1, with zero s = 1+α. Rechecked with exact fractions.
- **E38-COMPOSE.** The n=6 sign mutant gives b(6) = 0 versus −2, so covariance alone cannot reconstruct. Rechecked.
- A 60-pair matrix: 12 same-with-map, 18 specializations, 30 different, 0 incompatible.
- Cambrian contract crosswalk.

**Recommendation: TRANSCRIBE WITH PROVENANCE.** Import the three files unchanged at their original path, with a provenance note naming 343f95e5. This also repairs the dangling README link. Statuses stay as written ("awaiting principal acceptance").

## fa498a61: parked atlas WIP

Contents:
- registry `owner` paths;
- `start_timestamp_note` fields;
- the F48 matrix footer change "final principal artifact review remains pending" → "is accepted";
- three operational receipts: an atomic push, five CI cancellations ("Cancellation is not PASS"), and the cheap required validation at 80a53d24.

There is no mathematics. **Recommendation: ARCHIVE.** Optionally apply the one-line footer fix, which corrects the metadata mismatch noted in FULL_RECONCILIATION. Do not import the registry owner paths, which are local filesystem paths.

## Collision-merge variants

| Artifact | Fate | Lost substance | Verdict |
|---|---|---|---|
| scripts/bbp_minimal_path_probe.py @1e58c623 | Survives as `scripts/bbp_minimal_path_births_probe.py`. The diff is 2 lines: the import changed to `bbp_minimal_path_births`. Resolved at 9d0b2d02. | None | No action (superseded by the rename) |
| .github/workflows/bbp-minimal-path.yml @1e58c623 | Survives as `bbp-minimal-path-births.yml`, with path and name renames. The gauge family has its own workflow. | None | No action |
| scripts/mobius_matrix_probe.py @1d5df450 | Survives as `scripts/mobius_signed_contrasts_probe.py`. The diff is 6 lines of module rename. The engine is byte-identical as `observational_succ/mobius_signed_contrasts.py`. Resolved at 7bf1ccb8. | None | No action |
| docs/FRAMEWORK_CONSOLIDATION_MANIFEST.md @6283ff68 | 6283ff68 is the only commit on origin/research/ravel-consolidation-manifest-2026-10-28 and is an ancestor of main. 5fd31c07 then deleted the file ("stray… belongs to ravel-consolidation-manifest"), so the file exists nowhere in main. | It is a code-structure audit and certifies no mathematics. Its only mathematical statement, that the duck_bbp single-fraction forcing equals the four-pole r(n), was verified for n<200. Its module counts (646) are stale. | **ARCHIVE**, or transcribe it to docs/archive with provenance if the consolidation refactor is revived |
