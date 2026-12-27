# Validation — 2026-12-26

Connector-backed hash-verified partial mirror at exact #1089.
Sister #1061 head verified unchanged at its inherited pin.
No full repository suite, global provenance script or CI claim.

- Ten new tests passed (0.438 s). Nine HC direct-parent (1.440 s)
  and nine CT focused tests (0.290 s) passed. Earlier 163
  inherited pass outcomes from CT repaired runs were not rerun.
- Exact 96-clock original two-rail ledger, 41 births and
  21 19-adic branch rows. At every row full actual HC complement
  identity, NC P H/m/k/theta agreement, p-integral signed force,
  integer and angular defect recurrences, extra 19 digit, exact
  normalized formal-coordinate residues, all carry clock marks.
  Two-rail replay hash in receipt, includes parents, not a
  replacement for their original history.
- All 378 source-derived completed endpoint words (all start
  offsets for L=1..4) checked against direct exact tail-based
  digit recovery at sufficient depth. First four digits 3,2,4,3.
  Actual replay had no analytic winding seam in these rows;
  synthetic exact controls separately exercise positive seam
  arrival and raw 16 overflow/seam release while preserving
  complete phase recurrence. No claim that native seams vanish.
- Exact signed carry enumeration from −1000 to 1000, all 18
  homogeneous residue states, integer shift and next-digit controls,
  phase-only predecessor cones.
- Single same-force periodic restart control at B=96, j=12,
  k=1,2,4, all 96 absolute matches with angular matches 6,1,0;
  j=24,k=2 gives 96 and 0. Q has 772 bits; bounded analytic
  error below 1.8e-32 at these scales. Nonzero primitive
  coefficient, exact one-step predecessor rejection; every
  tested all-match comparison aperture obeys the phase bound.
  These are foreign origins, not alternate π histories.
- Finite histograms and Fourier-reference parameters are
  diagnostic only; no uniform distribution or asymptotic claim.

Reproduce:
```sh
python -m unittest discover -s tests -p test_principia_defectus_chronologici.py -v
python research/2026-12-26/principia_defectus_chronologici/probe.py > /tmp/dc-receipt.json
cmp /tmp/dc-receipt.json research/2026-12-26/principia_defectus_chronologici/receipt.json
(cd research/2026-12-26/principia_defectus_chronologici && sha256sum -c SHA256SUMS)
```
