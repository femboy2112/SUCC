# PRINCIPIA PINGPONG ARITHMETICI
## Shared-quotient transport, finite-address exhaustion, and symbolic co-terminal covering

**Research-only stack on #1106 (remote 6c4292d0ba5e50af97fccd92c05498db3aade0be; identical local tree 608caf45802b3f1f2acb9ee66b075a5d45d0eb8b at 0b3ee92aaca3527324d532a03aa16f4034bcb356).** This preserves all work on the ternary convolution, skeleton, 1–21 quotient, branch confluence, bipolar cumulative margin and computational runtime sets. No inherited source is modified. The native GC/TC/DB/Talisman modules are actually invoked. Exact provenance in SOURCE_BLOBS.

**Steelman:** both finite-place observers are stripping digits from the same arithmetic ball. If the remaining information is finite, show that it must run out. **Crucible:** do not equate a conditional projection with loss of the full arithmetic state. Construct the exact shared object, retain both address fields, test arbitrary finite growth, and seek a stronger merger closure. **Verdict:** exact shared payload exhaustion holds; it is not vacuum exhaustion. A new symbolic covering theorem exploits the remaining addresses. Global Collatz remains OPEN.

## PP-01 — Exact local two-radix transducer [PROVED LOCAL]

Domain: all positive odd integers x=2m+1, m>=0 (including odd multiples of 3); T(x)=(3x+1)/2^a, a=v2(3x+1)>=1. Write the next odd index t=(T(x)-1)/2.

For each a>=1 set

    d_a = 2 for a odd, 0 for a even;
    u_a = (2^(a-1)*(2 d_a+1)-2)/3.

The numerator is divisible by 3, since 2 d_a+1=5 or 1 and its residue compensates the parity of a-1. It obeys 0<=u_a<2^a (directly from 2 d_a+1<=5<6; the smallest cases a=1,2 give u=1,0). Then 6u_a+4=2^a*(2d_a+1). Consequently

    m=2^a q+u_a  <=>  the selected valuation is a and q=floor(m/2^a);
    6m+4=2^a*(6q+2d_a+1);
    t=3q+d_a;    floor(t/3)=q.

The reverse direction of the valuation equivalence follows from the displayed odd factor; uniqueness follows since 3 is a unit mod 2^a in the equation 3m+2=2^(a-1) mod 2^a. Thus the source binary low block u_a of width a is an exact code for the branch, and the target ternary low digit d_a is exactly the parity-dependent trit. The observer quotient maps are the commuting legs of a diagram, not two independent consecutive erasures:

             m --T-index--> t
             |               |
          div 2^a          div 3
             |               |
             +------ q ------+

t has low trit 0 or 2, hence T(x) is never divisible by 3. In particular a=2, m=0 is the actual odd root loop. No fictitious directed 1–21 loop is inserted; 21 is TC's canonical anchor for y=1.

If q>0, binary length between m and q drops exactly a, and ternary length from t to q drops exactly one. At q=0 these statements are saturated (the length of zero is defined as zero). The forward path goes from m to t, **not** from m to q followed by another reduction of q: constructing t from q appends a trit. Both observers removing a suffix see the same q. Conditional on a and a uniform finite quotient 0<=q<K, the source and target each have K distinguishable states, and the quotient is recovered bijectively. The two conditional entropies are identical log K; their sum is not independent lost information. The branch label (in particular its full exponent, not just its parity) must be retained for the inverse.

## PP-02 — Global rectangular carry / two-sided canonical word [PROVED LOCAL]

For any finite valuation word h=(a_1,...,a_n), each a_i>=1, define V=sum a_i, P=2^V, H=3^n. There is a unique pair of canonical integer addresses U in [0,P), W in [0,H) such that

    m in h's exact legal source cylinder iff m=P*q+U, q>=0;
    T_index^n(m)=H*q+W.

Proof by constructive induction, with empty word (P,H,U,W)=(1,1,0,0). Append a; split the old quotient q=2^a q'+k. Let u,d be PP-01's single-turn marks. The unique k is

    k = (u-W) H^(-1) mod 2^a,  0<=k<2^a;
    h_c = (W+H*k-u)/2^a = floor((W+H*k)/2^a);
    U' = U+P*k;
    W' = 3*h_c+d;
    P' = P*2^a, H'=3H.

Since W<H and k<2^a, 0<=h_c<H. Thus U'<P', W'<H': BOTH output and input offsets are canonical, without discarding a quotient. Every q'>=0 satisfies exactly the new valuation and every legal extension must have that k. Induction proves all claims, including uniqueness of the least nonnegative source and terminal within the legal word's image.

