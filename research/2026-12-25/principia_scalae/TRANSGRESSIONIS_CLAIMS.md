# Local claim ledger — TRANSGRESSIONIS PRIMARIAE

Scope: [TRANSGRESSIONIS.md](TRANSGRESSIONIS.md), pinned parent
`eb57a1b908c93f5c4d9c2a88137f1fede8b080ab`. Local research claims;
no canonical theorem or registry promotion.

| Claim | Status | Domain/proof and discriminating control |
|---|---|---|
| TG-01 | PROVED LOCAL | All signed BBP arrivals, monotone historical lcm, compatible exact numerator states modulo M L_n; division recovers rational floor residue and exact fractional state, including precision a+m for the ternary component. Independent Fraction comparisons and compatible-refinement checks. |
| TG-02 | PROVED LOCAL | Static critical primary fiber, exact floor-bin counts floor(K/M) or ceil(K/M), uniform complementary-lift conditional TV bound. Actual conditional lift distribution not assumed; full CRT witness is needed for unique resolution. |
| TG-03 | PROVED LOCAL | For every return divisor M of 16^d−1 exact completed word residue differs from raw rational-floor word by adjacent cyclic carry. Sparse transition TV bound, telescoping signed correction, low-harmonic transfer even at growing lag. Full conductor collapses only two extreme words; nonreturn mutation and persistent bit controls. |
| TG-04 | PROVED LOCAL | All N,d, no sparsity assumption: bidirectional collision comparison and constant entropy loss log 3 on return residue, log(b+1) word lift. Hostile correlated correction controls. |
| TG-05 | PROVED LOCAL / EQUIVALENT GATE | Subexponential excess of native return-word collision probabilities at unbounded d in ordered two-limit regime (or suitable all-N diagonal) is sufficient and necessary in the stated return banks for base-16 normality. Finite diagonal obstruction explicit; constant-digit control fails the gate. Not an estimate for π. |
| TG-06 | PROVED LOCAL | Fixed prime bank has vanishing logarithmic return-conductor share. Prime d≥7: K_d=(16^d−1)/15 has primes p≡1 mod 2d and near-full log size. Nonnegative conditional pair-collision excess by CRT expansion, order-independent telescoping total. Uniform-marginal countercontrol has positive conditional excess. |
| TG-11 / G0 / TARGET PS | OPEN | Need an arithmetic bound on authentic conditional pair survival or subexponential total collision excess; the exact critical-state transducer, carry comparison and finite receipt do not prove it. |

Disclosed: local proofs under explicit hypotheses. Observed: exact
finite numerical receipts, including diagonal collision contribution.
Refuted: recovery of the floor from the critical primary component
alone without its complement; inference from separate prime marginals
or mere source uniqueness; discarding nonreturn carry. Dark: limiting
joint collision excess of the literal zero-origin selected history
at prime word lengths. Lamp: large-primary conditional excess
estimates with retained complement and chronology, not generic
marginal uniformity. No physical gauge-field claim.

## Verification

From the repository root:

```sh
python -m unittest discover -s tests -p 'test_principia_*.py' -q
python research/2026-12-25/principia_scalae/transgressionis_probe.py | diff - research/2026-12-25/principia_scalae/TRANSGRESSIONIS_RESULTS.json
(cd research/2026-12-25/principia_scalae && sha256sum -c SHA256SUMS)
```

2026-12-25: 86 ancestral + 11 added = 97 focused tests PASS on
the isolated parent packet. The remote parent checksum manifest
matches the prior reconstruction, every file in that manifest
verified before edits, and all seven parent test files match
the pinned remote contents byte for byte. Exact finite integer
transducer uses no external π digits; independent Fraction
and analytic floor brackets validate selected tests. The 4096-start
receipt includes the finite diagonal and off-diagonal counts;
large-d rows are sample-size dominated, not evidence of nonnormality
or normality. Full repository / Lean / CI gates not run or claimed;
generated catalog refreshed incrementally from the pinned catalog.
