# Validation — 2026-12-29

- Hash-verified direct parent subset: 55 parent blobs and two exact
  donor manuscripts. Baseline 122 focused Talisman tests PASS
  (19.125s). Final 135 focused tests PASS (27.428s), 13 new tests
  PASS (0.554s). An intermediate 134-test run also PASS.
- New tests exercise direct repeated beta-division vs coset
  equality, three children, negative lifts, affine transport
  plus conductor scale shift, independent generator descent,
  exact occupancy saturation on the constrained sublattice,
  exact Q(omega) Fourier inversion and unequal occupancy, direct
  whole-dual rank equality and collision bound over a three-point
  chart, sparse chronological polynomial reconstruction, complete
  cross-shell signed-product orthogonality, weighted affine weak
  gate and exact large integer schedule inequalities, native
  literal/lock and mutation rejection. No fitted asymptotic claim.
- Fresh compact probe independently repeats 675 signed cover
  checks at depth 0..8 and 71 rational ternary DFT checks.
  Initial probe failed before receipt due to a local variable
  named all shadowing the builtin; renamed cases, no claim or
  bound changed. Complete new receipt successfully generated.
- Fresh native scales X=1328,1856,2464, overlap 473,649,855,
  B=N=208,288,382; L=11,12,14, v3(D)=7,8,8. K=4 and depth-two
  completed words are off prescribed K=8/M=16 and depth-one.
  Four tapes per scale, literal and wrong-entry each slow and
  alias-safe age, primary and completion seam slow age: 18
  regimes. All full signed Gamma pairs and HA cut lane reports
  checked; RC/MT completed words and integer carry identical;
  origin impulse zero only for literal, all other interior
  origin impulses zero. In all regimes pure character descent
  fails at every tested depth (the divisibility proof covers
  arbitrary depth); complete mixed terminal phase descends.
- Literal slow-age actual four-harmonic energy outward bounds:
  [0.0126,0.0175], [0.0094,0.0137], [0.0057,0.0087].
  Same-force wrong-entry lock [3.9687,4] on all three scales and
  both ages. Not a single alternate rational seed across scales.
  Literal slow block-constant origin energy intervals:
  [0.2474,0.3730], [0.2310,0.3566], [0.1916,0.3172].
  Corresponding weighted slope upper <=4.16e-6,1.68e-4,4.43e-5;
  second derivative residual <=2.13e-7,8.36e-6,1.45e-6.
  Literal certified affine upper <=1.1190,1.0701,0.9516;
  substantially coarser than actual estimates. Alias-safe age
  analytic affine bound can be trivial; no uniform finite decay
  asserted from asymptotic formula. No asymptotic conclusion
  from these different banks and ages.
- Pure label occupancy is unequal; at depth 14,16,16 literal
  occupation counts 165,222,316 rather than the respective
  cap 2187,6561,6561. In these finite tapes the block-polynomial
  pure filtration already reaches rank N before the mixed
  terminal step, so that step adds rank zero. This is a finite
  sampled-report interpolation fact, NOT ambient character
  descent, independent Haar mixing, or a proof of blindness.
  Every primary label is distinct, and trace rank increments
  add exactly N. Report signed shell overlaps and both errors.
- Compact receipt replay byte-for-byte identical; full exact rational bounds and typed raw
  mark digests. Full raw mode available but not separately
  executed. Partial mirror: full test suite, provenance/archive,
  observer foundation and ordinal scripts, Lean and CI not
  exercised. No main merge, no OT-08 promotion.

From repository root:

```sh
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_*.py' -q
PYTHONPATH=. python research/2026-12-29/principia_fluxus_solenoidalis/probe.py > /tmp/fs_receipt.json
cmp /tmp/fs_receipt.json research/2026-12-29/principia_fluxus_solenoidalis/RECEIPT.json
PYTHONPATH=. python research/2026-12-29/principia_fluxus_solenoidalis/probe.py --full >/tmp/fs_full.json
sha256sum -c research/2026-12-29/principia_fluxus_solenoidalis/SHA256SUMS
```
