# Validation and provenance

Research date 2026-12-11. Worktree based on Main XXVIII `129234acb83f00ba3f25647b67b89bcedcc143a2`. Source is the original rational BBP register, with the specified cofactor snapping operation when used. The local ledger is in [README.md](README.md). No dependency on a sibling checkout to reproduce these tests.

## Reproduction

With assertions enabled, run from this directory. Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0 were used. The floating receipts may vary by platform.

```sh
export OPENBLAS_NUM_THREADS=1
python arithmetic_probe.py
python bands_probe.py
python mirror_probe.py
python geometry_probe.py
python interior_probe.py
python rail_probe.py
python certify_banks.py
```

| Receipt | Tested scope |
|---|---|
| [Arithmetic](arithmetic_receipt.json) | 60 exact triple fixtures, 53 large-prime and 19 small-positive certificates with overlap, 60 rejected sign mutations, raw and snapped record collisions at 17, 61 and 137. |
| [Bands](bands_receipt.json) | 12 exact Walsh tables, 112 marked group identities, 42 paired Parseval checks, 30 independent-copy and 30 missing-side mutations rejected. Nonvacuous analytic enclosure of (1) on a locked comparison at depth 60. The four small numerical bank inequalities have negative left bounds, so are vacuous for cancellation. |
| [Mirror](mirror_receipt.txt) | Exact 15-grid cycles, segment bounds, 4088 shifts of nine finite blocks and two triangle certificates. Floating grid inversion and matched phase readouts. |
| [Geometry](geometry_receipt.json) | Nine exact weight controls. Three selected cofactor preparations and a point lock with both clock DFT and pair calculation. Finite differences test the local metric and focusing at the origin. Maximum reported residual below 2.32e-8. |
| [Interior](interior_receipt.json) | Exact rational Bernoulli cusp checks on five controls and eight selected raw/cofactor lists. Numerical cutoff transition and lag-band comparisons including lock and uniform-grid null. |
| [Rail](rail_receipt.json) | 2380 exact signed port identities. Direct two-port versus one-port source phasors and failed-clock mutation at 16, 64, 256. Matrix pulse and orientation tests plus numerical Jacobi controls for three potentials with known solutions. |
| [Certified scores](bank_bounds.json) | Integer lower and upper endpoints for both selected charts through 32767. [Enclosure derivation and result table](BOUNDS.md). |

The seven final replays agreed byte for byte on this host on repeat execution. The extreme locked depth-60 inequality uses analytic lower bounds, not enumeration of a shell of length $16^{30}$. The focal controls compare constant log-time potentials, not an integration of the full infinite apparatus. In the commutator test the first one-sided phase estimate at step $10^{-4}$ missed the tolerance by retaining a first-order error after division by the squared step. Reversing the step changed the sign of the residual. The final probe keeps both readings and tests the central estimate at the original tolerance. An early Walsh probe used an integer zero in a rational expression, which could promote a division to floating point. It now uses an explicit fraction zero and asserts rational type.

## Continuation on draft 874

