# PRINCIPIA TALISMANIS — source-native adelic cofinality, exact blind fiber and the minimal repair

Date 2026-12-09. Additive draft, direct parent #817 at 86cafdf42d94623a0a9c97bbf15be2fd8f6a4ab3. Read-only context #818 at 8ff7af641e65c45b4503fa99e7cefb8444503dc2, #816 at 0f72b2f411de6029d15e2f87841e9c4874e915d2, #783 at cb46296c49670990eadbfa1249b7b3167e8915b8, #745 at d6cc05d280845d4389375d00a284fef6028d7862. No main/source/archive edits, merge or canonical promotion. Selected signed current and pi normality remain open.

## Target and scope

The author asks whether the talisman gives a genuinely cofinal, source-preserving observation family on the actual BBP carrier rather than its congruence shadow. Here "carrier" is precisely the additive rational adelic solenoid, with the original four-pole forcing and an authenticated zero seed. This is the classical solenoid of the archived ADELIC_SOLENOID_POISSON_RECONSTRUCTION, and its dyadic projection is the inherited CV-02 raw BBP solenoid. The construction lifts the actual unwrapped rational state uniquely under additivity. It does not assert that the additive carrier includes all higher rational-function jets, physical matter, reaction registers, or arbitrary possible SUCC structures. These require additional separating probes.

The cofinality theorem will use a finite coordinate interface on the declared carrier (real Cauchy/arc readout plus finite residue), not infer that interface from an unknown physical detector. For the actual rational selected source these coordinates can be evaluated by a finite exact arithmetic program, without future terms or imported pi digits. Source replay is not independent authentication of a hidden actual state. Comparison seeds are retained to test this distinction.

Inherited:
- Parent #817 YD-02/03, accumulated zeta aperture and profinite co-Yoneda.
- [CV-01/02](../../2026-12-08/virtualis_causal_solenoid/PROOFS.md), dyadic source embedding, solenoid field and completed real comparison.
- [AS-01/02](../../2026-10-15/ADELIC_SOLENOID_POISSON_RECONSTRUCTION.md), rational adelic quotient and its characters.
- #783 HO-05/06, native precision K_n and source-selected path packet; #745, rational cuts and pointwise talisman withdrawal.
- #816/#818, selected communication band and residual obstructions. No inherited signed estimate is strengthened here.
- Classical Stone-Weierstrass (e.g. https://math.berkeley.edu/~moorxu/oldsite/notes/205b/205bmain.pdf , theorem 9.3) is used for uniform approximation, not as an external certificate of new arithmetic claims.

## TL-01 — Original source forces an odd-cofinal denominator ladder (paper proof)

Put b=16 and use exactly

    R_0=0, R_n=b R_(n-1)+g(n),
    g(n)=15[4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)].
    D_n=lcm_(1<=j<=n) den(g(j)), D_0=1,
    K_n=b^n D_n.

Here denominators are reduced positive integers. The exact grouping

    g(n)=15[4/(8n-7)-1/(8n-3)-(3n-1)/((2n-1)(4n-1))]

proves all D_n odd and D_n R_n integral. For each odd prime p and a>=1 construct a witness clock as follows. If p>=7, take the least positive solution to 8n=7 mod p^a. At that clock the first pole has valuation at most -a and every other pole is p-integral (offset differences 3,4,5). Its coefficient 60 is a p-unit, so v_p(g(n))<=-a. Such n<=p^a. For p=3 or 5, use the least positive solution of 8n=3 mod p^(a+1); the other pole addresses differ from 8n-3 by -4,-1,1, all p-units. The factor 15 costs exactly one p-adic valuation. Again v_p(g(n))<=-a, now at n<=p^(a+1).

Consequently for every odd d, d divides D_n eventually. A sufficient clock is the maximum of these explicit bounds over the prime powers dividing d. No distribution of primes or of the chosen numerator is assumed. D_n is the accumulated denominator of the actual forcing, not the reduced denominator of R_n at an individual clock (cancellation there is allowed). Since the reduced grouped denominators divide the lcm of odd parts of the original lane addresses, D_n divides lcm(1,...,8n), so log D_n=O(n log(2n)) by the elementary product bound. This is a source-native cofinal odd ladder, distinct from the abstract LCM birth clock of #817.

## TL-02 — The full additive source lift is rigid (paper proof)

