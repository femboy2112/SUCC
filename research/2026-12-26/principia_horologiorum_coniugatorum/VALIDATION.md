# Validation — 2026-12-26

Reused connector-backed, hash-verified partial parent mirror at exact
#1088; did not alter source implementations. Inherited full dependency
run receipts are in CT VALIDATION.md: 163 pass outcomes across repaired
runs, not rerun here. No global suite, provenance script or CI claim.

- Nine new focused tests passed (1.393 s) and nine direct-parent CT
  focused tests passed (0.530 s).
- All 288² and 360² field-unit ordered multiplication pairs validate
  the exact scalar, sign, and norm-square seam transfers. Enumerated
  all actual finite point counts. Exact rational binary and sequential
  additions independently agree on return, with t mod p³ = 4284,4693.
- 96 complete Talisman clocks, 41 original birth records, nested old
  5/11/13 registers plus 384 new two-rail primary marks; 21 branch
  rows at p19 preserve radicands and signs without a fake unit chart.
  Full replay hash in receipt; literal primary recurrence checked.
- Modular derivative valuation checks in four/five actual prime
  bank examples. Pure character rate established by proof, not sample.
- Native selected four/five port controls: B=32 ranks 4/5, B=64 rank5;
  actual cyclic finite Gamma convention, missing age mass retained,
  rigorous bounds on analytic tail and phase-box midpoint errors.
  Deliberately coarse clock group n mod2 and K=2, not a numerical
  convergence test. L1 discrepancy 5/8,19/16,21/32 respectively.
- Projectively consistent nonzero response 1/2 at all tested ranks,
  proper-subset null controls and exact oriented borrow/clock wrap
  tests over positive and negative lifts. Explicit failure of local
  ternary orientation outside its unaliased aperture.

Reproduce:
```sh
python -m unittest discover -s tests -p test_principia_horologiorum_coniugatorum.py -v
python research/2026-12-26/principia_horologiorum_coniugatorum/probe.py > /tmp/hc-receipt.json
cmp /tmp/hc-receipt.json research/2026-12-26/principia_horologiorum_coniugatorum/receipt.json
(cd research/2026-12-26/principia_horologiorum_coniugatorum && sha256sum -c SHA256SUMS)
```
