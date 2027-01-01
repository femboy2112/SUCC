# Validation and exact carry restoration

- Inherited local sparse-mirror regression suite: 83 passed.
- New focused exact tests: 10 passed. Combined discovery: 93 passed.
- Parent CL SHA256SUMS: passed.
- Both repository observer probes: exit 0.
- scripts/verify_provenance.py: exit 1 because the frozen
  provenance/IMPORT_MANIFEST.json is unavailable locally.
  No full repository archive, CI, or Lean certification claimed.
- Mutation of the native source tower rejected. Duplicate target
  census mark rejected before receipt generation; corrected
  the probe's repeated endpoint, not the model.

## Actual finite source receipt

Full finite good-prime bank at X=1024, M=16, mode 3,
9 primes with rigorous order/log membership enclosures, 360
chronological clocks, 3964 unordered forward actual same-cell pairs.
Each contributes to both ordered start charges with symbolic exact
log-prime exponent counts; independent parent integer-weight charge
calculation matches the census. 3448 echo-compatible pairs,
0 polynomial cheap class outside the echo class, 516 residual.
No asymptotic claim based on these counts. Full original-zero
history and all pair carry / descendant comparisons retained.

Additional: 10 virtual-pole mark checks, 4 full virtual Gamma
windows, 30 critical echo pairs, 5 target-bank censuses, 28
cross-window overlap pairs (3 complete anchors, 13 finite heavy
reuse cases), 5 omitted-fourth controls, 12 aligned tail
compensation checks, 3 native source slices with 168 forward
pair records and both raw/completed marked shell partitions.
Short-horizon high-conductor near-zero control retained.

## Lossless archive

Canonical expanded JSON has 19,608,554 bytes. In the full-bank
record the original source tower is shared across pair rows;
rather than re-store repeated winding, denominators and word
numerators independently in each row, the archive uses a reversible
reference encoding. It omits only fields exactly reconstructed by
restore_carry.py from the stored shared lifts, marks and witnesses,
including all original raw word fields, common numerator history,
every pair's signed integer carry, both denominators,
mode LCM and paid witness conductor. No actual original mark, pair,
phase class, residual or symbolic log weight is discarded.
Independent standard-library decoder restores the canonical
expanded byte stream and checks its SHA256; even the original
unpacked pre-compression receipt gave the same expanded digest.

Packed canonical JSON 4,783,715 bytes, gzip 1,086,370 bytes,
16 consecutive base64 chunks. Fresh PYTHONHASHSEED=19 and 97 replay
match packed and expanded hashes exactly. Replay is not an
independent mathematical proof; direct algebra and independent
integer charge census supply separate constraints.

From repository root:

```sh
D=research/2026-12-31/principia_realizationis_defectus
sha256sum -c "$D/SHA256SUMS"
python -m unittest discover -s tests -p 'test_defect_realization.py'
PYTHONHASHSEED=19 python "$D/probe.py" --out /tmp/rd-replay
diff "$D/RECEIPT.json" /tmp/rd-replay/RECEIPT.json
cat "$D"/carry.b64.part-* | base64 -d > /tmp/rd-packed.gz
python "$D/restore_carry.py" /tmp/rd-packed.gz --out /tmp/rd-expanded.json --receipt "$D/RECEIPT.json"
sha256sum /tmp/rd-expanded.json
```

Expanded digest expected:
52ddb93493bb6526aaf09f32ef340d76e911d032d19c30c8f6857fe95ccfea54
