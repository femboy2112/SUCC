# Validation — 2026-12-31

Parent #1214 checksums all pass; ten direct source/test Git blob
hashes independently match the pinned remote parent. Same sparse
workspace, baseline 156 tests passed. Final sparse suite: 163 tests
passed, including seven new tests. Both observer probes exit 0.
Repository provenance script exits 1 because the sparse mirror has
no provenance/IMPORT_MANIFEST.json. Full repository CI and Lean are
not locally verified.

Command:
    python -m unittest discover -s tests -p 'test_*.py'
Deterministic probe:
    PYTHONHASHSEED=17 python research/2026-12-31/principia_conservationis_spectralis/probe.py --out /tmp/cs-a
    PYTHONHASHSEED=2112 python research/2026-12-31/principia_conservationis_spectralis/probe.py --out /tmp/cs-b

Both probe executions produced byte-identical canonical receipts and
all encoded carry pieces. Independent gzip/base64 roundtrip verified
raw SHA256; 1,003,578 decoded raw bytes, 213,519 gzip bytes, 5 parts.
Read the full carry (not only the compact receipt):
    cat research/2026-12-31/principia_conservationis_spectralis/carry.b64.part-* | base64 -d | gzip -dc > /tmp/cs-carry.json

Design includes 11 literal native tapes, 198 accelerated steps,
594 paid moments (198 each degrees 1,2,3), 396 exact state-and-clock
decodes and 198 clock-only controls, 10 nonmerged recharge budgets,
7 eligible distinct nonroot prefix caps, 114 completed run forecasts,
26 censored forecasts and 58 true root comparisons; 1,188 pulse
pair/aperture comparisons with 11,484 native signed shell coefficients
and absolute values. Four true silent-recharge witnesses R=1,3,5,8
retain both Gamma/PP lanes and signed corrections, entire source
word and crossing pulse; exact relative flux verified. Additional
unit checks cover degree four, independent finite odd-residue
permutation, hostile pulses and rational cap, interval and endpoint
replay, all odd initial sources 3..159 for blind same-letter run
forecast. All calculations exact rational/integer. Counts are
declared design coverage, not IID measurements. No universal
fixed-source recharge upper bound or physical heat claim.
