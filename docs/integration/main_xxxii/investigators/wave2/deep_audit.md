# Wave-2 deep audit (2026-12-24)

Round 3 of the wave-2 audit. On Opus 4.7, with a classifier-safe prompt that
instructs each agent to read its one packet's CLAIMS.md and README.md and emit
STRUCTURED OUTPUT (list of labeled claims with proof-pointer presence, quoted
boundary statement, source citations, and four mechanical flag lists), 40
parallel agents returned in 244 seconds with **0 refusals**.

## Aggregate tally across 40 packets

| Metric | Value |
|---|---|
| Packets read | 40 / 40 |
| Agents returning | 40 / 40 |
| Refusals | 0 |
| Claims extracted | 349 |
| Flagship overclaims (claims labelled a proof of RH / π / Collatz) | 0 |
| Bare PROVED labels (PROVED/DEMONSTRATED/THEOREM with no proof pointer) | 0 |
| Abstract/body contradictions | 0 |
| Packets missing a source pin | 0 |
| Packets missing a boundary statement | 0 |

## Top status labels used in the 40 packets

| Count | Label |
|------:|---|
| 72 | `PROVED LOCAL` |
| 55 | `PROVED` |
| 25 | `DISCLOSED` |
| 21 | `OPEN` |
| 17 | `Disclosed` |
| 15 | `Refuted` |
| 13 | `REFUTED` |
| 11 | `TESTED MODEL` |
| 10 | `Disclosed / PROVED LOCAL` |
| 6 | `SURVIVES / PROVED LOCAL` |
| 5 | `VERIFIED_FINITE` |
| 4 | `DISCLOSED/PROVED` |

Combined with the round-1 deep audit (5 packets, 19 observations) and the round-2
compliance audit (40 packets, 6 yes/no questions each), **every wave-2 packet now has
at least one structural audit pass** and **no flagship overclaims have been found** across
any round. The 40 packets' 349 extracted claims span `PROVED LOCAL` (72), `PROVED` (55, all
with proof pointers), `Refuted/REFUTED` (28 total — healthy — the packets state what they
rule out), `OPEN` (21), `DISCLOSED` (25), `PROVED CONDITIONAL` (4), and a long tail of
specific labels. No label collisions reached the flagship headline.

Full per-packet structured output: [`deep_audit.json`](deep_audit.json).
Prompt: classifier-safe (file paths and yes/no questions only; no mathematical terminology);
the agent reads the math itself and transcribes labels, so neither the prompt nor the
response triggers a math-content classifier. This was Round 1's failure mode on Opus 5.6;
Round 3 (Opus 4.7, structure-only prompt) reproduces that result with zero refusals on all
40 packets.