Use the inherited classical compact groups, with the same diagonal sign convention:

    S = (R x Zhat)/{(m,m):m in Z},
    S_2 = (R x Z_2)/{(m,m):m in Z}.

For x=[u,z] in S and positive integer d, write

    p_d(x)=(u-[z]_d)/d mod 1.

These are continuous circle homomorphisms. For d|e the transition is p_d=(e/d)p_e. They identify S with the inverse limit of circles over positive integer divisibility: given compatible angles y_d, take u representing y_1; the integer u-d y_d modulo d is well-defined and compatible, providing z. Changing u by an integer changes z by the same integer. This proves bijection, and compact-to-Hausdorff gives homeomorphism. In particular the characters chi_(a/d)=exp(2 pi i a p_d) separate points. Multiplication by every positive integer, in particular b, is an automorphism: injectivity follows from k[u,z]=0 implying ku=m in Z and kz=m in Zhat, so k|m and [u,z]=0. For surjectivity choose integer m with z+m=0 mod k and divide the shifted representative by k. S is torsion-free; in contrast S_2 has nontrivial odd torsion. Projection rho:S->S_2 forgets odd components and has kernel the copy of product_(p odd) Z_p with representatives [0,(0,z_odd)].

Let Z_(2) be rationals with odd reduced denominator. Inherited CV-02 uses iota_2(r)=[r,r] in S_2, which kills integers. There exists the following additive lift with unwrapped domain:

    iota(r)=[r,(r at 2, 0 at every odd prime)], r in Z_(2).

It is injective: if its representative is diagonal integral then r is that integer and must equal zero at every odd prime, so r=0. It projects to iota_2. It is also the UNIQUE additive lift of iota_2 on Z_(2). Indeed the difference of two lifts maps to ker rho; for each odd p, every r in Z_(2) is divisible by arbitrarily high powers of p in the domain, so its image in Z_p belongs to every p^a Z_p and is zero. The lift is not a choice of physical odd residues for a measured state; it is a consequence of this additive-domain compatibility. There is NO homomorphic section on the nonzero odd-torsion subgroup iota_2(Z_(2)) itself: a homomorphism from a torsion group to torsion-free S has zero image. One must retain the unwrapped rational source, not only the torsion phase. The actual source lift is therefore selected by the old embedding PLUS additivity on the unwrapped domain.

This also gives a useful separation between finite rational validation and completion. The image iota(Z_(2)) is dense in S: for any d=2^a o, o odd, take r with numerator divisible by 2^a and arbitrarily large odd denominators; its residue at d is zero, and p_d(iota(r))=r/d mod 1 ranges densely in the circle. A common d handles every finite family of coordinates, so the assertion follows. In particular r_j=1/(2^j+1) goes to zero in R and to one in Z_2, while the odd components of the unwrapped lift stay zero. Thus

    iota(r_j) -> [0,(1 at 2,0 at odds)] != 0 in S.

Every fixed odd-conductor port of these rational states tends to zero. A family separating all exact rational source states need not separate the completion or admit a continuous inverse. The explicit limit is a hostile control against a rational-only proof of FULL YONEDA.

## TL-03 — Native source packet is recoverable, but distinguish it from the solenoid port (paper proof)

HO-05's actual finite packet is x_n=[D_n R_n]_(K_n) and x_n/K_n={R_n/b^n}. It is NOT the solenoid coordinate p_(K_n)(iota(R_n)); the latter subtracts the compensating profinite residue and divides by K_n, not by b^n. The finite probe detects these different readouts at every tested stage. We will REUSE the K_n precision numbers as conductor addresses, not claim an identification of the two instruments.

The native packet, with the source contract, does reconstruct the exact unwrapped selected rational at every n>=1. R_1=47. For a=8j-7>0 the positive Laplace numerator Q(x)=2(1-e^(-3x))+(1-e^(-4x))+(1-e^(-5x)) satisfies 0<Q<=15x. Hence 0<g(j)<=225/(8j-7)^2. It follows

    2 < 47/16 <= R_n/b^n <= 47/16 + (225/81)/240 < 3.

Here sum_(j>=2)16^-j=1/240. No pi value or future digit is used. Thus D_n R_n=x_n+2 K_n exactly. This branch recovery is conditional on the authentic source and zero seed; it is not a general branch-recovery or state-authentication lemma for arbitrary preparations.