The second pass starts at [ad05ba51](https://github.com/femboy2112/SUCC/commit/ad05ba512d5c0b1865caab9252e7a3ec18edfada). Its tree matches the first tested local tree exactly. The convention in the continuation is that **CERTIFIED FINITE** means an integer enclosure with an explicit error proof and retained code. All asymptotic assertions are paper deductions with the displayed hypotheses. The observed checks do not establish those assertions.

Run these commands in this directory with assertions enabled. The C++ programs use a C++17 compiler on a 64-bit platform with 128-bit integer support and the GMP C++ development libraries. Default census depth is 20. The endpoint audit uses the default depth.

```sh
set -eu
export OPENBLAS_NUM_THREADS=1
out=$(mktemp -d)
g++ -std=c++17 -O3 focal_census.cpp -lgmpxx -lgmp -o "$out/census"
"$out/census" > "$out/census.csv"
cmp focal_census.csv "$out/census.csv"
g++ -std=c++17 -O2 endpoint_audit.cpp -lgmpxx -lgmp -o "$out/audit"
"$out/audit" > "$out/audit.csv"
cmp endpoint_audit.csv "$out/audit.csv"
for probe in selection reciprocal winding
do
    python "${probe}_probe.py" > "$out/${probe}.json"
    diff -u "${probe}_receipt.json" "$out/${probe}.json"
done
```

- [Two-block proof](SELECTION.md) and [receipt](selection_receipt.json). The probe checks 5,760 rank fixtures, all reversed-sign mutations, 3,246 prime obstructions, greedy matching controls and odd versus even masks.
- [Message problem](RECIPROCAL.md) and [receipt](reciprocal_receipt.json). Floating controls include 44 attaining spectra and cutoffs, 880 other measurements, 37 quantum encodings, reversed signs and a coherent clock echo.
- [Winding](WINDING.md), [nested caps](TAILS.md) and [receipt](winding_receipt.json). Integer intervals are separated from floating comparisons. The latter use the raw 64-clock mesh, a point and the 64-grid, three excursion sizes and three incoming projections, with a second covariance. They test just the measured segment. The cap check uses a constant-speed subinterval and the $h=1$ component of a point. The universal topological obstruction has an analytic proof only.
- [Full and masked counts](CENSUS.md). Both C++ outputs matched on replay. The full census also matched with GCC undefined-behavior checks. The Machin audit uses independent series arithmetic at the endpoint, and direct rational quadratic replays verify small aggregates. The two computations share the BBP identity and the specified chart. All ten Python outputs in this dossier agreed with the retained receipts on this host. Floating outputs can differ across numerical stacks.

The complete local unittest discovery was replayed in module groups during this continuation on the unchanged runtime and test tree. The 1,084 unique groups covered 15,092 tests with 15,090 passes and two Lean skips. All three required standalone root checks matched the prior results. No external peer review is implied.

## Repository checks

The required `python scripts/verify_provenance.py` reproduced all 72 manifest entries, including 17 unchanged archives and 55 mechanical migrations. `python scripts/observer_foundations_probe.py` and `python scripts/ordinal_succ_report_probe.py` passed. All three outputs matched their baseline replays. No historical source was edited.

The initial `python -m unittest discover -s tests -p 'test_*.py'` exposed a subprocess import error in the meta-choice descent receipt because the package was not installed. After `python -m pip install --no-build-isolation --no-deps --no-index -e .` the affected 11-test module passed. The full corrected rerun used the same Python unittest discovery, grouped by module over seven local workers with one BLAS thread each. All 1084 groups reported success, 15092 tests total, 15090 passed and two pinned Lean 4.14.0 checks skipped (R26, R27). The temporary stale catalog line is the intended negative fixture in `test_math_memory`. This is local regression evidence. The new research probes are standalone and are listed separately. This local evidence is separate from hosted checks and any Lean kernel result.

## Sibling survey

Read-only draft heads surveyed against the main proof spine, the older signed-digit bank, the Circuitus Vacui, Demonis and Luminis treatments. Pinned identifiers are the heads inspected, not a claim they remain current.

| PR | Head | Role |
|---|---|---|
| [#857](https://github.com/femboy2112/SUCC/pull/857) | [12f88c1d67](https://github.com/femboy2112/SUCC/commit/12f88c1d67a5a361a83d28381e6303ab34c78372) | Reciprocitatis · common clock and which-record control |
| [#858](https://github.com/femboy2112/SUCC/pull/858) | [3095513973](https://github.com/femboy2112/SUCC/commit/30955139734fa5dacb2414a5b06828235e9f790d) | Cohaerentiae · causal coherent readout |
| [#859](https://github.com/femboy2112/SUCC/pull/859) | [361c76b0f8](https://github.com/femboy2112/SUCC/commit/361c76b0f8e3e0180b58d201dcc2aba645924403) | Caloris · vacuum stress boundary |
| [#860](https://github.com/femboy2112/SUCC/pull/860) | [6c458c5d43](https://github.com/femboy2112/SUCC/commit/6c458c5d436d23f8e8d791c9792625cdf0e05cf1) | Fulminis · birth and two-null geometry |
| [#861](https://github.com/femboy2112/SUCC/pull/861) | [8e1ca57e43](https://github.com/femboy2112/SUCC/commit/8e1ca57e439e364bb8ead56323f430699832367a) | Angustiae · memory, clock, 15/17, uncertainty and countermodels |
| [#862](https://github.com/femboy2112/SUCC/pull/862) | [d7eafcce06](https://github.com/femboy2112/SUCC/commit/d7eafcce062ec101db53b441f6da2317df2fe720) | Formarum · history forms |
| [#863](https://github.com/femboy2112/SUCC/pull/863) | [ce2d6b4a98](https://github.com/femboy2112/SUCC/commit/ce2d6b4a9898e0436383ceec98a1487c35a3b84f) | Matricum · resolvent and cofactor forms |
| [#864](https://github.com/femboy2112/SUCC/pull/864) | [b1bfce97da](https://github.com/femboy2112/SUCC/commit/b1bfce97da34cd04b6469236b6e451655814f0a5) | Liminis · access and returning radiation |
| [#865](https://github.com/femboy2112/SUCC/pull/865) | [dc379908fb](https://github.com/femboy2112/SUCC/commit/dc379908fbfffc16e64a448be1ce77d65664f628) | Motus · observer momentum |
| [#866](https://github.com/femboy2112/SUCC/pull/866) | [955314cf37](https://github.com/femboy2112/SUCC/commit/955314cf37ca0778954d87ea6435b0ddb6eb8986) | Praeparationis · source and radiation costs |
| [#867](https://github.com/femboy2112/SUCC/pull/867) | [91b4253ac8](https://github.com/femboy2112/SUCC/commit/91b4253ac8354fe1fde6961aabb2cc59c22fbd94) | Curvarum · marked path geometry |
| [#868](https://github.com/femboy2112/SUCC/pull/868) | [1609ae455b](https://github.com/femboy2112/SUCC/commit/1609ae455baeb9e15fccdf4cd2310c3ba5b98ed7) | Geminorum · Haar rotations and braid ports |
| [#869](https://github.com/femboy2112/SUCC/pull/869) | [354b464a8d](https://github.com/femboy2112/SUCC/commit/354b464a8d806a4deac9db1a2574949e96b0d2a3) | Dyadis · reciprocal characteristic problem |
| [#870](https://github.com/femboy2112/SUCC/pull/870) | [717610682d](https://github.com/femboy2112/SUCC/commit/717610682d2aab1f63a4b139eddc6d8ef7b02186) | Incertitudinis · affine quantum geometry and primitive divergence |
| [#871](https://github.com/femboy2112/SUCC/pull/871) | [d03cda2765](https://github.com/femboy2112/SUCC/commit/d03cda27656a4f357dfdbef1a32990fbf799df72) | Interioris · continuum contact and spectral regulator |
| [#872](https://github.com/femboy2112/SUCC/pull/872) | [ece554edb9](https://github.com/femboy2112/SUCC/commit/ece554edb9102be76a539e2c1cdfd44ca6de1734) | Curvaturae · reference-normalized curvature integral |
| [#873](https://github.com/femboy2112/SUCC/pull/873) | [4095db3428](https://github.com/femboy2112/SUCC/commit/4095db342825d0e9cea4557631bb55b6b07fc6a4) | Reconstructionis · controller and cofinal impulse comparison, read-only summary in the second pass |

Executed the pinned standalone JS probes for #861 (causal uncertainty only), #868, #869, #870 and #871 using Node 24.24.0. The Python symbolic probe for #869, the affine probe for #870 and the standalone #872 probe also passed. These are replays of the siblings' own tests, not independent replications of their conclusions. The new bounds follow from the paper proofs and stated exact calculations. Computational agreement alone does not settle the open estimates.

The cofinal impulse test of #873 prices a prescribed verification excursion. Our IW-4 finite affine exposure holds even for a lock, while the normalized count discriminates it. Those profiles and budgets differ. No estimate is transferred between their actions.
