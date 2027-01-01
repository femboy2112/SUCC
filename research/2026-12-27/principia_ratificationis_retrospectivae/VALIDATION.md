# Local validation

Reproduced from a partial exact-blob mirror of the pinned base (36
native files with Git blob hashes matched; not a complete checkout).
Direct Git transport failed certificate verification in the execution
environment; no certificate bypass was attempted. Publication is via
the GitHub connector. The full repository test suite and repository-wide
gates were not run; these are pending before any merge.

From the repository root:

```bash
python -m unittest discover -s tests -p 'test_principia_pingpong_arithmetici.py' -v
python -m unittest discover -s tests -p 'test_principia_ratificationis_retrospectivae.py' -v
python research/2026-12-27/principia_ratificationis_retrospectivae/probe.py
```

Native Ping-Pong baseline: 10 tests passed.
New targeted suite: 8 tests passed. Includes exhaustive finite words,
seeded mixed-modulus CRT versus literal candidate enumeration, sharp
aperture threshold and 5-alias, affine rebasing, native paired Talisman
ports with a mutation control, forward/reverse Gamma and native unit
anchor, long root shadows, endpoint mergers, false seam and exact
triangular certificates. Independent literal simulation verifies each
reported annihilation exponent. Probe: 1,365 words, 26,093 jet
coefficients, four source-window experiments in receipt.json.
No random result is promoted to a theorem. No numerical fit used to
derive the unique-minimum valuation identities.

Full checkout/CI and a cofinal, not merely bounded, obstruction
annihilation theorem remain outstanding.
