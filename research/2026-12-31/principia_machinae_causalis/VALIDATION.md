# Validation

Exact parent #1217 carry mirror: 132 files, every Git blob SHA verified
against the pinned parent's authenticated GitHub responses (SOURCE_BLOBS.txt).
No imported source altered. Baseline targeted Talisman suite: 77 tests,
PASS (19.320 s). New module: four test methods, PASS (0.606 s).
Final targeted suite: 81 tests, PASS (18.879 s).

Reproduction from a repository checkout containing the pinned ancestry:

~~~sh
python -m unittest discover -s tests -p 'test_talisman*.py'
PYTHONPATH=. python research/2026-12-31/principia_machinae_causalis/probe.py > /tmp/mc-replay.json
cmp research/2026-12-31/principia_machinae_causalis/RECEIPT.json /tmp/mc-replay.json
PYTHONPATH=. python research/2026-12-31/principia_machinae_causalis/probe.py --full > /tmp/mc-full.json
sha256sum -c research/2026-12-31/principia_machinae_causalis/SHA256SUMS
~~~

Compact receipt (244,968 bytes) reproduced byte-for-byte.
Full replay generated successfully (188,345,845 bytes); it is
reconstructible from the checked-in source and exact seeds, not
committed as an enormous duplicate. All retained marks, unreduced
carry, raw chronology, signed pair currents and source records are
available in the full replay. Compact receipt includes canonical
digests, exact parameters and exact summaries.

Coverage:
- 16 native histories, including 128-step holdouts; no source selection
  based on claimed global behavior.
- 90 source-cylinder return cases, 9 actual D returns or pending caps,
  5 moving-origin delayed-discharge constructions.
- 5 matched finite-report aliases with distinct primitive exposures,
  3 inherited delayed-pulse replays (R=4,5,8).
- 4,096 positive odd sources up to 8,191: independent direct maximal
  homogeneous-run endpoint and exact word comparisons; all live chiral
  forms and all four homogeneous exits realized.
- 1,364 valuation words of lengths 1–5 over {1,2,3,4}: direct affine
  carry sum, decoder, native cylinder at two representatives and
  adjacent swaps.
- Tests additionally check exhaustive small source cylinders; fixed
  motif lifetimes vs direct forward replay; malformed Gamma control;
  signed raw/stopped area and RZ roof reconstruction.

These finite checks calibrate stated exact derivations; they are not
a global Collatz certificate. This was a source-matched dependency
mirror, not a whole-repository checkout. Full repository test suite,
provenance script, observer and ordinal probes, Lean and GitHub CI
were not run or certified. No physical experiment or independent
reasoner claimed.
