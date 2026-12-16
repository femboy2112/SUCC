# Validation — 2026-12-16

Baseline local df4e15ff7adefd22531587e4737ba22c9e6ad4af;
authenticated draft PR #934 head 9d13057bbcd873ec7576dab6d8c04ea8ce2aa432,
tree c9620745fc01484ea7b373682020d786f84dd2b9.

Commands, executed locally:

- `OPENBLAS_NUM_THREADS=1 python research/2026-12-16/principia_renormalisationis_multiclock/certificate.py`:
  PASS and replay PASS, two exact integer residual certificates
  for the whole continuum support length 1.39. Zero-factor
  mutations rejected. The one-image lower-model negative
  Schur Rayleigh interval is certified (not a negative Q).
  Old Gamma interval overlap, fake6 null and larger-aperture
  mutation, wrong half-density, rounded-clock failure, double
  winding phase and matched non-Euler donor controls checked.
- `python research/2026-12-16/principia_renormalisationis_multiclock/transport_probe.py`:
  PASS (replayed), exact formal endpoint closure, all eight
  factorial walk masks, rational Schur derivative calibration,
  9,217 adjacent swaps / 230,425 CRT comparisons and legal
  parity histories through word length 11. The separate fixed
  node collision scan uses lengths 6,10,14. Explicit hostile
  descent pair tested by step-by-step positive integer iteration.
- `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -p 'test_multiclock*.py' -v`:
  PASS, 9 tests (five new and four previous). The fast receipt
  consistency test does not substitute for full matrix replay.
- `python scripts/verify_provenance.py`: PASS,
  SOURCE_PROVENANCE_VERIFIED, 72 items, 17 byte-identical archives.
- `python scripts/observer_foundations_probe.py`: PASS.
- `python scripts/ordinal_succ_report_probe.py`: PASS.
- `OPENBLAS_NUM_THREADS=1 timeout 100s python -m unittest discover -s tests -p 'test_*.py'`:
  TIMEOUT (exit 124), 1735 progress dots and no emitted errors
  or failures at timeout. The run began before the new fast
  regression file was added; those tests were run separately.
  Full-suite pass is not asserted.

Hosted CI not yet observed. No nontrivial zeta zero locations,
RH proof, or Collatz proof claimed. Cholesky factor/eigenvector
generation is floating point; all asserted signs are certified
with exact dyadic interval arithmetic.
