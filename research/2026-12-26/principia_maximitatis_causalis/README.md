# PRINCIPIA MAXIMITATIS CAUSALIS
## Signed inverse extremality, complete clock envelope, and the Gaussian–Eisenstein causal solenoid

Research-only child of #1117 at 8e7eb3b68168b5639725c2c9122b38e9f1a87d57. DO's fixed-clock largest-carry language, PP common ball, CCa carry, PCC signed sewing, TS signed Cayley chart, and newly landed GT Gaussian/Eisenstein transport are pinned in SOURCE_BLOBS; no sister merge. We extend the OBSERVER to signed odd Z and the algebraic cover. We do not change the positive Collatz conjecture, assert a physical spacetime, or claim a field isomorphism between Q2 and Q3.

### MC-01 — The full signed integer fibre [PROVED]

Let X=odd integers (zero excluded automatically), Y=odd integers not divisible by 3, and T(x)=(3x+1)/2^a, a=v2(3x+1). Valuation uses absolute numerator; 3x+1 never vanishes for integer x. T preserves sign exactly. Odd negative and positive states cannot meet; 1 and -1 are distinct fixed points. Even integers may first be divided by their exact power of 2 (zero separate). All claims below count accelerated turns, keep the odd fixed points uncut for comparisons, and stop positive trajectories at 1 for actual termination.

For each word of n positive exponents with A=sum a, P=2^A,H=3^n,C=the inherited carry, the exact signed relation is P y=H x+C. CCa/DO give the canonical odd source and terminal x_w in (0,2P), y_w in (0,2H). The same source congruence (P-C)H^(-1) mod 2P singles out the entire signed progression

    x=x_w+2P q, y=y_w+2H q, q in Z.

All q, not only nonnegative q, execute the indicated word: backward peeling of the last exponent using reduction mod3 proves each intermediate is odd integral with valuation exactly that exponent; sign then propagates. Alternatively translate a known positive trajectory by 2P q, which changes its i-th state by 2*2^(A-A_i)*3^i q and does not change any of its selected divisibility conditions. Thus q>=0 is the positive sheet, q<=-1 the negative sheet. In particular the paired minimal representatives x_w and x_w−2P lead to y_w and y_w−2H, not the same terminal. Crossing zero by a sign-blind observer is not a legal merger.

VP exact chart extends: a0(y)=1 or 2 according as y=-1 or 1 mod3. The full rail x_k=(2^a0 y 4^k−1)/3, k>=0, has exactly the sign of y; x_{k+1}=4x_k+1. For signed x, phi=log_4(1+3x) and theta=-log_4(2^a0 y) remain well-defined 3-adic logarithms on 1+3Z3. If a=a0+2k then theta=k−phi and v3(k−theta)=v3(x); exact finite wrap is kept. VP ordinary integer zero-address uniqueness is unchanged: a negative y times rational positive 2^a0 4^theta cannot equal 1 for an ordinary integer theta. Signed phase is not an identification of sign with ternary divisibility.

The two signs yield opposite carry correction to absolute real growth: for a full signed orbit,
    log(|x_n|/|x_0|)=n log3−A log2+sum log(1+1/(3x_i)).
Every factor is positive; log corrections positive on the positive sheet and negative on the negative sheet. TS contrast b=(P−H)/(P+H), k=C/(P+H), gives x=((1+b)y−2k)/(1−b); (x−y)/(x+y)=(bx−k)/(x+k) is positive exactly when |y|<|x| on either sign. Keep oriented source and target; replacing this signed tape by norms loses the difference.

### MC-02 — Opposite extremal carries and the signed seam [PROVED]

At fixed n,A and compatible terminal residue y mod3^n, all words in DO's cell share a canonical y0 in (0,2H) odd. Every such word realizes every signed y=y0+2Hq. For positive y the minimum source is the maximal C word; for negative y the minimum absolute source is the MINIMAL C word. Indeed x=(P y−C)/H and x negative implies |x|=(P|y|+C)/H. They are unique by the faithful carry codec. Thus the all-clock optimizer must retain both extrema, not take an unsigned norm or merely negate the positive optimizer.

