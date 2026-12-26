# Scoped claim ledger and validation — POLI POLORUM

Local PP labels refer to [POLI_POLORUM.md](POLI_POLORUM.md) only.
Parent PR #1061 commit 384b43c6aec9dc1337693bfea98de56b2d6410aa.
No canonical claim status or namespace registration is changed.

| Claim | Status | Domain / receipts / falsifier |
|---|---|---|
| PP-01 | PROVED LOCAL | s>0 exact common differential generator and positive bounds. Falsifier: a rational s with a different signed sum. Exact 300-point regression. |
| PP-02 | PROVED LOCAL | For each fixed finite odd P, λ>0, all Q supported on P, unit numerator, X≥Q^λ, every prefix L≤X. Uniform power-saving inequality. Classical LK-01 + exact LTE + finite differencing; independent cube calculation, prime-set holdouts, order and finite-inequality checks. A violating family with these hypotheses refutes it. |
| PP-03 | PROVED LOCAL | Fixed P, bounded kicks, Q_k→∞, PP-3H (complete gap AND last-block size), exact real-tail compensation. Counterexample in proof when last-block bound is dropped. |
| PP-04 | PROVED LOCAL | Every fixed m≥1 differentiated ternary constant normal; quantitative double-pole bound. Exact reduced conductors and shift valuations for multiple harmonics; floating phase diagnostics are not certificates. |
| PP-05 | PROVED LOCAL | Synchronized, four-pole signed subseries at distinct native ticks; exact full-state reduction verified over 32 coupled arrivals. Not a normality certificate for the same-tick four-pole subseries or π. |
| PP-06 | PROVED LOCAL | Exact finite cross-kick identity, unwrapped correction bounds and finite gcd budget. PF-05b asymptotic cited, not reproved. No lower bound asserted on the conductor after addition of J. Direct full rational history check. |
| PP-07 | REFUTED / OPEN | The inference “all individual components normal ⇒ sum normal” is false by β+(-β)=0. Normality of π and the unrestricted joint signed cross-kick estimate are OPEN. |

**Control verdicts.** Fixed-prime support is substantive: short-order
Q=16^k-1 has complete mean tending to 1, an exact analytic countermodel
to an unrestricted PP-02. The final-block bound is substantive:
the rapidly jumping ternary bank in PP-03 has normalized means tending
to 1 along long early prefixes. λ=0 has the one-tick obstruction.
A locked completion seed has constant phases despite identical innovations.
The exact seed-independent innovation alone is not a normality witness.

## Validation

From the repository root with Python 3.10+:

```sh
python -m unittest discover -s tests -p 'test_principia_poli_polorum.py' -v
python -m unittest discover -s tests -p 'test_principia_scalae.py' -v
python research/2026-12-25/principia_scalae/poli_polorum_probe.py | diff - research/2026-12-25/principia_scalae/POLI_POLORUM_RESULTS.json
python research/2026-12-25/principia_scalae/probe.py | diff - research/2026-12-25/principia_scalae/RESULTS.json
```

Results on 2026-12-25: **11 new + 15 parent tests PASS** (26 in one
discovery run); both receipts reproduced with empty diffs. Ran on an
isolated local reconstruction of the parent research probe, receipt and
tests fetched at the exact parent commit; new tests and files added there.
The available full checkout was on a different research branch; direct
git remote access returned a TLS certificate validation error. The full
repository test suite, provenance gates and Lean verification were NOT
run against this exact branch. Remote publication uses the GitHub
connector's fast-forward commit path; no TLS bypass or force push.

The new tests independently compute alternating additive cubes against
the factored difference, verify exact valuations and old-state transport
using Fraction, brute-force orders including prime sets not in the
ternary example, and check the finite van der Corput inequality with
numeric slack. The receipt is a deterministic regression observation.
All universal statements are supported by paper proofs, not finite
measurements. No external priority or peer-review claim is made.
