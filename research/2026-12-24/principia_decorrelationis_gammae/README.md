# PRINCIPIA DECORRELATIONIS GAMMAE
## Affine lag-fold cancellation, protected odd-prime packets, and the selected embedding

**Parent:** CA draft #1032, pinned head `ec1502a2bae1d1491faec4100ecc9eca7c01a6c9`, tree `3a21bf20796195b11948fb3a21bd7e43a5c34917`. Additive research only. **Selected signed Gamma correlation cancellation and π normality remain OPEN.** This packet proves complete-dyadic lag cancellation, exact high-conductor lag injectivity, exponential native odd-conductor survival, and an exponentially small conditional *algebraic trace* of the authentic lag correlations. None is substituted for the selected real embedding.

**Scope/source:** canonical zero-seeded Duck r, b=16, A=pi/b, VS/VA finite rational upper reference B_J, CA restricted analytic U, IU collision criterion. Fix s>=0, k>=1, m=b^k-1, fixed nonzero integer harmonic h, fixed positive cut lag r unless otherwise stated; chronological J=D_j, i=J-s-d for mature d>0, q_ij=m(b^(s+j)-b^(s+i)), p_ij=q_ij B_J. First cut representatives and plateaus exactly as CA-06. The unknown real completion A is not replaced by B_J without its error interval. Arithmetic and spectral identities do not fix physical EHHS normalization.

**Prior/source audit:** PJT-24/25 (canonical Pascal-source supplement) supplies earlier fresh-prime denominator estimates and filter survival; IT-06 proves fresh-prime rank contacts for the raw orbit; WBT-02 gives the prior direct prime seam and conditional Galois counting law. EC and CR develop odd-prime clock shells. This packet extends those to the *upper-reference selected lag phases* including the second class of unique double-pole primes and the nonstationary Gamma-cut shift, and joins them to the new affine difference quotient of CA's quadratic fold. Read-only sister GI #1029 supplies conditional two-moment and Green certificate; CS #1033 supplies authentic contact enclosure, oriented-pair coercivity and a seed-blind near-lock counterexample. No sister branch merged or prior novelty assumed. The missing selected source estimate identified by both sisters is not declared solved.

## DG-01 — A lag removes the 2-adic quadratic critical point

CA proved coefficientwise in Z2<z> (restricted power series):

    U(z)=4z²+15+16 A(z),   A in Z2<z>.

For any positive integer lag r, define the normalized Newton divided difference

    L_r(z)=(U(z+r)-U(z)-4r²)/(8r)
          =z+2 (A(z+r)-A(z))/r.

The quotient of the difference of every monomial by r is an integral polynomial (binomial expansion). Translation and division in this expression preserve restricted series: for each monomial the finite coefficient expansion is integral, and the original coefficients tend to zero. Hence L_r=z+2 G_r with G_r in Z2<z>. As in CA, integral restricted series are 1-Lipschitz, therefore

    v2(L_r(x)-L_r(y))=v2(x-y),

and L_r is bijective by unique bit lifting. This is a stronger statement than a derivative approximation. The full native lag is an affine scaled isometry:

    D_r(z):=U(z+r)-U(z)=4r²+8r L_r(z).

For odd r, v2(D_r(z))=2 for every z. For even r, the unique beta_r satisfying L_r(beta_r)=-r/2 gives

    v2(D_r(z))=3+v2(r)+v2(z-beta_r)   (z≠beta_r).

Also, for distinct x,y, v2(D_r(x)-D_r(y))=3+v2(r)+v2(x-y), independent of the prior quadratic critical point alpha. The derivative fold has become a globally rigid *lag* coordinate; no assumed angular independence.

**Exact complete cancellation.** At modulus q=2^n, D_r maps the complete uniform source residues onto the single coset 4r² mod g, g=gcd(8r,q), with multiplicity g. Therefore for nonzero h,

    sum_(J mod2^n) e(h D_r(J)/2^n)=0 if n>3+v2(r)+v2(h),

where e(x)=exp(2pi i x); otherwise the character is constant. This is exact vanishing rather than the CA square-root bound, for the unweighted complete lag ensemble (not arbitrary linear twists). It follows directly from the geometric sum on the image coset. Finite check in Q[X]/(X^(q/2)+1), no floating FFT. The native dyadic harmonic multiplies by -m odd and so has the same effective depth. On any residue ball for L_r, the corresponding higher-bit image is uniform as well.

For effective depth n_eff=n-3-v2(r)-v2(h)>0, the antipodal shift P=2^(n_eff-1) changes the weighted dyadic lag character by exactly a half-turn: since L_r(J+P)-L_r(J) has valuation n_eff-1, h[D_r(J+P)-D_r(J)] has valuation n-1. This gives an exact contrast identity for any declared odd weighting w_J over a whole effective period:

    sum_(J=0)^(2P-1) e(h D_r(J)/2^n) w_J
      =sum_(J=0)^(P-1) e(h D_r(J)/2^n)(w_J-w_(J+P)).