For the selected rational lift, p_d can now be evaluated for ANY finite d from this exact packet: compute the residue z mod d by CRT, taking R_n at the 2-power part (its reduced denominator is odd) and zero at the odd part, then compute (R_n-z_d)/d mod1. This gives an actual finite program for the declared source trajectory. It agrees with the inherited dyadic inverse-torsion reading at d=b^r and with ordinary real fractional phase at d=1. No physical independent measurement is inferred. For arbitrary completion states the operational interface is a finite residue and a real arc, as in TL-05, not replay of an assumed selected answer.

## TL-04 — Causal backtransport exactly identifies the missing binary fiber (paper proof)

Consider candidate initial states X in S, with actual additive source/forcing fixed and the seed marked. The selected state is X=0. At every n define

    X_n=b^n X+iota(R_n).

This implements X_(n+1)=b X_n+iota(g(n+1)), with original source and initial state, and projects to the inherited dyadic action. The arithmetic arrows are invertible on S. For any positive d,

    p_(b^n d)(X_n)-p_(b^n d)(iota(R_n)) = p_d(X) mod1.

Proof: apply the character at frequency 1/(b^n d) to the affine identity and use b^n times the character as frequency 1/d. The offset is exactly computable from the source prefix already received. It must be subtracted. This is an exact common-target transport, not a claim of backwards physical propagation.

First use the native-conductor addresses K_n=b^n D_n and all restrictions of those ports. Their common-time records have exactly the information in p_(D_n)(X). TL-01 gives their joint kernel:

    H_2 = {[0,(a at 2,0 at odds)]: a in Z_2}.

Proof: p_1=0 gives integral real representative, shifted to zero by the diagonal gauge. Every odd d is eventually admitted, so every odd p-adic component is zero; the 2-adic component is arbitrary. Conversely every such point gives all those readings zero. Thus the native-conductor family identifies S/H_2, not S. Even taking arbitrarily many later clocks with those same addresses cannot cure the blind fiber. This is about the defined solenoid-port family, not an unproved assertion about all possible observation methods or the different HO-05 normalized-angle packet.

Repair: choose any nondecreasing unbounded integer schedule k_n>=0, for example ceil(log2(n+1)), and set

    E_n=2^k_n D_n,
    M_n=b^n E_n=2^k_n K_n.

E_n is nested and cofinal in all positive moduli by TL-01. The source-corrected observation

    Y_n=p_(M_n)(X_n)-p_(M_n)(iota(R_n)) = p_(E_n)(X)

therefore yields a coherent point of the circle inverse system. For m<=n its restriction is (E_n/E_m)Y_n=Y_m; for any d|E_n it answers p_d(X) by multiplication E_n/d. Every fixed rational-frequency observation is eventually internalized. A sufficient clock for d=2^a o in the example schedule is max(1,2^a-1,the TL-01 odd witness bound for o). No physical cost claim is hidden in this potentially large clock.

**Sharp binary lift budget.** At fixed n and given exact native angle p_(D_n)(X), the recovered angle p_(E_n)(X) is one of exactly 2^k_n roots of multiplication by 2^k_n. This relation is surjective (p_(E_n) is onto the circle). The branch index j=floor(2^k_n y), y in [0,1) representing p_(E_n), and the native angle t={2^k_n y}, give y=(j+t)/2^k_n. Thus exactly k_n extra binary bits are necessary and sufficient in the ideal exact-angle model: fewer labels cannot separate the roots, while the branch label suffices. On H_2 the same phenomenon is explicitly

    p_(E_n)([0,(a,0_odd)]) = -[D_n^(-1) a]_(2^k_n)/2^k_n mod1.

The inverse is a unit since D_n is odd. Hence the lower bound persists even if ALL native-conductor observations are given for free. If sup_n k_n=K<infinity the joint blind fiber contains (and, for a nondecreasing schedule eventually equal K, is exactly) 2^K Z_2 in H_2. No prescribed positive rate is necessary for pointwise cofinality; unbounded extra depth is necessary, and monotone unbounded depth suffices. The growing-depth statement is not an exact analog-channel capacity at nonzero noise.

## TL-05 — Paid finite-precision talisman and coherent internalization (paper proof)

