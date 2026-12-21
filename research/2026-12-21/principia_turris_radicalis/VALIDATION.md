# Validation and publication boundary

Parent #980: 0b1773c410de4c04090c868a0b8006764a9e56e9, exact parent tree
9c782b206cbb0710b01ef4ef2f669d312a37363b. Explicit maintainer authorization
for this separate new pi-only research branch and draft PR. No merge, release,
tag, original path changes, canonical status promotion or consolidation edits.

The workspace is the carried-forward hash-checked reconstructed subset at
#980 plus its exact new paths, NOT a full git checkout (earlier clone failed
TLS). The remote commit is made from the exact remote parent tree, not from
the subset. All conclusions below concern that test subset, not the full
repository suite/hosted CI. The independent read of #960 and #963 was via
pinned GitHub files; no donor edits. TR-01 is an alternate derivation of
VC-01, not a new priority claim.

Executed from reconstructed root:

- python scripts/verify_provenance.py — rc 0, 72 verified entries (55 namespace
  migrations, 17 byte-identical research archives).
- python scripts/observer_foundations_probe.py — rc 0.
- python scripts/ordinal_succ_report_probe.py — rc 0.
- python -m unittest discover -s tests -p test_principia_turris_radicalis.py
  — 8 tests OK, 0.111s.
- PYTHONPATH=. python research/2026-12-21/principia_turris_radicalis/probe.py
  — exact replay of RECEIPT.json by cmp, rc 0.
- python -m unittest discover -s tests -p 'test_*.py' — **258 tests OK**
  in 96.388s (prior 250 + 8 new). Not full repo coverage.

## Calibrated probes

- Signed source times -128..128: literal four-pole and reduced formula agree,
  and 1,028 equality checks compare four binary depths of the exact signed
  rational history against the steady clock. Nonnegative times independently
  checked against the pinned natural BBP implementation. Eight zero-residue
  checks through 512 bits, plus new test through 1,024 bits. The analytic
  proof is the reflected primitive; finite agreement is not the proof.
- Rational reflected kernel vs direct logarithmic derivative checks at
  positive and negative rational inputs; fresh holdout grids in tests.
  Exact formal additive-character boundary check for 1,280 nonconstant
  h/16^j examples, plus holdouts incl. large divisible h and rejection of
  zero/non-primary q. Tests validate telescoping labels; the scalar
  nonvanishing factor is proved, not evaluated by floating point.
- Canonical residue lifts on 1,024 consecutive actual source labels, bits
  4,6,8,10. All 1,024 local increments valid in each row. Exact real-deck
  equalities: 0 in each. Error at most 1/16 on R/16Z: 3,7,7,9 respectively;
  at most 1/4: 21,26,35,32. These are exact rational-circle comparisons,
  not sampled real pi digit estimates or evidence of a limiting defect.
  Fresh 256-point rows at bits 4,5,7,8 and independent simple-lift checks.
- Constructed a counterfeit with eight genuine prefix ticks, 40 later
  modified ticks and 200 local state comparisons at {2,3,5,7,11};
  rational positive/decreasing forcing, errors <2^-n, dyadic target
  3622009729038561421/18446744073709551616. Held-out prefix 13 and
  bank {2,3,13,17,19}, 31 changed ticks and 155 state checks. Final
  real phases within 1/16 of zero. The infinite existence theorem in
  TR-07 is a separate weak-approximation proof, not extrapolation.
- Bounded-lag, continuous binary descent, and exact-integer lift
  refutations are analytic arguments. Finite tests are controls only.

All claims scoped to stated assumptions; proofs AI-assisted, not independently
peer reviewed. No claim that original pi digits are nonnormal or normal,
nor that a growing-depth canonical permutation has been asymptotically
disproved. The open real-deck correspondence remains the only new global
proof obligation of this architecture.
