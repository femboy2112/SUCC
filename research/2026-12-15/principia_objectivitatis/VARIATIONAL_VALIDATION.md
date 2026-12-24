# Variational validation — OB-07–13

Executed locally with Python 3 (standard library), command python variational_probe.py, exit 0 after correcting the initial negative-exponent float bug (tail evaluated as exact Fraction division) and reducing the exhaustive seed check to B=2. The final executed probe blob is 856e633135083d2231702656343c1e2d73a0c6f0. Every assertion is exact Fraction/integer arithmetic; floating point appears only for display of the family optimizer.

## Finite minimizer at theta=1 (rounded display from exact fractions)

| N | lambda_N | canonical action | exact improvement, rounded |
|---:|---:|---:|---:|
|8|0.03265642|9.85989058|0.00855709|
|32|0.02346368|9.86032875|0.00716710|
|128|0.01762499|9.86035446|0.00556765|
|512|0.01396549|9.86035604|0.00444772|

All four rational quadratic identities checked. Endpoint-preserving two-tap edits at n=2,8,32,128,512 all strictly reduce the action and preserve strict local monotonicity. At n=2 the exact saving is 336178402471/166007522419200 with edit t=20371/30368800.

## Low-amplitude lock

All nine B=2,3,4,8,16,32,64,128,256,512 have a dyadic locking witness in [0,16^-B), eta=1/64. At B=2 depth J=5, exactly 8 of 4096 grid seeds lock, independently exhaustively checked. At every other B use J=2B+2 and obtain exactly 128 locking seeds by exact interval counts. All witness clock phases satisfy the circle lock and all difference denominators are powers of two. This tests odd-primary invariance algebraically, not by enumerating primes. It does not assert that raw two-step returns lock in this specific control.

## Uniform word and R1 counts (certified by rational endpoint brackets)

| B | L | total grid seeds | robust count histogram for k=0,...,L | raw bad count (<3/16 fraction) |
|---:|---:|---:|---|---:|
|4|1|16|10,6|8|
|5|2|256|100,120,36|64|
|6|3|4096|1000,1800,1080,216|512|

Every completed word occurs exactly once, all robust digit implications checked on the actual raw forced returns. Exact binomial histogram equality. Total seeds: 4,368. Small samples calibrate the proof, not the selected asymptotic.

## Rational tail mutants

At K=2,3,4,6,8 and N=64, all rational coefficients were checked against the triangular recurrence and the first 32 mutant clocks verified exact rational-endpoint telescoping, positivity and decreasing tail. The splice also decreases in these five observed examples (the analytic proof assumes K>=3 for guaranteed large-N splice monotonicity). Coefficients through K=8:

    1/64, -7/512, 55/4096, -595/32768, 8551/262144, -149467/2097152, 3030175/16777216.

No claim that finite tests verify the infinite asymptotic estimates; the paper proofs do that. No independent human review or scholarly novelty audit. Repository root validation and Lean unavailable in this connector-only checkout (git ls-remote failed DNS); no CI claim. No imported paths edited. Main untouched. Full repo required commands remain integration gates.
