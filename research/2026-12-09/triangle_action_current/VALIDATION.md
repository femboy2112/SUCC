# Executed validation and evidence boundary

Executed on 2026-12-09 against direct parent
`9e61c4f724dad640d4f0995f168385ee68168d43`, on the isolated research branch
`research/triangle-action-current-2026-12-09`. All changes are additive under
this packet. The original source, tests, canonical documents and archived
research remain unchanged.

## Required repository gates

| Command from repository root | Observed outcome | Preserved output |
| --- | --- | --- |
| `python scripts/verify_provenance.py` | Exit 0; 72 items, 17 byte-identical archives and 55 mechanical namespace migrations | [provenance.json](validation/provenance.json) |
| `PYTHONPATH=. python -m unittest discover -s tests -p 'test_*.py'` | Exit 0; **15,092 tests in 1235.556 seconds, OK, two skips** | [full_unittest.log](validation/full_unittest.log) |
| `python scripts/observer_foundations_probe.py` | Exit 0; completed | [observer_foundations.json](validation/observer_foundations.json) |
| `python scripts/ordinal_succ_report_probe.py` | Exit 0; completed | [ordinal_report.json](validation/ordinal_report.json) |

The full suite used the repository's documented `PYTHONPATH=.` configuration
from the outset of this run. The parent's earlier unconfigured import failure
was recovered as context, not silently treated as a mathematical failure or
as an execution performed in this packet. The complete captured suite output
contains internal fixture diagnostics; its final unittest verdict is the
15,092-test successful result above.

The original extruded-triangle tests were also run separately:
`PYTHONPATH=. python -m unittest discover -s research/2026-10-30/spacetime_triangle -p 'test_extruded_triangle.py' -v`.
All 12 passed; see [old_triangle_unittest.log](validation/old_triangle_unittest.log).
While reconstructing the command for this record, a repeat initially searched
the root `tests` directory instead of the archived triangle directory. It
found zero tests and exited 5; that unsuccessful discovery is preserved in
[triangle_wrong_discovery_path.log](validation/triangle_wrong_discovery_path.log).
The corrected explicit path was replayed successfully. Neither zero-test
discovery nor the earlier successful run substitutes for this recorded replay.
The inherited arithmetic probe at
`research/2026-12-09/principia_influence/arithmetic/probe.py` was replayed
successfully to recover the primary/current baseline. This does not
independently re-prove every upstream analytic estimate.

## New mathematical probes

### Triangle geometry

Run:

```bash
python research/2026-12-09/triangle_action_current/geometry/corner_probe.py
```

The final source was replayed by the principal investigator and passed all
32 exact symbolic assertions. They include generic Christoffel/Ricci
contraction, the rapidity primitive and its sign/factor, Einstein-tensor
identities, Fisher rank, exact source residuals and asymptotic coefficients,
and the restricted dilaton obstructions.

Three numerical bulk-integral/corner comparisons and nine source-gap holdout
configurations, each at clocks 256, 1024 and 4096, are explicitly diagnostics.
They use 80-digit arithmetic and fixed Gauss quadrature, not interval bounds.
The universal claims are supported by the written proofs. The initial nested
adaptive-quadrature attempt was stopped without a completed result; the final
method and actual receipt are documented in
[geometry/VALIDATION.md](geometry/VALIDATION.md).

Receipt: [corner_receipt.json](geometry/corner_receipt.json).
Root replay output: [geometry_replay.log](validation/geometry_replay.log).

### Circle reduction and vacuum obstruction

Run:

```bash
python research/2026-12-09/triangle_action_current/uplift/probe.py
```

All **48 exact symbolic assertions** passed. The implementation contracts
the full three-dimensional Ricci tensor for generic static fields and both
fiber signs, checks radius and Maxwell terms, fixed-charge Routhian signs,
and the Oily obstruction polynomial. It also checks every Einstein component
for a nontrivial charged vacuum positive control. Constant curvature and
flat limits are null controls; dropping the radius divergence or changing
the Maxwell sign is detected.

