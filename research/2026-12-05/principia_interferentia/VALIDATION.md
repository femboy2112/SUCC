# Validation, provenance, and scope

Parent PR #700 (research/curvatura-prime-birth-cancellation-2026-12-03), exact head c9e3f988e7661bc90ce43af398dc6fa8acea8ab2 at branch creation. AGENTS.md reviewed. No main, frozen baseline, historical source, or canonical implementation modified. This research-only continuation uses original four-pole BBP forcing and the literal zero seed; source mutations occur only in explicitly labeled paper countermodels. SQ-06–08 and BC-01–03/07–09 are inherited rather than silently rederived. All selected numerical bounds concern raw return phases, not the completed approximation alone.

## Executed first probe

Run node probe.js. The function was executed in the V8 tool runtime, then the function source and JSON result were committed; both were fetched at commit 5e2af3494ce94e0c24b7838ae0b519e84da9be02 and matched the uploaded text exactly. The standalone Node entry point was not separately run after checkout; there was no checkout. The program needs only standard BigInt operations.

The source x is enclosed using M=65584 terms, each rounded down at scale 16^(M+4). The polynomial reduced rational expression equals the original four signed poles by common-denominator multiplication; the code checks the equality at n=1,...,128. The sum of truncation errors is below M scaled units. The remaining infinite positive tail is at most 16^-M r(M+1)/15 by source monotonicity, rounded up in the code. The enclosure is transported to the completed returns (16^d-1)16^n x and then to the raw V_n by the inherited one-sided SQ-08 delta_B bound. The 80-bit floor grid introduces at most one further grid unit. Each raw phase is within the same one-sided lifted interval from its grid anchor, modulo one; consequently pair circular distances differ from anchor distances by at most the padded width, not twice that width. Strict integer comparisons at radius +/- pad certify lower and upper ordered counts. Subtract within-block counts computed at the SAME radius on the same grid, so both bounds apply to the cross-block count.

For B<=1024, a direct modular zero-seeded recurrence with exact common denominator gives independent phase values and cross-checks the enclosed counts. The sorted sweep is compared to a brute pair walk at B=256 and in 1320 synthetic cases, including duplicate positions, antipodal boundaries, and padded thresholds. The finite uniform/locked controls have N=128, K=N, counts 128 and 16384 respectively. All of these tests passed. The mesh inequality H sum L_j^2<=N^2 is checked for every row. H is determined by the prime partition alone; the additional K=N counts are diagnostics, not the theorem's mesh choice.

The 20 configurations (five B values, two p values, two radii) all have coincident certified lower/upper counts. In particular:

| B | p | N | H | C_cross(B,H) | H C_cross/N^2 (display) |
|---:|---:|---:|---:|---:|---:|
|256|1|256|32|4068|1.986328125|
|1024|1|1024|64|32632|1.99169921875|
|4096|1|4096|128|260558|1.9878997802734375|
|16384|1|16384|512|1047872|1.9986572265625|
|32768|1|32768|1024|2096288|1.999176025390625|
|256|4|64|32|224|1.75|
|1024|4|256|64|2008|1.9609375|
|4096|4|1024|256|8318|2.03076171875|
|16384|4|4096|512|66216|2.020751953125|
|32768|4|8192|1024|130850|1.996612548828125|

B=32768 is beyond the immediate parent's largest shell B=16384. It is an extension holdout relative to that parent, not a guaranteed blind holdout relative to all historical SUCC experiments. The K=N counts there are also exact: p=1 all 97736, cross 64962; p=4 all 24584, cross 16392. The logRatioUpper field is a floating diagnostic of the ALL-pair count, not a rigorously rounded logarithmic bound or the cross-pair statistic. The pair counts themselves are integers certified by the enclosure.

## Executed second, independent arithmetic route

Run node residue_probe.js. Reconstruct each source term directly from the original four fractions, using exact signed rational addition, instead of the reduced numerator formula. Replay the actual zero-seeded recurrence modulo the common denominator, select primes by trial division rather than sieve, and walk all centered earlier-block pairs directly. Check fresh-prime valuation, the zero earlier primary components, nonzero current primary component, strict boundary, and recover each one-sided count from the corresponding tent mass by modular inversion. This route deliberately shares the specified source, stratum and partition rule (necessary common provenance), but not the phase-enclosure or sorted-sweep implementations. It is a separate algorithm, not an independent human reviewer.

Eight configurations (B=256,1024, p=1,4, K=H or N): 6,360 one-sided congruence checks, of which 3,152 are strictly beyond the first sample of the birth block, with 1,178,812 unordered earlier-block pair visits summed over the repeated configurations. All passed. All eight aggregate cross counts exactly match the first receipt. The second code and JSON were fetched at ba857eed704de4880c4dbc67a9e932ea409c8b8c and matched the uploaded executed function source and result exactly.

## What was not verified

- The actual asymptotic source bound TARGET PI remains open, as do G_B=o(1), R0, base-16 normality, and RH. The finite counts do not establish any asymptotic bound or a statistical confidence level.
- No source-selected upper bound follows solely from the new residue identities. The normal sparse-edit countermodel and non-authentic locked seed are proved on paper; they are not executed independent full-orbit tests.
- The finite canonical stride p=4 has b=65536; H<=1024 in these fixtures, so the spectral ray bank has only its first generation even for h=1. The data test the proposed arithmetic count, not deep asymptotic amplification. The p=1 bank is also short. The finite inequality can be vacuous.
- Local full repository/Lean CI was not run. A git ls-remote attempt failed with DNS resolution for github.com; the GitHub connector was available. The exact finite programs ran in V8 without a checkout. No claim of external mathematical peer review or independence of shared mathematical hypotheses.
- Before merge, perform standard repository validation, inspect the inherited SQ-07 proof and BC-02 mesh proof against the pinned parent, review the new lemmas, reproduce both probes in an ordinary Node checkout, and test new predeclared shells (including non-aligned B for the all-shell quantifier). The current probe covers B divisible by p. Any fixed H failure in the stronger sufficient condition is not evidence of nonnormality.
