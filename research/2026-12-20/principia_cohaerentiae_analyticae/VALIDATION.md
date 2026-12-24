# Local validation
Parent e56cd55ddb76929fe3fe5c6676d4a431a90d9a85, draft #977.
Reconstructed exact-blob source/test subset, not a full git checkout.
Pinned Round VII proof blob hash matched; baseline targeted receipt
passed. Original source, archives, prior probes and ledgers untouched.

- python scripts/verify_provenance.py: SOURCE_PROVENANCE_VERIFIED,
  72 imports.
- python scripts/observer_foundations_probe.py: exit 0.
- python scripts/ordinal_succ_report_probe.py: exit 0.
- python -m unittest discover -s tests -p 'test_*.py':
  246 tests, 82.251 seconds, OK (CA-01–05 plus moving-bank-independent
  mixed holdout; subsequent CA-06 extension gets final targeted replay).
- Final targeted Round VIII regression: byte-identical exact receipt,
  exit 0.
- 324 conditional Gram cells on 5 finite selected/contrast cases,
  15,324 signed rational phase samples, 228 cells in the verified
  nonstationary aperture, 137 nontrivial norm caps. Invalid cells
  explicitly use only trivial caps. Fresh mixed M=48 (binary q=16,
  historical odd order 3), N=8193, 144 valid cells, 96 nontrivial,
  unequal occupancy; no asymptotic extrapolation.
- 192 frozen original prefix-primary checks, 213 full-current
  periodicity mutations rejected, 24 exact aligned root checks,
  9 same-tail changed-anchor ratio controls.
- Direct rational trig enclosure of the actual F2 masks with
  formal two-frequency payload at q=32,128,512: all masses enclose
  one, max atom shrinks; coset shift 1/3; stride-alias negative control.
- Fresh moving-bank N=23,47,89: 9,337 exact rational native mark
  checks and greedy two-register certificates of 276, 1,128,
  4,005 distinct unordered pair labels, respectively. The direct
  dictionary realizes arbitrary finite-time payload; this does not
  assert the two-register size holds at all N.
- No floating-point phase sums; inherited rational Taylor enclosures
  only. Exact proof hypotheses and finite controls separated.
- No hosted CI, full exact-head checkout, Lean or independent
  external referee claim. Original selected primitive temporal
  zero atom remains OPEN.
