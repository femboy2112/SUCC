# Validation — EI

Parent DU head ca829213c9afe20fe9d21ad8ad04ffe116a2a3a8.
Additive packet only; no core/archive/old test changes.

## Replay

From this directory:

    python -m unittest -v test_einsteini_causalis
    python probe.py > /tmp/ei-replay.json
    cmp receipt.json /tmp/ei-replay.json

13 new tests passed. Full receipt replay was byte-identical.
All receipt calculations are exact integers or fractions.
No floating evidence is used for a sign, unique count,
lattice error, gap or decoded coefficient.

The literal window derives from DU's certified, quantized
virtual transcript, not known literal numerators passed
to the forward decoder. The forward decoder receives just
four same-clock fine kernel entries and six inter-clock
ones. Circle-distance tomography is exercised on 5^4
finite arrays including seams and near-seam noisy controls.
The error proof is uniform and analytic; the tests also
exercise all 2^10 vertices of the allowed readout-error
cube on a changed native source and three seam patterns.
Invalid distance data and invalid error budgets are rejected.

The analytic coefficient solve is tested on multiple
alternative integer preparations, including edge points
of the admitted coefficient family. Independent four-pole
form checks hold-out forces. Seed and earlier-mark changes
are tested on a clean late window; their same recovered
metric does NOT assert identical prior history. Tests of
H at selected clocks supplement the elementary all-n
proof. The sample-coordinate metric and its variation at
rational t are exact rational expressions; two algebraic
derivative paths agree. Gamma-jet proof is in the text,
not an asymptotic fit. No numerical/noisy metric inversion
is claimed.

## Receipt and aggregate certificate

Eight forward windows (three literal DU roundtrips, three
alternative-polynomial windows, a moving-seed control and
an early-mark control) reconstruct all coefficients, signs
and forces. Each window also checks 17 subsequent force
clocks against the source reference, and hostile readout
perturbations at the certified error bound. For literal,
D_postGamma=7/16 and C(t=3/4)=397629/2446096; for the
alternative a=(3,1,1), D_postGamma=77/180. The exact
post-Gamma clock coefficient contrast is -7/180.

Aggregate lookup: coefficient triples are all nonnegative
integer triples with total in [1,32]. At window n=32,
seed zero and no edits, 6544 records and 6544 distinct
scalar root energies; zero collisions. Enumeration uses
linearly combined unwrapped basis states, exact floor
and integer Gram sums, not rounded hashes. Sort exact
root energies to check global minimum gap as recorded
in receipt; the literal gap and nearest-pair labels are
also recorded. Separate direct rational kernels and
independently sewn literal/alternative paths cross-check
the fast path on the small subfamily sum<=4. This is a
finite exhaustive certificate at the fixed anchor/window,
not an analytic theorem for unrestricted aggregate data.

General-source countermodel: a monic orthogonal polynomial
with exact rational coefficients preserves the first five
forces and the virtual mass but changes the sixth-order
virtual moment by the displayed nonzero rational gap.
Strict positivity is certified via the coefficient l1
bound. Aggregate Gram relaxation collision, continuous
floor-invisible response and reflection/sign controls
likewise tested. None is alleged to be another authentic
literal BBP history.

## Broader regression

The focused parent/registry set (95 including DU) plus
13 EI tests and one prior import-path regression test passed:
109 focused tests. Ran with repository root on PYTHONPATH;
the previously identified subprocess test passes here.
Provenance, observer and ordinal foundation probes completed.
Full root discovery with corrected PYTHONPATH was attempted
but interrupted before completion after focused validation;
no full-suite or remote CI pass claimed.

## Boundary

The calibrated native geometric reconstruction closes in
the mathematical information-geometric sense. The fine real
readouts admit a polynomial precision bound; the aggregate
certificate is finite and tied to the specified source
family/window/seed. No inference of a physical stress tensor
from mere Gram positivity, no physical Einstein equation,
no selected macroscopic cancellation or pi-normality proof.
