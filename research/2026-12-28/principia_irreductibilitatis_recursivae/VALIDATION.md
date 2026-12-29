# Validation

2026-12-28; 83 exact direct-parent paths hash-verified before edits.
Partial mirror; full remote tree used for publication.

- Baseline: 91 parent focused Talisman tests PASS (11.206s).
- Final: 102 focused tests PASS (11 new, 11.890s). New tests include
  exact weighted signature, rational primitive construction with
  negative indices and higher pole orders, mutation rejection,
  block and Pascal annihilators, positional reduction, meromorphic
  pole train, balanced and unbalanced harmonic seam, rational
  null polynomial and infinite-rank control, exact native Gamma
  lift and tail transport, active and inactive clock cases, CRT
  phase and dual count, aligned unit weights, exact selected
  Fourier calibration (uniform, constant, alternating), MT
  completion seam, and forced interior mutation rejection.
- Fresh holdouts: five Pascal filtered pole trains, five block cuts
  (2,4,6,9,13), 15 rational primitive recoveries (higher orders,
  negative indices), five harmonic cuts including a filtered and
  unbalanced comparison, exact rational control 48 clocks,
  and three finite root-energy calibrations.
- Three fresh scales X=1648,2448,3456 with N=576,855,1191,
  conservative banks 11,21,26 and minimum-order selected port
  (1657,23),(2857,51),(3761,47). Four histories each: literal,
  wrong-entry, primary-seam, completion-seam. Newton/MT exact
  integer and word agreement, literal origin zero, other origins
  nonzero and later errors zero. A deliberately forced completion
  seam has one changed word at each scale; original three cases
  have none. Word depth 2 is OFF prescribed depth 1; raw selected
  Fourier K=8 is on the prescribed finite aperture M=16.
- Four native filters per history (identity, Pascal lags 1/3/7,
  selected prime return, return with lag 1). All 48 exact
  primary period counts have collision probability 1/number of
  eligible starts; each return filter kills the selected prime
  while remaining bank separates the paid starts. Every root
  polynomial has only exponent zero in these cases, giving
  exact whole-dual equality independent of the complement.
  A unit test where the multiplier is Q tests the opposite
  inactive extreme, with collision bound 1. No finite selector
  replaces the asymptotic full-bank hypothesis.
- Certified Fourier finite holdout: prescribed eight-mode literal
  band energies at the three scales lie respectively in
  [0.013818,0.016998], [0.007959,0.010358], [0.005779,0.008002]
  (outward-rounded here; receipt contains exact rational bounds,
  and these rounded endpoints are not the certificate).
  Corresponding dual averages are exactly 8/576,8/855,8/1191,
  and each is inside its literal selected interval. Wrong-entry
  energies are in [1.171372,1.196663], [1.118222,1.143060],
  [1.065928,1.089620] even though the dual averages are
  IDENTICAL. This demonstrates a finite discriminating difference
  in the entry/complement coupling, NOT asymptotic control of
  authentic selected bands or proof of a persistent wrong-entry
  counterexample. Both primary and completion-seam controls and
  original signed marks retained separately.
- Compact probe builds and hashes complete raw marks; --full
  serialization branch not separately run. No full repository,
  foundations, provenance/ordinal suite, Lean or CI run.

From repository root:
```sh
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_*.py' -q
PYTHONPATH=. python research/2026-12-28/principia_irreductibilitatis_recursivae/probe.py > /tmp/ir_receipt.json
cmp /tmp/ir_receipt.json research/2026-12-28/principia_irreductibilitatis_recursivae/RECEIPT.json
PYTHONPATH=. python research/2026-12-28/principia_irreductibilitatis_recursivae/probe.py --full > /tmp/ir_marks.json
sha256sum -c research/2026-12-28/principia_irreductibilitatis_recursivae/SHA256SUMS
```

Final compact receipt replay byte-for-byte identical.