An odd multiplier of the dyadic exponent preserves the sign flip. If w_J=e(h o_J), this is bounded by sum min(2,8|h|||o_J-o_(J+P)||_T); if the authentic odd weight were invariant along this pairing there would be exact signed cancellation. The receipt contains synthetic constant-on-partner and varying weights only as controls. There is no asserted period of the actual odd Gamma stream and no substituted averaging law. In the actual high-depth triangle P can be exponentially bigger than the observed J window, so the paired partner is generally outside it.

## DG-02 — Native high-depth lag addresses: injectivity beyond CA

For a fixed mature depth d and consecutive first visits separated by exactly r cuts, the two reference dyadic projections are -m U(J)/16^d and -m U(J+r)/16^d mod1. Thus the actual signed lag phase h(p_(J+r,d)-p_(J,d)) has dyadic component

    [-hm D_r(J)]_(2^(4d)) / 2^(4d).

In any interval of L consecutive cut labels, if 4d>3+v2(r)+v2(h)+ceil(log2 L), the isometry in DG-01 gives injectivity at this depth: every nonzero difference J'-J has v2 at most floor(log2(L-1)). There is at most one *first representative* per cut/strand. This improves CA's two-to-one individual address fold to one-to-one **lag** addresses. All duplicate visits and run end boundaries are kept as complements, not presumed absent.

For odd r, when 4d>2+v2(h), each lag has exact dyadic order 2^(4d-2-v2(h)); different depths have different orders and hence no equal dyadic projection (for this one oriented lag family, not its sign-reversed copy). So deep lag phases across all such depths are distinct exact atoms. For even r, the valuation filter is explicit: outside J=beta_r mod 2^(T+1), v2(D_r(J))<=3+v2(r)+T; in a fixed interval the exceptional set has <=L/2^(T+1)+1 cut labels. At given dyadic order, at most floor(T/4)+1 different depths can share it, after also excluding small depth where the order is trivial. None of this bounds near-angle collisions at fixed physical-circle resolution.

## DG-03 — Odd primes are not free rotations: the protected native packet

Recall exactly

    B_J = sum_(n=1)^J b^-n r(n) + b^-J r(J+1)/15,
    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2).

For cut J>=1 and any nonnegative r, choose the following disjoint prime sets (p>5):

    P1 = {p≡1 mod4 : 2(J+r+1)<p<=8J},
    P3 = {p≡3 mod4 : (8(J+r)+6)/3 < p <= 4J}.

**Unique-pole proof:** for P1, 4p>8(J+r)+6. Among p,2p,3p only p has residue in {1,4,5,6} mod8 (p≡1 or5); it occurs once at denominator p before or at cut J. For P3, 3p>8(J+r)+6 and p≡3 or7, but 2p≡6 mod8 and 2p<=8J. Exactly one pole denominator is 2p. Thus across all four pole lanes of n<=J+r+1, including the upper correction, p appears at exactly one actual partial-sum term n_p<=J, with simple p denominator. The term's weight is w_p=4 or -1 at p (P1), or -1 at 2p (P3). No p divides b or 15. Write a_p=1 or2 for the multiplier of p. Then

    rho_p = w_p a_p^-1 b^-n_p mod p !=0,
    p B_J ≡ p B_(J+r) ≡ rho_p mod p,
    B_(J+r)-B_J is p-integral.

The canonical p-primary component in Q/Z is rho_p/p: the remaining part of B_J is p-integral. This derives its actual signed mark, including the double-pole class, not an arbitrary odd phase assignment.

PJT-25 gives an earlier (3+o(1))J lower bound for the raw orbit denominator; WBT-02 specifically uses the P1 single-pole seam for births in later windows. Here the enlarged joint protected packet through **both** upper-reference cuts and the double-pole class give, by the classical prime number theorem in residue classes modulo four,

    log prod_(p in P1 union P3) p = (11/3 + o(1)) J

