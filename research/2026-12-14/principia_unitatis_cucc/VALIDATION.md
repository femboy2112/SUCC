# Validation record · 14 December 2026

**Scope.** The base is `4f36fefefd779962d8dd1f76a36e103bd8972408`. All changes live under this packet and in the dedicated handoff. Existing tests, imported packages, formal sources, other manuscripts and canonical documentation are unchanged. Results below are local executions. They do not certify hosted workflows or the paper proofs.

## Inputs

* [Initial branch snapshot](receipts/initial_heads.txt.gz) contains 925 named remote heads at intake. [PRs 915–925](receipts/donors.tsv) give the actual open cuts. No published Main XXX integration head was identified. The state of any unpushed work is unknown. The research branch starts on verified main and does not incorporate the donor branches.
* [Passport](receipts/passport.tsv) pins the Git blob and SHA-256 for 106 source rows, including 14 selected main records. The donor rows enumerate research Markdown additions and modifications from the corresponding merge bases. Shared ancestry can repeat a file. A manifest row identifies an input, with no implication of evidentiary independence.
* Full Git checkout with donor objects, Linux, Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. The native wall integrations are floating-point diagnostics. Exact rational tests, symbolic identities and numerical integrations have different scopes.

## Repository checks

These commands ran from the root during the campaign. The root test tree is identical to the base. The tests do not automatically discover this packet's probes.

~~~sh
python scripts/verify_provenance.py
python -m unittest discover -s tests -p 'test_*.py'
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
~~~

| Execution | Result | Original output |
|---|---|---|
| Provenance | Exit 0, 17 byte-identical archives and 55 namespace migrations | [JSON](receipts/root/provenance.json) |
| Serial discovery | Exit 1, 15,162 tests in 1441.470 seconds, one error and two skips | [Combined log](receipts/root/serial.log.gz), local checkout and Python prefixes redacted |
| Observer foundations | Exit 0 | [JSON](receipts/root/observer.json) |
| Ordinal SUCC | Exit 0 | [JSON](receipts/root/ordinal.json) |

The error came from the subprocess in `test_eodcs_meta_choice_descent.TestMetaChoiceDescent.test_exact_probe_receipt_and_independent_count`. The standalone `scripts/meta_choice_descent_probe.py` could not import `observational_succ` before installation. The EODCS subset also reproduced the error. Installed the existing project editable with already-present dependencies while the original run continued. The standalone probe and [all 11 tests of its module](receipts/root/module_retest.txt) then passed. No source or test was edited for this recovery.

~~~sh
python -m pip install --no-build-isolation --no-deps -e '.[test]'
python scripts/meta_choice_descent_probe.py
python -m unittest discover -s tests -p 'test_eodcs_meta_choice_descent.py' -v
d=research/2026-12-14/principia_unitatis_cucc
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python "$d/probes/suite_replay.py" > /tmp/unitatis-suite.out 2> /tmp/unitatis-suite.err
tail -1 /tmp/unitatis-suite.out
~~~

**Complete post-install replay.** The [runner](probes/suite_replay.py) uses the same discovery pattern and groups tests by module across six Linux fork workers. Exit 0, 1,093 modules, 15,162 total, 15,160 passed, zero errors or failures, two skips. See [compressed stdout](receipts/root/replay_stdout.gz) (last line is the per-module JSON) and [stderr](receipts/root/replay_stderr.txt). The temporary catalog diagnostic is a test fixture. Scheduling and process isolation differ from serial discovery. The original serial failure is retained and a second green serial run is not claimed.

The two skips are R26 and R27 of `test_observatoris_referee_receipts.LeanEncodingReceipts`. Pinned Lean 4.14.0, Lake and elan were unavailable here. No local Lean build, verification of the external RH kernels or formalization of the new propositions was performed.

## Packet replay

~~~sh
d=research/2026-12-14/principia_unitatis_cucc
python "$d/replay.py" > /tmp/unitatis-replay.tsv
cmp /tmp/unitatis-replay.tsv "$d/receipts/replay.tsv"
~~~

Use assertions, with `PYTHONOPTIMIZE` unset. [Replay](replay.py) sets single-thread BLAS and runs each script in a fresh process, comparing stdout to the original file byte for byte. The [14-row manifest](receipts/replay.tsv) gives input and output hashes and exact paths. Fetch missing Git objects by the pinned commits in the donor table for the provenance probe. A shallow clone of this PR alone may omit them. Platform changes can affect printed floating values.

| Probes | What was exercised | Boundary |
|---|---|---|
| passport, unitatis_observer | Source identity, finite histories, defect and energy identities, graph and memory controls | No infinite component decision |
| native_delay, phase_coefficient | Exact Wronskians, marked layouts and multiplier, wall comparison, ten native frequency cases and two further grade-3 shots | The two grade-3 cases use a different parameter, the same shooting implementation |
| return_tail, two_windows | Endpoint order, clock crossover, local flux cancellation, Gaussian preparation variance | Finite identities, no numerical proof of a weak limit |
| ehhs_response, flywheel_exact | Native coefficients, null constraints, stability controls, projected memory, nonlinear radius factors and focusing | No nonlinear Cauchy evolution claim |
| cut_ledger, entropy_inverse | Cut weights, recovered measures, calibration and angular mutants, 72 algebraic checks and four Volterra inversions | Numerical inversions start from squared fronts, before any raw entropy reading procedure |
| verify_quantum_response, marked_jump | Detector algebra, KMS and contact controls, paired phase and anchor tests, marked basis changes | No empirical quantum measurement |
| collatz_pressure, prime_response | Selected parity counts, 4,096 odd starts and 36 tail shells, prime locks, wrong origins, signed contact mutations | No universal capture, normality or independent RH proof |

The ten base native shots span grades 2 and 4, masses 1 and 0.45 respectively, $k=8,16,32,64,128$. The largest absolute phase chord change across the two forbidden-region cutoffs is below $2.26\cdot10^{-4}$ and the largest delay change below $4.47\cdot10^{-4}$. The comparison with a finite difference of the phase at the same cutoff is within $8.77\cdot10^{-7}$. These are sensitivities, without certified global numerical error. In grade 3 with $\mu=0.73$, the coefficient from the delay at $k=144$ differs from the analytic answer by less than $0.000424$.

**Remote comparison.** The first 13 receipts were replayed identically from a detached checkout of `08fc77d528e129d90f76c769302a0971a840fb1e`. The added inverse coefficient probe reuses the original shooting receipt and adds its own two cases. The previous thirteen hash pairs were unchanged. The release comparison uses the immutable research cut recorded in the handoff and the final PR head. Byte agreement checks reproducibility with the same dependencies. The analytic arguments still need mathematical review.

A second detached checkout of `01c207e75d041cfe5bb32921eeb9c358701c7764` ran all 14 probes including the new inverse coefficient test. The complete TSV matched the committed manifest byte for byte. No packet probe or receipt changed after this run.
