# Validation receipt

Parent baseline **50 PASS** (37.742s observed). Six new methods;
final targeted partial-mirror regression **56 PASS** (36.308s
observed). Full repository provenance gates, general test
suite, observer/ordinal probes, Lean, and hosted CI not run.

- 1,364 independent affine-lane words of length 1..5 with
  valuations 1..4. All nonconstant inverses, constant anchor
  cases, altered lane/control rejection, and native signed
  Gamma recurrences on seven seeds. 40 finite words of length
  0..3 exhaustively checked over two whole dyadic periods.
- 180 independent CRT report-family regimes across five seeds,
  two lengths, three precisions, six subsets, with exhaustive
  odd-start period comparisons, exact endpoint orbit bijection
  and both directions of index conversion. Contradictory and
  unpaid-clock reports rejected.
- 18 native past/next side information comparisons in tests;
  deterministic compact probe expands to 20 source/window
  cases including 6171 and 12345, all exact blind PP-delta
  inversions; independent constant word inverses, fixed-point
  zero and two consecutive nonzero controls. Source seed never
  passed to the actual decoder. 400 next-clock small-state
  tests, including ambiguity at insufficient precision.
- 20/20 native records have next valuation determined by
  current fixed-depth history in this finite sample; not a
  universal claim. 20/20 adequate earlier precision controls
  predict exact next report without next-letter or endpoint
  input, with one-bit-short adversarial controls giving rank 2.
  Seed 27/n=12/d=8: initial ambiguity 128, already-paid delta
  history gives rank 1, same-depth next prediction gives rank
  4. No free new precision claim.
- Three authentic silent pulse histories R=4,5,8, first
  nonzero-clock 108,44,172, entire signed lanes and exact
  origin inverses, raw correction chronology retained.
- 121 uniform auxiliary finite cohorts direct joint counts,
  five replay cohorts. Exact conditional rank, purity and
  gcd information law. Five arithmetic word-fibre rational
  zeta enclosures, no floating proof.
- 50 small integer real/adelic branch diagrams in tests,
  nine native replay cases, exact rational power identity
  where materialized and bound-certified CRT output. 1,024
  natural prefix codes, large marks and signed finite rails,
  real Zeno endpoint counterexamples. Original-zero BBP
  force replay tested at clocks 1/8/16/64, full 128-row probe.
- Fresh 82 parent Git blob hashes matched. Compact receipt
  replay byte-identical; full replay parsed: 5,399,098 bytes,
  20 full native payloads, 3 actual silent histories, 128
  original Gamma force clocks, marked cohort and rail
  payloads. Full replay reproducible rather than committed.

Reproduce:
~~~sh
python -m unittest discover -s tests -p 'test_talisman_*.py' -q
P=research/2026-12-31/principia_decoherentiae_observatoris
PYTHONPATH=. python "$P/probe.py" > /tmp/do.json
cmp "$P/RECEIPT.json" /tmp/do.json
PYTHONPATH=. python "$P/probe.py" --full > /tmp/do-full.json
sha256sum -c "$P/SHA256SUMS"
~~~