At q=0 the closest positive source is x_+=(P y0−Cmax)/H. At q=−1 the closest negative source is x_-=(P(y0−2H)−Cmin)/H. Their signed gap is

    x_+−x_-=2P−(Cmax−Cmin)/H.

The positive and negative endpoint separation is exactly 2H. Even perfect extremal carry cannot identify them. These formulas are arithmetic geometry of signed boundary representatives, not permission to use a negative witness for positive least-counterexample exclusion.

For any internal block starting after p prior turns, replacing it by a word of identical block length l and A but larger C (positive) or smaller C (negative) produces a legal strictly closer-to-zero initial source with the same full terminal if and only if the relevant carry difference satisfies 3^(p+l) divisibility; require replacement source on the same sign. In fact with signed common output and same full diagonal, this divisibility is automatic legality when enforced: external carry difference is 2^A_prefix 3^s times block difference for suffix length s, so 3^(p+l+s) divides it iff 3^(p+l) divides block difference. Full word compatibility then guarantees legal, same-sign inverse. This generalizes the prefix optimum to any cut with the correct extra ternary aperture; ignoring p would manufacture false local surgeries. In particular stable positive histories cannot improve a block at its raised prefix aperture. Adjacent-clock transfer of DO-04 is a special case, not independent support.

### MC-03 — Complete inverse-depth optimization over ALL binary clocks [PROVED]

**Theorem.** For every n>=1 and EVERY signed odd ternary unit y, some minimum-magnitude legal n-turn preimage x of y has total binary depth A<=6n−2. More precisely:

1. Let y0 be the unique odd representative of y mod 2H in (0,2H), q=(y−y0)/(2H), H=3^n. Let A0 be the smallest feasible cumulative depth for this residue. Then A0<=4n−2.
2. For q>=1 or q<=−2, the unique minimum-magnitude preimage is at A=A0, with max carry (positive) or min carry (negative).
3. For q=0 or q=−1, enumerate feasible A<=6n−2 and choose the signed extremal word with smallest absolute source. This is exact and no eligible winner exists beyond the bound.

**Proof of feasible clock.** Starting backward from ANY signed unit y, choose the minimum parity-compatible depth a0=1 or 2. If an earlier predecessor must remain a ternary unit and this choice yields a multiple of 3, increase a by 2. The predecessor changes by 2^a0 y=1 mod3, so the second choice is a unit. Inverting the first n−1 steps therefore costs at most 4 each; the last (earliest source) need not be a unit and costs at most 2. All inverse edges are real, sign-preserving and legal, giving total <=4n−2. Feasibility depends only on y mod2H via MC-01.

**Proof outside central windows.** At positive q>=1, ANY word with A0 has x<2*2^A0(q+1). At larger A>=A0+1, x>2*2^A q>=4*2^A0 q >=2*2^A0(q+1). Strictness follows from 0<x_w<2P. Thus all larger clocks lose; within the minimal clock choose max C. On negative q<=−2 use negative representative x_w−2P in (−2P,0) and r=−q−1>=1: |x|=|x_w−2P|+2P r. The same comparison gives min A followed by min C.

**Proof in central windows.** At A0 there exists a valid preimage with |x|<2^(A0+1). Any magnitude minimizer can be no larger. Along any genuine signed orbit,

    2^A |y| = |x| product_i (3+1/x_i) <= 4^n |x|,

with positive factors (on the negative sheet the sharper 3^n bound holds). If |x|<2^(A0+1), |y|>=1, then 2^A<2^(2n+A0+1), hence A<=2n+A0<=6n−2. This is a uniform finite clock cap derived from signed dynamics, not a chosen computational cutoff. For a supplied witness of magnitude B, the adaptive cap is floor(log2(4^n B/|y|)) (3^n instead of 4^n for negatives), evaluated by integer comparison; choose the smaller valid cap. The existence of a minimizer also follows by well-ordering positive magnitudes; uniqueness as an integer and actual word follows from determinism.

