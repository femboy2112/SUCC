# Validation — OBJECTIVITATIS III

Parent checkout: 9d53232172167c1f34f844e7469b5dae6269fc1c,
tree bc89c2b79b92cc54f7a6582a183e7ee94b533547. Full working tree cloned
with the configured CA certificate (initial plain Git request encountered
a certificate-chain error; corrected without disabling verification).
No imported theorem path edited. Scope: research-only.

## New exact checks

Executed python ehhs_probe.py twice in the actual research directory;
successful exit status (0) and byte-identical JSON output on rerun.
Final probe git blob: 336666f6a9f53b9bb523f688221234c376e59bac.
Receipt git blob: afb98c171c08622570c9b1ed26934e06c8b7e1e2.
All assertions use Fraction or integer arithmetic; floating point appears
only for display of selected/locked J and forcing action.

| Instrument | Exact scope |
|---|---|
| Ensemble mean, finite alias correction | 8,720 grid seeds across 5 fixtures (raw BBP, actual returns and arbitrary offsets) |
| Digit sensitivity | 5,006 digit edits using signed Green kernel; coarse end-digit mutations; all satisfied bound |
| Primitive work and per-clock ledger | four deterministic endpoint fixtures (including lock and periodic alternatives) |
| Metric response | three piecewise metric fixtures, direct flux integration at three nonzero parameter values each; constant scaling null |
| Nonflat metric kick | one rational four-interval metric, self term 949/6144, interaction -137/1536, total 401/6144 |
| Stiffness Hessian | four N, coincident versus equally spaced, independent polynomial integration and exact centered second differences |
| Same-prime history controls | B=8,16,32,64,128; all raw return middle counts 0; all odd-primary unchanged |
| R1 witness | three fixtures: full lock, periodic middle-bias, uniform finite grid |

The grid ensemble and inner-product identities are independently implemented
by direct rational Bernoulli pair sums; the metric response is checked by
integrating affine flux profiles, not merely repeating the Fourier formula.
All methods are authored in the same session, not independent blind
reasoners. Mutation drops diagonal energy and fails each exact mean equality.
The exponential tail and KL bounds are proved in the manuscript, not
validated by extrapolating these small finite samples. The coherent-state
unitary algebra and metric oscillator conservation are paper proofs; no
numerical physical solver or native PONTIS second-order result is claimed.

At N=64, kappa=64/3, coincident versus equal-grid stiffness thresholds are
4096/3 and 1/3 respectively; exact longitudinal directional curvatures
are -458752 and 7/4. Both use the same kappa. This is a model stress test,
not a derivation of intrinsic BBP stiffness. The selected and locked J
at B=128 are approximately 0.001331778 and 0.166666301, respectively.
The lock has exactly the same tap action (approximately 0.000001288464)
and odd-primary data as its authentic counterpart; its origin differs.

## Repository validation

- python scripts/verify_provenance.py — exit 0, SOURCE_PROVENANCE_VERIFIED,
  72 items (17 byte-identical archives, 55 mechanical namespace migrations).
- python scripts/observer_foundations_probe.py — exit 0.
- python scripts/ordinal_succ_report_probe.py — exit 0.
- Parent variational_probe.py replay — exit 0.
- Focused unittest discover patterns — exit 0, total 54 tests:
  test_bbp_circle_pin_pair_energy.py (10), test_bbp_green_coefficient_transport.py (7),
  test_bbp_clock_transport.py (17), test_bbp_virtual_seed_prior.py (9),
  test_bbp_spatial_haar_lift.py (11).
- Full python -m unittest discover -s tests -p 'test_*.py' —
  started, not yet certified complete at time of this receipt; no full-suite pass claimed.
- Lean/lake not available in this checkout; no mechanized theorem claim.
- No CI outcome inferred from local executions.

The full repository suite is an integration gate; keep this research draft
until that gate is replayed to completion. No mathematical status promotion
from the finite tests alone.
