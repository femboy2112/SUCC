# Validation — PRINCIPIA RELATIONIS

Parent draft #991 head `bbff8ffa83c5c92b4d12767b810da9a05a77b4df`,
tree `7324e5c223b945efc47c0eccd8f793a093572f89`. The maintainer expressly
authorized pushing this research. New separate branch and draft PR on
#991; no merge, release, edits to main, or prior branch changes.

## Scope of checkout

Copied the preceding UMBRAE runnable reconstruction into a fresh local
scratch directory, excluding generated Python caches. Traversed the
exact parent Git tree through the GitHub connector; all 176 local base
files' Git blob IDs matched remote leaves, zero mismatches. After the
work, all 176 base files retained those same blob IDs. The remote new
commit inherits the original complete base tree. This is NOT a full
checkout or complete hosted CI claim; reconstructable subset only.

## Commands actually run

Baseline:
- `python scripts/verify_provenance.py`: exit 0, 72 items (17 byte-identical
  research archives, 55 mechanical namespace migrations), same frozen
  source commit as preceding work.
- `python scripts/observer_foundations_probe.py`: exit 0.
- `python scripts/ordinal_succ_report_probe.py`: exit 0.
- `python -m unittest discover -s tests -p 'test_*.py'`: 372 tests,
  OK in 113.808 s.

Final:
- All three baseline probes rerun, exit 0, outputs byte-identical to baseline.
- `python -m unittest discover -s tests -p test_principia_relationis.py`:
  11 tests, OK in 0.319 s.
- `python -m unittest discover -s tests -p 'test_*.py'`: 383 tests,
  OK in 119.288 s (includes all 11 new tests; reconstructed runnable subset).
- `python research/2026-12-22/principia_relationis/probe.py`: generated
  RESULTS.json; independent rerun byte-identical with `cmp`. Path-law
  probabilities and Green computation exact rational; natural-log
  information numbers ordinary floating-point diagnostics, not rigorous
  inequality certificates. RL-01--04 give their analytic proofs.
- Exact base blobs unchanged. SHA256SUMS covers the five other new paths,
  not the complete repository. No remote CI or independent referee claim.

## Calibration and limits

Analytic proof checks: inherited B2 normalization, diameter 1/2 between
probabilities (distinct from 1/6 against Haar), total-variation convention,
Pinsker nats/bits conversion, conditional martingale identity, positive
density bound and explicit unresolved tail, native finite exact-phase
injectivity vs finite-observation access. Sharpness atom control is a
mathematical example, not a communication protocol.

Synthetic controls: null identical law, IID histogram sufficiency,
first-order marked-pair sufficiency, second-order marked-triple
sufficiency with positive pair-to-triple residual, same-law ten-sample
aperture holdout, mass conservation and direct posterior-increment
calculations. Direct conditional Shannon differences match the global
chain rule numerically; rational Greens match exactly. The higher-order
experiment is inference from fixed condition-sensor laws, not any
network traffic or modulation experiment. The model geometry is chosen,
not a native physical identification; no network bandwidth conclusions.
No independent reasoner, real traffic or held-out population was tested.

The source-derived finite-precision tail estimates needed for a two-sided
native correspondence and the actual BBP normality problem remain OPEN.
