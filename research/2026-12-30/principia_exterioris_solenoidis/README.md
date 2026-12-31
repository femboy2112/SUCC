# PRINCIPIA EXTERIORIS SOLENOIDIS
## Native chiral carry commutators, ramified exterior transport and the recharge/innovation distinction

2026-12-30. Additive child of [RECYCLATIONIS HORIZONTIS #1196](https://github.com/femboy2112/SUCC/pull/1196), exact commit `30226101ffa222867318334ad8f68be9519b4e66`. The parent contains the exact archived [SOLENOIDIS FIBONACCIANI #1158](https://github.com/femboy2112/SUCC/pull/1158), PP, EA, RHB and RH; [PRESSIONIS EXISTENTIALIS #1170](https://github.com/femboy2112/SUCC/pull/1170) and [FUNCTIONIS RIEMANN–ZAPPA #1192](https://github.com/femboy2112/SUCC/pull/1192) are separately pinned read-only sister sources. [Claims](CLAIMS.md) · [implementation](exterior.py) · [provenance](PROVENANCE.md) · [validation](VALIDATION.md).

**Author's premise (Leah):** the chiral splitting of 1 may be the exterior encoding of the Eisenstein virtual-field solenoid. Derive native chiral exterior transport and recharge rigidity, coupled to J*0, Riemann–Zappa and Ping-Pong. Preserve all carry.

**Verdict.** We obtain a strong exact identity not supplied by the generic norm law: the exterior of the actual two carry legs B,D is *one half of the signed ordered PP commutator*. The native paired Fibonacci parity limits have an exact chiral eighth-torsion displacement and a marked exterior of magnitude 1/8, while their full chiral lifts are non-torsion. We construct an associative central lifted convolution of J*0 and an exact second-order Gamma carry of rate 9. The native RZ cross-remainder determinant is the same exterior form on a different, explicitly declared homogeneous chart. The origin-credit and local-recharge exteriors are distinct. We prove their exact transport, paid reconstruction and coercive necessary growth on a persistent pair. We also prove structural obstructions to forcing fixed-source rigidity from either a bounded real exterior or the local exterior quotient alone. RHB-R (selected sublinear recharge), OT-08, and physical interpretations remain open; no infinite observed orbit or actual physical field is claimed.

## ESX-01 — Orientation, norm, and the actual solenoid domain (PROVED)

Use O=Z[omega], omega^2+omega+1=0, oriented coefficient basis (1,omega), e=1 wedge omega. Set

    u=-omega^2=1+omega; v=-omega.
    u+v=1; uv=1; conjugate(u)=v; u wedge v=-e.

The integral chiral frame is I(a,b)=a u+b v with coefficient pair (a,a-b). Its determinant is -1; inverse reads a and a-b_coeff, so the original signs are retained. The trace of I(a,b) is a+b, its conjugation exchanges the two coordinates, and the signed conjugate-odd difference is (a-b)(u-v). This is a linear coordinate realization, not a superposition postulate for physical states. All area scalars below are coefficients of e, including the sign.

Multiplication by z=A+B omega has matrix

    M_z=[[A,-B],[B,A-B]], det M_z=N(z)=A^2-AB+B^2,
    (z u) wedge (z v)=-N(z)e.

For rational coefficients local valuations extend by clearing denominators. For z≠0,

    v3 N(z)=v_beta(z), beta=1-omega,
    v2 N(z)=2 min(v2(A),v2(B)),

where a zero coefficient is omitted. The first follows from beta^2=-3 omega, N(beta)=3 and N(A+B omega)=(A+B)^2 mod3; the second by checking the three nonzero coefficient pairs mod2 (the polynomial X^2+X+1 has no roots mod2), then removing their common 2-content. The sign of the exterior is not the norm. On the ordinary real plane the oriented Euclidean area differs by the fixed factor sqrt(3)/2.

**Full native domain.** SF-01 uses the compact planar solenoid S_E=lim C/(3^m O)=(C × O_hat_beta)/Delta O, paired representative [z,t] with phase z-t_m at level m. An integral coefficient matrix commutes with every reduction in this cofinal even tower and acts on real and deck coordinates. Its linear exterior transport is determinant, with conjugation -1, multiplication N(z), and native F=[[1,1],[1,0]] determinant -1. The winding period 8*3^(m-1) of F at level m≥1 is inherited SF-01; its determinant is only (-1)^k. Thus an exterior-only rank winding cannot distinguish k=0 from k=2 even at arbitrarily deep levels. F itself need not preserve odd beta layers, precisely as SF-01.

**Finite deck exterior.** In O/3^m O, wedge descends to Z/3^m. At odd layer 3^m beta O, the ideal's coefficient basis is 3^m times columns (1,-1),(1,2), with Smith invariants (3^m,3^(m+1)). Consequently wedge_Z^2 of that module is Z/3^m, NOT Z/3^(m+1); there is no extra scalar exterior digit. E.g. 3^m in O/3^m beta O is a nonzero vector annihilated by every exterior pair modulo 3^m. Preserve the ramified coefficient and marked sign separately. These are exterior functors on lattice quotients/tangent/deck modules, not a pointwise bilinear form on the WHOLE compact solenoid.

**Counterexample to quotient pointwise wedge.** In the paired solenoid, [0,0]=[1,1]. Pair them separately with [omega/2,omega/2]. Marked componentwise determinants are [0,0] and [1/2,1/2], the latter nonzero paired two-torsion. Hence no canonical pointwise alternating bilinear operation on bare S_E points can equal these determinants for all lifts. The exterior value in this work carries a based representative/affine chart, or is in a finite lattice deck or the linear transport representation. The user’s requested "exterior encoding" therefore genuinely needs the carry, not just wrapped endpoints.

## ESX-02 — Exact ramified kernel and neutral horizon transport (PROVED)

For integral z, multiplication on O/beta^ell O has kernel 3^min(ell,v_beta(z)), image 3^(ell-min(ell,v_beta(z))), treating z=0 as full kernel. Indeed beta is prime with residue field F3 (omega=1), and O is principal on the beta-primary tower: after factoring its beta depth d, the remaining unit acts invertibly. A preimage of zero must have beta depth ≥ell-d. At even levels 2m, for d=2k+epsilon, the matrix's Smith 3-exponents are k,k+epsilon; kernel size is 3^(min(m,k)+min(m,k+epsilon)), the same value. Thus the norm of the multiplier records the exact lost ramified volume, NOT a probability of merger for a selected pair. A norm-3-unit multiplication cannot erase a deck distinction at any paid level.

If delta is the difference of two marked coefficients, multiplication by z shifts its beta horizon by d. Define the normalized neutral charge of the full finite group O/beta^ell O by the sum of its nontrivial characters on delta:

    A_ell(delta)=3^ell 1_{v_beta(delta)≥ell}-1,
    shell_ell=3^ell I_ell-3^(ell-1) I_(ell-1).

This is standard finite character orthogonality on the actual additive quotient. It has the exact shifted collision rule I_ell(z delta)=I_max(0,ell-d)(delta), with z=0 separately. For a real integer scalar δ on the subdeck, v_beta(δ)=2v3(δ). The scalar subgroup at beta^ell has order 3^ceil(ell/2), and each scalar character has 3^floor(ell/2) extensions in the full character group (restriction dual to the scalar subgroup inclusion; counts also follow from the explicitly Smith-diagonalized finite group). Average over this multiplicity before reading scalar RZ: at even levels 2j the normalized scalar conductor is 3^j, not 9^j. Consequently the scalar shell of RHB is 3^j I_j-3^(j-1) I_(j-1), not the unadjusted Eisenstein shell. This is an explicit coupling of the solenoid deck with the RZ character current without an artificial positive measure or hidden loss of the extra coefficient.

Rational multipliers with negative beta depth are NOT declared endomorphisms of the full deck, and dyadic division is not invertible on all of S_E. Retain marked rational lifts and the denominator-clearing rank. The raw integer operand for finite certificates is admitted separately.

## ESX-03 — Native chronological carry exterior (PROVED; main identity)

Use the actual SF Mark/PP word w, P=2^V, H=3^n, C the full affine odd carry, B=(H+C-P)/2, D=(P+C-H)/2, G=P-H. Both chronological legs are already in the native arithmetic construction. B+D=C, D-B=G. Define

    Z_w = B_w u + D_w v
        = C_w/2 + (H_w-P_w)(u-v)/2.            (1)

This is a faithful marking of the two carry legs, with P,H and the ordered word retained (Z by itself does not always recover rank). For w followed by b, exact PP affine composition gives

    Z_(wb)=H_b Z_w+P_w Z_b,
    z_(wb)=h_b z_w+z_b, z_w=Z_w/P_w, h_w=H_w/P_w.   (2)

The decisive new identity is

    2 (Z_w wedge Z_b) = G_w C_b-G_b C_w
                      = C_(wb)-C_(bw).          (3)

All quantities are signed coefficients of e. Thus the exterior of the *native* chiral legs, not of a postulated extra field, measures the difference between the two possible performed-word orderings as exact formal affine polynomials. On normalization by P_w P_b,

    2 (z_w wedge z_b)=c_(wb)-c_(bw), c=C/P.

For single letters a,b the wedge is 2^(a-1)-2^(b-1). For two nonempty words, zero exterior implies their full concatenation marks agree (same n,V and C) and hence by exact ordered carry injection (RP-01 / EA decoder), wb=bw as literal words; the converse is immediate. This is a genuine criterion for equality of ordered formal products, not proof that both reversed words can be performed from the same original integer. Actual inverse legality and co-terminal comparison remain separate.

### Native second-order Gamma carry

The alternating bilinear form omega_E(a,b)=a wedge b is a 2-cocycle:

    omega_E(a,b)+omega_E(a+b,c)
       =omega_E(b,c)+omega_E(a,b+c).

The central group (a,s)*(b,t)=(a+b,s+t+omega_E(a,b)) is associative. Projection forgets the center, and dilation a->h a must scale the center by h^2. In the PP word semidirect realization retain a raw central area S_w, starting with zero for each single primitive letter:

    S_(wb)=H_b^2 S_w+P_w^2 S_b+H_b P_w (Z_w wedge Z_b).     (4)

Together (2),(4) are associative because the normalized law is the central multiplication above preceded by dilation h_b on the first factor. No stochastic independence or symmetric reordering is introduced. Equivalently S_w is the sum over i<j of wedges of transported primitive carry impulses 2^V_i 3^(n-i-1) Z_(a_i). Our implementation independently checks this expansion. Along the actual primitive chronology

    S_(i+1)=9 S_i+3 P_i (Z_i wedge Z_(a_i)).

This is a native chronological Gamma lane, order 1, rate 9, inverse order -1 recovers every impulse exactly. It records a second-order ordered exterior cumulant, not a replacement for C or the original B,D. Keep all raw operands and signed center. A homogeneous rail has zero central area since the transported primitive impulses are collinear; mixed rails can interact, and a zero sum of center terms does not authenticate a whole path.

## ESX-04 — The Fibonacci chiral exterior lift (PROVED from exact SF limits)

The actual formal Fibonacci words w_k of SF have z_k from (1)–(2). SF's signed normalized quarter commutator is (-1)^k/4 for consecutive blocks; (3) gives

    z_k wedge z_(k-1)=(-1)^k/8.           (5)

This is also immediate from z_(k+1)=h_(k-1) z_k+z_(k-1): the adjacent wedge flips sign exactly. The normalized chiral carry pair is NOT proportional to the rank vector under the Fibonacci F-action; distinguish its actual affine-carry cocycle from F's parity determinant.

Because h_k tends to zero in both real and ternary places, the two marked z_k parity subsequences converge using SF-03's paired normalized carry limits c_e,c_o. In both places they are

    z_e = (c_e-(u-v))/2,
    z_o = (c_o-(u-v))/2,
    z_o-z_e = 1/8.

Here c denotes its particular real or 3-adic coordinate, not an assumed common rational for the full limit. Difference is the diagonal rational 1/8, so the paired rational class has exact order 8 at every cover 3^m by SF-02's order formula (denominator 8 is a 3-unit). The trace map z->z+conj(z) recovers the native scalar SF carry, with difference 1/4. It descends on S_E because conjugation preserves O. Neither chiral limit is torsion, since its trace would make the corresponding SF paired limit torsion, contrary to SF-03. For marked parity limits z_e wedge z_o=+1/8 in both places, also giving the paired rational order-8 exterior *on these particular lifts*. Marked real/deck and paired phase of 1/8 are distinct; the real-only and deck-only lifts do not have the same order as the paired rational one. No new arbitrary wedge on the compact quotient is asserted.

This both recovers the previously proved quarter-twist and exposes the additional oriented sector that disappears under the trace. The special Fibonacci fixed-source obstruction still requires its specified itinerary; no claim that every actual Collatz path follows it.

## ESX-05 — J*0 as central, order-sensitive marked convolution (PROVED LOCAL)

Use PE-01's actual free marked point group ring. The native zero-reference current is delta_1-delta_0, not the zero measure. In our declared chiral address chart

    delta_u * delta_v = delta_1.

Keep the two factors as ordered marked generators and lift them into the central group ESX-03. In the lifted algebra,

    delta_(u,0) * delta_(v,0) = delta_(1,-1),
    delta_(v,0) * delta_(u,0) = delta_(1,+1).

Both project to the same delta_1, but their difference is nonzero upstairs; their group commutator is central -2. The neutral current lifts by subtracting delta_(0,0) at the declared reference. This offers an exact chiral extension of PE's ordered convolution journal: free bilinear extension, retain each ordered product and only then fold. It is not an identity in the original abelian group ring without the lifted mark. Scalars alone cannot select which orientation was performed.

Apply to an actual PE Arrow from n to m in original-zero overlap: its four signed rational translations r_l, start 16^h U_n, predicted P, actual endpoint and raw current are preserved. A declared realization splits each scalar r into r u and r v before translating. The center of the pair is -r^2 (or +r^2 for reversed order); since each completed pair is scalar, the center of four such pairs is -sum r_l^2, while their base projection is exactly 16^h U_n+sum_l r_l. The actual PE scalar convolution and all raw source/force lanes are checked on the pinned J*0 sister. The real-only unsplit translations have zero wedges on one line; this center uses the declared lift, not a new discovered physical orientation, nor a new sufficient origin test. Indeed a PE wrong-entry same-force lock can have identical chiral center and distinct actual origin, and is explicitly tested. This preserves PE-02's entry/impulse requirement rather than hiding it behind a noncommutative notation.

## ESX-06 — Exact native Riemann–Zappa determinant (PROVED, cross-implementation)

An authentic RZ Word at a fixed paid aperture M carries historical odd conductor D, unwrapped scaled state S, integer quotient Q and remainder R:

    M S = D Q+R,   0≤R<D,   label=Q mod M.

Use the homogeneous chiral column I(D,R). For two marked words a,b, the signed exterior is

    E_ab=I(D_a,R_a) wedge I(D_b,R_b)
        =D_b R_a-D_a R_b
        = M(D_b S_a-D_a S_b)+D_a D_b(Q_b-Q_a).     (6)

This is EXACTLY RZ.determinant_cut's signed numerator before it discards magnitude modulo M. The denominator product is odd, so at every admitted low-bit level, the valuation of E modulo M agrees with the word-label separation. Full carry split into the signed source term and quotient/winding term (6) is retained; equality at a finite aperture is censoring only. Native lag/epoch weights and their original pair census are unchanged. The normalized exterior E/(D_a D_b)=R_a/D_a-R_b/D_b is rational, so transferring it to the beta deck requires checking denominator 3-units or marked denominator clearance; the integer raw E is the admissible operand.

For two adjacent authenticated historical transitions a->A and b->B with native signed forces f_a,f_b and full integer quotient jumps k_i=Q_next-16 Q, the exact normalized exterior law is

    E'_norm=16 E_norm + M(f_a-f_b)-(k_a-k_b).       (7)

This follows from R_next/D_next=16 R/D+M f-k. It is the native affine comparison current with explicit chronological defect, not multiplication by the Eisenstein scalar 16 (whose exterior determinant is 256), and not an equality of two independently sampled source distributions. The rate-16 homogeneous part on the lifted affine columns (1,r) is triangular with determinant 16, consistent with (7). Native J*0 force samples and RZ Word objects are used in the sister probe, not reconstructed by inventing substitute data. Neither the center-charge nor (6) proves the selected BBP upper bound.

## ESX-07 — Ping-Pong exterior recharge and genuine origin selection (PROVED LOCAL)

For an actual RHB pair x,y before its first true merge, the homogeneous column I(1,x) has wedge with I(1,y) exactly δ=x-y. Let a,b be the actual outgoing valuation letters and X,Y the endpoints. Unnormalized exterior after the arrows is

    I(2^a,3x+1) wedge I(2^b,3y+1)=2^(a+b)(X-Y).

Strip the two separately retained binary ranks, recovering E'=X-Y; c=min(a,b). By RHB's native switch law,

    2^c E'=3E+K,      R=(2^c E')/(3E).             (8)

