# PRINCIPIA MATRICIS CHIRALIS FERROVIARIAE
## A four-sector marked rail transfer matrix with the native 7–11 BBP weights

2026-12-30. Additive child of [CSU #1194](https://github.com/femboy2112/SUCC/pull/1194), exact head a52e517a4af15780e38d91b23b0be99502fb4cb3. [Claims](CLAIMS.md) · [Implementation](transfer.py) · [Probe](probe.py) · [Validation](VALIDATION.md) · [Provenance](PROVENANCE.md).

**Author's input.** Leah proposed four rail families, labeled (+,+), (+,-), (-,+), (-,-): the corrected geometric tower 4^(n+1)x+(4^n-1)/3+1; telescoped 8x+1; b*2^(a+1)-1 → 2b*3^a-1; and chains of 8x+1. She requests a transfer matrix derived from actual telescoped rails and frame changes, coupled to the 7–11 BBP bridge, retaining all carry.

**Steelman.** The labels become genuine orientations of frame scales, while actual causal transport must additionally include the ordered valuation letters, frame translations, prime ports and the original BBP coefficient and clock. These are distinct realizations of one marked history. A scalar 4×4 array of probabilities would erase the very correction we need. Instead construct an operator-valued transfer matrix with exact native weights, and determine its honest spectral and boundary properties. No conjectural upper bound on fixed-source recharge is assumed.

## MCF-01 — Exact maximal rails and universal tape (PROVED LOCAL)

For positive odd n the accelerated Collatz arrow is T(n)=(3n+1)/2^a with exact letter a=v2(3n+1). For any chronological finite tape w=(a_0,...,a_(r-1)) define V_j=sum_(i<j)a_i, V=V_r and

    C_w = sum_(j=0)^(r-1) 3^(r-1-j) 2^V_j,
    T_w(n) = (3^r n+C_w)/2^V = L_w n+beta_w,
    L_w=3^r/2^V, beta_w=C_w/2^V.

The identity tape has r=V=C=0. Composition of w followed by b is defined on the intersection with the pulled-back next domain; the concatenated tape has

    r_wb=r_w+r_b, V_wb=V_w+V_b,
    C_wb=3^r_b C_w+2^V_w C_b.

The exact positive-odd domain is the single residue cylinder

    n = 3^(-r)(2^V-C_w) mod 2^(V+1).

Necessity follows because the final state is odd. For sufficiency reduce the terminal congruence modulo each 2^V_j, use the composition carry identity to recover every prefix integrally, then obtain intermediate oddness from the next numerator (3n_j+1 is even) and final oddness from the extra bit. Thus each step fires the stated valuation exactly. Positivity follows by induction. The finite marked domain is not optional. Dropping it permits spurious rational trajectories.

For a constant letter a let d_a=2^a-3 (odd), h_a=1/d_a, M_a=d_a n-1. Then one such arrow acts as

    d_a T(n)-1 = 3 M_a / 2^a,
    T^r(n)=h_a+(3/2^a)^r(n-h_a),
    C_(a^r)=(3^r-2^(ar))/(3-2^a).

The exact a-letter is equivalent to v2(M_a)>=a+1: the identity d_a(3n+1)=3M_a+2^a and oddness of d_a show both directions. Consequently outside the root n=1, once the first actual a is known, the **maximal constant-letter length is read off without scanning**:

    R_a(n) = floor((v2(d_a n-1)-1)/a).

For each j<=R, the prefix state has M transformed by 3^j/2^(aj), losing exactly aj binary valuation. The next a fails after R by the defining floor. The only positive odd singular M=0 is a=2,n=1. Thus every nonroot constant-letter rail is finite, although the number of rails remains uncontrolled. The exact run segmentation of any performed trajectory is canonical, with root stopped or modeled by separately marked B self-steps. This is a finite compression, not a proof of termination.

Special cases (A:a=1, B:a=2):

    A^a(2^(a+1)b-1)=2*3^a b-1 (maximal iff b odd).
    B^r(1+2*4^r b)=1+2*3^r b (maximal iff 4 does not divide b),

for positive integral b and r or a>=1. The latter starts as 8x+1 with x=4^(r-1)b. Its admissible length is exactly floor((v2(n-1)-1)/2). These identities retain the complete original word and carry, not just its endpoints.

## MCF-02 — The corrected +,+ inverse tower and frame orientation (PROVED LOCAL)

F(y)=4y+1 has F^h(y)=4^h y+(4^h-1)/3, and
3F(y)+1=4(3y+1). For x>=0,h>=1 let

    y_h=F^h(4x)=4^(h+1)x+(4^h-1)/3,
    N_h=y_h+1, 3N_h-2=4^h(12x+1).

Here y_h is positive odd, N_h is even, and actual T(y_h)=12x+1, letter 2h. Incrementing h creates a different **preimage of the same target**, not a forward move from y_h to y_(h+1). It therefore belongs to a marked inverse-fiber refinement, which must not be concatenated as a positive causal edge. F has neutral homogeneous orientation because 4 is a square at 7 and 11.

Use an affine chart (h,d), n=h+d u with rational h and nonzero rational d. The full transition in coordinates is

    u' = (L_w d/d')u + (L_w h+beta_w-h')/d'.

A pure rebase at equal underlying state uses w=identity, so u'=(d/d')u+(h-h')/d'. Composition is exact by affine substitution, including basepoint translations. The two centered charts h=-1,+1 are not interchangeable without a ±2 translation. A constant-letter h_a chart eliminates its internal beta term but not the cross-frame correction. A prime-local reduction may be undefined: a=8 gives h_a=1/253 with v11(h_a)=-1. Keep the rational frame and native integer tape even then.

The author's four labels are naturally realized as frame-scale orientations, not intrinsically exclusive dynamical classes:

| Proposed family | Native scale or marked construction | Orientation of that scale |
|---|---|---|
| corrected inverse tower | 4^h (or 4^(h+1)), F has +1 carry | (+,+) |
| 8x+1 input chart | 8 | (+,-) |
| A rail after stripping common binary scale 2 | 3^a | (-,+) for odd a, (+,+) for even a |
| B chain output scale | 2*3^r | (-,-) for odd r, (+,-) for even r |

For the last two statements the frame variable b itself may contribute its own unit character and valuation; an orientation of d is not an orientation of the actual n. For arbitrary scale changes use the ratio d/d' with its two stripped prime ports. No assignment asserts that all members of a family have the same homogeneous causal orientation. The table is a typed realization of the user's insight, with the parity qualification explicit.

## MCF-03 — Four homogeneous sectors and the seam-only channel (PROVED LOCAL)

From CSU-03, units mod77 have unique
x=34^f 43^e 16^t, f,e in {0,1}, t mod15. Define group G=C2×C2 in order (+,+),(+,-),(-,+),(-,-), or bits (f,e). The slope L_w is always a unit at both primes, so

    g(w) = (r mod2,V mod2),
    chi_7(L_w)=(-1)^r, chi_11(L_w)=(-1)^V.

The radix phase t_w is read from the exact L_w modulo77; g and t compose additively. Pure rebases are identity in the physical homogeneous clock. In a coordinate clock the slope acquires d/d'; this is a gauge ratio and cancels at a sewn frame.

A constant-letter rail has V=ar, so its sector is:
* r even: (+,+);
* r odd, a even: (-,+);
* r odd, a odd: (-,-).

**(+,-) is impossible for a single constant-letter causal rail.** It is a genuine mixed-word channel: r even and V odd means the counts of odd and even valuation letters are both odd. In particular two odd-length rails of opposite letter parity yield it. The CSU-04 words AB (11→17→13) and BA (9→7→11) are exact examples. This excludes interpreting the (+,-) frame-scale label as a single homogeneous causal rail label. It also gives a structural zero in the homogeneous one-rail matrix; it is not an empirical frequency. A mixed-word block or a carry-shifted state transfer can populate that channel.

The unit modulus computation is a finite observation, never the full arithmetic tape. In particular phase equality does not imply merger.

## MCF-04 — Native carry factor and four stripped-state sectors (PROVED LOCAL)

For every actual nonzero rational z define the multiplicative local port

    P(z) = ((v7(z),v11(z)), (u7(z),u11(z))),
    u_p(z) = (z/p^v_p(z)) mod p in F_p^*.

This handles nonunits without inserting fictitious inverse residues. The stripped units CRT-combine to a unit mod77 with four orientations and 15 radix phases. This is a multiplicative homomorphism of Q^* into Z² × F7^* × F11^*. It loses global rational height, so retain z itself. Zero is a separate singular state. The integer endpoint is positive, and the signed individual BBP terms are nonzero.

The affine tape gives a canonical source-sensitive ratio

    K_w(n) = (3^r n+C_w)/(3^r n)
           = 1 + C_w/(3^r n)
           = T_w(n)/(L_w n).

Equivalently K is the exact product over performed primitive steps of
(1+1/(3n_j)). It is not fitted. It satisfies the exact multiplicative cocycle
K_wb(n)=K_w(n) K_b(T_w(n)). Hence

    P(T_w(n)) = P(L_w) P(n) P(K_w(n)),
    g_state' = g_state XOR g(w) XOR g(K_w(n)),
    v_p(T_w(n))-v_p(n) = v_p(K_w(n)).

The analogous mod15 phases add. This is a full four-sector state orientation update even at 7 and 11 themselves; their valuations are retained separately. The unstripped characters may vanish, in which case the stripped port is a distinct observation, not a reinterpretation of zero as a sign.

For 7→11, exact data:

    (r,V,C) = (1,1,1), L=3/2, K=22/21,
    g(L)=(-,-), v_(7,11)(K)=(-1,+1),
    stripped g(K)=(-,+),
    stripped g(7)=(+,-), stripped g(11)=(+,+).

Thus the actual state sector displacement is (+,-), even though the homogeneous step is (-,-). The other orientation is supplied by the **native carry**, including the nonunit valuation exchange. This is the actual source bridge, not a guessed phase.

## MCF-05 — Native signed BBP weights and frame-switch correction (PROVED LOCAL)

Use CSU-01 charts (k,j,s) with d=8k+j=s n. The universal j=4 chart uses s=4, and the secondary uses s=1 for odd n=1 mod4 (j=1 or 5) or s=2 for n=3 mod4 (j=6). On a marked source occurrence m=(source identity, primitive tick, n, chart), take the original BBP summand

    B(m)=c_j 16^(-k)/(s n),  c=(4,-2,-1,-1) at j=(1,4,5,6).

For a performed arrow e:m→m' with actual tape w, define its exact signed transfer weight

    W(e)=B(m')/B(m)
        = (c_j'/c_j)(s/s') [2^V n/(3^r n+C_w)] 16^(k-k')
        = (c_j'/c_j)(s/s') [1/(L_w K_w(n))] 16^(k-k').

This ratio is the unique scalar making B(m')=W(e)B(m), with B(m) nonzero. It is not a new BBP formula or a ratio of the full reduced row. Keep its signed rational coefficient and symbolic radix power even at huge clocks. Because all chart coefficients/scales and radix powers are 7/11 units,

    v_p(W(e)) = v_p(n)-v_p(n') = -v_p(K_w(n)), p=7,11.

The unit part of W is recovered by exact stripping, including sign of c and chart scale. Chart rebase n unchanged is an identity tape with unique ratio B(m')/B(m); it has zero primitive clock cost and zero changes in the arithmetic valuation vector, but a potentially nontrivial coefficient/radix ratio. Equal-chart and frame-gauge changes compose and cancel exactly when the full intermediate mark is sewn.

On the 7→11 j=6 rail, B(7)=-1/(16*14), B(11)=-1/(16²*22),
so W=(7/11)16^(-1)=7/176. The valuation shift (+1,-1) is the negative of K's shift; the stripped units are (1,8) at (7,11), signs (+,-). The destination CSU-02 adjacent-pole carry contrast remains +(1/16²)/(21*22), an independently marked additive observation of that same underlying arrow. Do not substitute the contrast for the ratio or for the signed sum Q(k). The three actual native quantities are distinct and reconstructible.

**Switch compression.** For constant-letter run a with n,n' not at its fixed point define H_a(x)=1-h_a/x. Then

    K = H_a(n)/H_a(n').

This follows directly from n'-h_a=L(n-h_a). On a performed sequence of r_m maximal rails with letters a_i, start/end n_i, the cumulative factor is

    K_total = H_(a_0)(n_0)/H_(a_(m-1))(n_m)
              * product_(i=1)^(m-1) H_(a_i)(n_i)/H_(a_(i-1))(n_i).

Every interior factor is a **frame-switch charge**, with exact rational values, signs of prime units and valuations; all rail interiors cancel only in this specifically marked multiplicative observable. Each absolute carry C_w and primitive tape is still retained; K itself cannot substitute for them absent the source/rank. The root a=2,n=1 is singular in H: use original K=4/3 on a root step, not 0/0. For positive nonroot junction n>=3 and h in [-1,1], the mean-value theorem gives absolute log switch charge <= |h_a-h_b|/(n-1) <=2/(n-1). If the junction states are distinct, sorting positive odd junctions gives a logarithmic upper envelope H_(m-1) for the absolute switch-log sum. This does not bound p-adic valuation excursions or rational heights; no identification of a small real charge with a small secondary carry. It recovers a local real occupation form without a new fixed-source conclusion.

## MCF-06 — The operator-valued four-sector matrix (PROVED LOCAL)

Let the base objects be marked actual occurrences with all chart data. A generating forward arrow has a paid tape and the exact time advance r; a chart rebase has zero time and same arithmetic state. The free path category extends these assignments uniquely by composition, path concatenation retaining every intermediate mark and valuation. On a finite record, or finitely supported actual source graph with finite outdegree, use the free vector module on marks. Define W_g as sum of matrix units |m'><m| times W(e), over arrows of shift g. Coefficients may be exact Laurent monomials in a symbol later specialized to 16; arithmetic weights themselves are rational. The occurrence mark prevents fictitious composition across source/clock mismatches. If a particular finite record has more than one lawful continuation, keep them separately marked; matrix products sum only actual composable words. Formal inverse-fiber refinements from MCF-02 are not placed in this forward matrix.

On four orientation fibers let P_g be the permutation h→h XOR g. Then

    M = sum_g P_g tensor W_g

or, in sector order (++,+-,-+,--), row target and column source,

    [ W00 W01 W10 W11 ]
    [ W01 W00 W11 W10 ]
    [ W10 W11 W00 W01 ]
    [ W11 W10 W01 W00 ].

There are two natural versions with identical native signed coefficients:
* homogeneous shift g=g(w), for the accumulated causal multiplier;
* stripped-state shift g=g(w) XOR g(K_w(n)), for actual observations.
In the latter, the realized source orientation lifts to its genuine target orientation. A given mark only realizes its one state-sector coordinate; the other fiber copies enable an equivariant comparison, not additional arithmetic events. Each shift can also carry t mod15, giving the full 60-component orientation-phase extension with the integer valuation vector separately on the arrows. The implementation checks the four-sector matrix and exact phase cocycle. No claim that 60 arbitrary fibers are actual number states.

For the four characters h in G the Walsh matrix H_(h,g)=(-1)^(h·g) satisfies H H^T=4 I. Conjugation exactly block-diagonalizes M into

    W_hat_h = sum_g (-1)^(h·g) W_g.

No commutation of W_g with one another is assumed. This is a decomposition into four signed operators, not four scalar poles. If a finite adjacency is chosen, these give ordinary finite transfer resolvents; a Hilbert-space or unbounded global extension needs independent domain/norm analysis. In the homogeneous maximal-rail matrix W01=0 before mixing, but the corresponding entry after products can be nonzero. In the actual state matrix W01 can be nonzero in one move, as 7→11 demonstrates.

**Gauge firewall and hostile controls.** With D diagonal on marks, D_mm=B(m), on each finite graph W(e)=D_m'/D_m; hence M=D M_unweighted D^(-1), extended identically over orientation fibers. This is exact regardless of whether the signed coefficients are positive. On an infinite graph B may tend to zero rapidly and D^(-1) need not be bounded, so no Hilbert-space similarity asserted there. Further, the stripped-state displacement equals g(P(n')) XOR g(P(n)), so on every finite marked graph reindexing each mark's orientation by g(P(n)) conjugates actual-state transfer to the identity-sector shift matrix. This is an actual gauge triviality, not a source spectral gap. The homogeneous transfer need not be trivial on cycles of the underlying arithmetic state graph (as distinct from the marked time ray): at n=1 a genuine B self-step moves homogeneous orientation (-,+), but K=4/3 cancels it, actual state is unchanged and BBP ratio equals 1. A nontrivial homogeneous sector is therefore not evidence of nonmerger.

The mod77 finite root-shadow from CSU-05 survives: n=1+77*2^(2L+1) follows L letters 2, has residue 1 mod77 throughout, same homogeneous phase as the root tape, and remains >1. We do not claim its exact stripped units or exact BBP presentation are always identical. Distinct source/clock marks reject false history concatenation even when the projected residue and value agree.

## MCF-07 — Coupling to the fixed-source RHB boundary (OPEN)

Read-only #1193 gives a lag-one recharge/Dirichlet equivalence with root arrival. The rail matrix supplies exact compression of both histories by splitting tapes at a common **primitive tick**; arbitrary alignment by macro count is invalid. At equal primitive times for two actual tapes absolute endpoint difference is

    delta'=(3^r_x x+C_x)/2^V_x - (3^r_y y+C_y)/2^V_y.

Keep each original C,V and exact source. Their K ratio, switch product and 7/11 prime-port vector are an auxiliary native diagnostic, not a replacement for RHB binary recharge or native Gamma/Talisman corrections. There is no source-derived upper bound on their sustained prime-height production. On a fixed finite record the BBP-weighted actual matrix is gauge-trivial, and positive-root shadows defeat finite residues; independently derived non-coboundary observable plus a fixed-source bound is necessary for a new spectral rigidity claim.

Next probe: on synchronized marked lag pairs record the signed difference of switch charges, full C/B correction, valuation and unit ports, exact gauge endpoints, and the primitive tick integral of cumulative recharge. Compare same-source prefix and fresh source holdouts, keeping root, long valuation-one rail, long valuation-two chain, a>=3, both mixed word orders, unit/nonunit and chart-rebase controls separately. Before numerical exploration register a proposed bound independent of the stop horizon, or a residual that fails on matched but improperly spliced histories. No simulated or fitted word is a performed source. A proof of sublinear fixed-source recharge or equivalent bounded height remains MCF-R, OPEN. No proof of Collatz, π normality or RH.

**Verdict:** the four-sector matrix exists as exact typed causal transport, with native BBP ratios and source-derived signed carry shifts. The most substantive constraints are the maximal-run closed form, the mixed-only homogeneous channel, and the all-carry switch product. The finite pure-gauge sector spectrum cannot itself certify convergence.
