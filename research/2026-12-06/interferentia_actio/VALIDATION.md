# ACTIO validation receipt and provenance

Pinned parent: PR #702, exact e860b161744da810822ab0e791c71e50cea63044. AGENTS.md reviewed. Other read-only research donors: #698 at 2e5bd2bfd8075b58c7c74ced7dd1d32788d4aeb5 (SQ-03,06–08); #697 at 0ba55f26145d92fcfae17cb6d9d9470210a1b11e (UD-01–04); #699 at b8a4aa2dca386e59ec9d8baea18e305ea8ab2 (CD-01–04); #700 at c9e3f988e7661bc90ce43af398dc6fa8acea8ab2 (BC-02/03/08/09); #702 PI-01–07. No canonical source, archive, production path, main, CI, or formal file modified. No changed seed in selected data.

## Exact source and entropy route

Executed the function in probe.js in the V8 tool runtime, committed that source with standalone entry point and the actual JSON output, and fetched both at da5de381273641e577fa2d2e18baef5c17a7eb23: byte-for-byte text equality. The ordinary Node entry point was not separately executed in a checkout.

Compute x from M=98354 terms of the original four poles (direct common numerator, not a digit file). Round each positive term down at scale 16^(M+4); the sum truncation error is below M scaled units. The remaining positive BBP tail is at most 16^-M r(M+1)/15; round this up in the same integer grid. Complete returns using (16^d-1)16^n x, then transport to the raw return by the one-sided SQ-08 bound delta_B. The pair circular distance differs from the 80-bit grid-anchor distance by at most the common interval width, as both points are in one-sided arcs of that width. A sorted circular sweep with strict radius +/- width gives integer lower/upper pair counts; use the same thresholds to subtract within-block counts and certify distinct-block counts. No coincident-boundary assumption needed.

For completed cylinders, certify the floor at both endpoints of the high-precision source enclosure, then reduce mod b^m. All word floors agreed; no unresolved cells. The shell starts are B=257,1025,8193,32771,49153, all deliberately nonaligned to the canonical p=4 clock; actual first sampled time n0 is retained and a=0 throughout. The mesh is forcing-selected, not phase fitted. The strict inequality H delta_B<1/2 is checked in integer arithmetic, as are H sum L_j^2<=N^2 and the exact cylinder-collision comparison.

Entropy calculations use integer enclosures at scale 2^48. For x>=1, write x=2^k t, 1<=t<2; ln x=k ln2+2 atanh((x-2^k)/(x+2^k)). For ln2 use atanh(1/3). The 24 positive Taylor terms are individually rounded down; their omitted tail is <=2*(1/3)^49/[49*(1-1/9)], which is below one scaled unit. Upper padding 25 units is sufficient; sum/multiply/divide endpoints outward in integer arithmetic. The JSON nats endpoints and A values are numeric display conversions; the assertions use integer bounds. Counts fit exact JavaScript integers for the declared fixtures; not an unlimited-horizon implementation.

Synthetic controls: exhaustive 1024 length-10 binary strings, eight chronological starts with three-action future words, 3072 finite AC-8-style entropy inequalities certified by disjoint log enclosures (no unresolved tests), exact shift-TV and subadditivity checks; 10 rational biased-Bernoulli depths verify Q_m=(5/4)^m; alternating law has positive mutual information despite uniform one-symbol marginals. These are finite calibrations of paper results, not independent evidence about pi.

Ten source rows: 18 finite entropy inequality checks certified, no unresolved cells or pair counts. Actual normalized counts (rounded only for display):

| B | stride | N | H | exact cross pairs | A |
|---:|---:|---:|---:|---:|---:|
|257|1|257|32|4134|2.002877|
|257|4|64|32|232|1.812500|
|1025|1|1025|64|32702|1.992079|
|1025|4|256|64|2010|1.962891|
|8193|1|8193|256|523838|1.997796|
|8193|4|2048|512|16382|1.999756|
|32771|1|32771|1024|2096596|1.999104|
|32771|4|8193|1024|130868|1.996400|
|49153|1|49153|1024|4714976|1.998386|
|49153|4|12288|2048|146614|1.988580|

