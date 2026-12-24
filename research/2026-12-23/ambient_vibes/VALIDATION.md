# Validation — AMBIENT VIBES

Parent draft PR #992, exact head `33bd14ed2cb5b67713b1fcdeb109b6c3516024b0`,
tree `33293db681241085e71dc7cbc6baf54be91fe0e8`. Maintainer requested
research and durable repository write following explicit push authorization
in this series. Additive non-main child draft. No merger, release, tag,
changes to earlier branches, canonical ledger or live server.

## Source scope

Copied the preceding RELATIONIS runnable reconstruction into a new local
scratch directory and removed generated Python caches. Traversed exact
parent remote Git tree through the connector: all 182 local base file
Git blob IDs matched the corresponding remote leaves; zero mismatches.
Post-test base blob recomputation: 182/182 unchanged. The new remote
commit inherits the original complete base tree, adding only the new
packet and dedicated tests. Not a complete checkout or full hosted CI.

## Commands actually run

Baseline:
- `python scripts/verify_provenance.py`: exit 0, 72 imports (17 byte-identical
  archives, 55 mechanical namespace migrations).
- `python scripts/observer_foundations_probe.py`: exit 0.
- `python scripts/ordinal_succ_report_probe.py`: exit 0.
- `python -m unittest discover -s tests -p 'test_*.py'`: 383 tests, OK
  in 111.844 s (hash-matched runnable subset).

Final:
- Same three required probes rerun, exit 0, byte-identical outputs to baseline.
- `python -m unittest discover -s tests -p test_ambient_vibes.py`: 13 tests,
  OK in 0.509 s.
- `python -m unittest discover -s tests -p 'test_*.py'`: 396 tests,
  OK in 116.920 s, including the 13 new tests (runnable subset).
- `python research/2026-12-23/ambient_vibes/probe.py`: generated the receipt;
  exact repeat compared byte-identically with `cmp`.
- One initial receipt serialization failed with Python's decimal-string
  conversion limit for a very large exact Fraction. Repaired representation
  using canonical signed integer-byte SHA256 and bit-length commitments for
  large rationals; no change to model parameters or exact arithmetic.
  This retains deterministic regenerability without giant decimal strings.
  Dedicated control tests same fraction -> same hash and mutation -> different
  hash (observed); it does not claim formal collision-freedom. Small exact
  fractions remain literal. Subsequent focused/full tests and replay passed.
- All 182 baseline file blob IDs unchanged. SHA256SUMS covers five other
  added files, not the full repository. No hosted CI or independent referee
  result is asserted.

## Calibration and failure surfaces

Analytic: expected risk = coherent Green + dispersion; strict propriety
of Green forecast loss by Hilbert variance; same-target refinement gain
and Shannon lower bound inherited from RELATIONIS. Compare the chart's
rational kernel directly to RELATIONIS implementation. Pure states and
50/50 ambiguity control; distinct entropy, geometry, forecast risk and
freshness. No physical health geometry claim.

Finite inference: independent direct latent-trajectory sum and forward
recursion coincide exactly on three short paths (including missingness).
Exhaustively enumerate 729 observable histories for each six-tick law.
Total probability 1 exact, exact Green and Brier score differences under
correct model, rational TV upper bound on Green distance, descriptive
floating natural-log values and direct chain-rule difference. Nominal
forecast parameters fixed prior to shifted holdout; no real data or model
fitting. Explicit stuck-normal critical condition falsifies unrestricted
historical dominance; nominal historical confidence worsens proper
scores. Missing observations change predicted risk without new innovation;
invalid freshness/trust gates give UNKNOWN even for a confident healthy
posterior. Health labels and thresholds are illustrative/model-relative.

No network I/O, host probing, secret or credential access, packet or
communication simulation, cryptographic implementation or transport/rate
claim. Source report validity is assumed externally and not certified by
this code. The model is not suitable for unattended operational actions
or calibrated real-host alarms without further independently labeled
instrument/source tests. Native SUCC arithmetic frontier unchanged.
