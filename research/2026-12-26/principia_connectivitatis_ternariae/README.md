# PRINCIPIA CONNECTIVITATIS TERNARIAE
## Root-loop renormalization, least-anchor quotient, native address transport and causal descent

**Research only, 2026-12-26. Stacked on PRINCIPIA SCELETI ARITHMETICI #1099, remote parent 7e0ac23c9031e6e6121948472fbda07707bc45b2 (source tree identical to local f0d468544da448c68013d5318e16e60433b567e2).** The initiating observation: every odd integer can reach an odd multiple of three by at most two sibling moves, and the root anchor is 21. The root reference is the formal inverse/forward loop backtrack, i.e. 1 --inverse T_6--> 21 --T_6--> 1. It is a backtrack of one legal edge, NOT a new directed Collatz cycle. The 21-vacuum, finite ternary addresses, canonical anchor clock, causal incidence/Gram matrix, exact computational Gamma and actual-source Talisman are sewn below without changing the archived source. No proof of universal Collatz or BBP normality.

**Steelman.** Construct a ternary-address decoder which gives a finite legal word to the root, without first simulating termination. The reduced clock should strip only recoverable sibling windings, maintain the signed affine cocycle, and make eventual descent an arithmetic statement. **Crucible.** Separately test real order, 2-adic branch selection, ternary prefix, unwrapped carry, ancestor closure and actual-source readout. A finite address is a residue witness, not a certificate of a rooted inverse address. A constant Gamma mode, two connected anchors, or an always-completing local episode is not basin completeness. The next lamp is specified in TC-08.

## TC-01 — Connectivity reduction and the exact least-anchor fibre [PROVED LOCAL]

Use SK-01 notation: positive odds O, odd ternary units U={y in O:3 does not divide y}; anchors C={x in O:3 divides x}. Set

    T(x)=(3x+1)/2^a, a=v2(3x+1); S(x)=4x+1.
    T(S^k(x))=T(x), valuation rises by 2k; S(x)=x+1 mod3.

All odd sources enter U in one accelerated forward step. For odd y define P(y)=S^h(y), h=(-y mod3) in {0,1,2}. Therefore every component of the undirected Collatz graph contains an anchor. Even sources enter O by finite division by 2. For a deterministic forward map, property "eventually visits 1" is preserved in BOTH directions across each legal edge (including the root loop). Thus all anchors are in a single undirected connected component iff every positive integer reaches 1. Simply reaching another anchor is automatic: S^3(x)=64x+21 is distinct and co-terminal. Being in the same component as an arbitrary other anchor does not show that component is the root component.

For y in U, 2 is a generator of the six units modulo 9 (its powers 2,4,8,7,5,1), hence there is exactly one a_*(y) in {1,...,6} with 2^a_* y=1 mod9. Define

    M(y)=(2^a_* y-1)/3,    M(1)=21.
    C_*={x in C:1<=a(x)<=6}.

M(y) is positive odd, a multiple of 3 and T(M(y))=y with exact valuation a_*. Every positive odd anchor x decomposes uniquely as

    y=T(x), k=(a(x)-a_*(y))/6 >=0,
    c=M(y), x=S^(3k)(c), 3x+1=64^k(3c+1).

The congruence of a modulo 6 and positivity force the nonnegative integer k. Conversely every c in C_* and k>=0 gives an anchor with that y and valuation a_*+6k. Thus f:C->C_*, f(x)=M(T(x)), is an idempotent retraction, with actual integer fibre decomposition x<->(c,k). It is strict numerical descent whenever k>0. Its quotient of a co-terminal fibre never erases the winding: k and a_* reconstruct x, original valuation and ordinary path. All members of a fibre terminate iff their common successor terminates.

**Two anchor clocks.** Define R=P T on C and Q=f R on C_* (Q not the Talisman conductor, denoted aperture below). Since T P=T, T R=T², and R^j(x)=P(T^j(x)) for j>=1. The root of R is 21 because P(1)=21. Every orbit of R comes to 21 iff its original orbit hits 1: if T^m(x)=1 then R^m(x)=21; if R^m(x)=21 then T^(m+1)(x)=1. R is not claimed to be injective. The sharper quotient is

    Q(M(y))=M(T(y)),  y in U;    T Q=T² on C_*.

