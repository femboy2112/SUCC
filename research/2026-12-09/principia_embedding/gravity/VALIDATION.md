# Gravity packet validation

## Executed final replay

```sh
python -u research/2026-12-09/principia_embedding/gravity/gravity_probe.py
```

The final executed script completed with **83 exact symbolic assertions**.
Its SHA-256 is

```text
2b57108e15391dc0fd2f2f5b4090315674fe223d71b9671899bca9aebde90be1
```

The output is preserved in `gravity_receipt.json`. No numerical integration,
floating sign test or finite extrapolation is used in this packet's probe.

An initial successful replay had 81 assertions. Two additional mutations
were then added: dropping the radius multiplier from the reduced matter
action, and reversing the kinetic sign in the radial concavity equation.
The current 83-assertion receipt comes from rerunning the entire changed
script; it is not a reused receipt from the earlier bytes.

## What was checked

- Curved-background off-shell Ward identities for each of the three scalar
  sectors and their combined interaction stress.
- Invariance of total stress under interaction allocation, together with
  an exact coupled energy-exchange example where sector allocations differ.
- The nonzero energy/stress residual of a frozen varying talisman, and
  rejection of separately conserving the free sectors or omitting the
  interaction energy.
- The complete three-dimensional Christoffel/Ricci contraction of
  `G=-f dt^2+f^-1 dx^2+Phi^2(dtheta+b dt)^2`, computed from its metric
  components. These calculations do not insert the reduced action's
  Ricci formulas as their implementation.
- The null contraction, time/circle isotropy equation and vanishing mixed
  Einstein equation after the constant-charge relation.
- Algebraic cancellation of arbitrary scalar potential and cosmological
  constant from the necessary radius identity.
- All nine Einstein components and all three scalar equations for three
  declared comparison models: charged vacuum, nonaffine regular-horizon
  scalar, and active three-sector positive potential.
- The Oily horizon derivatives, relative radius slope and exact radial
  budget, including the uncharged rank-two value `1/16`.
- Wrong twist sign, missing matter-radius multiplier and wrong kinetic
  sign controls all produce exact nonzero residuals.

The general proof in `THREE_SECTOR_GRAVITY.md` establishes the conditional
theorem with its quantifiers. Symbolic checks audit the tensor and variation
algebra; they are not Lean/kernel certificates or a physical source map.

## Scope and source controls

The matter action is a declared covariant model of three real embedded
sectors, not a derivation of an action from BBP digits or a physical
identification of energy with information. The lift obstruction requires a
stationary spacelike-circle ansatz, mostly-plus matter convention,
positive kinetic target metric, neutral circle-invariant radial fields,
regular positive-radius horizon and sufficiently long exterior. Removing
these hypotheses changes the question.

The source, historical claims and frozen originals were not edited. The
root worker reports repository-wide gates and publication status separately.

## Additional review sent to root

The observation manuscript's adaptive affine-fiber, rank/nullity update,
target-capacity and branch-conditional entropy derivations were read and
checked. A required application distinction was identified: its reversible
capacity bound for R alone assumes the entire final talisman state is fixed
across the comparison family. If only a source coordinate S is protected
while a talisman backreaction register P changes, the bound applies to
`(R,P)` conditioned on `(O,S)`. A reversible swap of an initial R bit into
an initially blank P gives the exact counterexample to dropping that extra
state. This review is same-model collaboration with shared provenance,
not an independent referee or an additional physical witness.
