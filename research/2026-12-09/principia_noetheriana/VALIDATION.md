# Validation, reproducibility and limits

## Executed result

All seven packet probes exited zero when rerun from the integrated worktree.
Each reproduced its archived JSON exactly in this environment. The three
short repository gates also exited zero. The full repository unittest gate
was attempted at the unchanged parent and timed out after 180 seconds;
it remains **INCOMPLETE**, not passing.

The machine-readable record is
[validation/replay_receipt.json](validation/replay_receipt.json).
The original baseline outcomes are in
[validation/baseline_receipt.json](validation/baseline_receipt.json), with
the copied logs beside it. Absolute log paths in that original receipt are
historical run metadata; the corresponding archived filenames begin with
baseline_ in this directory.

Environment: Python 3.12.16, NumPy 2.3.5, mpmath 1.3.0.
Exact source, residue, polynomial and character checks use integers and
Fraction arithmetic. Matrix singular values, total variation values,
ordinary complex means and 180-decimal thermal comparisons are numerical
diagnostics, not interval-certified measurements.

## Reproduce

From the repository root:

```bash
python research/2026-12-09/principia_noetheriana/replay.py
```

This runs the seven packet probes and the three short gates, retaining
stdout, stderr, command arguments, code hashes and exit codes.
It does not repeat or relabel the incomplete full-suite baseline.

The independently executed parent JavaScript probes are recorded in
[independent/parent_replay_receipt.json](independent/parent_replay_receipt.json).
Their commands, from the repository root, are:

```bash
node research/2026-12-09/principia_potestatis/charge_probe.js
node research/2026-12-09/principia_potestatis/carry_audit.js
node research/2026-12-09/principia_potestatis/terminal_bath.js
```

The charge and carry outputs matched their parent archives byte for byte.
The terminal-bath exact inputs and counters matched; five floating entries
differed by one last-place unit, with maximum absolute difference
1.1102230246251565e-16. The raw outputs and this discrepancy are preserved.

## What the new probes cover

| Probe | Main checks | Authority |
|---|---|---|
| independent/finite_replay.py | 1,025 source recurrence/sum equalities; 1,007 actual carry vertices and all-odd-charge lock identities; 3,962 memory identities; 3,200 charge balances; 160 pinned contractions | Integer/Fraction assertions; displayed complex means floating |
| independent/charged_projector.py | Source through N=2049; 256 exact character filters; 23,808 exact truncations; 8,192 exact coordinate/sign checks; direct/factored projector comparison | Algebraic checks exact; 420 norm/bound and 20 refinement checks floating |
| noether/noether_audit.py | 90 off-shell identities; 12 action covariances; 45 positional and 45 Fourier path contractions; 588 carry vertices; boundary/Ward/entanglement controls | Integer/Fraction and exact finite-character arithmetic |
| noether/source_resummation_audit.py | 512 pulse blocks; 2,048 class pairings; 1,238 full rational native charges; 149 native prefix congruences; five polynomial identities; 2,829 seed witnesses and matching blind-charge controls; 800 CRT word recoveries | Integer/Fraction assertions, with exact rational tail enclosures |
| audit/probe.py | 1,920 reverse-digit identities; actual/lock matrix cuts and entropy/rank diagnostics | Source arithmetic exact; SVD and DFT floating |
| audit/diagram_probe.py | 168 Fourier, phase-truncation and Ward comparisons; deliberate averaging false-pass control | Exact rational source; floating complex identities |
| audit/thermal_probe.py | 147 sign/index/error-budget comparisons at B=8,16,32, k=1,2, retained d<=5, L=4,8 | Exact rational source plus mpmath at 180 decimal digits, not rigorous intervals |

Some thermal upper bounds are conservative and vacuous at the smallest
shells, especially k=2. Their validity is checked; usefulness is not inferred
from an inequality passing. The largest observed completed-diagram error
divided by its stated bound was below 0.266.

## Mutation and hostile controls

The exact probes reject a missing outgoing carry weight, a reversed source
phase, and deletion of a charged initial boundary. The first finite neutral
source residual is exactly 1/28, which catches premature finite cancellation.
At the first p-squared address, the depth-one formula is deliberately tested
outside its domain and fails as predicted.

The source-derived unit witness detects nonzero seed residues while the
long fractional charge remains unchanged. Dropping the short integral
residue or reversing the witness sign fails in 1,958 tested nonzero cases
each. Below the specified CRT word-recovery capacity, the predicted 0/M
collisions remain.

Artificial newest-digit averaging is a particularly important negative
control: at B=64 and 128 it turns raw locked returns approximately
0.999888 and 0.999727 into floating values around 6.6e-18. This is a changed
source ensemble, not genuine arithmetic cancellation.

## Selected finite projection observations

The following values concern the exact source and the same-odd-charge
binary-boundary lock. Norms are floating diagnostics.

| B | h | Actual K at L=1 | Actual K at L=2 | Actual K at L=3 | Locked K at L=3 |
|---:|---:|---:|---:|---:|---:|
| 64 | 1 | 0.08326461 | 0.49927957 | 0.97182020 | 0.99999999 |
| 256 | 1 | 0.03046289 | 0.22224418 | 0.75075018 | 0.99987788 |
| 1024 | 1 | 0.01762696 | 0.13110303 | 0.42760436 | 0.99998920 |
| 64 | 7 | 0.12933959 | 0.39118010 | 0.97145647 | 0.99999952 |
| 256 | 7 | 0.03710138 | 0.22147417 | 0.75619675 | 0.99484298 |
| 1024 | 7 | 0.06593036 | 0.12333260 | 0.42206678 | 0.99949431 |

The h=7, L=1 values are nonmonotone. No decay rate is fitted or claimed.
The norm becomes more demanding as the older-digit context is refined.
The separate generic joining counterexample in PROJECTION.md proves that
this norm criterion is stronger than necessary for total Weyl cancellation;
it is not an actual-source counterexample.

At the balanced B=512, 23-by-22 matrix cut, source and lock have close rank
and entropy diagnostics but very different signed returns. The asymptotic
TR-07 width has only one row at these small B, so the finite matrix data
do not test that theorem's asymptotic rate.

## Repository gate scope

The following required short gates passed both at the parent baseline and
after integration:

```bash
python scripts/verify_provenance.py
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
```

The attempted full gate was:

```bash
python -m unittest discover -s tests -p 'test_*.py'
```

It exceeded the 180-second baseline budget, with no failure reported before
termination. The preserved output is not a completed suite result. All
changes in this continuation are additive research proofs, standalone
probes, receipts and one claim-ledger entry; existing source code and test
behavior are unchanged.

## Mathematical boundary

These runs validate the specified finite identities, implementations and
controls. They do not prove the all-integer-shell estimate for the literal
selected source. Neither raw thermal negativity decay, pi normality,
completed Weil positivity nor a physical force law is certified.
No nontrivial zeta-zero locations were used.
