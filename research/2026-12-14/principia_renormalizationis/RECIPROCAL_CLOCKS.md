# Reciprocal clocks — multiblock endpoint fibers and asynchronous descent (RN-09–10)

Continuation of [RN-01–08](README.md). Use the same actual positive odd carrier and block B(n) from RN-03. No new stochastic source. This distinction is motivated by the observed 31 trajectory: equal block depth is not the only legal way to establish common future. The block clock counts maximal 1-run/0-run pairs, not ordinary Collatz steps. An identity at different block times is legal if both paths are authenticated.

## RN-09 — cofinal common-future filtration [PROVED LOCAL; universal closure OPEN]

Define for h>=0

    F_h(n)=min{x positive odd : B^h(x)=B^h(n)},
    J_h(n)=min{x positive odd : exists j,k in [0,h], B^j(x)=B^k(n)}.

Both minima exist and are <=n because x=n is allowed. They can be computed at finite h by enumerating odd x<=n, so there is no infinite search hidden in the definitions. For F_h, equality at depth h propagates to h+1, hence F_(h+1)(n)<=F_h(n). For J_h the witness set increases directly; J_(h+1)(n)<=J_h(n) and J_h(n)<=F_h(n). A strict inequality J_h(n)<n is a valid smaller-source certificate: deterministic common future makes the two convergence verdicts equal. In particular direct descent B^k(n)<n is included by taking j=0. A smaller predecessor B^j(x)=n is included by taking k=0. Neither requires synchronizing artificial equal block clocks.

A least positive bad source n>1 would have J_h(n)=n for every finite h. Conversely if every n>1 has some finite h with J_h(n)<n, strong induction proves all positive odd n reach 1, hence all positive integers do. The reverse implication holds too: if Collatz is true, each n reaches 1 after finitely many blocks, so J_h(n)=1 eventually. In fact the same eventual statement holds for F_h because B(1)=1. Thus unbounded cofinal fiber minimization by itself is an equivalent criterion, not a reduction in the universal arithmetic burden. Its useful content is a finite lower-source certificate that can precede direct descent.

For each fixed aperture H, form the joint clock table of pairs (x,j) with odd x<=H, 0<=j<=h; record B^j(x) and the original mark. Group by actual endpoint. The minimum source in each group, then the minimum across the endpoints visited by n, gives J_h(n) exactly for n<=H (larger x cannot lower the minimum). This is a finite inverse-image instrument, not an assumption of independent witnesses. Retain the witness pair (x,j;k,n) for any individual certificate, not only the histogram. The independent probe computes minima and aggregate survivor counts; the explicit 27/31 pair is recorded below.

The equal-clock test in the receipt retains n>1 if, for all j<=h, F_j(n)=n and B^j(n)>=n; since F_j is nonincreasing only the direct-height tests need explicit history. The asynchronous test retains n>1 iff J_h(n)=n. Every excluded source has a smaller common future, but these counts are finite results, not probabilities of convergence or proofs for unexamined sources.

## RN-10 — upstream arithmetic aperture and the 31 certificate [PROVED LOCAL]

The inverse compiler RN-05 can be applied upstream to the seed n itself, not only to its first block endpoint m. For n a ternary unit, define t_s=v3(2^s n+1). If t_s>=1, the smallest positive odd source with endpoint n and terminal displacement s is

    p_s(n)=2^t_s (2^s n+1)/3^t_s -1.

This is RN-04 applied to the upstream inverse fiber. Its strict descent test is exactly

    (3/2)^t_s > (2^s n+1)/(n+1).

A convenient sufficient condition is 3^t_s >= 2^(t_s+s), since the right-hand side is strictly less than 2^s. This excludes any such n>1 as a least bad source. For n divisible by 3 there is no upstream B-predecessor at all (RN-03); the branch is not an applicable certificate there. The full exact one-block asynchronous minimum is the minimum of n, B(n), the bounded inverse minimum of n (if it exists), and the bounded inverse minimum of B(n), all bounded by n where applicable. These four cases correspond exactly to (j,k) in {0,1}^2. A direct endpoint B(n)>n contributes no strict certificate; allowing it in the minimum is harmless.

