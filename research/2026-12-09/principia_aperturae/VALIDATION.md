# Validation and next lamp

Parent: #790, 838f3ce1dccb4233ec5d6ad54e18f6a2ae5854cb. Base tree df548a6ef30fa66edc7d9fd4b4b4483b9ef17b7a. Other read-only context: #789 84c5bd79bc81ef5b4c898f68fc05f92c8a1d867b, #788 35256dda697d99207bd45a22e1b4ec1116b368a1. No source files, frozen history, canonical claim ledger, or existing research changed.

## Actual execution

The standalone BigInt JavaScript function in probe.js was evaluated directly in the tool runtime; the exact function text and resulting JSON are committed as the two blobs below. Replay with Node:

    node probe.js > replay.json

Source blob: 377cdb12cb13cb55984a85f5b1f0a5bd354d6b1f
Receipt blob: 52df77a7c08a425b3122a1bff0af5481b8efd538

Counts: 7200 exact finite sieve bounds (small odd-modulus fixtures with arbitrary interval positions, allowed residue constraints and 23 partial-depth examples); 75 exact terminal screen-preserving aliases with prescribed interior blocks; 29880 old activation/binary checks; 75 exact target-block checks. Source uses literal four signed lanes, common denominator recurrence, exact reduced q, actual E0=gcd(E,D_B). Tests cover B=32,64,127,256,511,1024, lambda=1, Q=3/5 bank. At each shell, try five words in three full-depth seed prefixes (zero, middle and last): zero, all-F, repeating 5, selected raw terminal word and a deterministic polynomial pattern. At B=32 no admissible seed in tested narrow intervals; at B=64 all 15 targets found but uniform certificate still vacuous. At B>=127 all targets are certified to exist uniformly for ALL words by the positive exact finite lower bound; only the listed 15 targets were constructed per shell. All scans are deterministic finite tests, not independent samples. No claim that B=127 is the earliest possible threshold.

All relative-error and tail-bound display ratios use log-based floating conversion of exact integers; the comparison with one, optimum of the tested sieve orders, gcd, block readout, prefix containment, and nontrivial tail certificate are exact. Chosen even sieve order searches through 48 or full inclusion-exclusion; it need not globally optimize the sieve.

| B | old fine relative bound | new relative bound | chosen order | all words certified | upper reference probability eta=1/4,h=1 |
|---:|---:|---:|---:|---|---:|
|32|8.54698038e16|8.29580810e8|2|no|1|
|64|1.31980822e19|204.351572|2|no|1|
|127|6.34692742e21|7.87758963e-5|8|yes|1|
|256|1.13326671e38|1.31264851e-10|12|yes|~0.500000000131|
|511|4.97654692e36|2.43364613e-41|34|yes|~0.0312500000001|
|1024|5.84024386e41|1.76314285e-65|48|yes|~0.0001220703125|

Probability entries rounded for display: rigorous bound is the exact rational in APX-05 using the exact epsilon and power of two. Do not round downward and use that as an exact certificate. Fine relative-error bounds differ in normalization from the parent's additive Lipschitz error; both old and new columns here use the same fine-word normalization, so their comparison is valid. No fitted power or claim of exact frequency.

## Scope

Only this isolated replay was executed. No full checkout, root test suite, provenance verifier, Lean, CI result, or independent referee in this packet. Earlier PR receipts are not new runs. The local process that originally crashed is not accessible from the connector; recovered committed state, not unpushed work. The finite proof formulas are reviewed by the same reasoner; a fresh referee should audit the interval decomposition, threshold at equality, and exact numerator readout, and use a distinct rational implementation. Selected pi normality, RH, actual causal source interaction upper bound and full physical GR identification remain open. Next discriminating test: enforce the actual pre-onset zero source boundary in a signed estimate that defeats these exact screen-preserving coherent aliases, rather than invoking uniformity of an unselected prior. 