M and T restricted to C_* are inverse bijections, so Q and T|_U are conjugate including fixed point 21<->1. This is an exact comparison of dynamical systems, not just graph reachability. In particular on the witnessed basin the first-hit Q rank of c equals the first-hit odd T rank of T(c); x has the extra first odd operation, and extra 6k divisions compared with c. This reduces the problem to termination on canonical anchors, but does not assume it. T(x) never lands in C, so R is not a forward first-return to C. A legal undirected lift is x -> y=T(x) -> z=T(y) <- P(y)=R(x); f removes a sibling winding sharing z. Each arrow has its valuation and direction. The root reference is the same reversible edge marked in both directions, zero net holonomy on a complete traversal.

## TC-02 — Root-normalized complete finite ternary address [PROVED LOCAL]

The two constants of the root loop are simultaneous:

    3*21+1=64=2^6, S^3(x)=64x+21.
    w(x)=(3x+1)/64 in 1+9 Z_3 for x in 3 Z_3.

The normalization uses division by a 3-unit, not binary valuation erasure. Define xi(x) as the unique 3-adic exponent satisfying 64^(xi(x))=w(x), equivalently log_p(w)/log_p(64) at p=3. No analytic logarithm is needed in code. For ordinary integer k>=0 the chart is x_k=(64^(k+1)-1)/3. Since v3(64-1)=2, for nonzero integer d the elementary binomial expansion (cube raises valuation exactly one; unit powers preserve it) gives v3(64^d-1)=2+v3(d). Thus

    v3(x_k-x_l)=1+v3(k-l).
    k mod3^m <-> x mod3^(m+1) with x=0 mod3.

The chart is injective on these finite equally sized sets, hence bijective; compatible refinement extends to all of 3Z3. xi is an isometric coordinate after scaling the integer distance by 3. Xi(21)=0 and xi(S^3(x))=xi(x)+1. Finite address of precision m is decoded by testing the three possible lifts k+t3^j. At each digit the journal keeps x mod3^(j+2), x//3^(j+2), index and new digit; no information need be thrown away. In a fibre of TC-01, xi(x)=xi(c)+k in Z3, but integer k is still an independent unwrapped journal. The real slopes of S³, binary slopes, and ternary digit translations have different types.

The ordinary ternary representation of a positive integer is finite. This does NOT imply that xi itself has an eventually zero ternary expansion. If xi(x) were an ordinary nonnegative integer j, equality in Q3 of the two rational numbers would give 3x+1=64^(j+1). At x=3 this is impossible (10 is not a power of 64). The finite values of xi(3) at increasing apertures are archived in receipt.json. This is the distinction between finite residue address, finite integer address, finite legal inverse-word address and full 3-adic completion. The latter three cannot be silently identified.

## TC-03 — Exact valuation-labelled ternary cylinder contraction [PROVED LOCAL]

For anchor x let a=a(x). T(x)=2^(-a) mod3, hence h=2 for even a and h=1 for odd a. The marked branch of R is

    R_a(x)=4^h (3x+1)/2^a + (4^h-1)/3,
    R_a(x)-21=(A_a(x-21)+B_a)/D_a,
    A_a=3*4^h, D_a=2^a,
    B_a=4^h+D_a(4^h-1)/3+21(A_a-D_a).

The formal affine branch is defined on 3Z3, where 2 is a unit, whether or not its extension is the selected integer map. It lands in 3Z3 by the congruence for h. For x!=z in 3Z3,

    v3(R_a(x)-R_a(z))=1+v3(x-z),
    v3(xi(R_a x)-xi(R_a z))=1+v3(xi(x)-xi(z)).

