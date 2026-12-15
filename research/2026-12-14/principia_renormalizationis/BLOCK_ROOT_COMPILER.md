# Whole-block root compiler — RN-22–23

Continuation of [RN-17–21](TERNARY_ROOTS.md), Main XXX base 4830c1eecf1cbe99955fafebd6b47a60b9930053. Use the literal block B of RN-03, not the accelerated odd-return clock C. RN-21's explicit arbitrarily deep accelerated witnesses have only one block to 1; a meaningful inverse instrument must support variable causal compression. This continuation provides a finite exact minimum over roots with a fixed number of whole blocks. No universal termination theorem, no claim of polynomial runtime. Prior FO-02 and DG-93 supply the accelerated root grammar; RN-05 supplies the single-block inverse.

## RN-22 — classify the root boundary inside each block inverse fiber [PROVED LOCAL]

For a positive odd ternary unit y and terminal displacement s>=1, put Z=2^s y+1, t=v3(Z). Each possible positive odd block predecessor is

    x_r=2^r (Z/3^r)-1, 1<=r<=t.

For t=0 there is no such predecessor. This is RN-03's exact inverse, and x_r decreases strictly as r increases. For r<t its odd payload is divisible by 3, so x_r=-1 mod3: it is an interior unit, not an incoming root. A ternary root can occur ONLY at maximal r=t, and occurs there exactly when

    2^t (Z/3^t)=1 mod3.

The root belongs to the sufficient lane 12j+3 precisely when this condition holds and t>=2 (equivalently its first accelerated gap is 1). Thus the source boundary is the saturated ternary-factor stratum of a block inverse fiber with a final residue orientation guard. Saturation alone is not enough: y=1,s=1 gives Z=3,t=1,x=1, not a multiple of 3. The RN-04 transfer can move from an interior unit to a root, but does not preserve root membership generally across an arbitrary change in s.

**Explicit one-block representative.** Every y in U has a predecessor in the sufficient lane with r=2: select the unique s in 1..18 with

    2^s y=8 mod27.

Then Z=2^s y+1=9 mod27, q=Z/9 is positive odd and q=1 mod3. Hence x=4q-1 is a positive odd multiple of 3 with x=3 mod4 and B(x)=y. Similarly, select the unique s in 1..6 with 2^s y=2 mod9. Then q=Z/3=1 mod3, x=2q-1=1 mod3 is a unit predecessor with r=1. Both exponent classes exist by the elementary order of 2 modulo ternary powers (RN-05). The root construction has exactly two accelerated returns and is a specific whole-block version of the existing lane sufficiency compiler. The interior construction has exactly one accelerated return. They provide a total arithmetic choice of a predecessor, not a proof that an arbitrary starting integer occurs in the inverse tree of 1.

In particular starting at any y in U, take d-1 of the unit predecessors backward and then one lane predecessor. This constructs a marked root x in M1 with B^d(x)=y for every d>=1. The resulting x is an explicit incumbent height H for the minimization below. These paths are not assumed to terminate unless the endpoint y does.

## RN-23 — finite exact block-clock root minima [PROVED LOCAL]

Define P_d(y)=min{x in M:B^d(x)=y} and P_d^lane(y) with M1. RN-22 supplies a legal finite incumbent in both fibers. At any positive odd state n=2^r q-1, its successor satisfies

    B(n)+1 <= 3^r q <= (2^r q)^2=(n+1)^2.

For the first inequality use B(n)=(3^r q-1)/2^s, s>=1; the second follows from 3^r<=4^r and q>=1. Therefore every path from a source x<=H has at chronological position i (1<=i<=d):

    x_(i-1)+1 <= (H+1)^(2^(i-1))=:A_i,
    2^s_i x_i+1 = 3^r_i q_i <= A_i².

Hence r_i<=floor(log2 A_i) and s_i<=floor(log2(A_i²)), both computable exactly by bit length. Use the slightly looser bit length bound in the reference code. At backward depth i, enumerate s up to this bound, compute t=v3(2^s y+1), enumerate 1<=r<=t, and reject x_r+1>A_i. If i>1 retain units only and recurse to i-1; if i=1 retain roots only (with r>=2 for the lane). Retain the smallest resulting x and its witness. When a better x is found, the incumbent height can shrink and all later bounds remain valid, since all possible better witnesses have a source no larger than the new incumbent. Each path is legal by RN-03 and RN-22. Conversely every path with source <=H satisfies these bounds; thus no possible minimizer is missed. The reference also supports an externally supplied height H, returning no source if the bounded fiber is empty.

This provides an unconditional finite minimum without iterating every smaller integer and without assuming termination. The bounds may be enormous and the search is not claimed to be efficient. In particular they do not imply a uniform bound on d. The whole-block asynchronous root aperture is now exact:

    K_h(n)=min(n, P_j(B^k(n)):1<=j,k<=h),

and similarly for the lane. No odd root is in the image of B, so terms with exactly one zero clock are impossible. Strict decrease of K_h is an authenticated smaller-root certificate with unequal block clocks. As for RN-20, universal variable-h strict descent for lane n>3 would be equivalent to Collatz; root 3 satisfies B(3)=1 and serves as base. Do not identify the two clock apertures. E.g. RN-21's hostile accelerated families all have B(n)=1 and therefore P_1(1)=3 gives a strict lane reduction whenever n>3. Conversely RN-06's endpoint-minimal Mersenne family refutes universal equal one-block descent among all odd states; root-only membership is an extra condition. No proof that any fixed whole-block asynchronous horizon suffices or fails on all lane seeds has been supplied here.

## Validation and boundaries

Exact JS BigInt function executed in isolate, source serialized and fetched byte-for-byte, blob 478098c615250fc893105d7bc8aca06e0a84fe79. Raw block_root_receipt.json. The bounded minima were compared to literal exhaustive root enumeration through height 16383 for unit endpoints <=511, at depths 1 and 2 and both root types: 684 comparisons. 342 explicitly constructed lane incumbent witnesses replayed, 44 unbounded-minimum witnesses on endpoints <32 replayed, 2037 legal inverse branches checked against the saturated-factor root classification. No second implementation of this new block minimizer or full suite run here. The accelerated compiler has its own separate Python oracle.

RN-22–23 PROVED LOCAL by the inverse identity and exact height bound. Saturation without orientation REFUTED by x=1 above. Universal finite grammar coverage OPEN. Next discriminating target: sharpen the expensive height envelopes, exploit root-saturation in intermediate unit branches, and prove a source-conditioned certificate budget that defeats the actual unresolved lane sources rather than merely finding an equivalent representative at an arbitrary depth. A useful negative result would be a proven family defeating a proposed fixed block horizon, not a finite census extrapolation. All new certificates retain the original integer, two causal clocks, and the exact common endpoint. Full checkout/provenance/root tests/foundations/ordinal/Lean/hosted CI unverified; draft only.