The row journal stores the local (u,d,a), k, h_c, both original/remaining quotients, U,W and their signed changes. Reconstruct the CCa affine constant C by

    C=P(2W+1)-H(2U+1);
    C'=3C+P;
    P*(2m_n+1)=H*(2m_0+1)+C.

This is exactly the inherited affine convolution C=sum 3^(n-1-j)2^(V_j) for the word, not a substitute carry. The chronological cost is n+V. A fixed legal word maps its source progression bijectively to its terminal progression; the inverse uses the full word. Distinct words can have common terminal cylinders, the branch merger effect. Without the full label, a ternary address is not a unique inverse binary address.

**Infinite binary address test.** Along any abstract infinite positive-exponent word, U_n is nondecreasing, U_(n+1)=U_n+P_n k_n, and U_(n+1) mod P_n=U_n. V_n>=n so the compatible congruences select one 2-adic index. That index belongs to the nonnegative integers iff the U_n stabilize (equivalently k_n=0 eventually): if they stabilize at M, M realizes every prefix; if M is nonnegative, P_n>M eventually and U_n=M. Every *finite* word admits arbitrarily large positive realizations and extensions by every next exponent. Finite local pinning alone is not a uniform termination certificate. The constant a=1 abstract infinite word has U_n=2^n-1 and selects -1 in the 2-adics, not a positive orbit. The a=2 infinite word selects 0. An eventual all-2 tail on a nonnegative index must be at the root: the all-2 word of length j requires the tail index divisible by 4^j for every j, so it is zero. Thus Collatz asks that every infinite word whose U_n stabilizes has an eventual all-2 tail. This is a precise language reformulation, not an exclusion proof.

## PP-03 — Finite payload exhaustion and hostile renewal [PROVED LOCAL / REFUTED INFERENCE]

For an actual finite m, q_n=floor(m/2^V_n). For each extension q_(n+1)=floor(q_n/2^a). If m>0, q reaches zero in at most bit_length(m) accelerated turns. Stop at first such turn (or root, which implies q=0); m_n=W_n then. This genuinely proves finite exhaustion of the *original common payload*, including its full address.

It does not prove W_n=0. A uniform countermodel to that inference within genuine positive Collatz is

    all-a=1 word length r;
    P=2^r, H=3^r, U=2^r-1, W=3^r-1;
    m=2^r-1 -> T_index^r(m)=3^r-1.
    original odd x=2^(r+1)-1, terminal odd x'=2*3^r-1.

At every earlier step q>0; first exhaustion exactly at r. All unit-chart seeds obtained by taking r even, and all noninitial images are units. The entire original payload is exhausted and the entire output is an address made of r trits 2. Growth ratio in odd index is unbounded. It even grows in binary bit length for r>=2. No claim of infinite divergent orbit follows. After this episode, reseeding with W is a legal renewal, but the theorem supplies no monotone budget between renewals. A global finite-description argument is also insufficient: deterministic computation can transform a short finite input into arbitrarily long finite outputs, without acquiring external randomness.

**Exact cumulative global balance.** In actual odd coordinate y=2m+1, put rho_i=(3y_i+1)/(3y_i)>1. Then from DB-01

    log(y_n/y_0) = n log3 - V log2 + sum log rho_i.

The binary consumption V log2 and ternary attachment n log3 have opposite signs in the global balance, plus the exact positive affine carry; the two losses measured towards common q do not add as a negative sum. For a fixed word, descent of odd index equals

    m_0-m_n = (P-H)q+U-W;
    D_unit=(P-H)y_0-C=2P*((P-H)q+U-W).

Both are exact integer sign tests. This is the native DB-02 cumulative invariant expressed as common payload plus address debt. For canonical 21 anchors DB preserves B=V+a_0-a_n, |B-V|<=5, and the two signed bipolar gauges Z=2p*m, Y=2p*(m+1), p=2^V/4^n. A vanishing normalized Z does not prove vanishing W if p also vanishes. DB-03's distinct-occupation envelope is still a sufficient selected certificate, not an enforced future valuation rate. Actual slope, observer norms and other-prime defect remain exactly as DB-01. No local loss is discarded, and no new stochastic assumption is introduced.

Probe: 2048 deterministic held-out random draws of bit lengths 1..256 (2041 nonzero). At first payload exhaustion 1964 lower, 77 higher, zero equal, 9 root (subset of lower). The counts depend on this sampling design. Independently replay 256 all-ones hostile lengths, all strict increases. No empirical proportion implies universal descent. The exact first-exhaustion theorem, not the frequencies, is the proved statement.

