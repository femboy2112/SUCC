# Validation receipt

Exact parent targeted baseline **67 PASS** (34.111s observed).
Five new test methods passed (5.703s); final available targeted
suite **72 PASS** (38.102s observed). The independently run
2048 unit-charge run / exit scan passed and was added to durable
probe; compact and full probe re-executed after that change.
Whole repository provenance, broad tests, observer/ordinal probes,
Lean, and hosted CI not available/run in this authenticated
partial mirror. Branch-only publication.

- 35 independent logs with outward rational interval and
  Decimal 80-digit comparison; log2 and negative logs tested.
  Exact atanh series tail, outward rounding, invalid-input
  mutations, four gamma brackets and unit-charge log products.
- 16 native source/window regimes, independent exact product
  of stripped heights and positive reciprocal factors,
  full signed Gamma/PP source, strict boundary, six instrument
  checks per window including stopped-tail classification.
  Actual x=3 defect 2(1-ln2) > gamma, x=1 exactly zero.
- Five fresh 48-clock holdout histories with 15 shorter
  prediction windows: rigorous interval tail, two normalized
  Abel parameters, exact exponent-2 Dirichlet tail; 20 rebase
  cuts, plus cut after observed merger. Exact affine clocks
  preserved and no new origin oracle.
- 24 native weighted RZ cases; 12 paired finite growth/vacuum
  actual alias controls, no pair-current distinction while
  harmonic charge differs; normalized charge purity undefined
  for zero mass. Four original BBP cutoffs replayed independently.
- Deterministic compact probe: 16 native windows (including
  held-out 837799 and 670617279 at 128 clocks), 5 actual
  growing/vacuum paired windows through 64 clocks, 3 genuine
  inherited delayed PP pulses R=4,5,8, 4 separate BBP
  references at 8/32/128/256, 2048 exact independent one-arrow
  checks via bit operations plus exact unit-run and exit scan.
  Maximum tested unit run 10 on that finite domain; no infinite
  survivor inferred. Compact replay byte-identical (120,311 bytes).
  Full JSON replay parsed: **72,044,315 bytes** with all actual
  native, rebase, alias/pulse, reference, and one-arrow records.
- Example x=27, 32 clocks: cumulative centered recharge 45,
  harmonic charge about 6.554761; rigorous Oily limit enclosure
  about [1.134796557,1.176788745] (rounded display only).
  x=12345 hits 1 at 14 odd steps, x=99991 at 55. No-hit finite
  windows (837799/128, 670617279/128) remain finite observations.
- 112 parent GitHub blobs matched fresh, separate #307 dossier
  read and pinned. Raw and weighted current, signs, both prime
  depths, primitive cofactors, and terminal source kept.

Reproduce from repository root:
~~~sh
python -m unittest discover -s tests -p 'test_talisman_*.py' -q
P=research/2026-12-31/principia_coercivitatis_vacui
PYTHONPATH=. python "$P/probe.py" >/tmp/cv.json
cmp "$P/RECEIPT.json" /tmp/cv.json
PYTHONPATH=. python "$P/probe.py" --full >/tmp/cv-full.json
sha256sum -c "$P/SHA256SUMS"
~~~
The full payload is reproducibly generated rather than committed;
compact receipt contains SHA-256 of full per-case payloads.
