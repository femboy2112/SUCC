# CONTACTUS CUCC — validation and exact reference/lock receipts

Parent 4ee4057631269648cc43ff6f711b167fbaf042d7, tree
c900952d9f1eb0f3140b8e0bd3b26ac1f8bd5d63, checked against the
retained local index and remote PR head. Research-only additions,
no core/import/default/Lean change.

Python 3.9+ standard library. Reproduce from this folder:

    python attractor_probe.py > /tmp/contact_parent.json
    cmp ATTRACTOR_RECEIPT.json /tmp/contact_parent.json
    python contact_probe.py > /tmp/contact.json
    cmp CONTACT_RECEIPT.json /tmp/contact.json

Parent baseline replay succeeded. Final probe successful, all
assertions use rational or integer arithmetic. Probe blob
b25d7e84f8fe0120401ec450106e8f750614d15a;
receipt blob 99604bac443c1ec003c19bd57cf8555ef72c65a3.
Decimal displays are rounded and are not proof certificates.
This is same-session verification using distinct formulations,
not independent human or Lean review.

## Finite validation

- Four signed dyadic edits, cancellation control: precision
  budget 13, union support 11, actual affected phase clocks 9.
  An odd-denominator mutation 1/3 violates odd-primary
  contact and does not expire. With an additional unit
  integer edit the return support bound is 22 and actual
  affected return clocks are 18; the edit is invisible to
  circle phase at its clock but visible to the divided
  two-step return. This calibrates OB-57's extended lifetime.
- Single-edit finite grid, four zero-prefix reveal depths
  q=0,1,2,3, choices 4096,256,16,1; 3 overlapping windows
  of 3 clocks, exact ideal covariance and square-root
  front error inequality. At the last depth the ordinary
  source is recovered exactly.
- Three adjacent active blocks of one digit each,
  exhaustive 4096 independent choices: all diagonal
  primitive pair means equal 85/512, all off-diagonals
  zero. An overlap of one clock between length-two windows
  gives covariance 85/2048 and variance 85/1024, exact.
- Six distributed locks, exact rational raw primitive
  stress across every length-B window of depth B,
  at B=16,32,64,97,128,257. Every root/prefix, positive
  monotone tap condition, individual polynomial height,
  nominal work, dyadic difference support, phase-distance
  bound, and transfer estimate checked; explicit extraction
  of ten odd-prime lanes throughout the B=16 fixture.
  The high-stress limit and reference expectation are
  analytical, not inferred from the numerical table.
- Exact identity of weighted cofactor stress with the
  independent direct Green tower at B=8,16,31,67. Rebuild
  H_n,k_n,c_n, check integer transport and affine pair
  expansion, nodal kernel for every weighted unordered
  pair (reversed orientation accounted for), sum of
  weights B³, exact scalar tent comparison and raw/cofactor
  error. No rounded pi digits used.
- Separately checked that all 1024 literal taps and clock
  values have odd reduced denominator, and 20 nonzero
  dyadic mutations at clocks 2,17,97,257,1024 lose that
  contact. OB-56's general 2-integrality/odd-primary
  statement is proved algebraically.

## Rooted polynomial-height control

Reference expectation at depth B is exactly 85/512. The
distributed lock is not a sample from the reference;
it is a deterministic greedy, shell-adaptive member,
using actual rational U at each front to choose the
edit. True source phase stress is observed, not bounded
by the reference mean.

| B | literal raw S | distributed lock S | edit slots | max tap denominator bits | nominal work |
|---:|---:|---:|---:|---:|---:|
| 16 | 0.282172 | 2.656148 | 16 | 58 | 1.73016e-12 |
| 32 | 0.099681 | 5.312251 | 32 | 67 | 1.85190e-14 |
| 64 | 0.176165 | 10.602074 | 43 | 79 | 1.19212e-16 |
| 97 | 0.210723 | 16.103496 | 65 | 82 | 1.77627e-16 |
| 128 | 0.177315 | 21.249930 | 85 | 84 | 1.53118e-16 |
| 257 | 0.193018 | 42.666010 | 129 | 96 | 1.08106e-18 |

For B=257, K=8,L=4, total digit slots=516, nonzero
edit lifetimes total 1540 radix stages, all 513 clocks
in the tower cone affected; lock stress per band
0.1660156015 compared to the analytic maximal
primitive norm 85/512=0.166015625. In contrast the
single-tap OB-48 fixture at B=97 needed a modified
tap of 1,010-bit denominator. Here the analogous
B=97 distributed family uses 65 smaller edits with
max denominator bit length 82. This refutes a class
of soft-action arguments even when individual tap
height is required to be polynomial; it does not
refute the exact pole source or its unknown normality.

## Actual cofactor phase representation

| B | raw S | cofactor S | weighted A_1 total | certified cofactor error |
|---:|---:|---:|---:|---:|
| 8 | 0.1507640242 | 0.1507639857 | 17.454024 | 3.7740e-4 |
| 16 | 0.2821719261 | 0.2821719261 | 18.828178 | 7.5344e-12 |
| 31 | 0.0960739976 | 0.0960739976 | 12.467354 | 3.5660e-24 |
| 67 | 0.2111537414 | 0.2111537414 | 15.975993 | 1.0418e-53 |

The identity maps actual native carries to the Green
phase reservoir; it supplies neither a far-mask
cancellation theorem nor an asymptotic bound on the
weighted tent total. This is a kinematic bridge to
TARGET PS, with explicit overlap averaging and
normality-equivalence firewall.

## Repository gates

Fresh provenance verifier SOURCE_PROVENANCE_VERIFIED,
observer foundations and ordinal report probes exit zero.
With PYTHONPATH=. all 65 focused existing tests pass
(10+17+7+11+9+11 in the prior six BBP/clock/meta-choice
patterns). Probe compiles. Earlier full shallow
checkout run had 15,162 tests, two skips and two
setup/history errors; see RESIDUI and RAMIFICATIONIS
validation. No full rerun or full green claim.
Keep draft and all headline statuses OPEN.

Final complete CONTACT_RECEIPT replay succeeded and was
byte-identical to the first final run.
