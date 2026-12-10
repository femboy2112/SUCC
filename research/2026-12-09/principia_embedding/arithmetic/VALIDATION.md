# Observer arithmetic validation

Executed from the repository root on 2026-12-09:

```sh
python research/2026-12-09/principia_embedding/arithmetic/probe.py > research/2026-12-09/principia_embedding/arithmetic/receipt.json
```

The final process exited successfully and the receipt reports **PASS**.
The final edit made the sharp angle control construct its two unit-phase
vectors explicitly with rational real/imaginary coordinates before deriving
the projected energies and overlap. The complete probe was then rerun.

## Executed scope

- Four original zero-seeded source charts: `B=32,64,127,257`, terminals
  `N=65,129,255,515`. Each terminal rational is hashed in the receipt.
- 964 original-versus-combined four-lane forcing comparisons, 964 separate
  binary modular recurrence steps, 1,928 primary recurrence steps, and 480
  exact primary/complement phase transport identities.
- 24 actual-source observer classifications, covering one and three
  operating segments and input precisions `(1,1)`, `(2,1)`, `(2,2)`.
- 48 stroboscopic segment certificates, including 23 nonzero transients
  and seven cycles longer than one input period. Every maximal realized
  state/input record is checked to be a function of the declared dominating
  transient/period label.
- Three actual-source exact projection/current cases at `B=32`. These
  compare the projection-energy difference with the squared refinement
  residual, expand the signed pairing independently, check both vanishing
  cross terms and the residual-variance identity, and retain the exact
  encoded plus unresolved decomposition through the parent current.
- The encoded-field WC identity is checked separately, including its window
  defect. Only the declared window polynomial is imported from the parent
  probe; the new source, observer, projection and current implementations
  are local to this script.

The current replay uses `H=2`, satisfying the exact support margin. It does
not claim that the asymptotically optimized `H` already fits the fixed
window or gives a nontrivial numerical estimate at these small shells.

## Controls

The sharp two-point control uses the exact unit phases
`A=(3+/-4i)/5`, `F=(12-/+5i)/13`. It gives

```text
primary projected energy a = 9/25
complement residual energy r = 25/169
selected overlap = 56/65
encoded overlap = 36/65
residual overlap = 20/65
```

Both the projection-angle inequality and its lower-deficit inversion are
attained exactly. No numerical square-root comparison is used.

The fourth-root coherent lock has selected overlap one. A trivial observer
has primary projected energy zero, whereas the fully saturated clock
counter has projected energy one. A countdown detects omission of the
transient despite its eventual period being one. The externally refreshed
one-state control records one operating segment per tick; it is not charged
as a single autonomous observer.

These are declared comparison controls. The original four-lane source and
its zero seed are unchanged. The parent and read-only donors already contain
same-forcing changed-seed controls; this packet does not relabel the altered
complement as another zero-seeded execution.

## Numerical and proof boundaries

Authentic finite projected energies and overlaps in `diagnostic` fields use
floating complex exponentials. They are descriptive finite measurements,
not interval certificates, fitted asymptotic rates or evidence that a
particular all-shell reconstruction bound holds. The source/partition/
projection/current identities and mutation controls use integers and exact
fractions or exact rational complex coordinates.

Formal rational-phase equality proves equality after Fourier evaluation;
no arbitrary nonzero formal polynomial is claimed nonzero at a selected
root. The exact negative controls are evaluated separately.

EO-02's universal estimate rests on the displayed derivation from the
inherited RV-04--06 theorem, including its eventual fixed-harmonic onset.
No explicit numerical value of that constant or onset is certified here.
The new finite-state theorem does not include hidden time input, arbitrary
fresh carrier data, or unrecorded transition-table changes.

## Final hashes

| File | SHA-256 |
| --- | --- |
| `probe.py` | `10c8015a4112f3fd991e6bc90976abe25cf7042e373c0cf85f0b94338f3d621f` |
| `receipt.json` | `1e34c20085fb288a9288fcbf618539e65140ce7c6f05b9f648bd556053e64988` |

The parent packet reports any repository-wide gates or independent replay
separately. This receipt claims no normality theorem, physical energy law,
independent referee, Lean verification, or worldwide novelty.
