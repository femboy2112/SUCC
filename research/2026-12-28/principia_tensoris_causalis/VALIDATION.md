# Validation and provenance

Pinned intake #1166 head
`345a6b023fdc09d04c2b4d6e1db69327b2312b53`.
Read repo AGENTS.md, AO-1–4, TL-01–08, source passport, and the
three preceding Talisman research packets. Prior memory packet
checksums matched, and local donor implementation/test/navigation
hashes checked against the pinned remote. This is an authenticated
partial mirror, not a full Git worktree. Direct Git TLS access
again failed certificate verification (self-signed chain);
no verification bypass. GitHub connector used for branch delivery.

Python 3.12.16. Inherited baseline 41 tests passing; final
50 local tests passing (9 new plus 41 inherited).
Exact calibrations:
- AO-2 order-one/-one past/future Gamma upper-reference and normalized
  inverse conjugacy, including force mutation;
- Talisman corrected common-time port for rational seeds, odd-lift
  domain rejection, paid dyadic localization, additive and inverse
  transport checks, nontrivial winding;
- affine chart cocycle, interval/CRT pairwise-but-not-joint
  counterexample, residue inconsistency and compatible count;
- full scaled return, four signed lanes, multi-step overflow and
  exact primary/complement phase gauge; mutated row residual;
- exact rational tent pressure vs direct rational circular
  distance, covariance congruence against recomputed second moment;
  finite illustrative Fourier truncation with a stated analytic tail;
- authentic zero transverse current; same-literal-force wrong-entry
  high pressure with zero transverse stress; one-row bank-preserving
  mutation has positive transverse stress and may hide cancelling
  intermediate residuals from a net edge;
- hot-chain counts, no artificial closing edge, shared coverage
  budget vs independent exact normalized signed-lane sum;
  quantitative charge envelope and finite reset current.

Separately the exact pinned donor module
`observational_succ/ascensio_observers.py` (blob
`015c2bc6fbae7632e07718a28c95534afbb50c6a`) was retrieved and
hash verified; for a direct independent formula check only,
the four standalone definitions _exact, _coefficients, gamma
and talisman_turn were extracted via Python AST in a temporary
scratch namespace with Fraction. New order-one and minus-one
specializations agreed on 48 donor comparisons across directions,
scales and vector fixtures; independently implemented Talisman
CRT turns agreed on 35 donor comparisons. This is not a full
donor-module import or its test suite. The new localization
is separately derived from TL-02 and tested.

The first fresh probe failed on a real type boundary: a
late odd-denominator raw entry shift divided by the elapsed
power of sixteen can have an even denominator, outside
the original odd-domain Talisman lift. Repaired with the
full-solenoid localization (TC-02), explicitly multiplying
the port address by the dyadic clearing factor, not passing
an even denominator into the original lift. All tests and
fresh probes then passed.

Fresh conservative finite good-order banks:

| X | bank | starts | prescribed M | pressure H | raw source pressure | same-force wrong-entry pressure |
|---:|---:|---:|---:|---:|---:|---:|
| 1280 | 9 | 450 | 16 | 4 | 0.497706257 | 1.779075884 |
| 5120 | 32 | 1781 | 16 | 4 | 0.483939386 | 1.780116398 |
| 9216 | 53 | 3183 | 16 | 4 | 0.499996972 | 1.783740821 |

Finite H=4 is a calibration, not the asymptotic moving
H prescription. Pressure is an exact rational sum; printed
decimal scalars are descriptive, not approximate phase
certificates. Original receipt and complete replay were byte-identical. The uniform-circle constant term is near
0.5 at these fixed M,H, so proximity of the actual
finite pressure to it is not evidence of OT-08. Original
and comparison tensors have zero transverse components;
the altered-row control has positive transverse stress.
All exact states, tensor and lag-pressure entries, origins
and four signed budget lanes are separately hashed and
replayable. The two disjoint patched windows (entry clocks
195,796) use already-paid entry conductors and positive
nonzero variation strictly less than 16^-194; the third
window is an independent holdout, NOT part of that patched
path. The infinite patched-control argument is a paper
construction, not an observed infinite execution.

No repository-wide provenance, observer/ordinal scripts,
full unittest suite, Lean or hosted CI certification was
possible in the partial mirror. No prior proof body or
archival original modified. TC-04 is a sufficient selected
pressure envelope, TC-05 a paid spectral target, TC-06 a
refutation of transverse-only or small-current sufficiency.
TC-07/OT-08 remain open. The tensor is mathematical and
has stated frame Jacobians, not physical GR.

Reproduce from full checkout:
```sh
python -m unittest discover -s tests -p 'test_talisman_tensor.py' -v
PYTHONPATH=. python research/2026-12-28/principia_tensoris_causalis/probe.py
sha256sum -c research/2026-12-28/principia_tensoris_causalis/SHA256SUMS
```
