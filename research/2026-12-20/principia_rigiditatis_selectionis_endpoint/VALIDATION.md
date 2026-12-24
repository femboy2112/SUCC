# Validation — 2026-12-20

Parent 4ef94929bb9b5642d54bfe1fb2290a403d4994b3, tree
48da8f22ed26aece5f51275b775b552b21935df4.
Draft PR #977; AGENTS.md at
2c04a24744366d5659f347caeb874a3613f893c9. Additive
only. Separate donor reads are not merges:
- #949 a2b464e5a802aee5f251b83b9b9c6bd07e1f6049,
  VA manuscript blob 9924eb0b32a7e84fa38140b6ee78f64236288807.
- #954 4e0a3d0553a725521ca3ab331bd72e6bb65fd425,
  HR manuscript blob 708c012d4ef1f4758c79fb00bdb39207e6aa4489.
- #969 9d96cf308b5d20223768549c4a2272eb431f0ffe,
  OR manuscript blob a54488ae0cb8a83cfc0052d45064e66783b8c908.
- #971 and #973 checked as read-only earlier source/selection
  references (RP/MR). Their signed high-order targets remain open.

## Execution and boundaries

Reused the reconstructed exact-blob subset of previous rounds,
not a complete Git checkout. Parent SCC exact receipt targeted
baseline: 1 test in 2.285s, OK. Prior subset 242 tests OK.
These final commands actually executed:

```sh
python scripts/verify_provenance.py
python -m unittest discover -s tests -p 'test_principia_coercivitatis_carry_fractionalis.py'
PYTHONPATH=. python research/2026-12-20/principia_rigiditatis_selectionis_endpoint/probe.py
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
python -m unittest discover -s tests -p 'test_*.py'
```

- Provenance: 72 imports, 17 byte-identical archives, 55
  namespace migrations; SOURCE_PROVENANCE_VERIFIED.
- Foundations and ordinal probes exited zero, with open
  claims and proof flags unchanged.
- Direct exact rational probe PASS, new byte-identical
  receipt test in final discovery.
- Final reconstructed-subset discovery: **243 tests in
  66.637s, OK**. Full exact-head suite, hosted CI and
  independent external mathematical review still owed.
  No tests or finite computations assert selected normality.

A preliminary probe hit Python's decimal integer-string
length cap when hashing large rational histories. Switched
the longer exact hash format to hexadecimal numerator and
denominator, with decimal clock and newline; no precision
loss or truncation. All later replays passed.
No floating-point phase evaluations, external digits or
statistical fits. Pinned lag-probe rational trig enclosure
used only for displaying already authenticated phases.

## Finite checks

- 1,200 literal two-coordinate force/state transitions,
  independent four-pole and source implementations agree.
  2,400 selected binary-integrality assertions (force and
  state); complete raw history regenerated and SHA-256
  8bc5884009d9132f72b6f88660c5033d93d20ebaf379d37eea9844a9f616637a.
  First 140 clocks retain exact four-lane pure digits,
  raw winding carries, boundary corrections and cross seams
  in receipt, verified against decimal ordered source hash
  2862435555180075af7ab0759ab5fb0227e9c0bc33619c54006fbbdfee0f13b2.
  All later clock values, lane and mark data can be regenerated
  from the exact signed source and zero seed.
- 36 mixed Chebyshev slip cells in both p=1,2 channels,
  orders k=0,1,2 and shells N=48,193; 108 direct unwrapped
  identity comparisons. 35 increments inside nonstationary
  finite aperture, one derivative-crossing control explicitly
  uses trivial bound. Several small-size bounds are vacuous;
  one direct slip bound nontrivial. Exact errors to radial
  profile recorded, no empirical convergence inference.
- Six forecast banks, including N=521 non-dyadic holdouts,
  16 Gram pairs plus 16 held-out consecutive subwindows,
  36 padded window-energy cells including L=N and L=2N.
  Seven nontrivial pair bounds. Two extra finite
  derivative-certified banks [4,5] and [6,7] at N=521
  are explicitly NOT the declared polynomial asymptotic
  bank; the actual rational increments certify their
  admissible pairs directly. In contrast p=1, h=1, a=5
  vs a=0, exact squared correlation lies in
  [0.00001464,0.00001465]; bound on modulus <0.03178408.
  Full bank Gram operator upper bound <1.54342787.
  These are selected-time interval observations, not a
  test of the eventual asymptotic threshold.
- Three actual weighted fractional Coboundary comparisons
  at q=3/2 (N=13,29,61); signed pair Green kernel and
  exact finite upper transport cost. Cost is conservative
  at small N; not a numerical proof of selected decay.
- Infinite surgery theorem calibrated via four exact
  dyadic edits n=5,9,17,33 and certified residual for
  next n=65. All 32 even forces through clock 64 equal;
  24,960 odd-primary comparisons across original and
  changed four-lane state records. Nonzero binary depths
  109,333,1165,4365; target terminating seed rational
  28296951008113761/144115188075855872. At clock 64
  distance to anchor integer <3.77e-6. Explicit 1/3
  mutation rejected by odd-primary test. On [32,64),
  fixed-h squared mean ≈1, at 16^4 squared mean ≈0.18886956
  with D_2≈0.97745924, and at 16^5 squared mean ≈0.00045925.
  Finite comparison only; infinite extension is proved by
  the inductive construction, not performed computationally.
- Three rational-function competitors with protected
  prefixes 2,5,9, witness primes 7,13,23 and 24 exact
  progression force-failure checks; state mismatch verified.
  Constant dyadic nondecaying rival explicitly exercises
  the decay hypothesis. Degree-one signed measure control
  matches first even force yet differs at the next,
  calibrating the infinite progression requirement.

No external theorem beyond classical elementary Fourier
and Hilbert facts, moment determinacy by polynomial density,
and the explicit paper proofs of the prime witness and
nonstationary bound. No prime-number asymptotic required
for this round. Source and probe share provenance. The
source-identity theorem is not the unresolved real
statistical estimate. No normality, RH, Collatz or physical
carrier claim.

## Payload SHA-256 (excluding this metadata)

```
62c3be0676b40825223364e74a805dadf2322053f3f60f703ffe2b9f4548ec07  research/2026-12-20/principia_rigiditatis_selectionis_endpoint/README.md
cd0e99c93c23628493c397ae763048a08423aa4ca680badf31996a0a290a18bc  research/2026-12-20/principia_rigiditatis_selectionis_endpoint/CLAIMS.md
5f4ea832996161ceb6bdcadd1c57d0628fc5baf0632b50f3fb8b34154e19695f  research/2026-12-20/principia_rigiditatis_selectionis_endpoint/ENDPOINT_SELECTION.md
b8dd0442eee52ed4ffbbab64ea1f3d21898a09aa550aa9aa010cffef5e028f66  research/2026-12-20/principia_rigiditatis_selectionis_endpoint/probe.py
bf518d0c491bcb86b3d4d192c48b7455ae611e4b50016114327c73d7a43902d2  research/2026-12-20/principia_rigiditatis_selectionis_endpoint/RECEIPT.json
e2ac906b9956d7db27f2db5aa7aae5b7d7fae7609e0bbeb49d1599655d2b01d9  tests/test_principia_rigiditatis_selectionis_endpoint.py
```
