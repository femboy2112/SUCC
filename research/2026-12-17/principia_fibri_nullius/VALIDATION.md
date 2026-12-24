# Validation — HNR, 2026-12-17

Parent WBT #938, 68574a105504d3f2fe635bc6969c23e9fa22c3ec,
tree c2b16ede37cb75dca6efbcfe54c4312c9cfbb20c.

## Executed

Standard-library exact rational code:
- 133 integer shells (1..128, 137,211,257,511,1024), all attain
  the complete odd conductor. 25,615 explicit maximal-prime-power
  interval witnesses, including 89 initial-clock endpoint cases.
  Exact endpoint debt K_B tested on all B≥4, with prime product formula.
- Every prefix through 2,047, and 1,946 individual prime-power births,
  checked by two independent rational source representations (raw signed
  taps vs CC-03 regrouped P/Q). 1,439 distinct birth clocks.
- Small B=1,2,3 exact denominators and endpoint K values 105,13,23.
  Literal instantaneous cancellation at n=20, missing 13, with
  concrete nontrivial Galois alias separated by clock 18.
- 24 noisy, quantized shell reconstruction cases on independently
  chosen genuine unit addresses (including all three small B, endpoint
  exceptions); five sparse-prefix decodes through N=512 and separate
  quantized holdouts B=47,99,N=191 in the test suite. Exact nearest-grid
  logic and generalized CRT; no floating-point decoding.
- 15 erasure patterns, 42 exact gap samples. Actual A_2 tower
  (17,280 units) fiber cardinalities, projector ranks, orthogonal
  debt; A_1=48-unit full pair-entry commutant support checks across
  four divisor resolutions. These finite checks calibrate the analytic
  general rank/algebra theorem, not universal selected phase claims.
- Five new unittests passed. Five parent WBT and four GCF tests passed
  on isolated replay; exact source bytes verified against immutable
  commits in their publication receipts.
- Archive dossiers explicitly fetched from parent commit via connector
  (blob provenance in ARCHIVE_UPGRADE.md). Existing archived results
  unchanged. No new external RH theorem relied on; asymptotic bit
  bounds use the classical PNT as in CC-03/LC-04.

Commands from root:
```sh
python research/2026-12-17/principia_fibri_nullius/certificate.py
python -m unittest discover -s tests -p test_fibri_nullius.py -v
python -m unittest discover -s tests -p test_transportus_weil_bbp.py -v
python -m unittest discover -s tests -p test_campi_gaussiani.py -v
```

All executed tests use only the standard library; receipt numerical
fields are integers or exact rational strings. Exact small cases and
finite controls are not a substitute for the universal case partition
proof. Distinct derivations and implementations by the same researcher
do not constitute independent blind witnesses.

## Limits

Full repository checkout unavailable in this execution context
(earlier direct clone TLS failure, connector read/write used; no
TLS bypass). Required complete provenance, all root regressions,
observer foundations, ordinal report probes and hosted CI not
certified here. Only additive packet, one new test and ledger
append. Draft stacked on prior work, no merge. Source identification
and finite arithmetic algebra completion do not solve statistical
equidistribution, universal Collatz or RH-by-SUCC.
