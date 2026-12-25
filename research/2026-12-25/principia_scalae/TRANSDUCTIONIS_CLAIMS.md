# Local claim ledger — TRANSDUCTIONIS ADELICAE

Scope: [TRANSDUCTIONIS.md](TRANSDUCTIONIS.md), parent AEQUIVALENTIA
`a71f8d974b79ca4b7e3d6d6866b5c1d0ff617cab`. No canonical promotion.

| Claim | Status | Boundary and discriminator |
|---|---|---|
| TA-01 | PROVED LOCAL | Exact rational generator is a 2-adic isometry; zero-origin recurrence reconstructs chronological residue at 4n≥u. Not the binary digit orbit. |
| TA-02 | PROVED LOCAL | No nonzero continuous additive cross-place homomorphism; missing ordinal quotient and decoder success bound. Full finite joint CRT clock is lossless. |
| TA-03 | PROVED LOCAL | Signed 3-primary shell event formula, parity-resolved profile and top-trit cancellation, for a≥max(1,2k−2). Full rational carry kept; no claim that the projected profile is Haar. |
| TA-04 | PROVED LOCAL | TV joint clock/jet law O(2^u 3^(2k−a)), including growing precision when this tends to zero. Finite exact-state and model-count controls. |
| TA-05 | PROVED LOCAL | Exact signed residual and selected-prefix depth q+m, normalized depth a+m. Static floor-mutated projected fibers refute recovery from shallow observations; not alternative authentic seeds. |
| TA-05B | PROVED LOCAL | Correction transition count O(N/log N); density-one rational-floor word residue transfer at ternary return lags d=o(log N). No bound on prevalence of the active bit and no digit distribution assertion. Synthetic activation/deactivation and locked-seed controls. |
| TA-06 | PROVED LOCAL | Oriented endpoint decoding and completed rational-cover product Haar criterion equivalent to normality; uniform ternary prefixes, even jointly with authentic dyadic clock, do not suffice (constant-digit counterexample). |
| G0 / TARGET PS | OPEN | Actual completed oriented word law, or selected absolute fixed-harmonic cancellation, still missing. Source uniqueness and projected mixing do not supply it. |

Disclosed: the local analytic proofs under their explicit hypotheses.
Observed: exact finite rational regressions and shell discrepancies;
these do not certify an infinite arithmetic limit. Refuted: inferring
normality from the demonstrated projected clock mixing, or inferring
sparse active floor bits from their sparse transitions. Next lamp:
couple the moving signed floor residual at critical/deeper primary
precision to the authenticated event frame, or bound the oriented
rational-floor word law on the return-lag rail. No physical inference.

## Reproduction and scope

From repository root:

```sh
python -m unittest discover -s tests -p 'test_principia_*.py' -q
python research/2026-12-25/principia_scalae/transductionis_probe.py | diff - research/2026-12-25/principia_scalae/TRANSDUCTIONIS_RESULTS.json
(cd research/2026-12-25/principia_scalae && sha256sum -c SHA256SUMS)
```

2026-12-25: 74 ancestral tests and 12 added tests PASS on the isolated
reconstruction of the exact parent packet, with all parent packet hashes
verified before editing. Receipt uses rational arithmetic and certified
analytic tail brackets, not external digits. Full-repository/Lean gates
were not run; local catalog entries are refreshed incrementally from
the pinned generated catalog. No CI or proof-assistant success asserted.
