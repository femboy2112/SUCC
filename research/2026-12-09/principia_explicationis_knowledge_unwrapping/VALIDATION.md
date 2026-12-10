# Validation and claim ledger

Pinned parent #809 62ef362b0d8fa0d7a4399d8605fbbaf78549b7da, tree dc9d04c9b091c8ca4617e609b5cae5e914f32e2b. PT-02/03/04 supplies the quadratic identity; #808 and PT-07 supply hostile aliases. No earlier/frozen files changed. The finite reference model and access to calibrated readouts are explicit choices.

Actual executed BigInt replay (stored function evaluated directly in JS tool runtime):
    node unfold_probe.js
Source 1c965496d791f45b6c98037c972cd58cbf4b6863; receipt 0d6d53584d1953edceed6fde135ca1b85cfc4a6e.
84 exhaustive finite fold cells, 336 members, 168 branch separation checks (12 precision/valuation settings); 56 high-depth square-coordinate checks and 196 isometry pairs through v2(x)=64; 25 observation-intersection cases, 25,600 candidate-filter checks and 20 one-bit mutations, zero reconstruction failures. Exact modular assertions, no sampling.

Independent algorithm, same reasoner: local Python Fraction evaluation of the literal poles with forward zero-seed modular recurrence rather than the stationary-window evaluator.
    python oracle.py > replay.json
    diff oracle_receipt.json replay.json
Actually executed: 2047 paired source transitions, 84 fold cells, 336 members, 168 chiral checks, 126 remembered-bit cells, 504 cross-branch valuation checks. Example 16/496 in receipt. Both Git blobs match local git hash-object:
    1a832de1812b03b4d7fb8c8b6ae108646f8980e2 oracle.py
    1431cfac03df53f1958406d95a87a1e46817d732 oracle_receipt.json
SHA256:
    616fde23c0493000a9165bab23cf99841010ca8fe906123c1a3fd5baeaf54197 oracle.py
    1c42bef0a00503987e14d3567b4c36696e0cfde42a4ab3d8f693a760a6378a38 oracle_receipt.json

First Git tree attempt rejected because of a mistyped blob hash; actual executed source and receipt were intact, verified against local hashes, corrected. No additional source mutation was necessary.

EXPL-01/02: exact elementary affine inverse/precision proof under declared calibration; EXPL-03/04: new paper consequences of PT-04, supported by two algorithmic replays, not independent referee; EXPL-05: finite knowledge accounting and a proposed instrument. Actual late carry coupling OPEN. Countermodels: neutral branches, unavailable historical bit, affine precision loss, PT-07 aliases. Root validation required by AGENTS.md NOT executed (no full checkout, provenance, root unittest, observer/ordinal probes, Lean or CI). No independent referee, source/main edits, merge/release, physical detector, or normality proof.
