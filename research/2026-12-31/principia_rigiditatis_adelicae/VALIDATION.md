# Validation

* Baseline: 163 inherited unittest tests passed.
* New: 7 focused tests passed, including actual Gamma concatenation,
  gcd identity, shell translation, local price, clock budget, prime
  spacing, finite deck, support floor and hostile silent controls.
* Combined local unittest discovery: 170 passed.
* observer_foundations_probe.py and ordinal_succ_report_probe.py: exit 0.
* verify_provenance.py: exit 1, missing local
  provenance/IMPORT_MANIFEST.json (sparse mirror access gap; not a
  diagnosed upstream provenance failure).
* Full CI and Lean checks not run or claimed.

Probe: 9 actual 18-step tapes, 162 transitions, 62 paid switches,
6 distinct-prefix records, 171 factorization records, 81 Gamma
windows, 45 conductor recurrence probes (63 repeat witnesses),
81 finite-deck probes (8 marked-pair witnesses), 4 hostile controls.
No fitted or sampled trajectory is a universal theorem.

Replayed with PYTHONHASHSEED=42 and 67, matching byte hashes and receipt.
The complete canonical JSON is 933542 bytes, gzip 199773 bytes,
split into five base64 parts. The archive includes native parent
objects, signed and absolute shell lanes, factor valuations,
unreduced Gamma/J*0 journals, primality audit, individual witness
windows, root and hostile cases. Source x0 varies only between
separate tapes; no rebasing within a tape.

From repository root:

```sh
D=research/2026-12-31/principia_rigiditatis_adelicae
sha256sum -c "$D/SHA256SUMS"
python -m unittest discover -s tests -p 'test_adelic_rigidity.py'
PYTHONHASHSEED=42 python "$D/probe.py" --out /tmp/ra-replay
diff "$D/RECEIPT.json" /tmp/ra-replay/RECEIPT.json
cat "$D"/carry.b64.part-* | base64 -d | gzip -dc > /tmp/ra-carry.json
sha256sum /tmp/ra-carry.json
```

The last digest must be RECEIPT.json's raw_sha256.