The last shell is a new extension relative to the immediate #702 frontier B=32768, not a guaranteed blind holdout relative to all project history. At the latest p=1 row, completed three-hex-digit histogram has all 4096 bins occupied, entropy deficit about 0.04045225 nats (marginal component ~0.00045653, total correlation ~0.03999572). This is an empirical finite histogram, including finite-sample bias, not evidence of intrinsic digit dependence or a limiting defect. Canonical p=4 rows have m=1, b=65536 and N<b, hence a large unavoidable finite entropy deficit log(b/N) from support alone. No claim of deep canonical amplification or meaningful finite uniformity bound. The theoretical all-B condition permits m->infinity, but our data cannot reach that limit.

## Independent recurrence route

independent.js computes original four fractions with rational gcd reduction, builds exact common denominator, replays U_0=0 modulo that denominator, chooses birth primes by trial division, and uses brute centered pair distances. For the completed word floors it uses the signed 24-term return tail H_n=sum 16^-j[r(n+j)-r(n+d+j)] with remainder <=16^-24 r(n+25)/15, outward rounded. This is independent of the global fixed-point sum, floor-grid and sweep implementation, sharing the source contract and partition rule. Four nonaligned rows (B=257,1025 and both strides) reproduce all pair counts, cross counts, cylinder collision counts and histogram support sizes exactly. No claim of independent proof review. Source and receipt exact readback at a89bb491f81116211f25307a09dbbba24fee0e31.

The initial script also checked nested finite fibers and a local XOR causal cone (1024 fiber configurations and 640 outside-cone comparisons). Its extra displayed ratio assertion was tautological (identical expressions on both sides), hence it is NOT a valid independent validation of the information identity and is excluded from the evidence count. The initial executed artifact is retained for provenance. The following separately executed mutation-calibrated probe supersedes that assertion.

## Information ledger and transport probes

boundary_probe.js: two independent finite routes (joint likelihood-ratio counts and weighted entropy decompositions) use exact prime exponents of rational likelihood ratios, with unnormalized weights. Across 8192 models of three binary reports on four states with two fixed priors, all conditional chain identities and independent entropy checks agree; 512 duplicate-report controls and 1024 known constant-action cases give zero conditional gain. Replacing conditional mutual information by unconditional information fails in 5344 cases. Exact source/output readback c894e64632507f08a278d0968d785d487b659fef. Counts overlap; no assertion of physical information/energy equivalence.

transfer_probe.js: exact KL chain in 135 two-state rational-channel cases, 25 stationary-reference cases, 60 deterministic cases (30 bijective, 30 mergers); 84 reject the mutation dropping the reverse conditional loss. Exact source/output readback 7a223c68d8c42d2cd507bc05d4c480bfb78c99d5. Counts overlap.

## Boundaries and next tests

- git ls-remote https://github.com/femboy2112/SUCC.git refs/heads/main returned 128, "Could not resolve host: github.com" in the local container. The live connector was available. No local full checkout, root test suite, provenance script, Lean, or hosted CI results are claimed for this branch.
- The actual asymptotic count upper bound TARGET AC, fixed signed G_B, R0, pi normality, and RH remain OPEN. The new estimate is a weaker sufficient requirement, not a proved bound, and the positive-real singularity theorem is for invariant cluster laws. No zeta-zero or physical energy connection is claimed.
- Strong hostile controls from #700/#702 remain mandatory: locked seed, rational horizon shadows retaining primary data, and normal sparse-edit stream failing the stronger moving-mesh condition. They are inherited paper/finite constructions, not rerun here.
- Before merge, run AGENTS.md gates and ordinary Node replays, independently review the finite entropy/coupling bounds and AC-09 Pringsheim argument, and seek an actual zero-seed real carry inequality with subpower slack. New probe calibration: test changing kernels/reference in AC-11, increase synthetic invariant depths; predeclare fresh shell starts and retain ambiguous intervals and complete source provenance. Do not infer asymptotics by regression on these finite A values.
