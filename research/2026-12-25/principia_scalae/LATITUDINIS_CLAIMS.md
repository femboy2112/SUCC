# Local claim ledger — LATITUDINIS PRIMARIAE

Authoritative scope: [LATITUDINIS.md](LATITUDINIS.md), parent
SCALAE II `b3b1bb5b7b05fd5fe8868bf2a3010c8d560671b0`.
LP labels are local to this supplement; no canonical registration/status change.

| Claim | Status | Domain / crucible / next falsifier |
|---|---|---|
| LP-01 | PROVED LOCAL | Growing prime support with explicit synchronization cost (LP-1H). Uniform all-prefix saving for each fixed positive λ. Exact LTE and finite differencing, not numerical inference. A sequence violating LP-1 under those hypotheses falsifies it. |
| LP-02 | PROVED LOCAL | Arbitrary breadth factor B screened by its short common order, finite-prime active A sector, LP-2H and exact character transport. The low-order bank Q=16^k-1 without an active sector is a countercontrol. |
| LP-03 | PROVED LOCAL MODEL | Constructed ternary-birth zero-seed normal source, squarefree B grows with all old primes retained; λ,σ both tend to zero. Not literal BBP. Exact denominator and screening regressions, plus illustrative phase diagnostics. |
| LP-03B | PROVED LOCAL | Literal signed four-pole BBP subseries with unbounded, strictly accumulating prime support; greedy chronology independent of the carried numerator. Exact signed kick and reduced conductor controls. No claim of positive-density coverage, same-tick four-pole normality, or both scale limits zero for this specific subseries. |
| LP-04 | PROVED LOCAL | Literal exact cross-kick compensation Gram, uniform at fixed harmonic on logarithmic lag bank. Derivative sign, integration by parts and sum-integral bound. Floating diagnostic only. |
| LP-05 | PROVED LOCAL | Frame inequality for any fixed-across-lag carried-state observable in normalized L² unit ball; optional rank/residual inequality has no established small-residual premise for π. Locked seed maintains force and refutes absolute cancellation inferred from the innovation bank. |
| LP-06 | PROVED LOCAL / ENGINEERING | Exact rational sufficient LK-08 enclosure and reproduced legacy underflow counterexample. Float path is a positive diagnostic, not all-size certified outward rounding. |
| LP-frontier | OPEN | Selected lag-dependent full absolute correlation, unrestricted literal conductor, TARGET PS and π normality. The modeled normality and force-bank inequalities do not establish these. |

**Scope controls.** Unrestricted growing support is not assumed from LP-01.
Selective screening needs a noncollapsing residual A/G. LP-03's limiting
coordinates do not determine normality and its source is not π. LP-03B's
literal terms are separate arrivals rather than all four at every tick.
LP-05's variable state mode cannot be silently substituted for a common
observable: locked seed gives the same exact J and near-constant pair phase.
The repair to numerical software does not alter LK-08's analytic theorem.

## Validation on 2026-12-25

From repository root:

```sh
python -m unittest discover -s tests -p 'test_principia_*.py'  # scoped reconstruction only; in full repo select the four files below
python -m unittest tests/test_principia_scalae.py tests/test_principia_poli_polorum.py tests/test_principia_scalae_descent.py tests/test_principia_latitudinis_primariae.py -v
python research/2026-12-25/principia_scalae/latitudinis_probe.py | diff - research/2026-12-25/principia_scalae/LATITUDINIS_RESULTS.json
python research/2026-12-25/principia_scalae/probe.py | diff - research/2026-12-25/principia_scalae/RESULTS.json
python research/2026-12-25/principia_scalae/poli_polorum_probe.py | diff - research/2026-12-25/principia_scalae/POLI_POLORUM_RESULTS.json
python research/2026-12-25/principia_scalae/descent.py | diff - research/2026-12-25/principia_scalae/DESCENT_RESULTS.json
(cd research/2026-12-25/principia_scalae && sha256sum -c SHA256SUMS)
```

12 new + 36 ancestral = **48 focused tests PASS**. All four receipts
reproduced; packet checksum regenerated and checked. Exact parent packet
files were fetched by commit and isolated locally; direct full-checkout
Git path had the previously recorded TLS issue and the available full
checkout was on another branch. No full-repo, provenance gate, CI success
or Lean verification is claimed in this round.

The generated catalog is refreshed by deterministic incremental update
of the exact parent catalog: only the changed research Markdown records
(path, first heading, byte size, SHA256) and the coverage count are
recomputed according to the exact parent generator; canonical claim
rows, registry and untouched source records are unchanged. The parent
generator matches the available script byte-for-byte. This is not a
claim to have executed the full-checkout catalog gate.

Regression evidence: independent exact Fraction recurrences for the
breadth history; prime factor/order tests; direct factored-vs-unfactored
shift phase identity, including non-unit harmonics; signed BBP coefficient
match at the chosen four poles; exact finite cross-lag relations and
convexity; float phase checks against rational values; frame test against
the actual finite rational U_n; locked finite-tail mutation; positive
exact and floating outputs in the former underflow regime. The first
small-scale screen can collapse completely (A=3); tests use the exact
max(1,A/9) rather than extrapolating the asymptotic formula there.
