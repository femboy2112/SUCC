# Validation receipt (2026-12-17)

Parent PR #934 head `3157ae35b8df8d0391d2b1b6e90418a90bec1d47`,
base tree `5f6cce1f34c0b49a7096f440106d234615e71a11`, authenticated by
GitHub connector. AGENTS.md, docs/METHOD.md, docs/GEOMETRY_FRONTIER.md,
docs/FOUNDATIONS.md and parent packet recovered. Isolated staging copy,
not a full checkout; no history/production import touched.

Baseline: 13 inherited local tests passed. After adding six NC tests:
19 local tests passed (repeated). Probe replay byte-identical; SHA-256
`d3159773abe6784d1cecf643391ed1b8b31b695a8e7215cecac5e88284fda941`.
Exact integer/Fraction arithmetic throughout. No RNG, zeta zeros or
floating-point certificate. Probe is a regression instrument, not
independent universal proof; analytic derivations are in manuscript.

| Probe | Exact cases |
|---|---:|
| Signed winding sum/composition | 3,211 |
| Sampled fiber-product components | 256 |
| Adjoints / projection semigroup | 31,104 |
| Phase transfer root cosets | 24,960 |
| Haar mixed covariance | 1,572 |
| Primitive projection inversion | 10,096 |
| CRT full phase transport | 25,776 |
| CRT without inverse factors (negative control) | 23,200 mismatches |
| Primitive root group-ring sum | 1,750 |
| Uniform finite cofinal map | 64 |
| Rational unitary/dilation overlap | 2,700 / 6,561 |
| Lifted phases / torsion no-go | 10,800 / 63 |
| Localization normal form / quotient / degree products | 2,160 / 7,080 / 8,000 |
| Exact weighted cutoff aperture / hostile regime | 2,427 / 1,236 |
| Weighted projection / phase coefficients | 225 / 2,025 |

Finite fiber-product test uses modulus mn and counts exact orbit components;
the continuous fiber product proof is separate. Uniform Haar and biased
mod-six controls yield covariance 0 and 1/4, respectively. Torsion mutation
forces nontrivial E_(1/n) to become the identity; rational lift provides
positive controls. Localization S={2} gives degree(2)=1, degree(12)=3.
Cutoff harmonic and integer beta weights are exact rational measures;
no finite cutoff silently stands for the infinite trace.

Required full repository suite and provenance/foundation scripts are
**NOT CERTIFIED**: only the isolated prior-packet staging copy is available;
scripts/verify_provenance.py, scripts/observer_foundations_probe.py and
scripts/ordinal_succ_report_probe.py are absent here. Full CI not claimed.
No change in RH/normality/Collatz status. Branch-only push authorized,
no main merge.
