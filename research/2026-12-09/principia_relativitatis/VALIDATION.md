# Claim and validation ledger

| Result | Status | Receipt / next falsifier |
|---|---|---|
| RV-01 heterogeneous ternary span | Paper deduction, disclosed in stated finite model | Exact DP vs greedy, independent enumeration; replace valuation or stride to test necessity |
| RV-02 exterior leakage | Paper deduction | Exact integer factors, d=1 equality; unwrapped half-phase hostile word |
| RV-03 joint 3–5 span / rapidity | Paper deduction | Exact brute shorter-pair checks; parity-restricted rapidities; full source denominator remains |
| RV-04 authentic 5-depth | Paper deduction with exact replay | Independent reduced Fraction plus streaming p-adic checks across both parities and all depth bands |
| RV-05 incomplete two-port bound | Paper deduction from complete Fourier and shift-CS | Exact cyclotomic/lag identities; arbitrary interval and low/high product split; finite floating CS tests do not certify bound |
| RV-06 all-sublinear J mixed port | Paper deduction | Exact conductor and resonance checks; test early constant lags explicitly; same-forcing 7-port lock |
| RV-07 relative Lorentz lift | Paper deduction | Integer and Fraction group identities; no common 1+1 form; changed seed preserves maps but defeats scalar equality |
| RV-08 finite frame budget | Paper deduction under inherited #758 facts | Gram/reindexing proof; no new selected bound on frame discrepancy |
| RV-09 native Oily boost transport | Paper deduction | Dominated convergence; 45 floating quadratures; same-forcing lock |
| RV-10 maximal adaptive aperture | Paper deduction | Finite maximal decomposition/BV checks; data-fitted low-complexity dictionary has large L1 residual |
| Actual selected signed complementary, PS, frame, entropy, purity and Abel upper bounds | OPEN | Need new arithmetic control of the literal selected winding |
| Base-16 normality, decimal/absolute normality, RH, GRH, Collatz conjecture | OPEN / not established here | No conjecture promotion |

## Reproduction

Run from this packet:
~~~
node probe.js
node joint_port_probe.js
python independent_oracle.py
python joint_oracle.py
~~~

The first two scripts were executed as isolated JavaScript functions in the tool runtime before the exact function source was committed. probe.js receipt: 360 span cases, 720 weighted minima, 450 relative lifts, 450 normalized boosts, 450 readouts, 256 exterior leakage tests, 512 LTE tests, 540 joint allocations, 175986 brute shorter-pair candidates, 10 exact independent primary reconstruction comparisons, 1656 floating maximal/conditional checks, 276 floating adaptive checks, 56 fitted-shell dictionary checks, 45 floating quadratures. The selected chirp calculations reached B=32768, full common-denominator complement reconstruction B=1024. The dictionary is a fitted diagnostic, not a holdout or interval-certified asymptotic bound.

joint_port_probe.js receipt: 16385 exact 5-depth, 16382 charge orientation, 1800 exact complete cyclotomic autocorrelations, 989306 exact derivative/reduced conductor checks, 302 exact joint resonance classifications; 84 floating same-label pair-groupings and 78 floating finite signed van der Corput checks. Mixed-port shells through B=8192. A high harmonic at B=8192 has an actual constant-lag period 6075; the asymptotic absence of such lags requires fixed harmonic and sufficiently large B. Do not conceal this finite regime.

Python oracle local output:
~~~
{"allocations_checked":5394,"boosts":450,"lifts":450,"reads":450,"spans":360,"weighted":720}
{"bands":{"(0, 1)":81,"(0, 2)":81,"(0, 3)":81,"(0, 4)":81,"(1, 1)":407,"(1, 2)":258,"(1, 3)":16,"(1, 4)":16},"charge":1021,"depth":1024}
~~~
Executed local Git blob hashes: independent_oracle.py e7788b4b14f7844ae7e1cae0db015dedc0ccbb49 (SHA-256 297a63b4615da4c2e887821d1cb47a55772bcfa077c3613f08e171904d51597b); joint_oracle.py 4b19e3e1766137eb7b4214146919120b872ce4ab (SHA-256 5d785a3fa6faa0fa169c48f2c6db1800a448977f6541884ce97101f9b03a3b62). This is two implementations of specified finite checks, not independent human review. Analytical proofs, exact assertions, and floating diagnostics are separate. No interval claim for trigonometric sums or Simpson quadrature.

Scope: read AGENTS.md and donor files, base pinned #777, all files additive. No full checkout, root suite, provenance replay, Lean, full CI, or independent agent/referee campaign performed in this session. No alteration of frozen source. Draft for review; do not merge automatically. No claim of mathematical novelty/priority, of physics or of any conjecture proof.

Read-back audit caught one extra blank line before the main guard in each manually transcribed Python script; corrected without changing any executable statement. The exact executed blob hashes above are the intended final bytes; verify again before promoting the receipt.