**The central window is genuinely exceptional.** 251 reaches 1 after 22 accelerated turns with A=43, whereas 1 reaches itself in 22 turns with A=44. Thus A0<=43, but the true positive minimizer is 1 with A=44. A global min-clock assumption is REFUTED; this is true even if an even smaller feasible A exists. The all-clock window theorem pays the missing price. This control does not assume Collatz.

### MC-04 — Exact extremal census and complete signed coverage [PROVED]

For each layer j and partial clock s, keep cells r=C_j mod3^j. In a cell store multiplicity, min and max carries and both replayable words. Start identity; append a positive letter with (s',r')=(s+a,(3r+2^s) mod3^(j+1)). Update C'=3C+2^s at each extreme and add counts. The two extrema propagate exactly since multiplication by 3 preserves order and all words in the same cell have the same outgoing residue and clock. This extends DO's same-diagonal census, not a new independent derivation of CCa. For depth n one need not consider A>6n−2 by MC-03. Use the resulting table to evaluate four winning charts per terminal y0: both minimal-clock extrema for the tails and the two complete extrema across all A for the central windows. Time O(K^2 sum 3^j) arithmetic transitions and space O(K sum 3^j) cells with K=6n−2, not polynomial in n and no constant-time big-integer assertion.

For each positive terminal y0+2Hq, q>=1, exactly one positive source is the least among all n-turn preimages; it forms a tail progression with spacing 2*2^A0. There is one (possibly different-clock) optimum for q=0. Negative q<=−2 gives the mirror progression (possibly different offset), and one adjacent central optimum at q=−1. Thus the complete stable sets on each half-line have the SAME natural density

    S'_n = sum_(odd unit y0 in (0,2H)) 2^(-A0(y0)).

This is an exact finite sum with no unknown clock tail. The progressions are disjoint because T^n is deterministic; the finite central exceptions do not affect density. Every nonminimal positive seed has a strictly smaller legal positive co-terminal witness after n turns, so is excluded as a possible least counterexample; every nonminimal negative seed has a same-sign smaller-magnitude witness, not a certificate about positive termination. For comparison DO's same-A test leaves S_n>=S'_n and its proved exponentially vanishing bound also bounds S'_n. This is not an assertion that each deleted positive seed's termination was verified without induction.

**Fractional rank bound, independent of finite census.** Choose one winning minimum-clock word per terminal residue (the same choices of clocks for either sign). There are M=2*3^(n−1) words. For p>1, Hölder on this finite set gives

    S'_n <= M^(1−1/p) [sum_y 2^(−p A0(y))]^(1/p)
         <= (2/3)^(1−1/p) [3^(p−1)/(2^p−1)]^(n/p).

The final sum is bounded by the sum over ALL positive exponent words of length n, exactly (sum_(a>=1)2^(−p a))^n=(2^p−1)^(-n). This is a spectral/reference word count, not independence of the selected trajectory. For p=3/2 explicitly,

    S'_n <= (2/3)^(1/3) [3/(9−4 sqrt(2))]^(n/3).

The base is <1 because 9−4 sqrt(2)>3. This sharpens the previous DO exponential bound in this all-clock setting and is an orthogonal counting proof, without the clock split or any cap. Note 9−4 sqrt(2) is the square of (2^(3/2)−1), the same geometric denominator underlying the fractional precision multiplier, but no identification of separate selected operators or a pointwise moment estimate is assumed. This is not a theorem that every integer except the vacuum lies outside the stable tree.

