# Validation
Parent 7295a2ce4f963eca988fdd009f7581e6e9a023a8, draft #1138.
Additive packet only, no archived or production source changes.

- Source mirror: 91 source input Git blob hashes matched local bytes;
  all eight preceding IC packet files fetched at the exact parent
  and verified. Includes RC, CC, SA and native Ascensio source pins.
- Direct `python research/2026-12-27/principia_exhaustionis_causalis/probe.py`:
  PASS. 154 target decks (two representatives per run/target),
  256 rail checks; literal replay of every odd source through 255,
  first-passage minima for phase levels 1–64, nine rooted-neighborhood
  alias constructions, ten rooted seed receipts plus their rail lifts.
  Native three-lane affine Gamma, extraction-prefix Gamma and exact
  fractional roundtrip; five exact admitted Talisman threshold reads.
  Exact integer and Fraction arithmetic, no floated valuation or
  phase. Mutation caught during development: inverse rail requires
  x ≡5 mod 8, not x ≡1 mod 4; regression retained. Further control:
  113→85→1 has terminal-rail distance 1 but phase reserve 0.
- `python -m unittest discover -s tests -p 'test_*.py'`: 32
  recovered/local tests PASS in 25.078s; direct packet and single
  test wrapper rerun successfully after adding 113 gap control.
- `python scripts/observer_foundations_probe.py` and
  `python scripts/ordinal_succ_report_probe.py`: exit 0.
- `python scripts/verify_provenance.py`: blocked by missing
  provenance/IMPORT_MANIFEST.json in the partial mirror. Full checkout
  previously failed TLS verification; no insecure bypass. Complete
  test and archive sweeps remain necessary before merge. No CI claim.
- Independence: literal div-by-two replay, digit-lift discrete log
  checked by brute force at smaller r, native marked affine and exact
  Gamma/Talisman read paths; all finite controls are not independent
  universal proof witnesses. Exact proofs are scoped in README.md.
  No observation of a nonterminating positive source.
