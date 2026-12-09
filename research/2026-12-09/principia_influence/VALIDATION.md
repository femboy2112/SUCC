# Claim and execution record

## Mathematical authority

| Claims | Authority and actual boundary |
| --- | --- |
| IC-01--03 | Paper proof of finite one-cut certificate and optimized actual-source first-moment reduction; authentic primary-depth theorem inherited |
| IC-03b | Paper proof of adaptive two-cut certificate; stride budget `J log(2B)=o(sqrt B)`; no wider-stride second-moment claim |
| IC-04/04b | Inherited carry cocycle with new explicit source-to-current action corollary; exact finite algebra, not a finite-memory closure |
| IC-05/06 | Paper proof of specified first-birth/carry timing and prebirth alias discriminator, in the declared representative chart |
| PI-01--03 | Exact doubled influence, current commutator, boundary and finite retarded projection identities |
| PI-04/04a | Exact first-return support and no-return theorem; native asymptotic corollary uses inherited conductor growth and the classical fixed-modulus PNT |
| PI-05 | Exact CRT closure/zero-memory control; it does not reconstruct the omitted initial phase |
| GH-01/02 | Paper proof of regular Killing horizon, curvature seam, affine boundaries and local coordinate extension for the chosen limiting metric |
| GH-03 | Paper proof of a unique late local null characteristic and its first asymptotic displacement; no early-clock or global event-horizon claim |
| DG-01--04 | Exact local inverse-designed dilaton completion, conserved scalar and local entropy/parameter identities |
| The selected signed commutator/current tends to zero | **OPEN** |
| Base-16 normality of pi, RH or a physical gravity/Higgs identification | **Not established** |

The derivations have been checked against exact finite/symbolic probes and
reviewed by the principal agent and same-model reviewers. Shared donor
results, repeated symbolic formulas and same-model reviews are not causally
independent witnesses. No new Lean/kernel-checked authority or academic
priority is claimed.

## New probes: executed and replayed

From the repository root:

```sh
python research/2026-12-09/principia_influence/geometry/horizon_probe.py
python research/2026-12-09/principia_influence/dilaton/probe.py
python research/2026-12-09/principia_influence/paths/probe.py
python research/2026-12-09/principia_influence/arithmetic/probe.py
```

All four final scripts exited zero. The principal-agent replays were compared
byte-for-byte with their committed JSON receipts. Hashes and exact reproduction
metadata are recorded in [MANIFEST.json](validation/MANIFEST.json).

- **Geometry:** 27 exact symbolic checks, rational controls for `r=2,...,8`,
  a flat horizon control, orientation/seam mutations, and an exactly soluble
  shifted-Gamma finite-clock deformation. See its receipt.
- **Dilaton completion:** 34 exact symbolic checks, including direct Ricci
  contraction in two coordinate descriptions, the full metric and scalar
  equations, conserved charge, flat control and potential mutations.
- **Paths:** 1,590 retarded expansions, 23,055 first-return checks, 180 CRT
  closure checks, 97 hidden-boundary omission counterexamples, 684 exact
  envelope-depth checks, 11,892 low-band checks and 11,882 propagated-boundary
  identities. Exact source and current checks and influence mutations are
  enumerated in [paths/VALIDATION.md](paths/VALIDATION.md).
- **Arithmetic:** 878 autocorrelation lags, 1,242 one-cut and 3,324 two-cut
  derivative phases, 84 one-cut and 62 adaptive two-cut certificates, 482
  carry seam identities, 1,446 original and 99 changed-seed chronological
  action checks, and 37,632 source-birth/event checks. Wrong-budget,
  frozen-carry, sign and prebirth controls are retained in
  [arithmetic/VALIDATION.md](arithmetic/VALIDATION.md).

The arithmetic/path probes use exact integers, fractions and, where needed,
cyclotomic reduction. Geometry uses SymPy 1.14.0 under Python 3.12.16. A
symbolic simplifier is not a proof-assistant kernel. No floating phase scan
or fitted example is used as the proof of an asymptotic estimate.

## Parent results reproduced

The following #780 probes were executed unchanged from the pinned parent:

```sh
node research/2026-12-09/principia_causalis/growing_bank_probe.js
python research/2026-12-09/principia_causalis/causal_oracle.py
python research/2026-12-09/principia_causalis/interaction_probe.py
```

All exited zero. The growing-bank replay reproduced the declared counts,
including 134,946 driver checks, 269,892 exact lag-depth checks and 5,946
selected transport checks. The causal replay reproduced 192 source
transitions, 142 primitive births, 2,453 lift checks and 4 symbolic curvature
checks. The interaction replay retained the actual hostile seed controls.
Parent floating diagnostics remain diagnostics; no numerical tolerance is
upgraded to an interval certificate. Executed stdout hashes and selected
counts are in the manifest; the source scripts and parent receipts remain
at their original paths.

## Required repository checks and the setup correction

The root provenance check completed successfully: **72** preserved source
items, including 17 byte-identical archives and 55 mechanical namespace
migrations. Its actual output is [provenance.json](validation/provenance.json).
Both required source probes also exited zero:

```sh
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
```

Their actual outputs are preserved as
[baseline_observer.json](validation/baseline_observer.json) and
[baseline_ordinal.json](validation/baseline_ordinal.json).

The full root invocation

```sh
python -m unittest discover -s tests -p 'test_*.py'
```

executed **15,092 tests**, with **2 skips and 1 error**, in 1214.093 seconds.
Its raw output is [baseline_unittest.log](validation/baseline_unittest.log).
The sole error was the existing
`TestMetaChoiceDescent.test_exact_probe_receipt_and_independent_count`:
its child entrypoint could not import `observational_succ` because the
uninstalled checkout was not on the child's Python path. The independently
reproduced stderr is
[unconfigured_entrypoint.stderr](validation/unconfigured_entrypoint.stderr).

The repository README already specifies `export PYTHONPATH="$PWD"` (and
editable installation). With that documented environment, the focused
module invocation

```sh
PYTHONPATH=. python -m unittest discover -s tests -p 'test_eodcs_meta_choice_descent.py' -v
```

ran **11 tests, all passing**. See
[baseline_import_recheck.log](validation/baseline_import_recheck.log).
The previously failing case was also re-executed separately and passed;
[configuration_rechecks.json](validation/configuration_rechecks.json) names
the exact case. The direct configured source entrypoint passed and its
receipt is [configured_entrypoint.json](validation/configured_entrypoint.json).
No inherited source or test was changed to hide this environment issue.

Every non-skipped test has therefore had a successful execution across the
full run and the focused configuration correction. **This is not represented
as a clean single full-suite invocation:** the entire twenty-minute suite
was not repeated after correcting the child import environment. Hosted CI
and any future clean full invocation must be reported as separate runs.

## Final integrity and limits

Only the additive `research/2026-12-09/principia_influence/` packet is changed.
The new relative links and Git whitespace diff were checked. Main and the
parent branch heads were read back unchanged before publication. The draft
PR contains the recorded research and execution evidence; it is not a merge
or a release.

No Lean executable was available on the inspected path, and no new formal
proof was attempted. The full selected signed estimate is still the next
load-bearing theorem. A physical gravitational interpretation of the entire
carrier, equality of the several entropy notions, or a Yang--Mills/Higgs
source identification remains unestablished. The exact probes test the
stated mathematics and its discriminating controls; they do not measure
physical gravity or prove statistical normality from finite samples.