Stable sets decrease with n: a strict same-time merger at any earlier depth extends through every future turn. Once a positive input has exhausted its original unread binary quotient (RC-01, A_n>=bit_length(x)), it lies in q=0 for every later n, so a hypothetical least counterexample is the unique central positive minimizer in each complete table, even when a shorter clock loses. On a signed negative input, A_n large similarly puts q=−1. This is a precise central-spine problem; no arbitrary cap or same-clock artifact remains. The two-sided stable set contains actual negative points other than -1: -5→-7→-5, with -1 and -3 in the -1 basin, so -5 and -7 are each minimal at every synchronous depth in their respective negative cycle phase. They cannot be erased by an assumption about finite information, and cannot certify positive descent. The root 1 is always positive stable. A null stable set is not empty.

### MC-05 — Signed deck of a spectral-causal solenoid [PROVED LOCAL MODEL]

The base 2/3/real solenoid S=(Q2×Q3×R)/Delta Z[1/6] is the native SA three-place carrier. The diagonal integer map into S is ZERO: all signed integers become the same torus point. Indeed every deck element in Delta Z[1/6] is quotiented out. A bare solenoid cannot possibly recover integer sign, extremality, or carry. This is an access-gap correction to a proposed carrier, not a reason to abandon the solenoid. Use the adelic COVER G with deck L=Delta Z[1/6], retaining section coordinates and an explicit signed deck.

For a point g=(g2,g3,gR), take d0={g2}_2+{g3}_3 (p-primary rational fractional parts), d=d0+floor(gR−d0), s=g−Delta d. Then s2 in Z2,s3 in Z3,sR in [0,1). This gives a unique section of the quotient: difference of two such representatives would be a diagonal element of Z[1/6] integral in both finite places, hence an integer; their real coordinates differ by less than one so it is zero. This measurable section need not be globally continuous. It gives g=s(b)+Delta d with d carried, not reconstructed from b.

For an authentic word put lambda=H/P, c=C/P, A_w(g)=lambda g+Delta c. Because lambda is a unit of Z[1/6] and c belongs to it, the descended base action is multiplication by lambda. Carry is invisible on the bare base. The exact deck transport is

    kappa_w(b)=lambda*s(b)+Delta c−s(lambda*b) in Delta Z[1/6],
    d' = lambda*d + kappa_w(b)  (identify diagonal with scalar),
    kappa_uv(b)=lambda_v*kappa_u(b)+kappa_v(lambda_u*b).

Derive the cocycle by composition of the marked affine maps; it has the original CCa twisted carry product. In particular b=0 for every diagonal integer, s(0)=0, kappa_w(0)=Delta c and d'=y exactly. Sign and chronological carry live in the deck, not in an alias-prone spectral phase. This is a genuine signed carrier lift for the user's widened window. Characters chi_h(b)=exp(2pi i[h gR−{h g2}_2−{h g3}_3]) for h in Z[1/6] are invariant under deck shifts and pull back by h→lambda*h. Therefore even ALL base characters together fail to distinguish two diagonal integers. The Talisman comparator on the signed lift and an independent height bound can recover the missing deck; not an oracle from the quotient.

### MC-06 — Gaussian–Eisenstein complex realization and native Gamma [PROVED LOCAL MODEL]

Following PCC-01 and sister GT-01, let K=Q(z), z^4−z^2+1=0, with z=exp(pi i/6); the coefficient ring R=Z[z,1/6] is free rank four over Z[1/6], i=z^3, omega=z^4, alpha=1+i, beta=1−omega. Use the two complex embeddings z→exp(pi i/6), exp(5pi i/6) (conjugates give the other two). Over R (real numbers), evaluation at the two complex embeddings is an invertible real-linear map R^4→C^2: a real degree<=3 polynomial vanishing at both also vanishes at their two conjugates, hence is zero. Define the spectral-causal cyclotomic solenoid as

    S_K = (Q2^4 × Q3^4 × C^2)/Delta Z[1/6]^4 ≅ S^4,

