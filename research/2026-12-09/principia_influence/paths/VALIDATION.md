# Exact path/influence validation

The standalone command

```sh
python research/2026-12-09/principia_influence/paths/probe.py
```

completed with exit code zero and produced `receipt.json`. It uses Python's
standard library, exact integers, `Fraction`, cyclic group rings, and exact
cyclotomic polynomial division. There are no floating assertions.

| Check | Executed count / result |
|---|---:|
| Direct retarded projection expansion | 1,590 identities |
| Operator composition versus explicit first-return kernel | 23,055 identities |
| CRT projection/operator closure | 180 checks |
| Omitting hidden initial term | 97 detected counterexamples |
| Native variable-grid versus fixed-grid intertwining | 478 identities |
| Literal rational source versus Fourier phase | 2,390 identities |
| No-return boundary formula | 478 cases |
| Exact reduced-forcing prime-power envelope | 684 prime-depth checks |
| Low-band no-return verification | 11,892 checks |
| Hidden initial term after retained transport to the band edge | 11,882 identities |
| Actual 3--5 bank/complement reciprocal transport | 328 identities |
| Current commutator plus explicit endpoint boundary | 76 cases |
| Five-clock influence cocycle | 125 identities |
| Exact uniform character-ensemble orthogonality | 25 identities |
| Coherent lock versus diagonal-influence mutation | powers 1 versus 1/5 |
| Endpoint omission mutation | detected |

No-return native source horizons were checked at precisely
`N=2,3,4,8,16,31,32,63,64,127,128`; the common odd conductor satisfies
`16^N < D_N-1` at all those horizons. This is a finite observation, not an
assertion for every N. PI-04a separately proves the sufficiently-large-N
native no-return corollary from the inherited `log D_N~6N` envelope law and
classical fixed-modulus PNT. That proof does not rely on extrapolating the
scan. The exact first-return theorem remains valid under its stated finite
inequality.

The added envelope check compares every prime p>5 through 8N against the
exact mod-4 prime-power address cutoff. No terminal-state saturation
assumption is used. The band checks cover H=1,2,5,17; their certified no-wrap
lengths are recorded in the receipt. At N=128 these lengths are respectively
277,277,277,276. They are label-graph certificates; the actual source on the
fixed common denominator is only evolved through N=128.

The finite memory cases include exact returns at lengths 1, 2, 3, 5, 9 and 27;
the no-return test is therefore calibrated against actual return cases, not
only against examples in which every kernel vanishes. Initial distributions
in the small-grid memory replay are a declared two-point mixture with weights
1/3 and 2/3. Actual BBP replay uses the literal zero seed.

The exact current test uses `B=3,8,16,23,32`, harmonics `1,-2,3,5`, and
gaps `0,1,floor(B/2),B-1` after deduplication. Both port phases and the binary
word come from the original Fraction recurrence. Phase transport is verified
before constructing the current. The sole small-modulus endpoint mutation is
a separate five-root control, not an alleged altered BBP history.

Mutation discrepancies are reduced modulo the exact cyclotomic polynomial
before being called nonzero; merely seeing unequal formal group-ring
representatives is not used as a falsifier at an evaluated root of unity.

Probe SHA-256:
`43d94640fc1143fb0136a6618eaf9cac70c8c1279b12890499b6c0623de61aa3`.
The receipt also records this hash. This packet does not claim a full-repo,
Lean, provenance or CI result; those are tracked by the integrating root
agent. Same-model agents are reviewers, not independent truth witnesses.

The remaining load-bearing arithmetic statement is a signed estimate for the
actual commutator matrix element, with the zero seed and hidden-initial term
retained. The probe does not establish that estimate or pi normality.
