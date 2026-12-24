# Validation and reproducibility

Authenticated parent 320a0b243f3d933601e4204925543ef9705530c7
(tree 188dc8ab7b508b3ddfd8d00bf5285ae0b16eb2f3), open draft #934.
Read AGENTS.md, docs/CUCC.md, docs/FOUNDATIONS.md,
docs/GEOMETRY_FRONTIER.md (native CT-07 swap), docs/METHOD.md
and previous TF/AR research context. No imported originals
or arithmetic definitions changed.

Commands executed from isolated staging root:
- `python -m unittest discover -s tests -p 'test_causal_rail_string.py' -v`:
  six new tests passed.
- `python -m unittest discover -s tests -p 'test_*adjoint_rigidity.py' -v`:
  seven inherited adjoint/loop tests passed.
- `python research/2026-12-17/principia_filorum_causalium/probe.py`:
  run twice; exact byte-identical receipt.
  4 overlap cases, 12 reciprocal boost checks and three
  partial-swap activation ranks (0,1,2); 6 rectangular
  curvature sewings and endpoint recalibrations; 9 null
  lift pairs, 9 characteristic cells, finite Gram witness,
  explicit nonsewn null closed diamond, and rank-2 through
  rank-7 curved metric obstructions; 48 rotating true
  one-time null pairs and exact Regge coefficients; 16
  exact density covariance tests, 3 bilinear cell checks,
  explicit checkerboard defect; 49 Poisson mode checks,
  32 central contraction sums, 343 Jacobi/cocycle checks
  and exact cutoff counterexample (bracket -4, Witt RHS 0).
  All calculations use integer/rational arithmetic; no
  numerical interval or physical experimental claim.

Workspace continues to be an isolated staging tree, not
a full checkout. Previous direct Git connection failed
TLS certificate verification; not bypassed. Therefore
the entire repository suite, verify_provenance.py and the
two foundational scripts were not rerun. Hosted CI not
asserted. Authenticated ledger is append-only, push uses
verified new file blobs and a non-force pinned branch lease.

Status limits: signed pairing is a distinct chosen
compatibility metric, not a Hilbert Gram; local product
support, order and joint-area calibration are hypotheses.
One-time embedding, tension scale and auxiliary metric
variation are explicit classical string modeling inputs;
conventional quantum anomaly check is not native quantum
physics. No physical theory, empirical prediction, or
resolution of RH, pi normality or Collatz is claimed.

Receipt SHA-256: `9fc3ee4eb12af0845243c49fda7ed3200b4d2dc29a5f62c1cbafb243828d8839`.
