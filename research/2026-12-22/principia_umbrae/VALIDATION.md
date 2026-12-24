# Validation — PRINCIPIA UMBRAE

Base #990 exact head `3791e7ec48bfab79aaaea9999c7f65703b5c784c`,
tree `a32dfdc006254eacf7345016c0376237dbb94188`. Explicit maintainer
authorization for new research-only branch and draft PR on #990;
no merge, tag, release or alteration of existing branches.

## Checked source scope

The previous direct Git access was unavailable due to certificate-chain
validation failure; the previous runnable reconstruction was copied
into a new scratch directory, with caches removed. Every one of its
168 files was compared by local Git blob SHA to the matching leaf of
the exact remote base tree, traversed using the GitHub connector.
168/168 matched, zero mismatches. All those file hashes were rechecked
after the work, unchanged. **This is not a full checkout**, and
the reconstructed test suite excludes other remote tests. The new
remote tree inherits the complete exact base tree rather than the
local subset; only new research and dedicated test files are added.
No independent referee, hosted CI or complete exact-head full-suite
result is asserted.

## Commands actually executed

Baseline:
- `python -m unittest discover -s tests -p 'test_*.py'`: 358 tests,
  OK, 110.301s.
- `python scripts/verify_provenance.py`: exit 0, 72 verified imports
  (17 byte-identical archives, 55 mechanical namespace migrations).
- `python scripts/observer_foundations_probe.py` and
  `python scripts/ordinal_succ_report_probe.py`: exit 0.

Final:
- Same three provenance/foundations/ordinal commands: all exit 0,
  all three outputs byte-identical to baseline.
- `python -m unittest discover -s tests -p test_principia_umbrae.py`:
  14 dedicated tests, OK.
- `python -m unittest discover -s tests -p 'test_*.py'`: 372 tests,
  OK, 120.985s, on the runnable reconstruction.
- `python research/2026-12-22/principia_umbrae/probe.py`: exact JSON
  generated twice, byte-identical.
- `python research/2026-12-22/principia_umbrae/cohort_probe.py`:
  exact rational interval receipts. Second run added independent
  exact direct-prefix and trigonometric calibration assertions;
  all cohort measurements, raw rows, and boxes identical between
  runs. No changes to cohort parameters, the underlying computation
  or measured results between runs. The JSON metadata clarifies
  the preselected larger depth is not an independent source.
- Recheck all 168 base file hashes: unchanged, zero mismatches.

## Research test calibration

* Four raw signed CRT lanes (1,028 integer carry opportunities,
  1,027 nonzero), unreduced-depth mark, rotating periodic
  shell backward boundary, independent direct rational state.
* Bounds (4) and (5) compared against exact finite continuations;
  derivations in UM-02 are the infinite-tail certificates.
* Fresh q=81,729,6561 coset histograms; exact homogeneous
  perfectly cancelling and reinforcing controls. Native ordering
  retained, no residual-assisted chronological permutation.
* Integer carry deletion, ordering swap, invalid inputs, genuine
  binary/odd prime CRT separation.
* Native source floor error computed by exact modular powers and
  integer division, directly checked against Fraction sum for
  n=1,2,3,7,13,31. Rational bounds for angle approximation verified
  using Machin's identity and arctangent alternating remainder.
  Quadrant controls and constant vs cancelling character control.
* Three small native cohort windows; complex boxes for h=1,2,3.
  All three windows and test harmonics specified before results,
  all share the same deterministic arithmetic source. No fitted
  rate and no extrapolation to general cofinal mixing.

SHA256SUMS covers the packet and dedicated test, not the full
repository. Reproducibility does not upgrade finite observations
to asymptotic proofs.
