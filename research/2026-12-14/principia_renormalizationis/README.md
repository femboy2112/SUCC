# PRINCIPIA RENORMALIZATIONIS — convolutional growth blocks, reciprocal peeling and endpoint-minimal sources

2026-12-14. Additive research from Main XXX 4830c1eecf1cbe99955fafebd6b47a60b9930053. Author cue: the valuation–unit spectral record is a convolutional signal; exploit the (n-1)/2 structure inside that signal. Steelman: move the binary boundary vertically through a literal horizontal arithmetic convolution, then use the resulting whole-block signal to build exact smaller-source certificates. CUCC means a realized common refinement, not independent contact or physical entanglement.

## Passport and scope

Read AGENTS.md, docs/METHOD.md, docs/CUCC.md, docs/COLLATZ_FRONTIER.md; [CONVOLUTIONIS CN-01–06](../../2026-12-11/principia_convolutionis/README.md) supplies the marked affine polynomial, odd-run identity and inverse rail; [ROTATIONIS RO-13–18](../../2026-12-13/principia_rotationis_collatz/CHEBYSHEV_FM.md) supplies the oriented logarithmic phase and bandwidth; [MODULATIONIS MD-01–04](../../2026-12-13/principia_modulationis/README.md) and [RADICIS RD-05–08](../../2026-12-13/principia_modulationis/radicis/README.md) supply current, winding-two blocks and boundary controls; [REDITUS XC](../principia_reditus/collatz/MANUSCRIPT.md) supplies the distinct parity-cylinder minimal-source problem and the audited source-specific obstruction. Main XXX's audit is controlling. Concurrent PRs #928 and #929 metadata consulted only; no claim to have audited their full contents. Classical antecedents: binary parity conjugacy of Bernstein–Lagarias (cited in CN), the usual affine iteration and inverse Collatz tree, elementary carry arithmetic and lifting of units modulo powers of 3. No priority claim. All statements below concern positive odd integers except the explicitly declared Haar reference on odd 2-adic integers and finite polynomial/affine instruments. No universal convergence or physical claim.

Notation: shortened T(n)=(3n+1)/2 on odd n, n/2 on even n; accelerated C(n)=oddpart(3n+1). Let R(n)=(n-1)/2 on odd n. For a positive integer n write D_n(z) for its finite binary digit polynomial, D_n(2)=n. Also D_0=0. Normalization N is the canonical digit polynomial of a nonnegative integer obtained by evaluation at 2, not a linear polynomial map.

## RN-01 — exact carry–valuation–unit convolution [PROVED LOCAL]

On positive odd n, X=D_n, Y=D_(3n+1), U=D_(C(n)), a=v2(3n+1). With raw coefficients b_j=x_j+x_(j-1)+1[j=0], incoming c_(-1)=0, define c_j=floor((b_j+c_(j-1))/2), y_j=b_j+c_(j-1)-2c_j. Trailing zeros are understood; the carry terminates. Thus with CARRY(z)=sum c_j z^j,

    Y(z)=(1+z)X(z)+1+(z-2)CARRY(z)=z^a U(z).

This is a local convolution by delta_0+delta_1 plus a boundary impulse, followed by exact nonlinear carry normalization. Fourier evaluation z=exp(i omega) yields Yhat=e^(ia omega) Uhat, |Yhat|^2=|Uhat|^2. The displacement is an oriented phase ramp on this *digit-index* Fourier axis; not the distinct log-height FM clock of RO-13. With a known nonzero payload polynomial, the full complex spectrum determines the displacement, since polynomial equality implies equality of valuations; magnitudes alone do not. In fact n=1,5,21 give respectively a=2,4,6 and U=1, with identical power at every frequency. A deterministic record of n adds no new contact.

At evaluation z=2 the carry residual vanishes, yet the output digits and valuation depend on it. Dropping that residual is refuted by n=5: raw (1+z)(1+z^2)+1=2+z+z^2+z^3, canonical Y=z^4. This is the literal activating wavefront; no physical propagation is asserted.

## RN-02 — reciprocal peeling, seam sectors and the nested causal sheet [PROVED LOCAL]