E is signed, K is the full transverse impulse of the two different arrows, R rational. For z=I(x,y), its conjugate-odd part z-conj(z)=(x-y)(u-v) has norm 3 E^2. Thus its norm depths are (2v2 E,1+2v3 E), while the oriented exterior directly recovers E. At a genuine merge E'=0, the exterior is zero and next finite depths/recharge are undefined; do not assign an infinite valuation in a finite cumulative product. At finite apertures, shells are computed from E exactly, including both signed terminal collisions and revelations. RHB's own paid aperture reads are cross-checked.

The correction R defines a scalar multiplication on marked chiral coordinates (not an always-integral endomorphism of S_E), with determinant R^2, and the orientation sign of R kept separately. On a nonmerging prefix, A_N and D_N are RHB's cumulative binary recharge and signed ternary loss:

    det M_(Q_N)=Q_N^2,
    v2(det M_(Q_N))=2 A_N,
    v3(det M_(Q_N))=-2 D_N,
    height(det M_(Q_N))=height(Q_N)^2.             (9)

With N≥1 distinct steps and initial u_0=v2 δ_0, RHB gives A_N≥N-u_0+u_N. Thus the determinant rational height is ≥2^(2(N-u_0)), and also ≥3^(2D_N) for positive D_N. A source-independent fixed determinant budget is therefore impossible on a persistent distinct pair; an INDEPENDENT fixed-source sublinear bound on its binary valuation would force lag-one root capture. This is an exact exterior formulation of the original necessary cost, not an independent proof of that upper bound. Absolute magnitude at the real place is not the rational height.

