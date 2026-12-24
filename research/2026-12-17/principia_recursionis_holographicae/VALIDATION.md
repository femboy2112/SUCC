# Validation — HR

Base: WC head 6c9df9b3707bc80ef280e36d0d517ff8c6f653cc.
Only this additive packet is changed.

## Reproduction

Run from this directory:

    python -m unittest -v test_recursionis_holographicae
    python probe.py > /tmp/hr-replay.json
    cmp receipt.json /tmp/hr-replay.json

All ten new tests passed; the full receipt replay was byte-identical.
The receipt uses exact integer/rational arithmetic, not floating-point
fits: Gram and weighted prefix-sum identities, floor/ceiling in parts
per billion, and exact decade ceilings. In particular, the squared
difference between two radical norms is certified using rational
comparisons rather than floating-point subtraction. The two-endpoint
detail bound, equal-child Pythagorean budget, reference word half
energy and conditional defect, and the actual late-birth average
have direct finite checks. The digit-sensitivity check is supplementary
to the analytic universal bound.

The inherited parent checks also passed: six registry tests and
WC (10), DO (11), HI (10), AR (10),
VA (10), PL (7), PA (9). This is 67 parent packet tests plus
six registry tests plus ten new tests = 83 tests.
The parent provenance/foundation checks, including
ordinal_succ_report_probe, completed successfully. No new
full-root discovery was run for this additive packet.

## Selected and hostile controls

At B=16,32,64,128,256 the receipt compares the literal
zero-seeded four-pole history against the inherited common-null
shadow with the same later force and virtual tail. Both satisfy
the deterministic recursive norm inequalities. The root energy
and recursive mixed defect are reported separately: the defect
can be negative, zero, or positive. For example at B=256:

- literal folded action floor: 1,871,477 ppb;
- hostile folded action floor: 382,205,366 ppb;
- literal root energy floor: 7,539,763 ppb;
- hostile root energy floor: 524,362,978 ppb;
- literal mixed defect floor: +2,643,458 ppb;
- literal and hostile fine residual action upper bounds at
  level 4: 38,725 ppb and 41,843 ppb respectively.

Thus small detail residual is not a proof of small coarse action.
Literal radial inherited energies have respective upper
decades -3, -5, -7, -10, -12 for depths 0 through 4.
These are finite diagnostics; the universal estimates follow
from the proofs, not the empirical sequence.

At B=256 the last common prime p=1021 is born at clock 511,
affects two folded observations, and the difference from its
complete label average at the literal mark is at most 1,033 ppb,
against the rigorous causal exposure ceiling 732,422 ppb.
This tests a genuine first-birth common mark, not an isolated
late P-only mark. The aggregate bound for arbitrary late sets
is analytic.

The isolated-word TV ceiling is 10^-95 at B=256; the inherited
finite polynomial envelope certifies selected low-order mixed
defect through degree 19 below 10^-6. Both are reference/projected
estimates, not certified suppression of the complete selected
defect.

## Scope

No full selected root or primitive contraction, pi normality,
physical Hawking law, or ER=EPR theorem is claimed. The hostile
control is a falsifier of the implication from the local
recursion/reservoir laws alone; it is not a second BBP source.
The earlier authentic odd-force passport is the unresolved
source-sensitive discriminator.
