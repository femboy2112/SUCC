# Validation — 2026-12-26

Hash-verified connector-backed partial parent mirror at #1090,
not a full checkout. No full suite, global provenance script
or CI claim.

- Eleven focused new tests passed (0.606 s); direct DC ten
  (0.151 s), HC nine (0.266 s), CT nine (0.087 s) passed.
  Earlier inherited tests not rerun.
- Exact augmented literal five-primary replay clocks 32..96
  (65 rows) at two extra digits per prime, independent old
  signed charge/true rational included-lane comparator, all
  carries and exact complement. Exact signed negative clock
  tests, extra modular inverse residues, full epoch
  recurrence, grid factorization. Sparse finite histogram is
  a diagnostic, NOT evidence of AA-04's asymptotic rate.
- Exact prime support for u=1,64,128,256,512; M_u bit
  lengths 4,542,1116,2181,4431. PNT-AP, not fitting samples,
  supplies the asymptotic constant six.
- True two-rail frame transport test on 24 clocks, 600 actual
  affine path checks, all P/Q null differences preserved,
  13 original births. Fixed-rational normality invariance
  is a proof, not an experiment. Exact frame birth/valuation
  classifications. 21 absolute-boundary/actual word checks.
- Same-force foreign comparisons (B,A,mode) =
  (160,32,absolute), (160,64,circle), (512,256,circle),
  all depth 19^4, with uniform turn errors respectively
  <7e-33, <7e-33, <4.24e-27. All 192,224,768 audit+shell
  rows legal, absolute 19^4 matched, respectively zero
  angular matches in each B-row shell. Last example exact
  dyadic seed exponent −1024 and first legal u=256,
  predecessor at 255 rejected. Circle-mode full unwrapped
  integer shift preserved. B=160,A=80 is a negative
  finite capacity control (uniform error bound >2600);
  no claim of certified periodic lock there.
- Source pins and all deterministic receipt checksums.

Reproduce:
```sh
python -m unittest discover -s tests -p test_principia_aperturae_ancestralis.py -v
python research/2026-12-26/principia_aperturae_ancestralis/probe.py > /tmp/aa-receipt.json
cmp /tmp/aa-receipt.json research/2026-12-26/principia_aperturae_ancestralis/receipt.json
(cd research/2026-12-26/principia_aperturae_ancestralis && sha256sum -c SHA256SUMS)
```
