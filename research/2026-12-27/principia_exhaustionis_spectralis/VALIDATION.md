# Validation and provenance

Research-only child of #1160, immutable head
20432c63d52233c048c4c4156003a5c736a0f23f. Additive files only.
The local workspace is a partial source mirror, not a full git checkout.
198 local matching blob pins: 189 inherited MC pins and nine MC
packet/test blobs independently reread from this exact parent.
Three remote-only read references (FR manuscript, current frontier,
claim audit). See SOURCE_BLOBS.txt. No imported theorem or archive
rewritten. scripts/verify_provenance.py exits 1 because the local
mirror lacks provenance/IMPORT_MANIFEST.json. No full archive or
remote-CI certification.

Baseline inherited 44 recovered tests passed in MC; in this packet
both observer_foundations_probe.py and ordinal_succ_report_probe.py
exit 0. Local recovered unittest discovery passed 45 tests twice (final 56.889s).
Main exact depth-12 probe was independently repeated byte-identically.
Final focused unittest also passed. See receipt.json. No floating
point used for bounds; displayed decimals are approximate summaries
of exact rational intervals. During startup the initial module name
exhaustion.py conflicted with the earlier native exhaustion module;
renamed uniquely to spectral_exhaustion.py, preserving the imported
carrier unchanged.

## Main exact receipt
- 12,430 marked child arcs compared to native global safe-interval
  reconstruction through depth 12. Parent/child source/endpoint
  marks retain word, P,H,C,B,D, rebase and count; no silent clipping.
- 816 anchor deaths with actual chronological receipt: 810 descents,
  six strict carry improvements at depth 12 (including 2815, gap
  6 in source units, five others gap 2). Full replays for the six
  carry witnesses. 8,844 cumulative births including the origin.
  8,028 current anchors at depth 12. No naturally finite clipped
  cells through this finite horizon; separately tested 109
  finite cells from explicit source cap restrictions.
- Finite source membership reconstructed through 4095 against
  the parent solver and literal safe_extremal; bucket is shared
  dependency, not independent witness to its maximum computation.
  Exact per-cell PGF inequalities at rational z=1/2 and 4/5,
  exact truncated PGF/tail bounds, moment lift enclosure with
  outward dyadic rounding, and length-proxy contraction for
  integer powers 2,3,5.
- Depth-12 anchor second moment approximately 0.0009889481385532122;
  off-anchor upper approximately 0.00000005988824379880132,
  tighter than exact native proxy upper 275673/2199023255552
  and unconditional uniform 1/4251528. No source cap in these
  moment intervals. Depth-12 comparison to MC full mass interval
  overlaps exactly (rational bounds).
- Separate capped birth/death Gamma lanes and their inverses,
  marked deck-rebase history with raw q and unwrapped displacement,
  exposure cap 127 at depth 6. Native Talisman raw endpoint
  comparison at admitted n+d, cheaper supplied quotient operand
  at d, shallow raw alias and out-of-aperture refusal. Six genuine
  all-one retained-anchor controls at even depths 4,6,12,20,40,64.
- Exact finite block hazard certificates through depth 12. These
  test the inequality, not existence of a globally divergent
  hazard sequence.

## Independent deep finite source aperture
The separate frontier.py run completed once through depth 66 on
the declared positive odd cap 32767. It compared exact source
sets at **every** level to incremental literal per-seed (y,V,C)
replay, with the same inherited bucket comparator. The previous
slower replay implementation was interrupted and replaced by
this incremental comparison; no incomplete run counted as passed.
There are 16,378 initial actual sources, 64 remain at depth 36,
57 at 37, 5 at 50, 2 at 51, one at 60 and 65, and zero at 66.
When the cap contains a survivor, its minimum is the global
minimum; 27 -> 703 at depth 37, 703 -> 10087 at depth 51.
10087 survives through 65 and descends to 961 at depth 66.
Record stores selected full anchor and death marks, all counts,
late source lists, and the exact global PGF and reciprocal-moment
bounds. No global minimum inferred after the cap empties beyond
the strict lower bound. This is the held-out finite source
certificate, not a claim of verifying infinitely many sources.
The main probe is byte-repeat verified; the separate longer
holdout was run to completion once with the independent incremental
comparison.

## Reproduction
```sh
python research/2026-12-27/principia_exhaustionis_spectralis/probe.py > /tmp/es.json
cmp /tmp/es.json research/2026-12-27/principia_exhaustionis_spectralis/receipt.json
python research/2026-12-27/principia_exhaustionis_spectralis/frontier.py > /tmp/es-frontier.json
cmp /tmp/es-frontier.json research/2026-12-27/principia_exhaustionis_spectralis/frontier_receipt.json
python -m unittest discover -s tests -p 'test_*.py'
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
```

ES-08 remains OPEN. The unconditional lift contraction is not
total fixed-source exhaustion. No Collatz proof or physical claim,
no main merge.
