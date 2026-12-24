# Validation: native convolutional reciprocity

Parent AQ #961 at 3dff9b5d9a06bf79c55798c41497ae0c455c19a4.
No earlier source files changed. All probes use integer and
rational arithmetic; printed decimal commentary is illustrative,
not a certificate. General claims are proved in MANUSCRIPT.md.

## Executed discriminators

- Exact original four-pole rational history, innovation inversion,
  2-adic binary lifting, and odd-part decoder for N=1..256.
- Autonomous second-order recursion checked from two path states
  (arbitrary rational initialization) for 30 accelerated steps
  at each of 1,3,7,27,31,97,255,871; separate direct unaccelerated
  odd/halving route verifies every tested gap and next odd.
- All 1,364 nonempty words of length <=5 over gaps 1..4:
  independent rational affine compositions, no collisions,
  and exact reconstruction by valuation peeling.
- All words of length <=3 over gaps 1..3: complete exhaustive
  odd binary residue cylinders, exact positive ternary inverse,
  and five forward lifts per word.
- Eight 18-step marked histories, actual gap prefixes and exact
  accumulators archived, including rising excursion of seed 31;
  50 active AQ seam addresses over five ten-step trajectories.
  Historical ternary cylinder precision verified independently
  against actual terminal integer and higher-digit family.
- All length-five typed S/C words from each address 1..7,
  all concatenation cuts, naturality at arbitrary rational
  seeds, full edge-tape distinguishes all these words.
  Native parallel edges S,C from 2 to 3 give same scalar
  readout; repeated fixed-point loop disproves endpoint aliasing.
- BBP pi series independently bracketed with exact Machin
  arctangent bounds; shifted Collatz-form sum independently
  bracketed using rational atanh/atan series; positive tails
  certified. Initial test's 100-term analytic interval was too
  wide to certify strict containment; strengthened to 180
  terms and passed. This was a probe-width failure, not
  contrary data. Discounted recursion checked with exact tails.
- Binary finite-precision hostile family for 1..14 bits.
  Marked first/squared-gap path accumulators checked against
  independent products of actual valuations and exact tail
  bounds, including k=1 critical loop and k=3 norm extremizer.

## Executed commands

- 161 packet tests passed (all 153 inherited tests plus the
  initial eight new tests); the final expanded nine-test
  packet passed independently after adding the marked-gap
  contraction probe, for 162 distinct tests across the
  current 2026-12-17 packet set.
- python scripts/verify_provenance.py: exit 0.
- python scripts/observer_foundations_probe.py: exit 0.
- python scripts/ordinal_succ_report_probe.py: exit 0.
- timeout 120 python -m unittest discover -s tests -p 'test_*.py':
  exit 124; full root test completion not certified.
- python probe.py and cmp receipt.json /tmp/cr-replay.json:
  byte-identical, exit 0.
- Remote CI not verified.

The true source action-to-gap-resolvent arrow remains open.
No claim of a global Collatz descent theorem, physical
energy, stress from the authentic signed tensor, pi
normality, or equivalence of their scalar path boundaries.
