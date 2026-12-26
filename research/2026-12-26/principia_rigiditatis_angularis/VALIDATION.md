# Validation — 2026-12-26
Connector-backed partial mirror at exact parent #1091; no full checkout.
Focused new tests: 9 passed; inherited AA 11, DC 10, HC 9, CC 16 passed
(55 total). No full provenance/global suite/CI claim.
- Exact signed rational frames d=7,23,29, both signs, 48 clocks each,
  matched absolute 19², complete tail intervals and pair aperture checks;
  insufficient depth, unmatched seed and dyadic-only controls rejected.
- 48 actual selected rows, 1 extra carry digit per prime, M=2, lag=2,
  explicit raw signed ledger; these are small finite controls, not
  AA's asymptotic growing precision regime. Deterministic receipt
  includes hash of raw ledger; emit all source and carry records with
  --ledger. No ambiguity removed; unresolved enclosure raises.
- Exact full factorial grid controls M=2,3,4, a=0,1/3,1;
  independent binary Fourier contrast, nonzero mutation.
- Bernoulli primitive energy vs negative value expression at orders
  1..8, separate complex Fourier check on all odd h≤63 (diagnostic),
  mass-preserving source mutation; exact finite reference grid checks.
- Independent rational orbit transport and rounding test (complex
  evaluation diagnostic; analytic proof supplies the bound).

Reproduce from repository root:
```sh
python -m unittest discover -s tests -p test_principia_rigiditatis_angularis.py -v
for p in aperturae_ancestralis defectus_chronologici horologiorum_coniugatorum cohaerentiae_cyclotomicae; do
  python -m unittest discover -s tests -p "test_principia_${p}.py" -v
done
python research/2026-12-26/principia_rigiditatis_angularis/probe.py
python research/2026-12-26/principia_rigiditatis_angularis/probe.py --ledger
```
