# Validation receipt

Parent targeted baseline **56 PASS** (37.602s observed).
Seven new test methods; final available targeted regression
**63 PASS** (34.942s observed). Full repository provenance,
all test modules, observer/ordinal probes, Lean and hosted CI
not available/run in this authenticated partial mirror.

- 288 small branch domain regimes, complete two-period
  enumeration for feasible selected classes and rejected
  incompatible letters; 78 native causal split/restart maps
  compare full source offset, stride, Gamma affine composition.
- 85 native moving unit decoders compare fresh inverses,
  chained and direct transport, explicit local report recovery
  and cache residue. Stale/unrelated and missing reserve
  controls. 48 streamed marked report regimes independently
  checked against parent global finite history compiler.
- 126 on-demand digit acquisition regimes across actual
  seeds/word lengths/prime apertures: actual word and every
  scheduled report, max-plus digit count, distinct digit
  positions, each single-prime-short and overall budget
  control. Fixed-point alias controls at 19 finite reserves
  in tests, six displayed in replay.
- 21 blind exact past inverse/restart tests with 20 future
  held-out steps each. Compact native probe 14 source/window
  cases (including 12345 and 6171/48 turn holdouts) adds
  280 further prospective comparisons with separately
  generated longer tape; exact restart external reads zero.
  This is not a bound on computational work.
- 180 fixed and 15 co-moving aperture finite cohort checks.
  Native RZ actual temporal pair comparisons in 12 test
  cases and 14 replay histories: signed K independently
  checks every marked pair, exclusions retained. Cohort
  controls reject selected population comparisons; 8 reference
  cases with exact EHHS entropy ratios in replay.
- 3 authentic silent PP histories R=4,5,8; first nonzero
  Gamma clocks 108,44,172. Signed Gamma lane word exact,
  digit wallet read 123,60,191 binary digits respectively
  for the declared terminal targets; no new ternary digit
  purchase at these late target times. All source carry
  retained. Separate raw BBP Gamma force replay at 128 clocks.
- Fresh 92 parent Git blob hashes matched. Compact deterministic
  receipt replay byte-identical. Full replay parsed:
  10,110,476 bytes, 14 native payloads, 3 silent histories,
  8 reference cohorts, full 128-clock BBP source record.
  Full replay reproducible rather than committed. No main merge.

Example x=27, 12 turns, every-clock (8,4) target:
23 bits and 4 trits read from invariant origin index (word
alone 16 bits); no repeated digit purchases. Each one-prime
short reserve fails as predicted. Fixed point x=1 shows
a fixed finite initial dyadic reserve does not guarantee
indefinitely observable word, absent exact origin knowledge.

Reproduce:
~~~sh
python -m unittest discover -s tests -p 'test_talisman_*.py' -q
P=research/2026-12-31/principia_transportationis_invariantis
PYTHONPATH=. python "$P/probe.py" > /tmp/ti.json
cmp "$P/RECEIPT.json" /tmp/ti.json
PYTHONPATH=. python "$P/probe.py" --full > /tmp/ti-full.json
sha256sum -c "$P/SHA256SUMS"
~~~