where the archimedean diagonal uses the preceding embeddings and the local factors use the coefficient chart; the lattice is the image of the same coefficient vector in all places. A single complex embedding is injective on K but not on the entire four-real-dimensional completion; two complex places are necessary for this faithful real-linear realization. This is a stipulated four-coordinate extension, not use of a single C place or a claim about the full adelic quotient of K. The quotient is compact: the section places every point in the image of the compact Z2^4×Z3^4×[0,1]^4 (use the closed interval for compactness). Gaussian/Eisenstein multiplication acts by rational coefficient matrices, localized at 6 for alpha/beta inverses, and the Pontryagin character label transforms by matrix transpose. Use the coordinatewise section cocycle of MC-05; the actual signed Collatz deck is the embedded rational coefficient axis, not arbitrary complex trajectories interpreted as integers.

The authentic clock identities are

    P=(-i)^A alpha^(2A), H=(-omega^2)^n beta^(2n),
    P*y=H*x+C in R.

The exact Q[z]/(z^4−z^2+1) implementation independently checks both identities, full chronological product and unwrapped deck. Sister GT uses a different coefficient basis; our exact ring model is an independent implementation of the identities, not independent evidence for a selected-orbit bound. GT's complete Gauss matrix and signed Cayley/root shear remain coherent with our affine deck; no unit phases, high quotients or coordinate winding are removed. GT-04's sharp bounded carry CRT also works on either sign: C depends only on the word, 0<C<PH/2 (positive sum of prefix powers each <=P/2). Thus signed decoding of the residues modP and modH recovers C with no extra bits when H divides a born native Talisman conductor. The endpoint itself and signed deck can need a larger bound; do not equate them with C. At row100 use all available H=3^j through j=5; later cuts use the declared d=27 and extra binary modulus with signed bound for each actual tape.

For a full signed trace keep Q_j=P_j/4^j, Y_j=Q_j(x_j+1), Z_j=Q_j(x_j−1). RC/IG bipolar recurrences Y=G_1(3/4)F_Y, Z=G_1(3/4)F_Z hold algebraically for signed x, using initial values and signed impulses Q_j(2^a−2)/4 and Q_j(4−2^a)/4. Their inverses and each carry/state/exponent/phase-wrap channel are exact. GT-05 covariant Gamma further specializes to signed deck scalar gauge g_j=alpha^A_j beta^j, with g_j bar(g_j)=P_j H_j and inverse bar(g_j)/(P_j H_j). For tau_j=g_j d_j, define L=g S g^(-1) on the lag shift S of the finite tape. Then

    G_s^cov(q) tau = g G_s(q) g^(-1) tau,
    (G_s^cov tau)_i = sum_(j<=i) (s)_(i−j)/(i−j)! q^(i−j) g_i g_j^(-1) tau_j.

The executable computes these exact ring lag sums independently of the scalar native Gamma and inverts all four coefficient lanes; s=1/2,q=1/3. This is GT's scalar-deck specialization, not a new physical Hamiltonian. Preserve raw state and all marks, VP signed wraps, RC/PCP cut overflow, native actual row phases, and binary residues with signed bounds. Replay the canonical word, not just final discrepancies. PCC warns an authentic divergent trajectory has zero splice current: a correct lift does not establish pointwise termination.

### MC-F — What this closes and what it does not

The all-clock finite optimization is now exact for every depth and signed unit destination. The binary bound is constructive and independent of height; the measure of surviving minimum-magnitude positive histories is exactly computed from finite complete tables and exponentially thin by DO. For any actual positive least counterexample, the only unresolved path is survival at every n in the central (after saturation) signed inverse-minimum table, or an earlier causal departure. This remains a pointwise problem, not a spectral-density statement. A negative cycle or a noninteger complex/2adic path is only a negative/control witness, never a positive integer merger. The quotient plus deck is faithful and distinguishes seams, but no automatic dissipation of an authentic counterexample follows.

Reproduce: python research/2026-12-26/principia_maximitatis_causalis/maximitas.py ; python -m unittest discover -s tests -p 'test_principia_*.py'. No floating-point arithmetic is required for the identities or optimizer; displayed densities are decimals of exact fractions.
