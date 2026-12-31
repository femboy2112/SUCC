# Validation — 2026-12-31

Exact sparse Git-object mirror, not full clone. Direct parent branch
compared identical to 9f02d4de; inherited ID SHA256SUMS and 97 source pins
independently checked (ledger separately checked against member ancestry).
All 31 donor changes independently Git-hashed at exact #1208 head;
all three prior donor packet SHA256SUMS exit 0. All 584 old ledger lines
remain in order. No overwritten conflicting change.

- Original ID-era sparse suite: 120 previously passing. With DO test
  imported: 126 passed locally. With BD tests: 132 passed locally.
- Complete integrated sparse suite, including donor HG/DP tests:
  python -m unittest discover -s tests -p 'test_*.py' — 143 passed,
  38.739 seconds. Six new BD test methods cover direct enumeration,
  independent actual native lag_one, silent word/anchor, swapped
  sign/parity, zero slope, inconsistent/negative exact report, modular
  rank via enumeration, native DO side constraints, rebases, partial
  word union, full rank, and finite aperture failure. Some tests share
  native code; direct arithmetic enumeration is a separate comparator,
  not a claim of independent implementations of all native code.
- python scripts/observer_foundations_probe.py — exit 0.
- python scripts/ordinal_succ_report_probe.py — exit 0.
- python scripts/verify_provenance.py — locally blocked (missing
  provenance/IMPORT_MANIFEST.json in sparse workspace). Full clone
  and full CI are required before merging. Do not infer archive defect.
- python research/2026-12-31/principia_decodificationis_bipolaris/probe.py
  --out /tmp/bd-replay with PYTHONHASHSEED=123 reproduced exact compact
  receipt and byte-identical compressed stream, then independent
  concatenation/decompression reproduced raw SHA-256.
- 36 distinct words (cube 1..3 plus all length-three K=7); all 1296
  ordered pairs, 104 compatible (36 diagonal, 2 distinct same K, 66
  distinct unequal K), 1192 rejected. 312 complete realized
  translations (h=0,11,73) with native PP edge/clock and J*0 journals;
  explicit 225 candidate pairs from depth 0 K=7 on each side, 17
  compatible. 72 selected four-clock source holdouts (odd seeds
  10001..10143, not IID); 16 exact next-letter ambiguity witnesses.
  No fitting precision, all predictions made from specified paid
  report before validating against source. Data coverage finite.
- Raw canonical JSON 6,051,947 bytes, gzip 408,605 bytes. To decode:
  cat research/2026-12-31/principia_decodificationis_bipolaris/carry.json.gz.part-* | gzip -dc > /tmp/bd-carry.json
  (ascending numbered chunks; no data omitted). Raw SHA-256
  30fd6395c1d4b62f08c68d98ce1219c8f24a8069d56436c72af721913e6f8f9a.
  SHA256SUMS verifies transported new files and exact native code/tests.

Blockers: general unequal LENGTH pairs not implemented (equal lengths,
unequal total valuation clocks are covered), exact report existence does
not prove lawful availability or bounded cost, full provenance/CI pending.
No fixed-source recharge, Collatz convergence, physical horizon or Nous
implementation result.