Examples:

* s=1, t_s>=2 iff n=4 mod9. In that congruence class, already the r=2 predecessor (8n-5)/9 is a positive odd integer strictly below n (n>1). Among n=3 mod4 this excludes n=31 mod36. For 31, 2*31+1=63=3^2*7. Thus p_1(31)=27, with r=2,q=7,s=1 and B(27)=31. In chronological shortened ticks, 27 -> 41 -> 62 -> 31. This certifies equality of convergence verdicts, not that 27 has converged without its own certificate.
* s=3, t_s>=6 iff n=91 mod729, since 8*91+1=729. Here the r=6 predecessor is smaller; n=91 gives 63. The full r=6 growth block of 63 is the Mersenne example from RN-06. These residue apertures are explicit families of strict upstream certificates, not a coverage theorem.
* 27 is divisible by 3, so it has no upstream odd block predecessor. This does not make it a counterexample, and the other common-future tests remain available.

### 31: equal-clock obstruction versus asynchronous repair

Direct literal block replay gives

    31, 121, 91, 103, 175, 445, 167, 283, 319,
    911, 577, 433, 325, 61, 23, 5, 1.

The first 12 endpoints are all >=31, and exhaustive enumeration of every positive odd x<=31 (included in the larger oracle) proves F_h(31)=31 for h=1..12. Equal-clock one-block descent was already refuted by the infinite family RN-06. Here the equal-clock multiblock filter fails through depth 12 for an actual terminating source. But J_1(31)<=27, and enumeration gives J_1(31)=27. The *asynchronous* certificate is strictly earlier than direct forward height descent at block 14. This is the load-bearing distinction: causal compatibility is equality of the witnessed endpoint, not equality of computational time.

### Finite aperture results

Independent Python standard-library oracle uses literal shortened parity steps, not RN-03's closed form or RN-05's modular exponent lifts. For all 65,536 positive odd seeds below 2^17, exact prefix tables give:

| h | Equal-clock endpoint fibers | Equal-clock live | Asynchronous live |
|---:|---:|---:|---:|
| 1 | 32981 | 12507 | 10394 |
| 2 | 20785 | 5258 | 4151 |
| 3 | 15782 | 3297 | 2242 |
| 4 | 12133 | 2249 | 1406 |
| 5 | 9641 | 1566 | 926 |
| 6 | 7774 | 1132 | 644 |
| 7 | 6369 | 819 | 453 |
| 8 | 5224 | 613 | 327 |
| 9 | 4331 | 478 | 248 |
| 10 | 3597 | 362 | 191 |
| 11 | 3006 | 278 | 154 |
| 12 | 2535 | 216 | 118 |

The counts include all x<n within the relevant aperture. They are not extrapolated to all positive integers. The live counts exclude 1. No claim of optimal clock choice or asymptotic decay. See [receipt](RECEIPT.md).

## Verdict / next probe

RN-09 and RN-10 PROVED LOCAL as specified; census OBSERVED-FINITE, exact reproducible. RN-09 is a closure criterion equivalent to Collatz; no proof of finite-horizon universal coverage. Equal-clock completeness at h=12 is REFUTED by 31; arbitrary fixed h remains a separate question. The natural next lamp is a source-conditioned multiblock inverse compiler that allows unequal clocks, and uses ternary congruence lifts plus actual height bounds to avoid enumeration of all smaller seeds. A genuine new theorem would bound the unresolved asynchronous sector by arithmetic structure, not count a finite bank or silently treat its endpoints as independent. A proof that a fixed h fails must supply a witness family for that h; do not extrapolate the finite table.

CUCC stores the actual endpoint with both clock labels, the source tags and any distinct costs. The legal common future is the relational invariant. No physical ER=EPR, quantum or thermodynamic inference follows.
