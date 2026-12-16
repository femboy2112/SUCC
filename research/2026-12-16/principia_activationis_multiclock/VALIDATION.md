# Validation — 2026-12-16

Local baseline: f279c2f9dff62f6c2986214b70599abb7ccbc7d4,
tree efaba8c0852a5d983b251003df0d8cb0465b4fed; authenticated
draft PR #934 parent 14deaad09c7d9527ab3d026e393687017fb81cd5.
No archive edits or nontrivial zero coordinates used.

## Scope and acceptance

The positive continuum lower bound depends on the proofs of
AM-03/04 and the full finite Schur certificates AM-05, not on
floating-point eigenvalue signs. The wavefront support/cell
proof and energy-continuity argument are separate; neither by
itself pays the full signed-source stress. Correct arithmetic
source provenance is a separate requirement from positivity.

## Commands and results

- `OPENBLAS_NUM_THREADS=1 python research/2026-12-16/principia_activationis_multiclock/probe.py`:
  PASS. Two 436-dimensional interval Schur blocks, all-mode tail,
  images, native source, factorial mixed trace, wrong witness,
  wrong half-density, fake6 and matched conductor-25 controls.
  See probe.json for the exact rational row bounds. Replayed.
- `OPENBLAS_NUM_THREADS=1 python -m unittest discover -s tests -p test_multiclock_wavefront.py -v`:
  PASS (4 tests). Fast regression checks exact source/cells,
  trig enclosures, receipt consistency, and exact residual
  verification on a small independent matrix. The full packet
  command above is the complete replay, not the receipt test.
- `python scripts/verify_provenance.py`: PASS,
  SOURCE_PROVENANCE_VERIFIED, 72 items; 17 byte-identical archives.
- `python scripts/observer_foundations_probe.py`: PASS (exit 0).
- `python scripts/ordinal_succ_report_probe.py`: PASS (exit 0).
- `timeout 140s python -m unittest discover -s tests -p 'test_*.py'`:
  timeout (exit 124) after 1757 progress dots and no emitted
  error/failure report. **Not** claimed as a full-suite pass.

Hosted CI: not observed at time of local packet preparation.
