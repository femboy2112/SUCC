# Validation receipt — AQ

Base AS #941 `c1b56ef9410d7a02e85afa5ba0dc9001b1908623`; #934
`40399ba01bef99de29768ad782bfd904f44a6bfa` read-only donor;
branch split ahead 8/behind 7 relative to AS. Research-only additions,
no change to imported code or archives. AGENTS.md and docs/METHOD.md
read. No additional AGENTS.md found at research/, research/2026-12-17/,
or tests/. Root working directory was not a Git checkout.

## Executed local tests

- New AQ focused suite: 9 tests PASS.
- AS donor focused suite: 9 tests PASS.
- TEX donor focused suite: 4 tests PASS.
- Probe receipt regenerated and compared byte-for-byte: PASS.

Probe uses integer/Fraction arithmetic and symbolic root-of-unity
turns (no floats and no nontrivial zero positions). It directly
evaluates ordered path words, arithmetic pullbacks and affine
refinements; takes an independent exact Gauss–Jordan solve of
the centered Green equation; compares enumerated finite valuation
banks with independent products of their local moments. Receipt:

- 19,972 Weyl loops; 5,076 chronological lift cases.
- 3,440 affine source cases; 3,360 inverse-charge cases.
- 2,079 exact Green cell residuals; 104 separately assembled
  exact constrained matrix solves; 18 actual prime births.
- Prime/composite multiplicative coefficient control to 96;
  180-state finite valuation moment contrast; 95 winding/sign cases.
- Finite controls are not universal certificates; the mathematical
  derivations and their explicit assumptions are in MANUSCRIPT.md.

SHA256:
- probe.py: f89df95a4e2f535721603ccee0b666d415404450ef14a1c04327b1c38f4af531
- probe.json: 9a2d7bcec713731e0e7c87c795fc7b4f6bf05a69980beb8655d715591090ee11
- tests/test_quanti_causalis.py: f97e7687984365598907913fc6fcca0e40cf7241a662d1916704358e048c3c7d

## Not certified

The full root test suite, provenance script and root observer/ordinal
probes were not executed in this scratch-only checkout. Hosted CI
must run on the actual pushed head. No claim of CI green, independent
formal proof or new headline theorem beyond the local derivations.