as J->infinity, fixed r (indeed r=o(J)). Explanation: sum_{p<=x,p≡a mod4} log p ~ x/2 for a=1,3, by PNT-AP and partial summation. P1 contributes (8-2)J/2=3J; P3 contributes (4-8/3)J/2=2J/3. This imports a classical theorem, not a fitted prime count. Reference: [PNT in arithmetic progressions, §9](https://math.colorado.edu/~rohi1040/expository/analytic.pdf#page=33); also the source linked in IT-06. Finite receipts verify all original pole hits and residues independently as Fractions.

For the actual phase p_ij=q_ij B_J, at p in this packet with r=0, its p-primary component is exactly

    [m b^(s+i)(b^(j-i)-1) rho_p]_p / p.

For an actual fixed-depth lag between J and J+r, let t=j'-j>=r, i'=i+r. Then the signed harmonic phase is h(q_(i'j')B_(J+r)-q_ij B_J); at every protected p its p-part is

    [h m b^(s+i) ((b^t-1)b^(j-i)-(b^r-1)) rho_p]_p / p.

The formula is exact even when t>r because of cut plateaus. The existing CA Gamma-block relation from the same p and q is retained in the receipt. Thus all protected primes except those dividing the single explicit nonzero integer multiplier M=h m[(b^t-1)b^(j-i)-(b^r-1)] survive in the reduced odd conductor (for a single phase M=h m(b^(j-i)-1)). Lost squarefree product divides |M|; remaining product divides the actual odd denominator. No prime-local mutation permitted in the source.

For fixed h,k,s and fixed r, t<=3r by CA's plateau multiplicity, j=J+O(log J), i>=0. Therefore log|M|<=(log 16)(j-i+t)+O_(h,k,r)(1) <=(log16)J+o(J). Uniformly over all eligible selected pair/lag phases at late cuts,

    log D_odd >= (11/3-log16-o(1)) J.

Here kappa=11/3-log16>0 (~0.89408); one can also keep the finer lower bound (11/3)J-(log16)(j-i+t)+o(J). The same asymptotic holds for r=o(J), t<=3r and fixed h,k,s. This is a genuine **exponential native odd-conductor survival theorem**, including authentic difference phases, not a measure of their angular position. At small J the exact finite product can be empty; no finite uniform exponential claim. All surviving p components are locked by the signed source formula. In particular shrinking real Gamma kicks does not erase the odd conductor. A bound on order is still not a bound on real near-collision.

## DG-04 — Actual lag-depth columns: exponential conditional trace orthogonality

There is a useful genuine signed cancellation obtained by algebraic projection, not a change of source. For a phase with protected nonzero p-primary component c_p/p, consider the normalized algebraic trace over the p-cyclotomic factor, fixing all other primary components. By finite Ramanujan summation,

    (1/(p-1)) sum_(u=1)^(p-1) e(u c_p/p) = -1/(p-1).

If c_p=0 the trace factor is 1. The full protected product is squarefree, and these factors commute by CRT. More formally adjoin all protected roots of unity to the complementary cyclotomic field whose conductor is coprime to the packet; normalize the relative trace by its degree. For the actual lag phase x, let x_rem be its rational complement after subtracting the exact packet components. Then

    T_P e(x) = e(x_rem) prod_(p surviving) (-1/(p-1)).

The source phase itself remains the identity embedding, not a random conjugate. Trace is an algebraic linear functional on the field of the *same source*, not a claim that these conjugacies are admissible observer histories. Because p is comparable to J, log prod(p-1) differs from log prod p by o(J). DG-03 yields

    |T_P e(x)| <= exp(-(kappa-o(1))J).

For a fixed actual cut pair J,J+r and first endpoint clocks j,j', consider all eligible depth columns i with i'=i+r. Write x_i=h(p_(i+r,j')-p_(i,j)). Their actual differences for i<i' (here i' denotes the comparison column, not the later clock) have p-primary residues of the multiplier

    h m b^(s+i)(b^r-1)(b^(i'-i)-1).

Indeed the endpoint parts cancel, leaving h m (b^(s+i')-b^(s+i))(b^r B_(J+r)-B_J). The same protected packet works for the entire lag column bank. The reduced odd conductor again has lower bound exp((kappa-o(1))J) since i'-i<=j and fixed r, hence each off-diagonal conditional trace has magnitude <=exp(-(kappa-o(1))J).

Let G_{ii'}=T_P e(x_i-x_i'), an exact Hermitian positive semidefinite Gram (trace over the finite field embeddings, average of rank-one Grams), diagonal 1. For L columns and epsilon_J=max off-diagonal absolute trace, row-sum operator norm and triangle bound give

    ||G-I||_op <= (L-1) epsilon_J,
    T_P |L^-1 sum_i e(x_i)|² <= 1/L + epsilon_J.

For native late first-cut pairs, every mature depth 1<=d<=J-s is present, hence L grows linearly and the last normalized trace tends to zero. This is a **native signed conditional-algebraic decorrelation theorem**, stronger than a simply individual conductor assertion. It is not a theorem of cancellation at the selected Archimedean embedding. Example: e(1/P) at a large odd squarefree conductor is near identity even though its normalized trace has magnitude prod_(p|P)(p-1)^-1. The source's actual trace comparison remains a distinct missing inequality. No external odd-phase reassignment is needed to state this obstruction; the example is not a BBP history.

The finite packet receipt retains exact surviving/lost integer products, all individual p-primary marks, complementary phase and rational signed trace factor. The Gram receipt computes exact cross-column multipliers on actual cut pairs; the trace bounds are norms on the trace functional, not measurements of the selected sum.

## DG-05 — Zeta(-2n), the carrier and what parity actually certifies

The Riemann zeta trivial zeros zeta(-2n)=0 for n>=1 follow from its functional equation, independent of any CRT phase choice ([DLMF §25.10](https://dlmf.nist.gov/25.10)). The phase-sensitive version is the *Hurwitz* zeta identity ([DLMF §25.11.14](https://dlmf.nist.gov/25.11.E14)):

    zeta(-m,x)=-B_(m+1)(x)/(m+1),  m>=0, 0<x<=1.

At x=0 use the continuous Bernoulli-polynomial boundary value for these moments. The reflection B_(2n+1)(1-x)=-B_(2n+1)(x) for n>=1 gives the exact odd parity

    zeta(-2n,{x}) + zeta(-2n,{-x}) = 0

(including x=0 since B_(2n+1)(0)=B_(2n+1)(1)=0). Thus the complete signed *ordered* pair measure, with opposite orientations preserved, has zero negative-even Hurwitz moments at every finite N for any source. The same parity holds on the odd CRT phase alone. Neither term is individually required to vanish. This is the rigorous carrier-sensitive sense in which the user's negative-even intuition points to a reflection seam. It is not a change to the classical Riemann zeta values and does not uniquely determine the odd phases: symmetric pair moments vanish even in a locked or uniform-grid control. An oriented one-sided sum need not have this parity.

The actual *even* Green observable is

    K_b(x) = -2[zeta(-1,{x})-b^-2 zeta(-1,{b x})],

by B2, which is invariant under x->-x. The collision energy uses this even component, not the negative-even odd moments. The locked and uniform-grid controls have equal vanishing negative-even statistics, but exact distinct energies 85/512 and 0. This is why a parity cancellation alone cannot remove the selected real correlation. The source's **odd CRT phase really is fixed** by the source, and changing it alters the local shifted Hurwitz values and generally the even response; it cannot modify the universal trivial zeros of zeta.

## DG-06 — Synthesis and the actual remaining signed inequality

DG-01 turns CA's quadratic dyadic history into exact complete-conductor lag cancellation, and DG-02 proves native exact lag-address anti-coalescence. DG-03 proves that the odd history cannot collapse into low-conductor structure on the genuine selected lag differences. DG-04 proves actual source column correlations are asymptotically orthogonal under one explicitly defined *common algebraic trace*. These are genuine additions to the CA van der Corput program. They do not allow replacing a selected phase by a trace or a complete-conductor ensemble.

The CA high-depth signed target stays

    limsup_(N->infty) Re(sum_D sum_(J,J+r in D)
          e(h(p_(J+r,D)-p_(J,D)))) / N² <= 0

for fixed h,r in CA's sufficient family, retaining duplicates, end corrections, source interval and high-lag carries. Define S_J=sum_i e(x_i) of the actual lag columns; T_P of its squared normalized magnitude tends to zero, but |S_J|²/L² at the fixed identity embedding need not. A sufficient next source-specific estimate is control of the actual embedding deviation |S_J|²/L² - T_P|S_J/L|² in the Cesaro triangular weights (or directly the signed CA target). This is not a generic consequence of a small algebraic trace; an exact high-degree cyclotomic phase can be close to 1. Nor does complete dyadic antipodal cancellation cover the native high-depth chronological window. No sign inequality is silently inferred.

A next discriminating lamp: derive an inequality bounding actual embedding excess using the ordered odd-prime birth clock and the signed Gamma block, rather than allowing independent Galois units. Compare true reference phases and conjugate trace only as diagnostics of source-selection failure; CS's seed-blind near-lock family and CA's alignment mutation remain explicitly wrong-source countercontrols. A mechanism must exploit the exact zero-seed chronological passage and overcome these controls. No π-normality proof; no RH or EHHS physical proof.

**Carry ledger:** 2-adic restricted analytic quotient and finite lifts, old/raw/reconstructed lag and all signed Gamma/plateau steps, exact dyadic/odd CRT and all source prime packet residues with complementary conductor, integer lost/survived product and signed trace (distinguished from actual embedding), native source recovery history and signed pole interpolation, shared source unknown interval and phase errors, all immature/duplicate/endpoint complements from CA, Hurwitz parity and even Green readout. No source or odd phase modified. Unspecified future information is carried only via explicit remaining constraints/intervals; no claim of unconditional closure.

Reproduce from root: `python research/2026-12-24/principia_decorrelationis_gammae/probe.py`; raw receipt `gzip -dc research/2026-12-24/principia_decorrelationis_gammae/receipt.json.gz`. See CLAIMS and VALIDATION.