### Actual co-terminal exterior, equal and unequal clocks

For w,v of the same nonzero rank (P,H), (3) specializes to

    2 E_wv=(P-H)(C_v-C_w).

P-H is odd and a 3-unit. Hence v3(E_wv)=v3(C_v-C_w), v2(E_wv)=v2(C_v-C_w)-1 for nonzero difference. The exact SF/Pascal intersection criterion for equal rank is H|E_wv. When lawful common endpoint y is replayed, signed source gap x-z=2 E_wv/((P-H)H). Signed transported seam terms from SF-05 multiply by the common (P-H)/2; their Gamma sum reconstructs the exterior, preserving low-layer ternary cancellations. The rightmost nonzero local seam must still meet its own ternary gate. The Fibonacci relay family and the nonintegral fixed displacement obstruction of SF-06 therefore have an exact exterior expression; they still require the specified repeated comparison.

For the actual PP/EA bank with different ranks and lengths, let w from x and v from z land at the same actual y. Their inverse-origin homogeneous exterior is

    L=I(H_w,P_w y-C_w), R=I(H_v,P_v y-C_v),
    L wedge R=H_w H_v (x-z).                      (10)

This works without identifying P or H. The half-index credit is (x-z)/2; for min-origin comparisons it is precisely the bounded source credit. Extend both words by the same actual suffix: wedge scales by 3^(2*length), and the same scale is in H_w H_v, so no fresh credit is produced by continuation of the same admission. This coherence survives unequal arrival clocks. Both original C/B marks, words and actual source receipts are stored.

