# Validation receipt — 2026-12-20

## Reproduction boundary

Parent: `ee8ea8862236b97328686eeda38cc9d8ae5934b9`, tree
`32d3572837628d88541a5f4f6a9ba6a1f481d912`. Research branch of
draft #977; #975, #976 and main are not edited by this packet.
Validation used a reconstructed exact-blob subset in a scratch
workspace, not a full Git checkout. The four source donor files
radial_probe.py, lag_probe.py, zero_mode_probe.py, ZERO_MODE_RECEIPT.json
were fetched at the pinned parent and checked against these Git
blob IDs, respectively:

- 603bed91211990bdfad111b54257ad240449f7a7
- dd07cc67c48f1f75478ed543bab2973ad8cb7378
- 57473c59c8717c5554c0e2a842a54f2b3cb9729d
- 01be7220b755133d53f5ffdc47bd5bef8467122d

No TLS verification bypass or network digit source.
Prior exact-blob subset baseline: 240 tests OK; TRI/CT targeted
parent replay 2 tests OK. Final commands executed from the
reconstructed repository root:

```sh
python scripts/verify_provenance.py
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
PYTHONPATH=. python research/2026-12-20/principia_rigiditatis_fractionalis_causalis/probe.py
python -m unittest discover -s tests -p 'test_*.py'
```

- Provenance: 72 imports, 17 byte-identical research archives, 55
  mechanical namespace migrations; SOURCE_PROVENANCE_VERIFIED.
- Foundations/ordinal probes exited zero, with their explicitly
  unresolved foundational and Weil-identification claims unchanged.
- Probe returned PASS; exact JSON is in RECEIPT.json.
- Reconstructed-subset discovery: **241 tests in 61.538s, OK**.
  Includes new exact byte-for-byte receipt replay. Not full-head
  suite/hosted CI, proof-assistant formalization, or independent
  external audit. Those remain owed.

## Calibration and observations

- 272 source times, 1,088 four-lane original digit/carry/boundary
  replays, 546 cross-lane checks; authentic source history SHA-256
  c792e996cef17f55ad4d318f011798b0cba4eb6a2e6ea720ce0e889c2a6ec177.
- 348 exact inverse group tree pairs; 8 signed projection folds
  including L=N and L=2N masks.
- Exact cyclotomic calculations and rational enclosing intervals;
  q=3/2, not an extrapolation in q or N. For (N,k,h) =
  (32,1,1), (64,2,1), (128,2,1), (128,2,8), fractional moments
  round to 1.73130766, 1.78082597, 2.06185474, 2.14275030.
- At N=256 the constant, alternating, balanced-run (zero mean)
  and length-16 coherent-block controls have moments about
  45.27958, 1.00359, 15.09799, 3.63336 respectively. These are
  calibration inputs, not fitted evidence of authentic asymptotics.
- Relative polynomial/true-source defects at M=1,4,16 and n=16,37,128:
  nine paired exact inequality checks; positive relative costs at
  sum order -5/2 and contrast -3/2, outside their raw domains.
  Bounds use certified positive rational/square-root intervals.
- Eight exact rational refractory/logarithmic-average upper
  certificates, four N values and both source lanes. Pair envelope
  sums use upward rational rounding at 10^-12 per term to avoid
  unnecessary denominator explosion; no finite frequency scan
  masquerading as a proof. The displacement/lane combinations
  across the four shell lengths total
  2*(15+31+63+127)=472, with zero near pairs in these finite shells.
  The proof handles nonzero near counts; these finite tests do not
  exercise near-threshold positive cases.

The actual source, derivation and finite code share provenance.
The new literal proofs and exact finite replays test different
aspects of the representation, not independent sources or
asymptotic verification. Fixed-character atom remains OPEN.

## SHA-256 of packet payload (excluding this metadata file)

```
026dae1e14862897a8c4e6f7e389437aca820c99bd031dc63f0535a08557686e  research/2026-12-20/principia_rigiditatis_fractionalis_causalis/README.md
59ec8dea23816db21333de3519e22b45a0c7eb885cb40f572611ca92c529bff1  research/2026-12-20/principia_rigiditatis_fractionalis_causalis/CLAIMS.md
cba3886377cf67df55baff1e102a659ca36c4318335f4a0647e7f9c8b9e9796b  research/2026-12-20/principia_rigiditatis_fractionalis_causalis/FRACTIONAL_CAUSAL.md
3ad0d135ab0d5e6e4ac29c4b3ac5f32c054c3fe15947df49591143cd81a3f939  research/2026-12-20/principia_rigiditatis_fractionalis_causalis/probe.py
9452cb0c7393a91e7091b88358d67df747134e26cbd4d38b3ba1ff546500a8b8  research/2026-12-20/principia_rigiditatis_fractionalis_causalis/RECEIPT.json
da4f1b2f427c3612c1c5daef243d7811b4867514ede4b641bb95f5b41b52a01b  tests/test_principia_rigiditatis_fractionalis_causalis.py
```
