# Validation and reproducibility

Base remote commit 4f62ae9ad383c928924b9ca51712321da417b1b0
(tree 9be466545b6871df70a7b9f32cbf39e53bd81837) in open
draft PR #934. AGENTS.md, docs/METHOD.md, docs/RH_HANDOFF.md,
previous RR manuscript, UZ donor and append-only claim ledger
read via authenticated connector. Research isolated; no imported
theorem or historical defaults touched. No nontrivial zero
positions used.

Commands run from staging root (same relative paths as repo):
- `python -m unittest discover -s tests -p test_native_adjoint_rigidity.py -v`:
  four tests passed.
- `python research/2026-12-17/principia_rigiditatis_adjunctae/probe.py`:
  exact receipt regenerated; repeated run byte-identical.
  Standard-library rational tests: 64 complex quadratic-field
  cases including 40 circle cases, 480 exact Chebyshev returns,
  literal primes independently enumerated to 256 (54 primes,
  70 prime powers), exact Dirichlet-polynomial log expansion,
  fake composite 6, matched non-Euler 35, wrong phase and
  half-density, eight rational apertures and 77 independent
  finite determinant evaluations; rational digamma partial-sum
  enclosure (7.179,7.180) certifies the local completed bound.
- Optional mpmath theta calibration at four predeclared points
  using 50-digit arithmetic, eight theta terms, cutoff 3:
  agrees with direct Gamma/zeta evaluation to reported
  differences below 1e-50. This is an OBSERVATION, not a
  rigorous numerical interval or independent mathematical proof.

The current workspace did not contain a full checkout. Direct
Git clone discovery via the configured network failed TLS
certificate verification; no TLS bypass was attempted.
Only the new isolated files and authenticated base-file reads
were available, so the full repository unittest suite,
verify_provenance.py and the two foundational scripts were
NOT rerun in this round. Hosted CI is not asserted.
The remote push is a tree update against the pinned base
with a non-force branch-head lease; no merge requested.

Universal claims are based on the derivations in MANUSCRIPT.md,
not on finite probes. AR-06 local completed bound is explicitly
restricted to L<=1/200, before prime arrivals. SUCC global
completed Weil positivity, native self-adjoint determinant and
its identification with xi remain OPEN; no new RH proof.

Receipt SHA-256: `b3ba1dd4143be0cc9edd803491243bc088cf217459ef006645c666fe63081266`.