Given independently verified |x-z|≤M0, raw (10) modulo 3^(n_w+n_v+d) with 3^d>2 M0 permits a unique signed lift: divide out 3^(n_w+n_v), center the residue in (-3^d/2,3^d/2), check cap. This is a decoder, NOT authentication of the raw mark. A genuinely paid small example (13,3)->5 is checked via native Talisman masked_family with depth 5, epoch first_birth(3,5) and underpaid rejection. For deeper actual admission 27 and its smaller rival at cut 37, retain raw area/seam exactly but do not pretend its enormous theoretical aperture was historically paid. This is the precise origin innovation read that differs from RHB local separation exterior (8).

## ESX-08 — The real central area is subexponential on a hypothetical injective source (PROVED conditional, NOT a height bound)

Let s_i=C_i/H_i and rho_i=P_i/H_i for one actual performed trajectory of fixed source x. Both are rational. From the primitive carry recurrence,

    s_(i+1)-s_i=rho_i/3≥0,
    rho_i x_i=x+s_i.

Put A_i^real=S_i/H_i^2, and Z_i/H_i=(s_i/2)+(1-rho_i)(u-v)/2. The chronological central law (4) gives the *exact polygon area*

    A_N^real=sum_(i<N) (Z_i/H_i) wedge (Z_(i+1)/H_(i+1)).
 
