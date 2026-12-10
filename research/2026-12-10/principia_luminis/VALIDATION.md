# Validation and limits of the evidence

### Reproduce from the repository root

```sh
export PYTHONPATH="$PWD"
python scripts/verify_provenance.py
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
python -m unittest discover -s tests -p 'test_*.py'
cd research/2026-12-10/principia_luminis
python probe.py | cmp - receipt.json
python books.py | cmp - books_receipt.json
python geometry_probe.py | cmp - geometry_receipt.json
python view.py | cmp - clock.svg
```

Use Bash with pipefail to propagate pipeline failures. Python 3.12.16 and SymPy 1.14.0 were used. The arithmetic and chart scripts need only the standard library. The symbolic check uses the existing test extra. No changes to source, workflow, frozen originals, package dependencies, or historical claim statuses.

### Controls and outcomes

The comparison asks whether tracking a perfectly balanced clock is distinguishable from the real zero-seeded joint law. Equality of empirical marginals alone cannot decide. An exactly factored joint table must have zero covariance score. An identical-register lock and a bit-flipped lock must have equal positive power and opposite signed contrasts. A one-bit link at the newest level must disappear under reduction. Overlapping intervals between selected and locked optical responses would be inconclusive. Finite separation does not test the asymptotic implication.

* [Arithmetic](probe.py) and [raw results](receipt.json) contain 42,459 exact checks. The rational recurrence carries the numerator modulo the running odd denominator times 4096. It is compared with direct fractions through 513 and unrolled literal lanes at six endpoints. Incremental joint moments are checked against explicit tables and direct Walsh sums at small depth. All 256 seams of the two-digit capacity fixture are checked. The chart script also checks the one-bit construction at depths 1 and 2. The operational aperture is one level through 255 and two levels through 8191. The recorded next level before activation is diagnostic only.
* [Prediction](books.py) and [raw results](books_receipt.json) contain 12,388 checks. The independent real route uses the identity $\pi=16\arctan(1/5)-4\arctan(1/239)$. Indeed the tangent of four times the first angle is $120/119$, and subtracting the second angle gives tangent one with angle in $(0,\pi/2)$. The alternating series is enclosed term by term in integer units, including a one-unit remainder at the first omitted term. The helper bounds also certify distance from the lower half-integer seam greater than the BBP tail allowance for every tested index. The binary clock is independently evaluated by pairing the even lanes before inversion. The SHA-256 digest of all 8,191 common pairs modulo 4096 agrees across routes. The additional 4,098 clocks extend the test through 12,289. This common arithmetic target and the shared tail lemma prevent treating the two implementations as independent statistical samples.
* [Geometry](geometry_probe.py) and [raw results](geometry_receipt.json) contain 121 symbolic checks. These include the metric connection and all Ricci entries, matter equation, both null-frequency signs, exact pulse normalization, Bell and dephased covariance, partial transpose with a hidden record, transfer and sign calibration, boost response, native critical coefficient, and a missing-reaction mutation. The symbolic tests check algebraic consequences. They do not solve the coupled native initial-value problem or certify an actual EPR experiment.
* [The figure generator](view.py) maps exact counts to row probabilities and uses a common piecewise linear color scale. The SVG was rendered and visually checked. Underlying table counts come from the same arithmetic implementation as the first receipt.

### Exact optical comparison

For each dyadic shell the arithmetic probe computes $P_L=G L\sum S_n/n^2$ using exact rational scores. Each summand is rounded down in units of $2^{-72}$, then the upper endpoint pays one unit per term. If the mass is in $[l,h]$, the L7 kick lies in $[(1-h)l,h]$. The selected upper endpoint was strictly below the lock lower endpoint on all seven dyadic intervals starting at $64,128,256,512,1024,2048,4096$. For the last interval the following widened decimal intervals are for readability. The receipt holds exact rational endpoints.

| Clocks | Selected rescaled kick | Identical-register lock |
|---|---:|---:|
| 4096 through 8191 | $[1.1398,1.1399]\times10^{-6}$ | $[2.6805,2.6813]\times10^{-4}$ |

This is integration of a specified source with a rigorous transfer bound, not a numerical Einstein solution for the native bridge. The same signal drives both encodings by design.

### Signed predictor outcomes

The online book applies a probability **before** updating each row. Exact factorial products check the two running likelihoods. The bounds below are on base-two log ratios after activation, without the L10 weights. They use adjacent integer powers of two and are half-open. A negative sign means the assisted predictor paid more.

| Clocks through | Alphabet | Selected saving in bits | Lock saving in bits |
|---|---:|---:|---:|
| 8,191 | 16 | $[-400,-399)$ | $[31312,31313)$ |
| 8,191 | 256 | $[220,221)$ | $[29960,29961)$ |
| 12,289 | 16 | $[-467,-466)$ | $[47569,47570)$ |
| 12,289 | 256 | $[74,75)$ | $[51029,51030)$ |

The finite assisted advantage changes with resolution. No p-value, sign trend, entropy-rate estimate or physical energy measurement is inferred. The regret bound at these depths can be large.

### Repository checks

The parent [CVL-06](../principia_circuitus_vacui/VALIDATION.md) replay matched its stored JSON with 4,798 assertions. Provenance verified 72 items and both required observer probes exited zero. An initial uninstalled checkout ran 15,092 unit tests with one error in the existing meta-choice subprocess, which could not import the package, and two skips. Reproduction isolated the import error. With the checkout on PYTHONPATH the 11 tests of that module passed. The full discovered suite then ran in seven groups by test module, returning 2,011 + 2,230 + 2,523 + 2,050 + 2,215 + 2,089 + 1,974 = 15,092 cases, 15,090 passed and 2 skipped. The two skips were R26 and R27 because pinned Lean 4.14.0 was unavailable. No proof-assistant or hosted CI success is claimed. These tests exercise the existing package. The standalone research receipts above are separate.

These are paper proofs within the stated domains, local derivations using the cited background results, and finite calculations. No external peer review or claim of worldwide priority.
