# MATERIALIS CUCC — exact validation and held-out failures

Parent: 25b4b9972c2e360f2d1ba206e4a52d907f5c49e3, tree
bb487b2a26d2257bdc101a27bdba8ce7e65ce4a0. Verified local index/tree against
remote and advanced local branch without changing its contents.
Research-only additive continuation; no core/import/formal file edit.

## Executed exact arithmetic

Python 3 (3.9+ for math.lcm), standard library. Run in this folder:

    python material_probe.py > MATERIAL_RECEIPT.json

Final run successful; final JSON replay byte-identical. Probe Git blob
f4609164b25f651d33f118678e65b9ed0718ae6d and receipt
fa825b5189317f130ffcd03771765e9c43af1967. The initial slower Fraction
implementation and optimized common-integer implementation gave the same
initial receipt byte-for-byte; the final extension verifies flux moments
also by the exact rank-midpoint/unit-cell formula. No fitted parameters.
Same-session independent formulations, not a blind human review. All
assertion signs use rational arithmetic; floats in the receipt are
display only. The Gamma finite parts have outward rational intervals.
The stability signs include independent sorted-pair and integrated-flux
calculations; the nonlinear Gibbs results are paper theorems and exact
contrast bounds, not a numerically integrated physical field equation.

| Instrument | Count / scope |
|---|---|
| Literal four-pole material/tail and Schur identities | through clock 2,047, finite part cutoff 1,024 |
| Actual odd-primary graph fixture | 3 banks, 644 labelled edges (unsigned and signed treatments), 868 exact odd-primary invariance comparisons |
| Inverse-column compliance checks | 48 exact rational linear solves in addition to Schur minimizers |
| Raw and return genuine fields | 8 shell sizes each, 4,056 records in total |
| Same-prime terminal-lock controls | 16 fields, 4,056 records; all fail the coherent material stability threshold even at upper stiffness |
| Stable-sector checks | 16 literal Hessian-stable, 11 positive interior for every allowed PSD coupling, 5 negative-length failures for every allowed PSD coupling |
| Clock normalization / Gibbs ratio | 3 sizes, 9 normalization threshold comparisons, exact locked vs equally-spaced exponent ratio N² |
| Rank-cell moment cross-check | 16 selected fields and 3 independent small fixtures |

## Fixed material, genuine selected source: do not erase failures

kappa=sum n k_n for the relevant raw or return clock interval, no tuning.
All 16 genuine Hessian gaps kappa-2E are positive. The table gives minimum
length of unconstrained quadratic stationary metric at the lower material
bound; signs exact and decimal display rounded. For positive rows the
uniform lower bound verifies all admissible PSD rail couplings; for negative
rows the exact signed monotonicity upper bound proves failure even anywhere
in [K_loc,S]. Late 256,512,1024 were not used to set the material scale.

| B | raw min length | return min length | held-out? |
|---:|---:|---:|---|
| 8 | 0.554175 | 0.664059 | no |
| 16 | -0.125269 | 0.422007 | no |
| 32 | 0.571189 | 0.543157 | no |
| 64 | 0.678681 | -0.674402 | no |
| 128 | -0.104686 | 0.526486 | no |
| 256 | 0.252790 | 0.442629 | yes |
| 512 | 0.501461 | 0.256309 | yes |
| 1024 | -0.001145 | -0.029698 | yes |

Universal all-shell interior positivity for this quadratic constitutive
law is REFUTED, despite the 16 Hessian-stable observations. Eventual
positivity, and all-shell asymptotic selected stiffness/stability, remain
OPEN. Adding the logarithmic completion is an explicit model change with
the same small-strain stiffness, not a post-hoc positive status promotion.

## Finite parts / distortion

Outward rational enclosures at cutoff 1024:

- gamma_mat in [2.955005, 2.956119].
- extensive C_mat in [1.921089, 1.923044].

The digamma closed forms were checked against NIST DLMF 5.7.6/5.4.19,
with a separate mpmath 40-digit smoke comparison of signed and unsigned
finite-part expressions (not used in exact bounds).

At B=1024, for the return field (N=1021), kappa_loc~=1021.4432.
The actual selected Gibbs log contrast has certified bounds (rounded
display) 0.232428 <= log contrast <= 4.328837; the same-prime locked
return has lower bound 170.092833. These are bounds for the Gibbs
stationary metric, not solved numerical metric values. At N=128 in
the exact synthetic coincidence versus equal-grid controls with
kappa~=129.9084, log contrast is respectively 63.059830 and 0.003849.
The material compliance ratio in the 12-clock graph is about 1.456474
(unsigned), 1.594795 (signed), both below the independent exact
harmonic-degree bound (approximately 27.769066).

## Repository validation

- Provenance verification: exit 0, SOURCE_PROVENANCE_VERIFIED.
- Observer foundations and ordinal report probes: exit 0.
- Focused unittest discover patterns: total 57 passed (10 BBP circle
  pin-pair energy, 17 clock transport, 13 Gamma boundary, 8 Gamma
  kernel algebra, 9 virtual seed prior).
- The prior full checkout suite was still in progress at time of this
  receipt; no complete root-suite pass is claimed.
- Prior head 25b4b997 hosted workflows: Institute theorem contracts
  and core Lean, One Object II original source cancellation and
  zero-shift Schur, Collective observer source and certificate replay
  completed successfully; Observational SUCC validation remained
  in progress when checked. Those statuses apply ONLY to that head,
  not this new material manuscript.
- No new Lean formalization or native physical metric calculation.
  No status promotion from a finite experiment. Keep the PR draft.

Main remains unchanged. Exact proofs and model boundaries in MATERIAL.md;
the next missing edge is the authenticated clock/metric intertwiner with
subextensive logarithmic contrast and the independently specified
coherent aggregation gain, not a stronger finite sample.