For n=2k+1, X=1+z D_k. Evaluation and uniqueness of canonical digits give

    N((1+z)X+1)=z N((1+z)D_k+2).

The kernel survives the vertical peel while the forcing changes from 1 to 2. C(n)=oddpart(3k+2). The full reduced map R C R^(-1) is

    k odd:          (3k+1)/2,
    k=0 mod 4:     3k/4,
    k=2 mod 4:     R(C(k/2)).

Indeed in the first case 3k+2 is odd; in the second its valuation is exactly 1; in the third write k=2h, h odd, and use 3(4h+1)+1=4(3h+1). Thus n=4h+1 (odd h) and h have the same next odd state. The even-k sectors exclude all n=1 mod4 other than 1 as least counterexamples, by direct descent or a smaller common future. This is a recovery of a classical restriction, not new global descent.

More generally R_d(n)=(n+1)/2^d-1 is defined on n=-1 mod2^d. If r=v2(n+1) and 0<=d<r, then R_d(n) is odd and

    R_d(T(n))=T(R_d(n)).

Proof: T(n)+1=3(n+1)/2; the peeled input is odd, so the same identity holds there. The equality remains true when the peeled output is even. Only legal integer reports are used. At d=r the input is even and the odd-branch intertwiner is not available. This is a triangular commuting causal sheet, not an unconditional commutation of R with C. For example n=5,k=2: R(C(5))=0 while T(2)=1. The 5n+1 mutant also breaks the root-centered identity: T_5(7)=18 whereas T_3(7)=11; more specifically T_5(n)+1=(5(n+1)-2)/2, not 5(n+1)/2.

## RN-03 — maximal 1-run / 0-run block and convolution compiler [PROVED LOCAL]

Let

    n=2^r q-1, r=v2(n+1)>=1, q odd positive,
    s=v2(3^r q-1)>=1,
    B(n)=m=(3^r q-1)/2^s (odd positive).

The shortened parity word up to the next odd state after the first even passage is exactly 1^r 0^s, of length r+s. For 0<=j<=r, T^j(n)=3^j 2^(r-j) q-1 (even at j=r). For j<r-1, C=T; the r-th accelerated step has gap s+1. Thus B(n)=C^r(n); for n=1, r=s=1, B(1)=1. Any actual positive path reaching 1 stays there; a block cannot hide a failure to reach 1. The variable-time clock is defined everywhere on positive odd integers.

The payload signal is

    N((1+z)^r D_q(z)-1)=z^s D_m(z).

The binomial kernel is the r-fold convolution power of delta_0+delta_1. Evaluate at 2 to prove the identity; signed normalization of the subtract-one expression is on its nonnegative evaluation. This is a literal convolution law on a marked whole block, not a linear binary-digit dynamics. In log-height coordinates,

    log2(m/n)=r log2(3/2)-s+log2(1+1/n)+log2(1-1/(3^r q)).

The last two terms retain the exact finite boundary forcing. If the same block is expressed by an affine operator,

    B_(r,s)(n)=(3^r n+3^r-2^r)/2^(r+s).

For a source law supported on the legal cylinder, using positive Fourier exponent, its pushforward is e^(2 pi i xi b) muhat(g xi), with g=3^r/2^(r+s), b=(3^r-2^r)/2^(r+s). Compose affine maps in actual chronological order, i.e. convolution of point masses on the affine group. The histogram of block lengths alone is not sufficient because the affine translations do not commute in general. A block ket |n>_F |r,s> |m>_S is an authenticated CUCC record, with q reconstructed by either rail. The marked inverse is

    q=(2^s m+1)/3^r, n=2^r q-1,

    3^r | (2^s m+1), r,s>=1, m positive odd.

Conversely these conditions imply q positive odd, exact valuations r,s, and the actual shortened block by the displayed derivation. No illegal virtual inverse is admitted. The ternary endpoint m is always a unit modulo 3. Every positive odd ternary unit has a preimage: r=1 and s=1 if m=1 mod3, s=2 if m=2 mod3.

## RN-04 — ternary payload transfer and strict smaller-source certificate [PROVED LOCAL]

