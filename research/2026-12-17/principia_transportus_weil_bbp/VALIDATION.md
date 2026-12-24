# Validation — WBT (2026-12-17)

Pinned parent 18f3c33bed00a7caf41f7b3f95256555fe2a020f (#937 GCF),
tree 0cd40f339080ab25f4814e8b6c438887634806e3.
No archive or imported theorem modified. No zero locations used.

## Executed

- Standard-library exact Fraction certificate, five predeclared shell
  starts 7,13,31,64,127: 118,024 checks of actual P/Q and mixed primary
  components / complement reconstruction, prime factors and conditional
  nonzero-residue permutations. Separate holdout B=47.
- 237 exact integer cyclotomic norm checks at q=2,3,5;
  101 exact rational null-primitive checks.
- Fixed zero-seeded dyadic mutation, literal prefix through 3:
  3,688 odd-component invariance checks and 58 small-phase checks
  through 80 using rational error bounds; exact signed null unchanged.
- Five new unittests passed; four parent GCF tests replayed and passed.
- Exact factorial test at B=2,3 with 6,336 and 30,240 embeddings;
  all four cells counted (null RMS aperture, transverse fixed-width primitive
  tent). For B=3 width 1/32, bias probability 967/5040 unconditionally,
  29/126 conditional. Different thresholds/widths retain both counts.
  Tiny shells are calibration only, not extrapolation.
- Separate mpmath 45-digit direct diagonal Gram matrix/determinant vs
  convergent log series, literal P, null P-Q, Y=2P-Q, locked comparator.
  Residuals <1e-36; truncated series has analytic tail bound (matrix
  values themselves not rigorous numerical intervals). Conditional means
  explicitly enumerated at B=2,3 (6,336+28+36 combinations), compared
  with exact Ramanujan factor -1/(p-1).
- Source triangulation includes institutional verification statements,
  MIT and Waterloo reports and dated human-readable outline. These
  were **read, not locally replayed**. A/B/C are not new SUCC lemmas.

Commands from root:
```sh
python research/2026-12-17/principia_transportus_weil_bbp/certificate.py
python -m unittest discover -s tests -p test_transportus_weil_bbp.py -v
python research/2026-12-17/principia_transportus_weil_bbp/factorial_probe.py
python research/2026-12-17/principia_transportus_weil_bbp/gram_probe.py
python -m unittest discover -s tests -p test_campi_gaussiani.py -v
```

Only the optional numerical probe needs mpmath. Different methods by
the same researcher are not independent blind witnesses.
Exact local parent GCF file bytes were verified remotely in #937's
publication. Current parent is the same immutable commit.
Full repository checkout unavailable in this context (earlier TLS
failure; no TLS bypass; GitHub connector used). Full provenance script,
full regression suite, observer/ordinal probes and hosted CI are
not certified. The draft is deliberately stacked; no main merge.