Discrete summation by parts (use d_i=rho_i-1 and the wedge of the two coordinate pairs (s,d)) yields

    2 A_N^real =
        sum_(i<N)(rho_i+rho_(i+1)) (s_(i+1)-s_i)
        -(1+rho_N) s_N.                         (11)

Both positive and negative signed contributions retained; verified against native Gamma order 1, rate 9. Since x_i≥1, rho_i≤x+s_N and s_i nondecreasing,

    |A_N^real| ≤ (x+s_N)s_N +(1+x+s_N)s_N/2.

For a hypothetical injective infinite fixed trajectory, integer determinism implies x_i->infinity. The exact multiplicative correction satisfies 1+s_N/x=prod_(i<N)(1+1/(3x_i)), whose log is o(N) by Cesàro. Therefore log(1+|A_N^real|)=o(N) on that branch, without assuming reciprocal summability. If s_N is bounded, the real area is bounded. This is not a contradiction to (9): this is a different area (the normalized chronological real central coordinate), whereas (9) concerns rational height of local correction transport. Their denominators, signs, full integer area and chronology are deliberately retained. A hypothetical nonroot cycle does not satisfy the injective Cesàro argument.

Thus a small / bounded real exterior is intrinsically an insufficient instrument for the desired fixed-source upper bound. The nonarchimedean cost and global origin-cylinder contact must be compared explicitly, not identified with real winding volume.

