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
