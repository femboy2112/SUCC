# Validation receipt

Parent targeted baseline: **32 PASS** (13.123 seconds observed).
Targeted final suite: **39 PASS** (32 inherited + 7 new methods,
17.785 seconds observed). Exact partial mirror, not full CI.

- Independent odd radix count matrices at b=3,5,7,9,15;
  nonproduct b=16 and even cyclic affine rank control.
- All 30 scalar and 30 interleaved bipartitions across levels
  1–4: derive exact Schmidt populations from direct support
  rectangles, compare all weights to closed carry formula.
  Scalar cut path census independently matches four-state Markov
  propagation. HR singleton last-layer purity matches.
- Long-range symbolic factors at 200 scalar digits and 32
  ramified layers, no exponential enumeration needed; exact
  CMI upper log argument for a 30-digit separator.
- 56 direct cyclotomic reduced purities for exterior phase prefixes
  over ell=1–4, c=0,1,-1,3; 48 repeated in compact replay
  (ell=2–4). Gauge-free phase-zero agrees with carry spectra.
  Balanced ell=4 unit phase gives rank 81, purity 1/81;
  rank 16 phase-free. Both phase signs share spectra.
- Complete successive native character birth labels through ell=5:
  363 labels, exact inverse, phase composition and parent pad
  consistency. Old two-stage section differs on 342 labels
  (sum of 0,6,24,78,234) with all raw coordinates retained.
- Native selected forward RZ pairs m=6,7,9: 48,336,2912
  (3296 total) with full source cuts, raw signed determinants,
  source words and carry paths. First coordinate collapsed in
  every pair; four occupied carry sectors, charge >=4. Do not
  conflate this count with full RZ-R selected spectral charge.
- Actual PP sources 1,3,27,703,10087, 182 live edges at cap 96;
  complete marked four-sector carry current with separate merger
  and split counts; source and signed correction retained.
- Receipt replay byte-identical. Full mode (levels 1–3, epoch 5)
  parsed, 26,858,737 bytes, 39 character labels, 24 native marked
  BBP pairs plus complete phase prefix and PP payloads.

Reproduce from branch root:
~~~sh
python -m unittest discover -s tests -p 'test_talisman_*.py' -q
P=research/2026-12-31/principia_fluxus_cohaerentis
PYTHONPATH=. python "$P/probe.py" > /tmp/fluxus.json
cmp "$P/RECEIPT.json" /tmp/fluxus.json
PYTHONPATH=. python "$P/probe.py" --levels 1 2 3 --epochs 5 --full > /tmp/fluxus-full.json
sha256sum -c "$P/SHA256SUMS"
~~~
No full provenance script, repo-wide test run, observer/ordinal
probe, hosted CI, Lean or physical quantum experiment certified.
