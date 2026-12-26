# PRINCIPIA ORIGAMATIS ARITHMETICI
## Anchored inverse families, binary-to-quaternary fold conversion, and ternary-protected finite-word origami

Research only, 2026-12-26. Continuation of SOLENOIDIS ADELICI / GEMINORUM RESONANTIAE (#1093, exact parent 1b6b847fe135912369f22518d340f4abe2334966). Read-only prior TRANSITUS GEMINORUM (#1061, TG-01–08), NEXUS LOCORUM (#1078), GR-01–05 and SA-01–06. Use actual positive odd-to-odd Collatz T(x)=(3x+1)/2^a(x), a(x)=v2(3x+1). All exponents/carries witnessed; no empirical independent-branch assumption. No global convergence, π normality, twin-prime infinitude or physical claim.

**Steelman.** The author's 7→11→17→13 and 15→23→35→53 are not merely two nearby orbits. 3=2·1+1, 7=2·3+1, and 13=4·3+1; 3→5→1 and 13,53 are actual siblings on the branch rooted at 3. The first branch is a direct affine copy of the main inverse root. The key is to characterize the two fold operators and their conversion, identify the unique anchored example, and then lift the fold to arbitrary depth without losing ternary or other prime reports. Multiple-of-three points have no positive odd inverse; they are inverse-terminal anchors, not fixed points of T. Positive fixed point 1 and rational 2-adic fixed point -1/3 of S are distinct.

## OA-01. Exact affine copies of the root branch [PROVED LOCAL]

Define
    R_m=(4^m-1)/3, S(x)=4x+1, B_k(x)=2^k(x+1)-1, B=B_1.
Then S^m(x)=4^m x+R_m=x+(3x+1)R_m and
    3S^m(x)+1=4^m(3x+1), T(S^m(x))=T(x), a(S^m(x))=a(x)+2m.
The fixed positive odd target y has no odd inverse iff y=0 mod3. Otherwise its full inverse set is
    I_(a0+2m)(y)=(2^(a0+2m)y-1)/3=S^m(c)=c+(3c+1)R_m, m≥0,
where a0=2 if y=1 mod3, a0=1 if y=2 mod3, c=I_a0(y). The parity condition follows from 2^a y=1 mod3. All values positive odd and the indicated valuation is exact. Every odd seed x has a unique primitive sibling base c and height m=floor((a(x)-1)/2). Thus the fiber equivalence T(x)=T(y) is exactly equality after repeatedly removing legal S factors (negative exponent allowed only within the positive branch). Primitive seeds have a(x)∈{1,2}; T restricted to them bijects onto the positive odd ternary units. This classifies all one-step sibling folds, not all forward orbit components.

For y=1, c=1 and S^m(1)=R_(m+1). For y=5, c=3, S^m(3)=10 R_m+3=(10·4^m-1)/3, yielding 3,13,53,213,853,... . Because S(x)=x+1 mod3, each sibling branch has one inverse-terminal leaf per three indices, with earliest j0=(-c) mod3 in {0,1,2}. Mark this canonical anchor; indices before j0 can be recovered by legal negative S exponents. In the branch of 5, the anchor is literally c=3, while on the main root y=1 the earliest inverse-terminal anchor is 21. 3 has no odd predecessor, but 3→5→1, so the labels (1-root,3-anchor) are compatible views of this joined inverse tree. They do not assert every Collatz component reaches the root.

## OA-02. Three-place root clock and exact fold algebra [PROVED LOCAL]

The transformation S is a dilation about C=-1/3, and B_k is a dilation about -1. For k,m≥0,
    S^m B_k(x)-B_k S^m(x)=2(2^k-1)R_m.
In particular S B - B S =2. This is an exact signed affine carry, not the same claim as the GR-01 two-word trajectory theorem. Affine maps commuting identically with the affine degree-one map F_1(x)=(3x+1)/2 have the form λ(x+1)-1 (solve the coefficient equality). Actual commutation requires the legal depth-one cylinder; B_k preserves it for the duration stated in OA-03. Affine maps preserving a given T fiber are classified by OA-01, which is stronger than comparing slopes.

The root coordinates are common-place realizations of a single S-step:
* Real: L_R(x)=log_4(3x+1) obeys L_R(Sx)=L_R(x)+1 for positive x. On a branch over y, L_R(x)=a(x)/2+log_4(y).
* Binary: S^m(x)-C=4^m(x-C); v2 increases by exactly 2m. Every entire sibling family tends to the same C in Z2 while the real representatives diverge.
* Ternary: v3(R_m-R_n)=v3(m-n) for distinct nonnegative integers m,n; this follows from v3(4^d-1)=1+v3(d), by elementary binomial induction (LTE). Hence R on Z/3^r is bijective and compatible as r increases. It extends uniquely to an isometric homeomorphism R: Z3→Z3. Its inverse L_3 is a native branch clock, L_3(Sx)=L_3(x)+1. Equivalently by the ordinary 3-adic logarithm, L_3(x)=log(1+3x)/log(4); the finite digit construction proves the claimed map without using analytic logs. Every S-orbit is dense in Z3, independent of its azimuth/large real size; this is density of a branch orbit, not the selected forward T-orbit.

For any c,target mod3^r, there is exactly one index m mod3^r with S^m(c)=target mod3^r, namely L_3(target)-L_3(c). This is the literal ternary branch-angle transport. Real/binary/ternary charts remain distinct with their marks; no cross-place field identification.

## OA-03. Exact conversion from doubling to sibling fold [PROVED LOCAL]

Let x>0 odd and a=a(x); z=T(x). Directly,
    T(B(x))=3x+2=2^a z+1.
For general k≥1 the input B_k(x) has depth one, and
    T(B_k(x))=2^(k+a-1)z+2^k-1.
When a=1, this equals B_k(z); when k=1 and a=2 it equals S(z). Thus the B-coupling is preserved through the maximal depth-one runway and converts into an S-coupling at a depth-two exit. For k=1,a≥3 the next depth at 2^a z+1 is exactly two, since its numerator is 4(3·2^(a-2)z+1), giving T(2^a z+1)=3·2^(a-2)z+1; the carry does not disappear.

Write x+1=2^(r+1)c with c positive odd. For 0≤j≤r, T^j(x)=2^(r+1-j)3^j c-1 and for j<r the depth is one. At exit t=2·3^r c-1 the depth a≥2. The lifted companion B_k(x) follows B_k(T^j(x)) on all those steps. After the exit edge the two endpoints are z=T(t) and w=2^(k+a-1)z+2^k-1. They have the **same next odd child iff k=1,a=2**: the ratio
    (3w+1)/(3z+1)=(A·3z+C)/(3z+1),
    A=2^(k+a-1), C=3·2^k-2,
must be an even power of 2 by OA-01. For k=1,a=2, A=C=4. For a=2,k≥2, A<C<2A so ratio strictly between consecutive powers. For a≥3, C<A and ratio >A/2 (z≥1), so no power. This exhausts exactly the immediate next-child conversion for all k, not eventual coalescence after other carry words.

For k=1 and depth-two exit the two forward seeds merge first at the synchronized step r+2: before exit w>B counterpart; immediately after exit w=S(z)>z. The condition a=2 is equivalent to 3^r c=1 mod4, i.e. c=(-1)^r mod4. Among all positive odd seeds x this set has natural density 1/2: fixed r gives one class mod2^(r+3), total natural density 1/4 among all integers. Summing finite classes with a geometric tail gives O(log N) count error through N. For x>1 in this fold domain, both paths if convergent have equal accelerated stopping time and the larger B(x) has exactly one more ordinary step (exit depth 2 vs1, sibling merge depth b vs b+2). The trivial seed x=1 already is fixed and must be excepted from stopping time comparison.

As a sufficient reduction for the global conjecture, every odd n>1 with n=1 mod4 immediately decreases. For n=3 mod4 write n=B(x) with x<n odd. Half that class meets the fold condition and is known equivalent to convergence of the smaller seed x. These classes cover asymptotically 3/4 of positive odd seeds; if convergence holds on the remaining class, strong induction implies it for all positives. This is a specific finite coalescence reduction, not a density-one convergence claim.

## OA-04. Unique anchored 3→(7,15)→(13,53) seam [PROVED LOCAL]

The author's stronger anchor condition is not simply that two B neighbors eventually become siblings. Demand that starting from B(h), after its maximal depth-one runway and a depth-two exit, the endpoint is exactly S(h). The lifted B²(h) then lands at S²(h) by OA-03.

For h positive odd write h+1=2^m c, m≥1, c odd positive. B(h) has m depth-one steps, followed by t=2·3^m c-1. If its exit depth is 2, the endpoint is (3^(m+1)c-1)/2. Equality with S(h)=2^(m+2)c-3 is equivalent to
    c(2^(m+3)-3^(m+1))=5.
For m=1 the coefficient is 7; m=2 it is 5; for m≥3 it is negative. Thus uniquely m=2,c=1,h=3. The legal trajectories are exactly
    B(3)=7→11→17→13=S(3);
    B²(3)=15→23→35→53=S²(3);
    T(13)=T(53)=T(3)=5=S(1); T(5)=1.
Also B(1)=3. This is the unique positive anchor of this typed short conversion square (arbitrary longer paths or other exit words are not classified by the uniqueness). It explains why 13 and 53 are the first two nonterminal points on the inverse-terminal anchored branch of 3. The anchor 3 itself is not an odd inverse fixed point; -1/3 is a fixed point of S and 1 of T.

## OA-05. All inverse B→S fold pairs and the exact ternary aperture [PROVED LOCAL]

For odd z=1 mod3, the primitive inverse siblings on the two neighboring fibers satisfy
    I_1(S(z))=B(I_2(z)).
Indeed (2(4z+1)-1)/3=(8z+1)/3=2(4z-1)/3+1.
Inverse degree-one steps also commute with B on their legal ternary cylinders. Precisely, I_1^r(t)=(2/3)^r(t+1)-1 is positive odd and all intermediate inverses legal iff 3^r|(t+1) for positive odd t. With t=I_2(z), t+1=2(2z+1)/3, so the full family of B-to-S fold seeds landing at z,S(z) is
    x_r=2^(r+1)(2z+1)/3^(r+1)-1,
    y_r=B(x_r),   0≤r≤v3(2z+1)-1.
These are all such pairs by reversing the witnessed r degree-one and one exit-depth-two word. When z=13, 2z+1=27: exactly r=0,1,2 gives (17,35),(11,23),(7,15). No longer degree-one ancestry exists on that anchored pair. This is the user's inverse-tree geometry and retains the FULL ternary carry.

Every S sibling branch c contains exactly one index class modulo 3^(r+1) with v3(2S^m(c)+1)≥r+1, since S^m(c)=-1/2 mod3^(r+1) is one target of the bijective OA-02 clock. Thus every branch has arbitrarily deep B-to-S ancestry at appropriate lifts; fraction 3^(-(r+1)) of indices support at least r backwards depth-one stages after the I_2/I_1 seam. The difference between consecutive depth classes is exact: one class lifts to three classes, one continuing to an additional depth. For c=3,r=2 the legal index is m=1 mod27, recovering z=13. It is not enough simply to observe residue 1 mod3.

In particular, successive Mersenne neighbors (2^m-1,2^(m+1)-1) with m odd have m-1 initial common depth-one edges and satisfy the conversion condition c=1, m-1 even. They coalesce after m+1 accelerated edges. At even m the a=2 seam is unavailable; this is not a claim of nonconvergence.

## OA-06. Complete classification of finite common-terminal folds [PROVED LOCAL]

For a witnessed forward word w=(a_1,...,a_l), sum A, use original GR affine formula F_w(x)=(3^l x+C_w)/2^A, C_empty=0, C_(w,a)=3 C_w+2^A. The legal odd source cylinder is x=(2^A-C_w)3^(-l) mod2^(A+1). Its inverse on positive odd target z exists precisely when
    z=C_w 2^(-A) mod3^l.
Necessity immediate. Sufficiency: the final inverse is integral by reduction modulo3 and positive odd; remove it and divide the congruence by3 to recover the shorter inverse constraint, induct. This yields the actual marked finite path; no positivity of an arbitrary infinite itinerary is asserted.

For two words w,u of lengths l,k, exponent sums A,D and carries C,E, their common-terminal cylinders intersect iff target residues agree mod3^min(l,k). Then the common positive odd targets are one progression modulo 2·3^max(l,k). Every such target gives a unique pair of positive sources. Equivalently all finite common-terminal relations have the affine form
    y=2^(D-A)3^(l-k)x+(2^(D-A)C-E)/3^k
on the exact legality and positivity domains. Every actual finite coalescence, including unequal lengths, appears in this catalogue (take its witnessed words); the congruence test rejects nonintegral fake relations. Composition through a common marked terminal is legitimate. This classifies finite coalescence, not whether all infinite histories possess a common terminal.

For ANY finite word w of length l, its inverse target class mod3^l has exactly one index class m mod3^l on any sibling branch S^m(c), by OA-02. All j=m+3^l t≥0 produce legal finite ancestors of that branch. In particular choose c=1; S^j(1)→1 for all j, so every prescribed finite valuation word has infinitely many positive integral seeds subsequently reaching 1. Therefore any finite word, even a long initially growing one, is insufficient to certify divergence; positive convergent seeds are dense in the odd binary space. This is a finite cylinder theorem, not density in real natural measure or a proof that every seed converges.

## OA-07. Higher inverse-depth origami and new prime admission [PROVED LOCAL]

Let x execute w of length l, exponent sum A, carry C, terminal y. Try to change y to S^m(y), keeping the entire word and lifting it back to a positive source. The difference
    S^m(y)-y=(3y+1)R_m
has v3 exactly v3(m) for m>0. Thus by the exact inverse target class,
    F_w^(-1)(S^m(y)) is legal iff 3^l | m.
Zero m is identity. For m≥0 satisfying this condition all inverse steps are positive:
    L_(w,m)(x)=4^m x+R_m(3C+2^A)/3^l.
In particular the least positive protected index is m=3^l, with affine multiplier 4^(3^l). This is forced by the retained ternary carry. One additional inherited inverse step triples the minimum fold stride. It answers how root branches fold the deeper forest into affine copies without changing its exact word.

The center of this fold is
    C_w^* = -(3C+2^A)/3^(l+1)=F_w^(-1)(-1/3).
It has exact 3-adic denominator depth l+1, lies in the legal odd 2-adic cylinder of w (its terminal is the odd binary unit -1/3, and 3 is a binary unit), and the conjugated affine map contracts toward it at the binary place. These centers are dense in odd Z2: every positive odd x and its actual finite prefix w of length l gives v2(x-C_w^*)≥A+1≥l+1; such x range densely in odd Z2. No finite binary neighborhood determines a selected infinite positive orbit. The real centers are negative; this is not a new positive cycle or an arithmetic-to-physical identification.

More generally protect prime-report moduli p^e, p≥5, at the original terminal or leaf (the fixed inverse word transforms differences by 2^A/3^l, unit at these primes). The exact minimal positive stride is
    M= lcm(3^l, ord_(p^d_p)(4) : protected p),
    d_p=max(0,e-v_p(3y+1)), ord_1=1.
Necessity and sufficiency: v_p(S^m(y)-y)=v_p(3y+1)+v_p(4^m-1), and preserving the inverse word already demands 3^l|m. At 2, for every m>0 the lifted difference has v2=A+v2(3y+1) independent of m, since 4^m-1 is odd. Thus deep binary marks past this exact threshold prohibit a nontrivial same-word fold even if all odd places are protected. This is a genuinely adaptive prime admission period, not the norm-one cyclotomic lcm or a statistical mixing claim.

Example y=1, first-depth bank (5,7,11,13,17,19) requires ord_p(4) lcm 180 at l=0: +23 gives 1980, +29 gives 13860, +31 does not enlarge. At inverse depth l, take lcm with 3^l. If all prime-to-6 birth levels D_N of SA-01 are protected at y=1, then 4^M=1 mod D_N, so M≥log_4(D_N+1); by SA-04 asymptotically M≥(6/log4-o(1))N. This is a necessary stride cost, not equality or selected escape. An unprotected leaf report or changed source can violate the conclusion.

## Verdict and next discriminator

SURVIVES: affine root copies, canonical inverse-terminal anchors, exact two-fold transition and unique (1,3) ancestral square, complete finite common-terminal catalogue, ternary clock/ramification protection, and prime-bank protected folds. PRODUCTIVE FAILURE: finite words and positive-root inverse forest coverage of all finite binary cylinders do not establish total basin coverage; distinct components or nonterminating itineraries remain possible. The next discriminating probe is the signed carry transition when the doubling fold exits with a≥3, including multi-step conversions beyond the unique OA-03 immediate sibling seam. Seek a provably decreasing ancestral representative or a native selected-orbit obstruction to perpetual carry migration; do not substitute uniform cyclic branch phases for the actual itinerary.
