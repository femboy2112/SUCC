# Reproduction and validation

Parent: #1155, ea8a615293824ddc130e2b6c4d44bbfb312003a1.
No frozen archive changed, no main merge.

From repository root:

    python research/2026-12-27/principia_scalarum_bipolarium/probe.py > /tmp/sb.json
    cmp /tmp/sb.json research/2026-12-27/principia_scalarum_bipolarium/receipt.json
    python -m unittest discover -s tests -p 'test_principia_scalarum_bipolarium.py'
    sha256sum -c research/2026-12-27/principia_scalarum_bipolarium/SHA256SUMS

Actual results:
- New staircase suite: 6/6 passed, including malformed lanes, root-censor
  mutation, wrong sibling depth, unpaid epoch, fractional Gamma shape,
  insufficient precision, exact core progressions and finite-group controls.
- Combined focused suites: 43/43 passed (before the final stricter carry
  and shape validation; new suite rerun afterward).
- Independent division-loop receipt: 256 histories / 8192 edges,
  768 maximal runs, 256 held-out random CRT triples, 32 paid histories.
  Deterministic seed 20261227. Byte-identical rerun.
- Complete-core rank windows through inclusive rank 80; no nondecrease
  source for 4516 subcritical AB rank/exit pairs and 2258 BA rank pairs.
  This computation covers all source magnitudes within those finite
  rank pairs, not all ranks.
- Enumerated affine groups 42 (mod 7), 2058 (mod 49), 23100 (mod 385).
  Enumerated slope groups through 7^4. Larger group orders are derived,
  not full materialized enumeration.
- Required provenance verifier, observer foundations probe and ordinal
  report probe returned exit 0. Provenance verified 72 items (17 archives,
  55 mechanical namespace migrations).
- Required entire unittest discovery was attempted under a 180-second
  bound: exit 124, 2815 progress dots without displayed errors/failures
  before timeout. No full-suite pass claimed; CI remains unverified.
- SVG rendered with Inkscape and inspected for legibility; arrows represent
  marked maps, not physical Feynman amplitudes.

Probe and receipt use independently coded literal integer division to
cross-check the matrix replay. The native Gamma/Talisman readback uses
the inherited implementation; these are not independent proofs of its
internal theorems. All hypotheses and boundaries are in CLAIMS.md.