Each formal branch maps 3Z3 bijectively onto ONE cylinder modulo 9, so the induced map on xi is an onto contraction of ratio 1/3 into one cylinder modulo 3. A branch with its valuation label adds one exact digit of target information, and its inverse removes one target digit when the label is supplied. The leading xi digit is (R_a(21)-21)/3 mod3 (xi(x)=(x-21)/3 mod3 by chart at depth 1). Reduction modulo 9 uses only a modulo 6:

| a mod6 (6 means zero) | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| h | 1 | 2 | 1 | 2 | 1 | 2 |
| destination xi digit | 0 | 2 | 1 | 1 | 2 | 0 |

Every digit has exactly two exponent-residue labels, plus unbounded multiples of six. A word of n fixed formal branches maps a whole 3-adic ball onto one depth-n subball with exact contraction 3^-n. There is NO selected itinerary probability in this assertion. Binary legality of a is 3x+1 congruent to 2^a mod2^(a+1); on a fixed finite ternary aperture each a has an arbitrarily large legal positive odd anchor by CRT. Thus no individual fixed finite ternary address determines a, the next digit, or the real slope. Moreover a(R(x))=a(T(x))+2h, so subsequent selected labels are constrained, e.g. 1 and 2 impossible after the first step. Formal branch words cannot all be treated as legal.