If 3|q, then the source

    n'=2^(r+1)(q/3)-1

is positive odd, strictly smaller than n, and B(n')=B(n) with the same s, because 3^(r+1)(q/3)-1=3^r q-1. Iterating t=v3(q) times gives

    n_min(s)+1=(2/3)^t (n+1).

For fixed endpoint m and terminal displacement s, the entire inverse fiber has r in 1..v3(2^s m+1); n+1=2^r(2^s m+1)/3^r decreases strictly with r. Thus the transfer above reaches its unique minimal source at fixed s. This is an exact exchange of one ternary payload digit for one binary growth grade, with the same authenticated block endpoint and terminal valuation. It preserves the convergence verdict, not chronological time, r or n.

Consequently a least positive bad seed (if one exists) has q coprime to 3, equivalently 3 does not divide n+1. Together with RN-02, n=3 or 7 mod12. Example n=11 has r=2,q=3,s=1,m=13; n'=7 has r=3,q=1,s=1,m=13. No assertion that the smaller seed is on the original forward path; the shared future is the certificate.

## RN-05 — exact bounded inverse-fiber minimum using ternary exponent lifting [PROVED LOCAL]

Unlike RO-19's minimal source for a fixed parity cylinder, this minimizes across ALL first whole-block histories with the same authenticated endpoint. Fix m positive odd with 3 not dividing m and height H>=1. For each r<=floor(log2(H+1)), an inverse block exists iff

    2^s = -m^(-1) mod 3^r, s>=1.

The solutions form one exponent class modulo p_r=2*3^(r-1). To see this without an imported discrete-log assumption, 2 has order 2 modulo 3 and v3(2^2-1)=1. Cubing a unit 1+3^k u with 3 not dividing u raises the difference valuation exactly by one; hence ord_(3^r)(2)=2*3^(r-1), the number of units. A residue e_r in [0,p_r) is lifted from r to r+1 by testing e_r+t p_r for t=0,1,2; exactly one works. Start e_1=1 for m=1 mod3 and 0 otherwise. Let s_r be e_r if nonzero and p_r otherwise (least positive solution). Since n increases strictly with s for fixed r, the minimum among all n<=H with B(n)=m is the minimum of

    n_r=2^r(2^s_r m+1)/3^r-1

over candidates n_r<=H. If none exists the bounded fiber is empty. This is an exact finite compiler using O(log H) growth grades and three modular lift tests per grade (when reusing successive lifts; the reference code recomputes lifts). It does not enumerate all n<=H or step their Collatz paths. Avoid constructing astronomical powers: if 2^s_r exceeds 3^r floor((H+1)/2^r), reject the candidate before exponentiation. The probe uses a conservative bit-length guard, then exact comparison. No bit-complexity optimality or speedup against all methods is asserted.

Take H=n and m=B(n). The minimum F(n)<=n always exists. If F(n)<n, n and F(n) have the same convergence verdict. Define a deterministic legal-for-verdict reducer L(n)=F(n) if F(n)<n and B(n) otherwise. Unlike C, an F edge need not be a chronological forward edge. A finite L path to 1 certifies convergence of its original seed by induction along shared futures. A global termination theorem for L would prove Collatz; it is not established. A least bad seed must satisfy BOTH F(n)=n and B(n)>=n, since B(n) and n share the convergence verdict. This is stronger as a local test than RN-04, which minimizes at fixed s only.

## RN-06 — exact infinite obstruction to one-block descent [PROVED LOCAL; universal local descent REFUTED]

For every odd r>=3, n=2^r-1 is a Mersenne source. Its payload is q=1, and 3^r=3 mod4 gives s=1. Its endpoint m=(3^r-1)/2 exceeds n: 3^r>2^(r+1) for r>=3 (check r=3, then induction). Also F(n)=n. Indeed any inverse source n'<=n must have r'<=r because n'+1>=2^r'. For its s'>=1,

    n'+1=(2/3)^r' (2^s' m+1)
         >=(2/3)^r(2m+1)=2^r=n+1.

Equality forces r'=r,s'=1. Thus arbitrarily large strictly expanding sources are already the unique smallest source of their whole-block endpoint. This defeats the proposed theorem that reciprocal peeling plus one-block fiber minimization always gives descent, including any proof based solely on uniform one-block contraction. The explicit control 31 -> 121 has r=5,s=1,q=1 and F(31)=31. This is not a Collatz counterexample.

More generally arbitrary prescribed finite r,s>=1 occur at arbitrarily large sources even with q coprime to 3. Choose q=3^(-r)(1+2^s) mod2^(s+1), and impose q=1 mod3 by CRT. Thus neither r alone nor the absence of the ternary shortcut forces a lower bound on s beyond 1. For fixed r,s, exact descent occurs iff

    (2^(r+s)-3^r) q > 2^s-1.

Negative or zero left coefficient forbids descent. For q=1 and even r, the elementary LTE identity gives s=2+v2(r): factor 3^r-1 repeatedly into difference and sum, using v2(3^2-1)=3 and v2(3^(2j)+1)=1. For odd r, s=1. Neither class determines the eventual orbit. For example 63 has even r=6,s=3 but B(63)=91>63. The growth and compression poles -1 and -1/3 in Z_2 are distinct from actual positive states; compare the RD-07 negative-root boundary ghost.

## RN-07 — exact two-clock convolution under Haar, critical gain and its source firewall [PROVED LOCAL]

Reference ONLY: normalized Haar on odd Z_2, excluding the null set of infinite runs and singular exact roots. For a single block, (r,s) has probability 2^(-r-s). One can see this from the unique parity cylinder 1^r 0^s 1 modulo 2^(r+s+1), with the leading odd bit conditioned. On that cylinder n=n_0+2^(r+s+1)t maps to m=m_0+2*3^r t. Since 3^r is a 2-adic unit, the endpoint is conditionally Haar odd. Induction gives independent identically distributed pairs (r_i,s_i), and independence of r,s within each pair, for all finite block counts under this reference. This is the classical parity conjugacy viewed on a variable-time clock. It is NOT a distribution theorem along a selected positive integer or under the RO-20 inverse-square source.

The bivariate clock generating signal is

    G(z,w)=sum_(r,s>=1) 2^(-r-s) z^r w^s
          = z w / ((2-z)(2-w)), |z|,|w|<2.

Block-length sums have generating function G^j; equivalently their distributions are j-fold ordinary convolution. Keep the ordered word for affine offset, since this scalar convolution loses chronology. Define random linear gain g=3^r/2^(r+s). Then E[r]=E[s]=2,

    E[log2 g]=2 log2(3/4)<0,
    E[g]= (sum_(r>=1)(3/4)^r)(sum_(s>=1)(1/4)^s)=1,
    E[g^2]=infinity (the r series has ratio 9/8).

For 0<p<1, strict concavity gives E[g^p]<1. This is a useful fractional-moment target, not a height Lyapunov proof. The Haar model has a negative log drift, critical first moment and infinite second moment for the block gain itself. Independent reference gain convolution is therefore a bad substitute for actual positive-source pressure or second-moment contraction. The gain's affine offset and the source-conditioned endpoint law are retained separately. Arbitrarily long legal growth prefixes and the explicit Mersenne family refute any pathwise inference from this reference drift. The prior Main XXX RO-22/XC-14 audit already warns that changing gap weights changes the arithmetic law; this result supplies another precise boundary.

## RN-08 — discriminating continuation and claim ledger

| Claim | Status | Boundary / next lamp |
|---|---|---|
| RN-01 digit convolution, carries, phase displacement | PROVED LOCAL | Power-only decoder refuted by 1,5,21; retain phase and payload |
| RN-02 peeling and exact sector map | PROVED LOCAL | Unconditional intertwiner refuted at 5; mutant 5n+1 control |
| RN-03 maximal block compiler, legal inverse and oriented Fourier transport | PROVED LOCAL | Retain r,s, actual marks and cutoff; compare independent shortened replay |
| RN-04 ternary transfer | PROVED LOCAL | Fixed-s minimization only; arbitrary s requires RN-05 |
| RN-05 bounded complete endpoint minimum | PROVED LOCAL | Exhaustive finite oracle comparison; no universal L descent |
| RN-06 expanding endpoint-minimal Mersenne family | PROVED LOCAL | Uniform one-block descent REFUTED; no escape claim |
| RN-07 Haar law and critical gain | PROVED LOCAL | Selected-source transfer OPEN; no second-moment contraction |
| Universal Collatz via L or multiblock fiber minimization | OPEN | Need well-foundedness or actual-source tightness, not Haar substitution |

Next lamp: construct multiblock endpoint-minimal certificates while retaining total shortened ticks and source weight, and determine whether a well-founded descent rank exists on the expanding minima that survive RN-05. Compare against the ordinary minimum over fixed parity cylinders and the Main XXX XC-13 controls. Pass: exact strict smaller positive common future with replay. Fail: a proved family of expanding minimal sources at the proposed horizon. Ambiguous: finite coverage, unbounded lookahead, or a reference average without selected-source estimates. Include negative root ghosts, nonintegral anchors, 5n+1 cycles, and Mersenne families; do not silently replace the source or confuse a common future with an actual chronological descent. RN-06 already kills the one-block version.

Frodo: literal source and chronological activations. Sam: peeled payload, carry field, r/s and history. Smeagol: minimum inverse-fiber proposal. Gandalf: legality and strict height certificate. Gollum: power-only aliases, Haar substitution and the expanding minimal family. CUCC: common realized block with both source and endpoint, not a new independent witness.

## Continuation: asynchronous clocks

[RECIPROCAL CLOCKS RN-09–10](RECIPROCAL_CLOCKS.md) proves the unequal-clock common-future filtration, upstream ternary descent criterion, and the 27/31 repair, with an independent 65,536-source twelve-block census. This supersedes equal-clock-only certificate search as the broader finite instrument, without settling universal closure.

## Continuation: the 27/31 phase transition

[PRINCIPIA TRANSITIONIS RN-11–16](PHASE_TRANSITION.md) constructs the cumulative forward patch and source ownership, proves the exact 27 mod1024 two-block resonance, and gives reciprocal prime-power and Mersenne families with arbitrarily large two-block amplification or ternary source depth. Same-prefix controls refute identification of the phase pattern with global patch novelty. Executed exact BigInt and disjoint Python holdout receipts are retained.

## Continuation: the ternary root boundary

[PRINCIPIA RADICUM RN-17–21](TERNARY_ROOTS.md) builds on the existing FOLIORUM and DIAGONALIS root grammar: finite exponent caps for exact inverse-depth minima, a ternary phase lower envelope, and an explicit terminating family defeating every fixed accelerated-clock asynchronous aperture. [Whole-block root compiler RN-22–23](BLOCK_ROOT_COMPILER.md) proves saturated ternary-factor root classification and exact variable-time block minima, including a finite incumbent construction on the sufficient lane. The two clocks are not interchangeable; universal certificate coverage remains OPEN. Executed BigInt and separate Python oracle receipts retained.

## Continuation: signed and fractional phase coupling

[PRINCIPIA PHASIUM RECIPROCARUM RN-24–29](SIGNED_PHASE_COUPLING.md) gives an injective periodic-anchor address for positive root inverse histories, an exact signed reciprocal denominator-debt classifier, the negative -5 block reference and its 27/31 phase exit, arbitrarily deep actual terminating whole-block witnesses, and the exact lane horizon for 27. Negative and fractional companions are legal phase transports, not positive convergence witnesses. The general uniform asynchronous block horizon remains OPEN. BigInt and disjoint Python Fraction receipts retained.

## Continuation: Gamma, phase transitions and Oily seam action

[PRINCIPIA GAMMATIS RN-30–37](GAMMA_SEAM_ACTION.md) derives the exact frame-change cocycle and asymmetric binary-prefix/ternary-suffix anchor triangle, Gamma products and signed discrete-continuum seam finite parts on actual legal integer rays, trigamma Green response and orthogonal retained-action ledger. A separately declared symmetric clock tilt recovers Gamma(2), Euler–Mascheroni and the canonical auxiliary Oily transform; the sign-split control shows that the limiting scalar does not distinguish expanding from contracting reference phases. RN-37 bounds phase precision by source and reduced anchor height, ruling out bounded cumulative anchor dictionaries for arbitrarily long prefixes of a fixed ternary root. Global selected-source transition bounds remain OPEN. Exact and numerical receipts retained.

## Continuation: activating virtual field

[PRINCIPIA ACTIVATIONIS VIRTUALIS RN-38–45](VIRTUAL_ACTIVATION_FIELD.md) constructs exact residue-channel Green refinement and Gamma/Oily scale corrections, source-atom concentration, the marked Collatz Gamma incidence, exact visible/hidden Schur boundary action, and a sharp known-edge wavefront connectivity discriminator. The 5x+1 shared-anchor countercontrol and zero counting-space spectral gap separate arithmetic certificates from phase-only connectivity. Global source-conditioned coverage remains OPEN. Two exact JS banks and executed Python dense-oracle receipts retained.

## Continuation: marked adelic arithmetic boundaries

[PRINCIPIA LIMITIS ADELICI RN-46–54](ADELIC_BOUNDARY.md) proves the full normalized ternary unit image via a bounded binary gap compiler, exact prefix annuli, integral lifetime and terminal orientation, source-alias shells, a reference entropy ledger, simultaneous real/ternary boundary separation, the source-marked finite-connection equivalence, and the conditional whole-block root-grade compiler with binary accumulation poles. The global marked coverage assertion remains OPEN; unmarked source identification is REFUTED. Executed Python Fraction, direct modular census, literal replay and mutation receipts retained in [BOUNDARY_RECEIPT.md](BOUNDARY_RECEIPT.md).

## Continuation: cyclotomic boundary resolution

[PRINCIPIA PHASIUM LIMITIS RN-55–60](CYCLOTOMIC_BOUNDARY_RESOLUTION.md) joins DG-122–134 to the RN-46–54 boundary: exact first-hit shell × marked phase image, same-conductor and same-growth-grade aliases, finite character projectors, a logarithmic conductor aperture, source-specific binary capture, and an exact reciprocal phase/height law on fixed-boundary root families accumulating at dyadic poles. Marked source discrimination is PROVED LOCAL; universal source coverage remains OPEN. [Executed exact receipt](SHELL_PHASE_RECEIPT.md).

## Continuation: real Chebyshev capture

[PRINCIPIA CHEBYSHEVII LIMITIS RN-61–67](CHEBYSHEV_BOUNDARY_CAPTURE.md) gives the real primitive polynomial tower and cumulative first-hit factorization, single-bit orientation transport, uniform-condition Gram and minimal-degree cardinal decoder, exact dyadic-pole energy removal, a finite source/degree-dependent Chebyshev residual capture threshold, and a fixed-boundary counterfeit and inverse-square band-edge law. PROVED LOCAL; universal moving-threshold capture OPEN. [Executed exact receipt](CHEBYSHEV_CAPTURE_RECEIPT.md).

## Continuation: Chebyshev shadow descent and Main XXXI handoff

[PRINCIPIA DESCENSUS CHEBYSHEVII RN-68–74](CHEBYSHEV_SHADOW_DESCENT.md) proves the orientation-selected phase/2-adic proximity comparison, constant height-weighted spectral gap, exact near-miss shadow descent with compression exponent `1-log2(3)/2`, local r>=7 and original-source contraction criteria, and hostile root/Mersenne/27–31 controls. Universal selected-source growth/deep-agreement coverage remains OPEN; smaller-unit descent alone does not discharge root-only induction. [Exact execution receipt](CHEBYSHEV_SHADOW_RECEIPT.md). [Main XXXI integration handoff](HANDOFF_MAIN_XXXI.md) inventories the three outstanding draft donors and their qualified frontiers.

## Reproduction

Standalone exact BigInt probe: node probe.mjs. Independent literal-clock oracle: python multiblock_probe.py. See [receipt](RECEIPT.md). Full checkout/provenance/Lean/root test suite and hosted CI are not established by this connector session. No edits to imported, archival, canonical or workflow files; draft integration only.