## ESX-09 — Hostile silent family and the remaining rigidity gate (OPEN)

RH-04 proves an arbitrary R≥1 family of actual fixed-to-its-seed finite lag-one prefixes 1^L 2^2 1^R with original primary exhaustion at L, fresh recharge R after exhaustion, and NO smaller-origin or offset admission through the full prefix. Apply (8)–(10):

- actual correction exterior has v2(R_correction^2)=2R and v3=-4;
- genuine capped origin exterior has zero new credit (complete actual inverse census returns only the same source/time);
- actual signed local signature and paid finite Talisman aperture can be identical for arbitrarily large R.

The executable hostile witnesses R=1,3,5,8 retain full history hashes, raw areas, actual inverse cone and paired aperture alias (R=5,8). This is a stronger obstruction than an arbitrary pair: no new credit is available to pay the local exterior growth, even though all local determinant laws hold. The family changes original source, so it does NOT rule out a source-dependent, nonlocal bound on cumulative completed renewals. It proves no source-independent local exterior-only subsidy closes RHB-R.

**Next necessary research step, exact lamp:** couple the marked order area (3)/(4), source inverse exterior (10), and normalized local correction area (9) through the same original finite-prefix cylinder across several secondary renewals. Need a source-specific bound on total *unpaid* binary determinant valuation (equivalently A_N) after stabilization of the co-terminal bank, or independently force one strict smaller-origin seam. Must distinguish fixed-source from moving hostile sources, preserve both local and origin charts and both Gamma impulse lanes. A candidate upper bound must survive the arbitrary silent family and cannot use an unknown stopping time or future orbit maximum. The normalized real area (11), determinant parity, or fixed-aperture deck equality alone cannot pay it. No upper estimate claimed. OT-08 likewise needs signed selected BBP carry control in (6)/(7), not just the existence of a faithful finite projector. The exterior/carry identity and associative central transport are disclosed results; global Collatz, π normality and physical virtual-field interpretation remain open.
