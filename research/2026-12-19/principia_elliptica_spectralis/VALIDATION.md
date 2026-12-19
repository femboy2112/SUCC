# Validation — 2026-12-19

Base verified at 58fc90ef24ef75d0dd070b023979db06a1524b5d. Clean shallow clone of public SUCC main; isolated non-main local research branch. GitHub connector used for isolated remote draft publication. No source/core edits, archived file changes, merge, tag, Wiki write, registry generation, or consolidation worktree change.

Executed with Python 3.12.16 and Python standard library; imported the repository's existing atom and Farey certificate implementations as reference. No external peer review.

## Required baseline probes

On the unmodified baseline ran:
- python scripts/verify_provenance.py — SOURCE_PROVENANCE_VERIFIED, 72 items, 17 byte-identical research archives, 55 namespace migrations, source pin ba075348b7bcc66d938b3e0ca96c26e95bba340a.
- python scripts/observer_foundations_probe.py — OBSERVATIONAL_SUCC_FORMAL_FOUNDATIONS, no traceback.
- python scripts/ordinal_succ_report_probe.py — FINITE_ORDINAL_SUCC_SECOND_ORDER_WEIL_PROBE, no traceback.

The required full test discovery was launched with PYTHONPATH=. on the baseline, before the final packet existed. It had not completed when this packet was prepared; no full-suite or hosted-CI pass is claimed. The full suite must be rerun on the exact integrated commit before merge. The three baseline probes do not themselves validate a new theorem.

## Focused final validation

From repository root:

    PYTHONPATH=. python research/2026-12-19/principia_elliptica_spectralis/probe.py
    PYTHONPATH=. python -m unittest tests.test_principia_elliptica_spectralis tests.test_bbp_atomic_substrate tests.test_farey_gauss_defect tests.test_bbp_log_mixture

Final targeted run: 25 tests, 3.698 s, OK. The new test replays the complete exact JSON receipt byte-for-byte. No fitted or random numerical sample; no float enters the probe's certificates.

- 128 Gaussian atom coefficients (both orientation channels) compared with pinned implementation. 128 forcing comparisons with actual source. Conjugation-deletion negative control gives −1/8 instead of 0 at m=2.
- 12 odd finite fields, 18,608 homomorphism-pair comparisons, torsion-fiber checks; both roots of i checked in split fields. Rational target surjectivity is explicitly falsified.
- Exact character image histograms for every residue through depths 1–8, not numerical complex-root approximations.
- 2,040 ripple-carry comparisons and 6,120 phase comparisons across all Gaussian digit words of lengths 1–8 and four signed Gaussian impulses. Conventional binary carry mutation rejected. Single seam at depth 8 has 16 states; two seams generate 256.
- 4,096 length-12 prefix words, 13 censored; all two-run cylinder counts exactly predicted. Rational packet compiler checked at 33 points and four depths. All 80 tested affine valuation pairs matched across m=1,3,5,7,11; neutrality distinguishes m=3 but not convergence.
- 64 actual BBP two-lane source steps; selected identity and exact delayed forcing checks; 256 carry and 1,024 phase checks. First two lane forcing vectors have determinant 489731/561600. This certifies finite algebraic transport, not long-time orbit distribution.

Paper claims are grounded by explicit derivations; tests are finite corroboration, and share some source dependencies with the original reference implementation. No status promotion of open SUCC/RH, pi normality, Collatz or physical conjectures. No formal Lean or computer algebra proof claim. Review the packet independently before incorporation with the ongoing consolidation.

## Round II — SIGNED_SHEAR and canonical-sign erratum

The first draft's sign in the arithmetic source recurrence was wrong. It produced the negative of the genuine orbit and the self-comparison failed to detect that. Corrected display, sign-sensitive arithmetic, carry and phase receipts in a new draft commit, preserving the initial commit in history. The exact fresh regression compares the revised selected projection to **both** original-state implementations (128 comparisons at 64 exact times) and rejects the minus-sign mutation at time one. The scalar atom/cover results were not sign-dependent.

New exact finite replay:

    PYTHONPATH=. python research/2026-12-19/principia_elliptica_spectralis/shear_probe.py

- 512 source times, 130,816 distinct ordered-time strict orientation comparisons (all n<m), rank-one mutation rejected.
- Exact rational dyadic Gram diagnostics on six actual forcing shells, five adjacent-determinant calibrations, no floating point.
- Six endpoint-matched polynomial competitors at M=1,2,4,8,12,16; 390 pointwise rational angular equality checks, 384 source recurrence/boundary identity checks per positive lane pair; exact nonnormal resonance certificates.
- 128 additional original canonical orbit comparisons; 40 exact moment-bound verifications.
- 12 critical-resolution schedules at N=4,8,16,32 and offsets −2,0,2, using exact zero-seed orbit and rational source tail bracket. Observed difference divided by alpha 16^N rho_M close to 1; asymptotics proved in SIGNED_SHEAR.md, not inferred from the measurements.
- Final focused suite replays both receipts and original atom/Farey/mixture tests. See execution summary below.

No prior full-suite pass claimed. Earlier baseline full discovery log stayed incomplete (no Ran/OK footer) after the preceding turn; full discovery on final remote integration is still owed. No hosted CI or Lean proof claimed.

Round II final focused suite: **26 tests, 4.807s, OK**. The three required provenance, foundations and ordinal scripts were rerun on this additive working tree, all exit 0. The final full test discovery was launched with an explicit 60-second budget to avoid the previously unfinished ~full-repository run; it is not used as a passing gate. A complete run remains required before integration.

Final bounded full discovery returned exit **124** (60-second timeout); no full-suite result. This is a budget limitation, not an observed assertion failure.