## PP-04 — Symbolic co-terminal cylinder pairing [PROVED LOCAL]

Let left and right words have canonical marks (P,H,U,W) and (P',H',U',W'), chronological lengths n>=j, H=3^n,H'=3^j. The output cylinders have a common terminal iff W mod H'=W'. If compatible, set h=floor(W/H'), c=3^(n-j). For EVERY q>=0, the legal right quotient is q'=c q+h and

    H*q+W=H'*q'+W';
    source_left-source_right=A*q+B;
    A=P-P'*c, B=U-P'*h-U'.

This is the exact uniform lift of DB's branch merger geometry (the actual cross residual is zero). If A>=0 and B>0, *every* positive odd integer x=2(Pq+U)+1 in the left cylinder has a strictly smaller positive odd co-terminal witness x'=2(P'q'+U')+1. This condition is also necessary for strict comparison at all nonnegative integer q: q=0 demands B>0, arbitrarily large q demands A>=0. The right path may cross root earlier; that only strengthens reachability, and the ordinary first-hit runtime must be kept separate. A past word and a smaller source share a forward terminal; determinism propagates equivalence of eventual root arrival. Under strong induction on odd integers, a member of this cylinder cannot be a least counterexample. No circular assumption that the smaller member is already known to terminate. Even integer seeds reduce to an odd seed.

Concrete all-q merger: DB's 79/59 witness words (1,1,1,3) and (1,2,1) give

    left  (P,H,U,W)=(64,81,39,50)
    right (P',H',U',W')=(16,27,13,23)
    q'=3q+1;
    odd sources 128q+79 and 96q+59;
    common odd terminal 162q+101;
    odd source difference 32q+20>0.

The entire infinite residue class 79 mod128 is excluded as least counterexamples by this one pair, not just seed 79. This result is not a claim of independent universal termination for all class members. As a control, incompatible ternary residues have no common terminal with these words, and identical words yield no strict smaller source. The actual source-based Talisman tests must keep the signed residual (PP-06).

## PP-05 — Prefix-free least-counterexample exclusion cover [PROVED LOCAL / FINITE EXACT RECEIPT]

Construct all legal source word cylinders up to depth N with every exponent at most a cap A. For each word consult a finite alternative bank (length<=J, exponents<=K) including the empty word (direct descent), with right length<=left length. If PP-04 succeeds, retain the cylinder and prune all its descendants. Otherwise expand. Every retained cylinder is disjoint from every other: unequal valuation words have incompatible binary suffix cylinders unless one is a prefix of the other, in which case pruning prevents double membership. Exponent branches above cap and surviving leaves remain UNKNOWN to the cover, not counterexamples.

A word of binary depth V has natural density 2^-V among odd indices (also normalized binary Haar measure). For the finite disjoint cover, exact density is sum 2^-V, and count in integer indices [0,M] is sum max(0,1+floor((M-U)/2^V)). These are not probabilities about a chosen trajectory or a proof of stopping-time density. Each retained class excludes ALL its members as least counterexamples; the theorem is a symbolic statement about infinitely many positive integers, established by finite certificates. Neither the size of the density nor the fact that it grows excludes a surviving positive index.

Machine receipt (direct vs matched merger cap; independent larger cap, all 2^64 indices counted arithmetically):

| N,A | Alternative J,K | Disjoint cylinders | Exact density | Count in [0,1000000] |
|---|---|---:|---:|---:|
| 10,8 | 0,1 | 5621 | 61037323/67108864 | 909545 |
| 10,8 | 4,8 | 2952 | 62834091/67108864 | 936302 |
| 14,10 | 4,10 | 140734 | 66431665387/68719476736 | 966715 |

The matched comparison uses the same left caps. Additional mergers improve certified coverage and prune more early, so the number of retained leaves decreases. The largest cover has 96.6707963% density and excludes exactly 17,832,614,390,998,761,472 odd-index atoms in [0,2^64-1] as potential least counterexamples, not all possible least counterexamples. Independent literal replays at q=0,1 for every retained class, reversed-bit dyadic interval disjointness, exact mass recomputation and brute membership counts on [0,100000] validate implementation. Full word lists are regenerated, receipt hashes preserve reproducibility. Remaining leaves, missing exponent classes, and m=0 do not imply divergence.

**Global exact gate (equivalent formulation).** Consider ALL finite left words and ALL compatible no-longer right words, retaining uniform certificates. Let E be their union, an open subset of the 2-adic indices. Collatz iff every positive ordinary index belongs to E. Forward implication: if m>0 hits odd root, its stopped word has H*q+W=0, so q=W=0 and U=m. P>H follows from P*y_n=H*y_0+C with y_n=1,y_0>1,C>0. Against the empty word, A=P-H>0 and B=U>0, hence uniform direct certificate. Conversely if every m>0 lies in E, strong induction via PP-04 proves all positive odd seeds reach root. A least counterexample, if present, survives every finite cover. No all-integer coverage established. The residual contains 0 (root; cannot have smaller positive source) and -1 in Z2: the only all-1 prefixes have P=2^n; a shorter right word has P'*3^(n-j)>=2^j*3^(n-j)>2^n, so A<0, and equal-depth alternative with A>=0 must be the same all-1 word, B=0. Infinite formal residual words do not necessarily correspond to positive integers. The precise target is to exclude *positive stabilizing* U_n from the residual; finite density, even if one could prove limiting density one, would not suffice.

## PP-06 — Authentic causal Gamma, Talisman and computational runtime atoms [PROVED LOCAL]

The inherited DB/TC modules produce the actual canonical anchor trajectory for y=2m+1 a ternary unit. Independent native marks yield P,H,C, endpoint, margin and clock boundary B=V+a_0-a_n exactly equal to PP-02/03. Signed ternary fold carries, two-rate precision and primal marks are retained there; the raw transducer extends to multiples of 3 although TC's unit chart is not defined there. No claim the arithmetic branch time equals BBP chronological time.

GC.apply operates on each exact integer/rational history (branch a, emitted trit d, k, h_c, q, binary birth P*k, signed ternary change W'-W). Finite nilpotent convolution G_s=(I-z S)^(-s) with source history order, rational z, rational shapes tested by exact inverse G_-s. Summing recovered births from zero returns U; summing recovered signed ternary changes returns W. All address fields and branch labels are retained; no fractional log-product approximation. The authentic Gamma is reversible on these finite channels, so smoothing cannot by itself supply the missing sign. DB's log-factor ledger and actual primal/Talisman source data remain accessible, not conflated with our digit stream.

For selected genuine co-terminal pairs in the unit domain, evaluate DB.merge on both canonical anchor trajectories. Its cross residual is P P'*(y_end-y'_end); PP-04 makes it zero for compatible quotients. Use actual BBP paired source row at the born 81 aperture, check primal recombination 15(Y+Z)=R, and explicitly retain complementary binary modulus and a signed bound. DB.masked_seam decodes exact signed residual, not just a finite zero phase. Mutants +/-81 fake the odd readout zero but are distinguished by binary/odd CRT. Source-mutated/shortened word negative control is nonzero. This is arithmetic seam verification, not a theorem about the BBP source distribution.

Runtime shell decoder: for ordinary first-hit runtime L, each odd seed >1 in DB's shell S_L has one stopped valuation word of total cost n+V=L, with W=0 and q=0, U=(x-1)/2. Conversely enumerate finitely many positive valuation words of that weighted length, select W=0,U>0, reject early root hits, output 2U+1. Every candidate reaches root by the exact word law; the root cut makes runtime exact. No duplicates by deterministic valuation sequence. Empty word gives root shell 0. All even atoms are obtained by initial doublings of these odd atoms with their extra ordinary cost. Thus an exact finite computational object is the original consumed binary address whose complete selected ternary computational word annihilates at the vacuum; its set index is ordinary runtime and its identity is the atom. Independent complete DB inverse BFS comparison through L=20 is exact. This still constructs the basin only; do not assume every finite address occurs in some runtime set.

## Next verdict-changing gate

The constructive object is the marked language of infinite valuation words whose binary births stabilize but whose ternary address never vanishes. A proof must control authentic reactivation of W under the same signed GC history and ternary folds, or show that each such word has a smaller compatible co-terminal address at some finite prefix. For selected nonrepeating paths the inherited occupation envelope supplies an independent sharp target; nontrivial cycles require separate exclusion. Arbitrarily long all-1 words refute any uniform fixed-duration exhaustion-to-vacuum theorem. Arbitrarily large finite coverage, local two-clock dissipation and injectivity of Gamma/CRT do not settle the remaining positive-address obstruction. The ping-pong conjectural intuition survives as the rigorous shared-quotient calculus plus this explicit global gate, not as a completed proof.