**Full carry composition.** For a sequence of actual marks, use homogeneous matrix [[A_a,B_a],[0,D_a]] on (x-21,1). Appending (A',B',D') sends (A,B,D) to (A'A,A'B+B'D,D'D). Keep both terms, matrices and every intermediate x, T(x), h, T²(x), forward/inverse valuations and folding marks. In particular the signed sum A(x-21)+B is passed through the parent CTn signed ternary journal with all quotient fields, not merely its residue. Endpoint certificate:

    D(R^n(x)-21)=A(x-21)+B.
    R^n(x)<x iff (D-A)(x-21)>B.
    |R^n(x)-21|<|x-21| iff |A(x-21)+B|<D|x-21|.

For the actual Q word, append the exact additional folding matrix at each R arrow. If the outgoing winding is k, its centered numerator matrix is [[1,64(1-64^k)/3],[0,64^k]]. The constant is integral because 64=1 mod3. It is not permissible to discard this negative affine carry. The implementation composes both matrices and tests the signed journal for the full Q word, rejecting a changed winding or valuation.

These are exact word-specific descent half-spaces/absolute inequalities. They are not legal on untagged integer interpolations. The multiplier of a branch is A/D and its adelic absolute-value product at 2,3,R is 1, as it is a rational unit supported only at 2 and 3. The affine displacement is retained; product formula for slope does not establish real contraction or conservation of distances.

## TC-04 — Two exact poles, finite growth exit, but net expansion certificates [PROVED LOCAL / REFUTED stronger claim]

At a=6 (h=2) the branch is exactly

    R_6(x)-21 = (3/4)(x-21).
    |3/4|_R=3/4, |3/4|_2=4, |3/4|_3=1/3.

This is the actual root branch, not a slope-only approximation. For x!=21, a=6 iff v2(x-21)>=7, because 3x+1=64+3(x-21). A run of r>=1 such branches occurs iff v2(x-21)>=2r+5, destroying two units of binary proximity and gaining one unit of ternary proximity on each step. It is finite for x!=21. At x=21 it is the true fixed R branch. For a>=5 and x positive anchor, R_a(x)<x except root equality: odd a>=5 has slope<=3/8 and intercept<=9/8, hence strict for x>=3; even a>=6 has slope<=3/4 and intercept<=21/4, and its legal x>=21 (since 3x+1>=64). Equality only at x=21. For a=1,2,3,4 the affine branch strictly increases positive x.

After the first step, a>=3 since a(R(x))=a(T(x))+2h. The only possible continued growth branches are therefore a=3 or a=4, and a=4 is even and forces the next a>=5. Their common pole is -3:

    R_3(x)+3=(3/2)(x+3),
    R_4(x)+3=3(x+3).

For a=3, v2(3x+1)=3 iff v2(x+3)>=4 (3x+1=3(x+3)-8). Each such step reduces v2(x+3) by one and raises v3(x+3) by one. Starting from any positive odd anchor, a=3 can therefore repeat only finitely many times; then either contraction already occurs or there is at most one a=4 step before it. Apart from root equality every orbit R reaches a strict locally decreasing step after finitely many steps; this continues after every such visit. The actual selected growth episode clock is defined with a terminal a>=5 mark, not replaced by a real expected slope. This proves finite exit from pure growth, not global termination. R_3 and R_4 have adelic slope product 1, with both expanding over R. The pole -3 is nonpositive and is not a positive integer Collatz counterexample.

**Unbounded hostile family, including after canonical folding.** Fix an arbitrary ternary address k mod3^m and r>=1. Choose a positive anchor x in the address cylinder x=chart(k,m) mod3^(m+1) satisfying

    x+3=2^r t mod2^(r+8),    t=152*3^(-r) mod256.

CRT permits arbitrarily large x. Then v2(x+3)=r+3, so the first r valuations are a=3. At x_r the shifted coordinate satisfies x_r+3=152 mod256, i.e. x_r=149 mod256. Thus its next valuation is a=6; its actual output x_{r+1}=21+96L for odd L=(x_r-21)/128 has valuation a=5, since 3x_{r+1}+1=32(2+9L). Every node in this whole word has a<=6 and hence lies in C_*. Q equals R along it. The full net endpoint is

    x_{r+1}=3+(3/4)(3/2)^r(x+3) > x.

This is an explicit net expansion of a complete growth/contracting episode in every finite ternary cylinder, even with least-anchor folding and the exact vacuum contraction. It refutes any fixed finite ternary aperture guaranteeing a bounded horizon of monotone real descent, or that every first contraction episode decreases the initial source. It does NOT refute eventual descent. As another independent explicit selected receipt, 63 -> 381 -> 573 -> 861 -> 1293 -> 1941 -> 1461 has valuations (1,3,3,3,3,6), then net increase. The larger family used in the probe verifies 256 varying apertures and arbitrarily long constructed prefixes (lengths 1..64 sampled). For any fixed horizon H choose r>=H to manufacture H growth steps even on an arbitrary finite address. This is the exact obstruction that a finite-window first-hit embedding cannot bypass without a selected multi-episode argument.

## TC-05 — Rooted causal incidence matrix, full ordinary lift and exact recovery [PROVED LOCAL / TESTED MODEL]

On a finite set of canonical anchors with witnessed finite Q paths to 21, take the ancestor closure. Cut the root row, put A[x,y]=1 iff x!=21 and Q(x)=y. Sort by first-hit rank then integer; A strictly lower triangular and nilpotent. This is the finite sparse causal transport operator of the preceding raytrace, now in the quotient chart. Let H be maximal witnessed rank and

    Z=(I-A)^(-1)=sum_(j=0)^H A^j,
    B=Z with root column removed,
    K=B B^T.

A row of B is its ancestral edge-indicator support. The nonroot square block is unit triangular, so affine dimension N-1 is maximal for N vertices. K[x,y]=d(LCA(x,y)), and squared Euclidean distance equals the tree-edge path distance, d(x)+d(y)-2K[x,y]. The inverse reduced Gram is the grounded Laplacian (I-A_*)^T(I-A_*). The spectrum of A alone is zero, so the Gram/Laplacian geometry, not a claim of nonzero transport eigenvalues, is the relevant spectral object. No rooted coordinate is assigned to an unresolved vertex. Sparse parent table is the exact matrix; dense construction is unnecessary.

By TC-01 the Q tree is identical, under T(c), to the accelerated odd tree of the associated ternary-unit vertices. For every Q edge c->q, lift T(c)=y -> T(y)=T(q); its ordinary weight is 1+a(y). For anchor x with fold c, the original ordinary distance is

    d_ord(x) = 1+a(x) + sum_(Q path c->21) [1+a(T(c_j))].

This includes six extra divisions per removed winding. A leading even prefix contributes its exact count. The weighted quotient Gram counts only common *compressed* odd edges: two paths can merge at an even point before the next odd node, so it is not generally the full ordinary LCA. To recover the complete ordinary matrix, expand each marked odd edge y->z into y->3y+1->...->z with every even division, add x->T(x) for every original anchor, and add leading even prefixes. Cut 1, not 21, in that expanded tree. Distinct expanded edges are deduplicated by integer identity, never by quotient coordinate or angular projection. Exact ordinary LCA now includes even merge points. The code builds both parent maps and exports ranked CSVs on demand; no giant matrix is checked into git.

**Finite reconstruction receipt:** seeds 1..250000, canonical representatives of all odd units and every odd anchor in that range. The resulting canonical closure has 157,024 vertices (157,023 independent causal edges), max Q rank 163; the lift containing artificial anchor prefixes has 947,995 vertices. Restriction to the actual original seed ancestor closure recovers precisely 542,755 ordinary vertices, max value 17,202,377,752 and max ordinary first-hit 442 at 230631, with no unresolved seeds. The ranked triples (integer,parent or null,ordinary rank) are SHA-256 identical to the preceding session's direct ordinary-raytrace CSV: 816250a5842a8152e6727b6c408a7bcdf0fdabeb41045fc7630dc101d48cd2ee (JSONL encoding specified in receipt.json). Independent literal arithmetic replay and LCA/set difference controls are included. These figures do not establish any unbounded coverage.

## TC-06 — Loop-normalized computational Gamma, exact ground and signed primal stride [PROVED LOCAL]

Use authentic GC-01 coefficients g_s(j)=(s)_j/j!, implementing finite nilpotent polynomial in the chronological shift. For the witnessed root-cut A above,

    Z_s(q)=(I-qA)^(-s)=sum_(j=0)^H g_s(j)q^j A^j.

This is exact rational for rational s,q, and Z_s Z_t=Z_(s+t), inverse Z_-s by binomial multiplication modulo A^(H+1). The root readout is g_s(d)q^d for a unit impulse at 21; d is Q rank, NOT BBP age. All word labels remain external channels or parallel marked rows. On the root-preserving transport U with U[21,21]=1 and other rows as A, define Pi[f](x)=f(21) for all x. U Pi=Pi U=Pi. On functions with zero root value U is nilpotent. For q in (0,1),

    (1-q)^s (I-qU)^(-s) f
      = Pi f + (1-q)^s sum_(j=0)^H g_s(j)q^j U^j (I-Pi) f.

This removes the common root stationary response EXACTLY, not by dropping its profile, and is invertible at -s. Finite rational integer s is implemented, the algebra extends to real s on the finite split. The grounded unnormalized polynomial is tested for fractional rational orders with exact inverse. The full finite rooted transport has no universal uniform rank bound; stabilization on a witnessed bank does not imply global dissipation. Marked x->T(x)->T²(x)<-R(x) is not an unmarked forward-time edge; pullback Gamma on that quotient clock is separate from GC on actual chronological rows. An ordinary lift permits evaluation of GC along the actual uncompressed path.

The root reference fixes the triple sibling amplitude (SK-04, PQ actual impulse) to the signed factor -(1/4)^3=-1/64 for each S³ hop. On root fibre c=21, impulse taps at index 12k+j are exactly (-1/64)^k c_j, j=0..3, with c_j=(2,2,1,0); on other fibres the same pullback is anchored at c. At ternary aperture 3^m, k and k+3^m have the same xi residue and opposite sign. Keep k (and original binary valuation) and unwrapped amplitude; parity is a 2*3^m clock, not inferred from ternary residues. For the native cyclic GC kernel with reciprocal q=1/64, the signed character response is [(1-q)/(1+q exp(2pi i j/3^m))]^s; pure sign sector j=0 has response (63/65)^s. This is an amplitude-derived choice of q for triple sibling transport, not the SK-03 return-survival q=2/3 nor the q=1/16 literal common source chronological rate. The raw factor -1/64 is not the normalized smoothing multiplier. Full positive/negative rail components are retained before signed projection. Tests use the inherited cyclic Gamma, exact signed character sum and actual source GC histories.

## TC-07 — Actual primal and Talisman address readout [PROVED LOCAL; prescribed diagnostic, no new source]

Use the actual TL-01 four-pole zero-seeded source R_N and denominator D_N (see pinned blobs); no arbitrary carrier substitution. Given a finite aperture q_m=3^(m+1), choose the existing CTn-05 birth witness such that q_m divides D_N. For the prescribed integer displacement x-21, apply the same-source paired turn at frequency 1/q_m,

    q_m [turn(R_N+x-21,1/q_m)-turn(R_N,1/q_m)] mod q_m
        = x-21 mod q_m.

The difference is taken on the circle, so the right side is a residue, not an unwrapped identity. Adding 21 and using TC-02 digit lift gives xi(x) mod3^m. Store original integer, quotient floor((x-21)/q_m), fold, source N,R_N,D_N,K_N and four actual pole lanes. Every branch with centered affine parameters A,B,D pulls back an exact solenoid character:

    turn(x'-21,h)=turn(x-21,h A/D)+turn(B,h/D) mod1.

The second term is the full affine carry, also for a rational probe outside the legal integer class. This is an exact rational-solenoid readout using CCa/TL source code; the source is not claimed to implement Collatz or choose a binary valuation word. At the birth clock for m=5, actual paired turns, offsets and residues are checked on 64 holdouts. Since both increasing and contracting branches coexist in each finite ternary aperture (TC-04), even source-authentic Talisman visibility does not establish selected descent.

Use SK-04 actual primal angle/radial forms on x>=1, now with reference at x=21: Theta_21(x)=4(arctan x-arctan21), R_21(x)=2 log(F_*(x)/F_*(21)). Keep BOTH oriented differences; they telescope along each legal lifted path including the inverse/forward root reference. In the Cauchy chart the exact Gaussian rational phases use SK.primal_phase and phase_difference; these are not the actual BBP turns. The PQ eight-tap angle and radial sources Y_N,Z_N obey 15(Y_N+Z_N)=R_N at the literal zero seed. The paired phase factors into turn(15Y_N), turn(15Z_N), and turn(x-21), subtracting the same-source denominator. GC linearity and inverse are evaluated on the marked Y,Z and R histories at their actual forward radix 16 / reciprocal 1/16 separately; the anchor-clock 1/64 never replaces those source weights. No such coupling implies synchronization of selected BBP and Collatz clocks.

## TC-08 — Next lamp: selected multi-episode descent with carry [OPEN]

Disclosed: each anchor has a canonical exact representative, each formal labelled branch contracts the ternary address by one digit, each positive selected growth episode exits in finite time, and canonical witnessed geometry reconstructs the full ordinary causal matrix. The local first-return statement alone does not establish connectivity: even a disjoint union of two rooted anchor-fibre graphs would satisfy local sibling connectivity without global connectivity. Refuted with explicit arithmetic receipts: every xi has a finite nonnegative ordinary expansion; uniform finite-address horizon of real descent; one growth/contracting episode gives net descent even after folding. These are precise failure modes, not a counterexample to Collatz.

The missing constructive theorem: on all canonical positive anchors c!=21, after finitely many *selected* complete episodes with true fold/valuation labels, either reach 21 or reach a strictly smaller canonical anchor. One may use the affine margin (D-A)(c-21)>B for R when no folds occur, or the analogous full product including every inverse S^3 folding (x -> (x+1/3)/64^k-1/3) for Q. The exact inequality, not just A/D, must be controlled. Strong induction on the positive canonical representative would then prove termination, and TC-01 lifts it to all integers. Uniform finite horizon across all addresses is ruled out; a lawful input-dependent horizon, a lexicographic well-founded rank or a complete adaptive cover is the actual target. A merely 3-adic contraction admits unbounded real growth, and an integer can lie in all refining residue cylinders without a rooted finite word. The hostile CRT family gives a fresh falsification opportunity for any proposed uniform bound. An independent proof of finite selected multi-episode escape is still required.

No assertion of RH, pi normality, universal Collatz, arithmetic density, or physical mechanism. See CLAIMS.md, VALIDATION.md, receipt.json and SOURCE_BLOBS.txt.
