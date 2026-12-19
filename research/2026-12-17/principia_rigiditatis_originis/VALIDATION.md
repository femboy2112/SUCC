# Validation receipt (2026-12-18)

Reviewed against parent AF commit
`06382e6cdc2a061b2dd3be05095ebd55056ba18e` (unchanged donors).
All added code uses the original exact Fraction-based arithmetic.

- New packet: 7 tests passed, including 24 literal raw/folded block
  certificates, exact group-algebra recovery, 16- and 80-digit
  authenticated prefix consistency, finite Fourier correction,
  address overlap, exhaustive overlapping length-two word control,
  disjoint-color independence count and post-edit origin mutation.
- The exhaustive overlap probe initially rejected an unjustified
  symmetric-extremes assumption: the exact extrema are -53/16 and
  15/4, not opposites. The mean is exactly zero. The expectation
  was corrected; the theorem uses centered range bounds, not
  symmetric extrema.
- All 23 dated research packet suites: 219 tests passed (212
  inherited + 7 new).
- `python probe.py` reproduced `receipt.json` byte for byte.
- `python scripts/verify_provenance.py`: passed.
- `python scripts/observer_foundations_probe.py`: passed.
- `python scripts/ordinal_succ_report_probe.py`: passed.
- `python -m unittest discover -s tests -p 'test_*.py'`:
  ran but timed out (exit 124); incomplete root-suite result,
  no full-pass claim. This packet does not modify root test paths.

No external digits are used in the construction; hexadecimal
`243f6a8885a308d3` is an independent known-value regression check.
The exact enumerated overlap and mutation controls are finite,
not universal empirical evidence for pi normality. O4 is proved
symbolically and the bridge to the actual selected origin remains open.