For a general chart [u,z] with u in [0,1), the declared finite port p_M needs z mod M (a discrete alphabet of M possibilities) and an enclosing interval for u, interpreted modulo the circle and with correct gauge at the seam. A rational Cauchy/arc name for u and the compatible residue name of z give an ordinary finite oracle implementation. For selected iota(R_n), TL-03 gives exact arithmetic implementation. At an arbitrary unknown X the actual finite name/readout is an ACCESS HYPOTHESIS, not supplied by knowing g. Exact source offsets use only the original finite prefix. In the repaired port log2 M_n=4n+log2 D_n+k_n; this is an address/register budget, not a measurement energy. With the elementary bound on D_n it is O(n log(2n)+k_n). The observer need not know real or profinite names at infinite precision on any one tick.

Suppose a reading of p_(M_n)(X_n) has circle distance error <=delta_n; the corrected phase Y_n has the same error against p_(E_n)(X). A fixed d|E_n restriction has error <=(E_n/d)delta_n, since multiplication by an integer is Lipschitz in circle distance. With m_n=ceil(log2 E_n)+n+1 bits of phase resolution, choose delta_n<=2^-m_n. Then the error is <=2^-n/d. These are sufficient paid precision bounds, with no assertion of global optimality. One may retain the intersection of all pulled-back closed arc constraints on S; it is nonempty (contains X). Every fixed coordinate diameter tends to zero by the newest sufficiently accurate reading. Since the coordinates separate points, the decreasing compact sets intersect in {X}. This is a concrete coherent knowledge tower, including finite noise margins; arbitrary exact equality/discontinuous decisions need not settle at a finite time.

For known raw-source affine arrows F_n(x)=b x+iota(g(n)), the character pullback is

    chi_q o F_n = chi_q(iota(g(n))) chi_(bq).

Inverse arrows have q/b and the corresponding known source phase. Thus the rational-character algebra carries the actual action and its compositions. Fixed multi-time observables with rational frequencies reduce by substitution to a finite character polynomial and source phase; continuous readouts can be approximated uniformly as below. This realizes talisman withdrawal for each FIXED finite experiment of the declared algebra once sufficient precision has been retained, not uniform prediction of all future clocks or unknown functions. If required resolution increases with the forward time, that increased multiplier must be paid. The observer can continue along the source orbit while learning the common transported state; no convergence of the visited points is assumed.

## TL-06 — Operational FULL YONEDA on the additive adelic carrier, at the arrow level (paper proof)

The repaired coherent response identifies S as lim_(n) T with maps E_(n+1)/E_n; this is the inverse-limit isomorphism of TL-02 restricted to a cofinal sequence, and identifies every point including the selected zero. For a compact connected solenoid one must NOT reuse finite discrete readouts as all continuous tests: their continuous functions into finite discrete sets are constant (the solenoid is connected, e.g. as an inverse limit of connected circles with surjective maps). Use continuous phase characters and their conjugates instead.

Let A be the complex algebra of finite rational-character polynomials on S. All its functions factor through one circle p_d, since a finite set of frequency denominators has a common multiple. A contains constants, is self-adjoint, and separates points. Complex Stone-Weierstrass gives

    closure_(sup norm) A = C(S).

Consequently the repaired family's responses determine every continuous scalar observable at the learned point, in the sense of uniform approximation by accessible formulas; evaluation on an unknown continuous function still requires its approximation or a name. The algebra retains addition, multiplication, conjugation, unit, norm closure and pullbacks, not only scalar traces or frequencies without labels.

For compact Hausdorff X,Y the contravariant observable-algebra functor is fully faithful:

    Cont(X,Y) ~= Hom_(unital *-alg)(C(Y),C(X)).

Here the right side consists of complex unital *-homomorphisms of the indicated C*-algebras, not arbitrary set maps between outputs. Proof: a continuous map gives pullback. Conversely for any such homomorphism T and x in X, eval_x T is a nonzero complex multiplicative functional. Its kernel must have a common zero y: otherwise by compactness finitely many kernel functions have sum of squared magnitudes everywhere positive, producing an invertible element of the kernel, impossible. Evaluating f-(eval_x T)(f) at y gives (Tf)(x)=f(y) for every f. Uniqueness follows from separation. The resulting x->y is continuous since every continuous scalar function pulls back continuously and these generate the compact Hausdorff topology. This constructs every map, with identities and compositions. For S one may equivalently construct a continuous map from the compatible output-coordinate functions p_d composed with that map. This is the appropriate observable-category full faithfulness for the connected carrier, unlike a naive finite-Set Yoneda claim. On actual affine arrows their entire pullbacks are source-defined by TL-05. For arbitrary maps a single walking point does NOT supply their unknown pullback functions. That stronger operational access claim remains open; it is not a consequence of cofinal point probes. The category here is the marked additive carrier with its continuous observable algebra and prescribed affine dynamics, not all possible carriers and unobserved degrees of freedom.

