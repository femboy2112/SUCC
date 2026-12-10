# Observation interface validation

## Reproduction and observed result

From the repository root:

```sh
python research/2026-12-09/principia_embedding/observation/interface_balance_probe.py > research/2026-12-09/principia_embedding/observation/interface_balance_receipt.json
```

**Observed result: PASS**, exit code 0. The script uses Python's standard
library, exact finite-field integer arithmetic and `Fraction`; no numerical
tolerance or floating-point rank decides a claim.

Final probe SHA-256:

`4109e96ce95dcb326ab7ede92355ad6ff6327cf58f039bb777ac97d2ab498c47`

The receipt's embedded hash was compared against the final file bytes after
the run and matched. The receipt includes the parent commit, exact original
source values, all four factorial cells, a source-reaction completion matrix,
and examples with all three balance terms nonzero.

## Scope and calibrated results

| Instrument | Exact observed count | What it checks |
|---|---:|---|
| Exhaustive local subspaces, scalar readouts and all two-dimensional backreaction matrices over F_2 and F_3 | 4,694 | Current ambiguity splits into readout gain, merger and surviving image |
| Raw adaptive initial-state trajectories over F_2, F_3 and F_5 | 1,420 | Actual deterministic trajectory enumeration, separate from branch equation reconstruction |
| Feasible adaptive history fibers | 2,034 | Full initial fibers, affine current images, equal preimage multiplicities and three-way balance |
| Adaptive step balances | 2,002 | Outcome-dependent intervention, rank gain and merger increment |
| Target-memory cardinalities | 8,136 | Exact missing labels for coordinate and mixed linear targets |
| Invertible coordinate/output transports | 2,034 | Same ranks and transported source offsets/predictions |
| All invertible three-coordinate complete maps over F_2 and F_3 | 11,400 | O initially blank, two initial R symbols, exact retained-observer capacity |
| All invertible four-coordinate complete maps over F_2 | 20,160 | O and T reaction register initially blank, exact source-reaction entropy correction |
| Every four-by-three O/R map over F_2 | 4,096 | Minimal row-basis completion by exactly k reaction coordinates |
| Deleting a necessary completion coordinate | 1,683 | Strict failure of injectivity with an undersized reaction register |
| Fixed O, protected source readout, reversible R/Z swaps | 3 field regimes | Apparent R erasure with zero observer acquisition; actual state retained in T reaction |
| Dropped reaction return channel | 7 nonzero cases | Later recovery fails in the mutant that omitted Z |
| Full read/coupling factorial tables over F_5 | 5 | Signed contrast equals the retained hidden initial state, including the null cell |
| Hidden-initial deletion / coupling deletion | 4 each | Calibrated nonzero cases reject each mutant |
| Reset / accounted swap | 2 | Current-state certainty differs from learning the original state |
| Forgotten transcript | 1 | Two acquired symbols cannot be silently treated as present in one retained symbol |
| One scalar port used over time | 6 dimensions | Interface bandwidth and total retained memory are different resources |
| Independent exact BBP lane groupings | 4 clocks | Original source forcing equality |
| Original-zero-seed affine source runs modulo 101 | 10,201 | Declared source offsets retained for every two-coordinate R initial state |
| Same-forcing seed-one output controls | 10,201 | Same observation rank does not authenticate the source boundary |

The adaptive suite uses three current coordinates and four time steps;
it includes histories with `(acquired,merger,current)=(1,1,1)`. The paper's
arbitrary finite dimensions and horizons follow from its proofs, not from
these finite enumerations. The fields in the executable are prime fields;
the abstract proof uses only finite-field linear algebra and also applies
to prime-power fields.

The source reduction is defined on the localization at the explicitly
tested denominators, all invertible modulo 101. It is not reduction of all
rational numbers modulo 101. The original T values are
`0, 47, 205826/273, 615863723/51051, 1428806141948/7402395` and their
modulo-101 readouts are `0,47,61,87,21`. These are source calibrations for
this finite interface, not a source normality probe.

## Probe and review history

The original protocol was written before the first run. The first probe
passed. During compatibility review of the complete-carrier entropy theorem,
the researcher distinguished a protected authenticated T coordinate from
the full T reaction state. A source-coordinate-preserving cotangent lift
can change the latter. The manuscript was extended by OI-05 and the exact
`H(Z | O,R,tau)` correction. The protocol records this explicitly as an
audit refinement after the initial probe, before the extended run.

The extended final probe passed after adding the complete source-reaction
maps, minimal completions, fixed-observer swap and returning-boundary
mutations. The smaller fixed-observer control was also requested by another
research branch reviewing the same modeling boundary. This agreement is
shared-context review, not an independent physical witness.

The manuscript credits the repository's existing original/current-state
beliefs, observability and target factorization, boundary realization,
retarded hidden-initial term and retained-memory controls. The new assembly
is the adaptive three-way rank accounting and its exact source-reaction
completion, not an invention of Shannon entropy or rank-nullity.

The root researcher separately reviews the proofs and runs repository-wide
gates. This local receipt claims only the executed probe above; it does not
claim an unrun full test suite or a physical experiment.

## Remaining boundary

The finite model assumes exact field-valued states, declared affine branch
maps, known source offsets and the specified record. It does not establish
numerical stability under noise, acquisition of an unavailable hidden label,
the actual microscopic Hamiltonian, thermodynamic work, a gravitational
area law, or pi normality. A concrete physical interface and a calibrated
capacity-to-area or source-to-energy map remain separate research targets.
