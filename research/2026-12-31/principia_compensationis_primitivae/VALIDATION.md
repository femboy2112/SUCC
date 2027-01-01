# Validation receipt
Authenticated exact parent targeted baseline **72 PASS** (33.352s).
Five new test methods **5 PASS** (1.445s). Final available targeted
regression **77 PASS** (41.203s). Full repository/Lean/observer/
ordinal/provenance sweep and hosted CI not run in partial mirror.

- 4,096 positive odd one-arrow tests through 8191, all seven
  coercivity cases, actual full factorization and sharp witness
  233->175 (P=29); stage-only control 161 (M=5).
- 30 exact user minus-one macro tests, 14 two-rail resonance
  controls including depth 64, signed cancellation and terminal
  zero, incompatible mantissa control.
- 16 native recurrence and joint recharge test windows, exact
  parent Gamma replay / raw centered edge identity, capacity
  enclosures at three caps; 4 fresh larger holdouts over two
  caps and two spectral rulers.
- 1,024 source / finite CRT aperture checks, two lifted points
  per nonterminal, invalid joint and zero-marker controls;
  36 marked joint RZ cases, 3 actual preserved report histories.
- Finite 2048-source basin revalidated; six native sufficient
  hitting tests, incomplete-basin mutation rejects.
- Deterministic probe: 16 native histories (including 837799
  and 670617279 at 128 clocks), exact pair spectra, two Oily
  harmonic charge ledgers, five actual finite cofactor report
  alias histories, twelve moving-source resonance controls,
  five long homogeneous macros, three authentic delayed PP
  pulses R=4,5,8, 4096 independent one-arrow factorizations,
  62 full-period independent CRT censuses and 2048 exact
  terminating basin traces. Fully parsed JSON payload:
  **108,582,239 bytes**. Compact 159,709-byte replay byte-identical,
  full per-case digests and all raw data reproducibly generated.
- Sharp local factor 8 independently recovered from the
  4096-source census. All seven cases: minus exposed 1365,
  minus next exposed 171, minus shallow 512, plus exposed 1364,
  plus next exposed 342, plus shallow 341, steady 1.
- Native example x=27/32: joint cumulative recharge 88,
  observed primitive max peak 1025; sufficient primitive
  certificate succeeds earlier in that window. x=703/12
  false certificate despite independently known basin membership;
  no false inference of nonconvergence. x=99991/128 hits 1
  at clock 55. Long held-out windows without merger remain
  finite observations.
- 122 parent GitHub file blobs matched freshly. No modification
  to parent source, original Gamma/PP/RZ provenance, or other
  branches; additive packet and ledger append.

Reproduce from repository root:
~~~sh
python -m unittest discover -s tests -p 'test_talisman_*.py' -q
P=research/2026-12-31/principia_compensationis_primitivae
PYTHONPATH=. python "$P/probe.py" >/tmp/cp.json
cmp "$P/RECEIPT.json" /tmp/cp.json
PYTHONPATH=. python "$P/probe.py" --full >/tmp/cp-full.json
sha256sum -c "$P/SHA256SUMS"
~~~
Full payload reproducible rather than committed; compact packet
carries SHA-256 digests of histories and raw receipts.
