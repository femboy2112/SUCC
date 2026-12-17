# Validation — 2026-12-16

Authenticated remote PR #934 parent c2d50cd9dcd7250010fe156ec189aad52841bccb,
local parent 06a654be (same tree aa97b2a501c860a651ed90cd1179f737cbe684d3).
Only new research packet, tests and appended draft ledger. No imported
archive changes, no main merge.

Executed:
- python scripts/verify_provenance.py — exit 0, 72 items and 17
  byte-identical research archives, no truth certification.
- python scripts/observer_foundations_probe.py — exit 0.
- python scripts/ordinal_succ_report_probe.py — exit 0.
- OPENBLAS_NUM_THREADS=1 python probe.py > probe.json — exit 0.
  Actual source and two controlled mutations, exact incidence/Green
  factorization, matched analytically completed conductor-25 pair,
  mixed native 2/3 covariance and diamond, interval parity inertia,
  translation-chain lower bound, TWO continuum Schur positivity
  certificates (520 cells and 1680 parity-refined cells).
  The latter certificates use numpy 2.3.5 as a candidate factor
  generator and bounded exact integer matrix multiplication only.
  The proof uses interval entries and exact integer residuals,
  not floating eigenvalue predictions. Cross-platform candidate
  factors need not be bitwise identical; pass requires the directed
  lower margin, failed verification is inconclusive.
- OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests
  -p test_causal_variationalis.py -v — 8 passed, final replay 4.138s.
  Rational flow/cycle model, parallel contrast, exact cube rank,
  negative-factor mutation, parity abstention, source and interval
  receipt, both actual continuum certificates. NumPy tests explicitly
  skip on installations without it (no unconditional dependency added).
- python -m unittest discover -s tests -p 'test_volumetric*.py' -v —
  9 passed, 4.587s.
- python -m unittest discover -s tests -p test_frobenii_scaling_site.py -v —
  6 passed, 4.657s.
- python -m unittest discover -s tests -p test_assimilatio_frobenii.py -v —
  4 passed, 0.117s.
- timeout 75s python -m unittest discover -s tests -p 'test_*.py' —
  exit 124, progress dots only, no complete run. Started prior to
  final parallel contrast test addition; final targeted replay passed.
  Prior baseline errors documented in FS/VO validation. No claim of
  full-suite or hosted-CI success.

Initial certificate comparisons were deliberately rejected when the
quantized-factor residual exceeded an overly tight provisional target.
The final exact Schur margin, not a fitted floating minimum, is the
acceptance criterion. The independently derived infinite-dimensional
Schur estimate pays the unresolved directions of the continuum, and
the finite partial-ladder signs are separately labeled. No zero
coordinates used. Global RH, π normality, Collatz and physical EHHS
identification are not established. The cubic exchangeable covariance
is not recovered from unequal source weights without an additional
authentic transport.