## TL-07 — Positive-zeta aperture sees the repaired versus blind limit (paper proof)

Let P_d be the Haar conditional projection onto functions of p_d. Its eigenvalue on chi_(a/e), a/e reduced, is 1_(e|d), because integrating a nontrivial character on ker p_d gives zero. On the repaired ladder put for real s>1

    Q_s^+ = zeta(s)^(-1) sum_(n>=1) n^-s P_(E_n),
    Q_s^- = zeta(s)^(-1) sum_(n>=1) n^-s P_(D_n).

The superscripts here mean repaired and unrepaired, not positive/negative physical time. Both are norm-convergent positive Markov contractions. If e first divides E_n at j(e), the multiplier of Q_s^+ is zeta(s,j(e))/zeta(s); all frequencies with the same birth index share the multiplier. Thus the literal source conductor schedule yields a zeta-weighted resolution filtration exactly as YD-02, now for the full additive carrier. Unlike on Zhat, the individual circle ranges have infinite rank (all integer characters are already present), so these operators are NOT compact. For each fixed rational character the multiplier tends to 1 as s decreases to 1, since the finite omitted prefix is bounded while zeta(s) diverges. Fourier density and contraction extend convergence strongly to all L2(S). The unrepaired limit, by the same argument, is the orthogonal projection onto the characters of odd reduced denominator, or averaging over H_2. It is not identity. In particular chi_(1/2) is killed at all s by Q_s^-, but its multiplier in Q_s^+ tends to one. This is a genuine test of a missing observable sector, not evidence of a physical energy or the selected statistical limit.

## TL-08 — Crucible, remaining debt, and verification

No cofinal observation or invertibility result implies a distribution theorem. For the exact same forcing, the admissible comparison seed [ -beta,0 ] with beta=sum_(j>=1)b^-j g(j)=15 pi/16 produces p_1(X_n)={-sum_(j>n)b^(n-j)g(j)} tending to zero on the circle. The actual seed is zero; the control changes only the initial state and is not a counterexample to actual pi normality. The very same cofinal probe family is available for both preparations, so probe adequacy alone cannot yield Haar or decay of the selected E-tower current. The probe also validates finite exact approximants to this lock using beta_N=R_N/b^N; no external pi digits needed. It is essential to retain the source identity AND initial-state evidence if claiming selected cancellation.

TL-01–05: DISCLOSED mathematical identities and cofinality under the explicit additive solenoid and finite-interface contract, including sharp additional branch alphabet. TL-06/07: DISCLOSED conditional observable-algebra realization and operator limits, classical underlying facts credited. Physical realization of the interface, cofinal access to every higher jet/reaction register, arbitrary unknown-map learning, and the actual selected signed cancellation remain UNVERIFIED/OPEN. REFUTED as general implications: dyadic torsion phase lifts additively to S; native-conductor history sees the full completion; rational-only injectivity suffices for completion; or full observation implies normality. The exact next lamp is to use the signed character records to bound the actual complement-conditioned E-tower residual rather than replace its measure by Haar. Inspect the complementary phase alongside the transported root, and require all-shell signed estimates with the lock rejected.

Validation: standalone probe.js (BigInt, exact fractions, no floating phase or imported pi digits) executed in this turn twice, with the same reported counts. The original four-lane source is compared with the independently grouped forcing formula. Source packets, inherited dyadic inverse-torsion ports, prime witness valuations, gauge invariance, transported restrictions, exact hidden fiber enumeration and finite precision error bounds are checked. Math.log2 only selects the small finite integer schedule in the probe, not a numerical certificate of a limit. The raw receipt distinguishes the native packet/solenoid port disagreement at all eight stages. Includes rational-to-hidden limit controls and the finite same-forcing lock. These finite checks do not prove the universal theorems; proofs and declared classical inputs above carry the quantifiers. No local repository checkout/full required provenance, root suite, Lean or independent referee run. Hosted CI status is not claimed. Draft pending required gates; no merge.
