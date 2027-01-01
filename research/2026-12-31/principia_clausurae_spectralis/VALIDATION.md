# Validation and replay

Sparse authenticated executable subset, not full repository CI.
Original import dependency omissions in initial local mirror were
repaired by retrieving pinned relative imports. 73 inherited local
unittest tests passed; 10 new focused tests pass (combined 83).
Both repository observer probes exit 0. verify_provenance.py fails
locally on missing provenance/IMPORT_MANIFEST.json; full frozen
archive and Lean/CI verification not certified.

Primary exact receipt:
- 7 fixed windows, 112 original pole marks, 93 witnessed poles,
  3 fully witnessed windows. All incomplete windows retained.
- 42 insertion cases: 14 exterior reference matches, 26 of 28
  interior cases excluded exactly. The remaining two are genuine
  aliases at the first original force, in an unwitnessed window.
  They are not failures of the complete-witness theorem.
- 7 deliberately paid rational repairs; 28 fixed-mode probes;
  21 native tail compensation checks; 4 original-zero Talisman
  slices with ordered quotient carries and raw/completed horizon atlases.
- 240 gap census cases at fixed starting ranges, 157 fully
  witnessed. These are finite observations, not proof of density.
- 128 distinct force-phase marks, 9 weighted-measure controls.
- 1,188,540 canonical raw bytes, gzip 160,250 bytes; full warnings,
  marked J*0/Gamma, decompositions, insertions, inverse/repair and
  signed/absolute horizon lanes stored across four base64 parts.
- Hash-seed 43 and 71 reproducibility matches the receipt exactly.
  Same-code replay is not a second independent derivation.

From repository root:

```sh
D=research/2026-12-31/principia_clausurae_spectralis
sha256sum -c "$D/SHA256SUMS"
python -m unittest discover -s tests -p 'test_spectral_closure.py'
PYTHONHASHSEED=43 python "$D/probe.py" --out /tmp/cl-replay
diff "$D/RECEIPT.json" /tmp/cl-replay/RECEIPT.json
cat "$D"/carry.b64.part-* | base64 -d | gzip -dc > /tmp/cl-carry.json
sha256sum /tmp/cl-carry.json
```

The final digest must equal RECEIPT.json:raw_sha256.
