# Validation and scope

## Pinned source and branch

Direct parent #806 6a08e05910d9badf365d4196c0e2b8e580347166; base tree 64be21c22c6e8a6ec1a55d984d61e47eb68678cb. Inherit #802 151a499ccd120b9e4d5f391b82aa055cd92f7c93, #799 63c60e25323190799a8c66b75da906e0c4f11c8c, #795 ef2b9180, #792 e48e0acc5e7b333689afd8fb834e2e02052fc0b3, #791 9e8c3d0567a378160b764d3e802c0a0b5b989860, #790 838f3ce1dccb4233ec5d6ad54e18f6a2ae5854cb. Read-only #804 64c01df4be0608e41989d6b3e8d4a0913256282a, #800 545affce47ef5d31b882a3ae9de49c339d415d20, #805 7d4ba7c7328ba3f10abc4724ba2ce55d3f8f0d89, #788 35256dda697d99207bd45a22e1b4ec1116b368a1. Main a050f794e65363fd52d619068240e853390bd98a at recovery. No frozen/production source, canonical claims, or ancestor files modified. Field action and detector noise are explicit model choices.

## Executed exact JavaScript replay

    node ward_probe.js

Git source blob f32986c3406a82f5afb25692123c9e65c3df10b4; receipt d4dba3ed36a7fe9cfeb821e7b1a5cd123047cdf4. Function was evaluated directly in the tool runtime; the stored function text is the executed algorithm. Counts from receipt: 1503 Ward vertices, 2505 local gauge action checks, 501 graph characters, 501 mutated-loop character checks plus complete histogram controls, 1503 affine intertwiners, 1503 affine commutators, 1337 actual first births, 1337 actual retarded terminal-charge checks, 4011 local two-exclusion character histograms, 2014 distinct origin frequencies, 128 exact signed-moment histogram cases and two nonpairing controls. Actual shell B=32,64,127,256,511,1024 (2049 source steps using common-denominator recurrence). Actual and hostile moving rational near-lock W values are floating diagnostics, not rigorous phase intervals. The p-bank at B=1024 has 625 primes, all tested origin modes distinct. The first receipt's positive word/covariance bound display underflows to 0 at B=1024; do NOT interpret this as exact zero. Independent log diagnostics below repair the display.

## Independent local standard-library Fraction/cyclotomic implementation

Executed with Python in the local container, independently implemented rational recurrence (not the JS common-denominator state engine), exact modular prime pulses, cyclotomic coordinate-versus-Ward diagram sums, native chain lift enumeration, independent direct CRT word counts. Same reasoner, different algorithms, not independent referee.

    mkdir -p /tmp/succ-noether
    tar -xzf oracle_replay.tar.gz -C /tmp/succ-noether
    cd /tmp/succ-noether
    python oracle.py > replay.json
    diff oracle_receipt.json replay.json

Final counts: 15 exact three-sector diagrams, 15 surviving compiled Ward contributions, 7425 local simultaneous gauge shifts, 2070 native dual-flow lifts, 7344 exact word-bin counts, 2049 literal Fraction source steps, 1337 actual prime births and 1337 retarded charges, 2014 origin frequency orthogonality checks. Both runs agree on all six actual bank sizes and nontriviality decisions. Python log conversion is floating DISPLAY only; counts, residue assertions, and the comparison of error with one use exact integers. The independent diagram implementation uses direct convolution of cyclic group-ring coefficients and checks equality modulo the prime cyclotomic polynomial; it does not numerically cancel phases.

Git hashes of exact locally executed files:
    e51079defaa5d8dca7b6b7bc17a0ea601c76d84b oracle.py
    8d014d32262479d50430daebec696eb1930d36a1 oracle_receipt.json
    bff128fc68588ac618fcb2f9712fcea96ef70c47 oracle_replay.tar.gz
SHA-256:
    2cba4029079e6999dc2d161e52f49d23ec8f4ee72393f29690ac11d9b75fc659 oracle.py
    708c0c0adcdef604833258ba303fa01f70cfc5db26fa3c14b55df65302395d0f oracle_receipt.json
    2b86c5b0bec4f7196c7b8d41263f3c9ca0cc60e54b11f86be327f694fa1f9146 oracle_replay.tar.gz

|B|bank primes|log10 full-word relative bound|log10 cross-moment offdiag bound (h=1, B times sharp two-clock bound)|
|---:|---:|---:|---:|
|32|30|-6.5398567|-3.0974776|
|64|57|-26.6214075|-19.4868107|
|127|103|-66.6006441|-53.3891547|
|256|184|-139.3159618|-115.6536024|
|511|338|-311.3291722|-268.1035215|
|1024|625|-670.7418327|-591.3407116|

These bounds concern the full nonzero-defect comparison law, no extra seed-prefix conditioning. At B=1024, conservative full-order coefficient leakage bound ~0.24551 (not small numerically in this finite regime, although O(1/log B) by proof); actual and hostile near-lock raw Weyl magnitudes 0.01412685 and ~1 are only floating diagnostics. No fitting, Monte Carlo, or claimed empirical Gaussian convergence.

## Claim ledger / steelman–crucible–verdict

- NO-01: variational model and identities, paper proof; actual source-derived spacetime dynamics OPEN. Treat background-source covariance honestly.
- NO-02/03: exact finite Ward compiler, constrained graph, native flow lifts: disclosed within declared finite model; unit loop mutation and independent cyclotomic/direct checks support the derivation.
- NO-04: exact affine and retarded insertion algebra; non-Abelian but metabelian, not physical color. Existing HO/OR and standard algebra credited.
- NO-05: conditional comparison-bank Fourier/word bounds, with inherited PF-05/OR-02 mass; exact count checks and a cardinality converse. No extra prefix, no selected upper estimate.
- NO-06/07: fixed-order moment and joint Gaussian theorem via explicit nonpairing counts, exact origin pairing and reconstruction lower bound. Polynomial histogram probes verify low-order combinatorics and higher-order carry counterexamples; no independent probabilistic referee or simulation of limiting distribution.
- NO-08: exact all-order origin coefficient and calibrated full-interaction power, paper deduction, local root tests and analytic leakage paid; the full coefficient remains OPEN.
- NO-09: classical smoothed information criterion, paper deduction, entropy continuity proof included. No numeric MI estimate or independent replay claimed.
- Refuted as a universal implication: source-independent Ward/closed-loop constraints, separate Gaussian marginals, or reference dephasing alone force selected decay. A same-forcing moving rational lock gives a hostile tape with the same generic theorems and radically different selected pairing. Comparison states are not the literal zero history. This does not refute normality of pi or a proof that uses its distinguished source and full root.

Required root gates per AGENTS.md were NOT executed: no full repository checkout, provenance verifier, full unittest suite, observer foundations / ordinal report root probes, Lean, or CI result in this packet. Prior PR validation is not a new run. No claim of independent referee, merge, release or external publication. The next verdict-changing probe must exploit authentic signed pulse interactions to bound the selected full-order derivative or joint origin covariance, defeating moving-seed locks without assuming the conclusion. Physical GR/QED/QCD, RH, selected pi normality remain OPEN.