A separately entered derivative calculation by the geometry investigator
reproduced the obstruction polynomial and its positive-coefficient form.
This is implementation diversity within one model family, not independent
referee certification. The principal investigator's output matches the
committed [receipt.json](uplift/receipt.json) byte for byte.

### Signed window current

Run:

```bash
python research/2026-12-09/triangle_action_current/arithmetic/probe.py
```

The principal investigator replayed the final script. Its output matches
the committed [receipt.json](arithmetic/receipt.json) byte for byte. Checks
include four authentic source charts with `B=32,64,127,257`, 964 force
identities, 3,856 primary steps, 480 primary/complement transports, 21 exact
signed phase-measure current identities, and 14,985 pointwise finite-difference
and derivative-bound checks. Exact polynomial-moment and optimization checks
cover the stated finite calibration orders.

The nonvanishing coherent-lock control is evaluated in exact rational
real/imaginary coordinates. Missing or reversed doubled shifts change its
value and fail the identity. A constant complement has zero current, and
support overflow is rejected. These are controls on the instrument, not
evidence that the actual selected current vanishes.

The path investigator independently expanded the window identity and
commutator order, recomputed the optimization exponents, checked support
and stated survival ratios, and verified the dyadic-to-arbitrary-prefix
argument. The inherited conductor estimates were treated as declared inputs.
Further details: [arithmetic/VALIDATION.md](arithmetic/VALIDATION.md).

### All-order carry action

Run:

```bash
python research/2026-12-09/triangle_action_current/paths/carry_action_probe.py
```

The exact comparison uses chronological carry transfer versus occupation
multiset enumeration, not two calls to the same expansion routine. It
includes 108 generic all-flux dictionaries, 324 selected-seed evaluations,
108 neutral-sector identities, 36 authentic BBP all-flux cases, and 34
independently grouped checks of the original rational source. Neutral carry
budgets are checked on 15,731 generic and 35,415 authentic-source cases.
The old first resonances are recovered as inherited calibrations; further
cases include order `k=32` in base 16.

The boundary-deletion control gives exactly selected 16 versus neutral 4.
Terminal-phase deletion and source-sign reversal are checked after exact
prime-7 cyclotomic reduction. Floating moment defects are diagnostics, not
certified bounds. The all-order source-range inequality is proved on paper.

The arithmetic investigator checked the integer carry budget and oscillation
constant and found a stronger sharp bound from the two obligatory sign-run
exits. The path investigator incorporated its proof and attaining examples;
all 51,146 carry-budget cases pass the sharpened inequality, 27 exact
attaining/padding controls pass, and 12 exact counterexamples reject a
further one-unit improvement. The principal investigator replayed the final
augmented script; its output matches the committed receipt byte for byte.
The final receipt and detailed counts are recorded in
[paths/VALIDATION.md](paths/VALIDATION.md) and
[carry_action_receipt.json](paths/carry_action_receipt.json).

## Provenance, tooling and limits

The runtime was Python 3.12.16, SymPy 1.14.0 and mpmath 1.3.0.
[validation/MANIFEST.json](validation/MANIFEST.json) pins source and receipt
SHA-256 hashes, command outcomes, runtime versions and source commits. The
manifest hashes the final deliverable bytes except itself; it is an integrity
record, not a proof checker.

The root reviewed the manuscripts, replayed the final probes, checked local
document links and `git diff --check`, and retained exact raw outputs. Agent
reports prompted checks; they were not promoted directly to independent
evidence. All investigators used the same model family. There was no external
referee review, Lean/kernel proof or physical experiment.

Primary literature was checked for place terminology, gravitational
dimensional reduction, two-dimensional gravity, boundary joints, Wald entropy
and influence functionals. Those sources supply classical context; they do
not certify the new SUCC identities or the selected arithmetic estimates.
The source pins distinguish the direct parent from read-only side donors.

The manuscript proofs disclose statements within their explicit mathematical
models. WC-03 additionally inherits its cited primary estimates. Finite
symbolic and exact-rational executions are observed validations of their
implementations. The selected signed-current limit, a unique source-derived
gravitational action, a quantum-field identification and pi normality remain
unproved. Hosted CI is not claimed by this local validation record; its live
state is reported separately on the draft pull request.
