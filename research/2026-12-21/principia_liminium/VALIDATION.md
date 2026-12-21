# Validation and publication boundary

Parent #981: 9091b6aa954ce6e4298840d7fedd63324cd1da1e, exact tree
afd932ba580948121e497f999cf7fc8b6fb48378. Explicit maintainer approval for
a separate endpoint research branch/draft PR. No merge, tag, release, historical
edits, canonical promotion or Claude-consolidation change.

Local execution uses the carried-forward hash-checked reconstructed subset
of the pinned parent (earlier Git clone failed TLS), NOT the full checkout.
The actual remote parent tree is used for publication. The complete repository
suite/hosted CI and independent peer review were not performed.

## Executed commands

- python scripts/verify_provenance.py — rc 0, 72 import artifacts, 55 namespace
  migrations, 17 unchanged archives.
- python scripts/observer_foundations_probe.py — rc 0.
- python scripts/ordinal_succ_report_probe.py — rc 0.
- python -m unittest discover -s tests -p test_principia_liminium.py
  — 8 tests OK (initial 0.169s; final rerun after extra two-endpoint probe
  0.191s).
- python -m unittest discover -s tests -p 'test_*.py'
  — **266 tests OK (95.368s)** on reconstructed subset (prior 258 + 8).
  The additive two-endpoint finite receipt helper was written during the
  subset run; existing tested functions and tests did not change, and the
  final targeted suite plus complete receipt replay passed afterward.
- PYTHONPATH=. python research/2026-12-21/principia_liminium/probe.py
  — final deterministic receipt exact byte comparison via cmp rc 0.
  Initial syntax typo in the new series probe was corrected before any
  receipt or passing-test claim. No inherited source correction.

## Exact probes and failure controls

- 550 endpoint derivative recurrence checks on n=0..24, orders 0..10,
  both endpoints. Independent coefficient recurrence vs Pell products
  through order 30, held-out through 65; boundary unit at n=10^6.
  Actual negative/positive relative class signs checked; finite
  tests support, not replace, analytic derivative and quotient proofs.
- Six endpoint pairs (forward and backward) replayed via rational
  source sums, separate unwrapped states and rigorous pinned tail
  intervals. Independent actual source state replay at n=0..136.
- Canonical moved-endpoint rational fold rows at n=3,8,19 with target
  loss 15: n=3 has binary increment but error >=1; n=8 has correct
  approximate real deck (<1/256 error) but binary increment 8, not 1;
  n=19 realizes both on a MOVED source. Held-out inverse-deck
  and endpoint curvature/parity checks. Three coupled two-endpoint
  rows at n=6,10,17 verify lower loss near 3, upper near 2, joint near 5
  (each error <1/16) and the first force strictly changed.
- Literal 17-primary seam scan: n<=136, forward lag<=45, source
  nonintegral at 17 and binary increment; 333 eligible pairs, exactly
  one retained 17-primary state n=10,m=11. Old 5/17, endpoint
  10/17, new 5/17. Real deck error strictly between 3 and 4.
  134 nonintegral states among labels 0..136. No empirical
  pair-frequency or asymptotic inference. CRT pole bank at p=17,257,65537
  checks literal forcing at the enormous congruence-selected index
  only; no claim to have executed the trillions of preceding steps.
  Analytic endpoint-pair support proof uses the recurrence.
- Exact positive rational-polynomial counterfeit sharing jets through
  order 3 at BOTH endpoints and first four original forces. Degree 140,
  geometric order 32, rational target denominator 503 bits, exact digest
  in receipt. Held-out order 5, prefix 5 and order 0, prefix 0; later
  forces changed and positive decreasing. The explicit positivity
  certificate and Gram solution establish finite controls; arbitrary
  K,J are proved in LM-07. Counterfeit intentionally changes poles.
- Zero-origin gauge and relative loop proofs are mathematical
  derivations, with calibrated rational regressions; no false claim
  of independent model or human proof.

Claim boundary: the authentic deck generator now exists on the relative
endpoint fiber, but not yet as a symmetry of the original chronological
counting observer. The proof of pi normality remains open. Source-kernel,
Pell and binary-zero results credited to pinned donors.
