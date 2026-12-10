# PRINCIPIA RAMIFICATIONIS — source-constrained path sums, hidden rails, and a maximal information-rate normality gate

2026-12-09. Additive child of TRANSVERSALIS #822 at b176eb20da6843a4adcc360862988fed712c1a60. Read-only INTERFERENTIAE #820 at 3e936ce6e62020e7f18807d886cbf4ac4a0def4a (CHARTS/INCREMENTS, JOINING J1–J3), TALISMANIS #821 at bf9ab2675a7b0e3288a117328b7de50430cb2634 (TL-04–08), DILATATIONIS #819 at 502bd8fa07775d39b57660e64287acf8c4d6b32b, CONSORTII #816 at 0f72b2f411de6029d15e2f87841e9c4874e915d2, CONNEXUS #800, NOETHERIANA #808 and historic main research/2026-11-01/feynman_source_paths/PROOFS.md (F-01–06). Original four-pole forcing, zero initial state, archives and main untouched. Author's intuition: an observer-talisman geodesic performs BBP computation at a sequence of causal vertices, diverting information into orthogonal but coupled hidden rails; normality might be maximal scrambling/information indeterminacy of the accessible stream. Steelman: maximal conditional innovation entropy *rate of the actual output*, with the complete retained hidden transcript determining the output. Distinguish path support, coherence of an explicitly prepared state, conditional entropy, and empirical law of the selected deterministic path. No physical quantum dynamics, entropy generation, RH or pi-normality proof.

## RA-01. The actual path and the finite hidden carry action (paper proof)

The original Feynman donor uses the unscaled recurrence U_n=16 U_(n-1)+r(n), U_0=0, r=g/15. Its exact time-sliced kernel is
    16^(N/2) delta(x_N-16^N x_0-U_N),
with action sum_j p_j(x_j-16 x_(j-1)-r(j)) and distributional Fourier integration over p. This is a literal computational representation (F-02), not a distribution over different native trajectories. With initial point fixed the constraints select one trajectory. The optional Fresnel regulator is a different quantum model. The donor F-05 proves that fixed-width point-seed smoothing makes even a nonnormal same-forcing seed's character vanish; never use such smoothing to certify the selected orbit. Here use exact scaled R_n=15U_n with g=60/(8n-7)-30/(8n-4)-15/(8n-3)-15/(8n-2), R_0=0, beta=15pi/16.

Inherit #822 GLUING G-1/G-4: q=256 (two base-16 ticks), N_k=2k+1, z_n the exact integer part of the CRT decomposition R_n=z_n+a_n+e_n with a_n in [0,1) the complete 3/5-primary fraction and e_n in [0,1) the remaining fraction. Define D_k=z_(2k+3)-q z_(2k+1), -1<=D_k<=517, and
    X_k=sum_(r>=0) D_(k+r) q^(-r-1)
       =a_(2k+1)+e_(2k+1)+T_(2k+1).
Here T_n=16^n beta-R_n positive and bounded by tau_n=15/[(8n+1)(8n+2)]. Thus 0<X_k<C0=3 (safe absolute constant), and x_k={X_k}={16^(2k+1) beta}. Set m_k=floor X_k in {0,1,2}, c_k=floor(q x_k) in {0,...,q-1}. Then the exact radix and carry constraints are
    x_(k+1)={q x_k}, D_k=c_k+q m_k-m_(k+1).
The carry m is a small *hidden readout* of the rational/real CRT sum, not the full omitted prime history. It depends on the actual source, including the completion tail. Do not silently replace it by a random independent carry.

For any specified D word of length L, define the finite tensor
    V_D(m,c,m')=1_(D=c+q m-m'), m,m' in {0,1,2}, c in {0,...,q-1}.
This has exact charge-conservation intertwiner e^{i theta D} V = e^{i theta(c+q m-m')} V. It is a constraint tensor, not generally a unitary if inputs or records are discarded. A reversible implementation with a register storing all independent input labels can append the computed output labels by controlled addition, on the consistent support; a physical energy cost is not inferred. For fixed D and outgoing m', integer divmod of D+m' gives unique c in [0,q) and predecessor m=floor((D+m')/q); reject if m not in {0,1,2}. So for any current word, at most THREE admissible carry paths (one per terminal m). Define the transfer matrix
    M_j(m,m')=sum_(c=0)^(q-1) V_(D_(k+j))(m,c,m') e(h c/q^(j+1)),
with e(t)=exp(2pi i t), j=0,...,L-1. The product over j, with the actual endpoint labels selected, is exactly the finite signed path contraction. Summing unspecified endpoints gives a deliberately alternative boundary instrument, not the selected source. The internal transfer dimension is three; for fixed D and actual endpoint there is one constrained path, not exponentially many independent histories. This is analogous to the delta action but with actual signed redundant digit constraints. The small transfer dimension does NOT bound the correlation/Schmidt complexity of the full tape across clock cuts, since its actual D labels vary with the entire source. This is precisely the limitation of the small-carry argument in #808/#804.

## RA-02. Exact current-block quotient and entropy bookkeeping (paper proof)

For a sampled starting clock k, define
    A_L(k)=sum_(j=0)^(L-1) q^(L-1-j) D_(k+j),
    U_L(k)=[A_L(k)]_(q^L),     C_L(k)=floor(q^L x_k).
C_L is the packed canonical block of L radix-q digits (two hexadecimal digits per symbol). U_L is a canonical residue of the actual redundant current block, computable exactly from the leader's packet WITHOUT any uncertain digit-seam decision. Telescope the constraints:
    A_L = C_L + q^L m_k - m_(k+L),
    C_L=[U_L+m_(k+L)]_(q^L).                              (RA-QUOTIENT)
Also by the positive decoder tail, ||x_k-U_L/q^L||_T <= C0 q^-L. No cumulative rounding and no use of completed pi digits to compute U_L. The ordered current word plus the final carry determines the entire canonical block by the previous path sum. Conversely the canonical block and full carry path determine D. The final carry alone is enough to translate between U and C.

Sample k uniformly on the ACTUAL shell K<=k<2K. This is a finite empirical law, not randomizing the seed, source or independent clocks. For any finite retained observation W (possibly computed using the complete actual tape), entropy in nats obeys the exact ledger
    H(C_L|W)-H(U_L|W)
      =H(m_(k+L)|U_L,W)-H(m_(k+L)|C_L,W).
Indeed the pairs (U_L,m_end) and (C_L,m_end) are related by a bijection for fixed W. Hence the difference is bounded in absolute value by log3. This is a sharp cardinality upper bound, not a claim that the actual endpoint has log3 entropy. If HIDDEN=(D word,m_end), then H(C_L|HIDDEN,W)=0 and
    I(C_L:HIDDEN|W)=H(C_L|W).
This realizes the author's two-sided interpretation exactly: outcome information can be entirely determined by hidden rails while remaining maximally indeterminate to the retained observation algebra. The maximal-information-rate statement below refers to these empirical variables, not ontological randomness or a measured physical entropy flux. A full clock label identifies k and makes the conditional entropy zero, even for a normal number; choosing the accessible algebra is essential. Revealing a record costs at most H(W), since H(U_L)-H(U_L|W)=I(U_L:W)<=H(W). No free loss of correlations through relabelling.

Countermodel to raw current entropy: for even q>=4 choose a stationary reference with independent c_j uniform on {1,...,q/2} and independent fair m_j in {0,1}, all mutually independent. Define D_j=c_j+q m_j-m_(j+1). Then D_j in [0,3q/2], within the inherited bound for q=256. From each D recover m_j=floor(D_j/q), and from two adjacent currents recover c_j. Thus
    L log q - log(q/2) <= H(D_0,...,D_(L-1)) <= L log q + log2.
Lower bound: D block determines L independent m labels and L-1 independent c labels. Upper bound: D is a function of L c and L+1 m labels. Therefore RAW current entropy rate is log q (eight bits at q=256), but canonical entropy rate is log(q/2) (seven bits), and half the output digits never occur. In this comparison the infinite canonical digits define x_j by the usual radix expansion, X_j=m_j+x_j and the decoder equality by telescoping bounded X. This is an exact stationary changed-current model, not the original four-pole source or a claim about the actual m distribution. It disproves the generic implication from raw current entropy rate, many hidden paths, or reversible information diversion to normality. No positive physical heat law is inferred. The earlier #822 bounded aperiodic and diffuse biased controls remain independent failures of weaker criteria.

## RA-03. A direct signed Weyl bound from the actual quotient entropy (paper proof)

For any K,L>=1 use the actual shell of start indices k=K,...,2K-1, and define
    Delta_(K,L)(W)=L log q-H(U_L|W)
      =D_KL(law(U_L,W) || Unif_{q^L} tensor law(W)).
The comparison makes only the quotient word uniform, NOT the actual record W, and is used as a variational inequality, not a replacement of the source. Let
    A_K(h,xi)=K^-1 sum_k e(xi k+h x_k)
for fixed h!=0 and rational clock character xi=a/d. If W includes k mod d, for q not dividing h,
    |A_K(h,xi)| <= sqrt(2 Delta_(K,L)(W)/L)
                    +(L-1)/K + 2pi |h| C0/((q-1)L).     (RA-WEYL)
At xi=0 no record required. For arbitrary W append k mod d at additional entropy deficit <=log d, or apply the unconditioned deficit plus log d. All constants given, no growing-frequency asymptotic implicit. This is a direct bound on actual signed T-CURRENT, not a small-primary matrix assumption.

Proof. Choose theta to align the complex actual A_K; when zero choose any theta. Define
    S(U,W)=sum_(j=0)^(L-1) Re [exp(-i theta) e(xi(k+j)+h q^j U/q^L)].
The record supplies k mod d; this expression is well-defined even for the uniform comparison. Conditional on W and all base-q digits of U *after* position j+1, the term j has zero mean under uniform U when q does not divide h (sum of q-th roots with frequency h). Terms with larger j do not depend on that digit. Each term is in [-1,1]. For real t, convexity bounds its exponential by cosh t + X sinh t; conditional mean zero gives cosh t<=exp(t^2/2) by power series. Integrate the digits from position 1 through L, keeping later digits, to get log E_ref exp(t S)<=Lt^2/2. This is a finite reverse-digit martingale exponential bound, no independence premise for the actual currents. The canonical phase approximation error per term is <=2pi |h| C0 q^(j-L); their sum <=2pi |h| C0/(q-1). Also x_(k+j)={q^j x_k}; the shifted shell mean of e(xi(k+j)+h x_(k+j)) differs from A_K(h,xi) by <=2j/K because only endpoints are changed. Therefore E_actual S>=L|A_K|-L(L-1)/K-2pi|h| C0/(q-1). Nonnegativity of KL against the exponentially tilted reference gives Delta>=t E_actual S-L t^2/2. Optimizing t>=0 proves RA-WEYL. This is analogous to #820 J2's rotated-polygon argument but operates directly on the exact aggregate residue of the selected current, with its endpoint-carry budget, without a separate primary uniformity hypothesis. It is not a new probability law of the literal source.

For any h write h=q^v h0, q not dividing h0. Radix shift by v and clock phase e(-xi v) give
    |A_K(h,xi)| <= |A_K(h0,xi)|+2v/K.
Thus all fixed harmonics follow. The completed base-16 shell [2K+1,4K] has W_(2K)(h)=1/2 (A_K(h,0)+A_K(16h,0)), so a safe explicit bound is
    |W_(2K)(h)| <= sqrt(2 Delta_(K,L)(const)/L)+(L-1)/K
             +17 |h|/K+17pi C0 |h|/((q-1)L).           (RA-16)
Here v<=|h| and the two h factors are averaged. This bound covers all h (or cap by one). Odd shell lengths differ by O(1/B) in normalized bounded averages from even shell lengths; no missing asymptotic quantifier. Fixed-s joint temporal clock coefficients of CT-02 are also controlled: split into odd/even n=2k+1,2k+2, their temporal character becomes a fixed constant times e(2 a k/d), with even phase frequency 16h. Include k mod d at cost <=log d. Therefore a vanishing normalized quotient entropy deficit implies all fixed joint coefficients vanish and D_s->0 by summable domination; no bath or artificial twirl. The Green criterion inherits the correct two-stage fixed harmonic/conductor then infinite limit.

For a raw thermal finite certificate use #800 CX-03/CO-07. Fixed loop order kappa>=1 (integer, not horizon surface gravity), a=15^kappa, x=sqrt(q0) in (0,1), eps_(2K,kappa)=(15/8)(kappa+1)! (2K)^(-kappa-2). Set A=sqrt(2 Delta/L)+(L-1)/K and B0=17/K+17pi C0/((q-1)L). Summation of RA-16 at harmonics a d gives the all-mode bound
    Neg_(2K) <= A x/(1-x) + [a B0+2pi eps_(2K,kappa)] x/(1-x)^2.
Use the exact original negativity sum x^d |C_(2K)^(kappa)(d)|, not an externally dephased state. All inequalities permit finite vacuity. If an exact count-based upper entropy deficit is desired without evaluating logs, Delta<=log(q^L sum_u p_u^2) for W constant by Jensen; sum p_u^2 rational. This bound can be looser than the Shannon criterion. Logs can be enclosed separately for numerical certificates; the archived numerical entropy diagnostics are NOT interval certificates.

## RA-04. Normality iff attainable maximal hidden-to-output information rate (paper proof)

The following are equivalent for the actual zero-seeded source:
 (i) pi is normal in base 16.
 (ii) There exists a schedule L=L(K)->infty, L/K->0, such that Delta_(K,L)(const)/L->0 through ALL K.
 (iii) For such a schedule and any finite record W_K with H(W_K)=o(L), one has
     I(C_L:HIDDEN|W_K)/L -> log q.
For (iii) the quantifier means existence of a schedule with this property for every family of records satisfying the entropy condition on that schedule; equivalently existence with W constant suffices. (ii)->(i) by RA-WEYL/RA-16, Weyl, shell-to-prefix and fixed rational scaling (#800/#815). Equivalently odd-clock orbit under radix q is Haar: pairing its image under x->16x mod1 produces both parities. (i)->(ii): for each fixed L canonical block histogram tends uniform along odd-clock shells. Proof from normality: progression sublimits are T^2-invariant, their positive mixture Haar, hence absolutely continuous and Haar by Fourier/Riemann-Lebesgue (CNX-07). Cylinder boundaries Haar-null. For each L choose a threshold K_L above which entropy of C_L differs from L log q by at most 1. Choose thresholds increasing, also requiring L<=sqrt(log K_L) (or any sufficiently slow explicit upper aperture, natural log). The diagonal schedule L(K) is unbounded with L/K->0 and H(C_L)/L->log q; RA-QUOTIENT pays at most log3. This is an existence result, not an effective convergence rate supplied by normality. (ii)<->(iii) by the entropy identity of RA-02 and conditional entropy loss <=H(W). For arbitrary fixed preassigned growing L, normality need not ensure maximal measured rate (#820 hostile order of limits). All statements also work on all dyadic K with the inherited bounded-ratio invariant-measure lemma. Do not claim sparse successful shells suffice.

Unavoidable finite-sample budget H(U_L|W)<=log K, so Delta/L>=max(0,log q-log K/L). Exact singleton conditioning or L too large gives spurious entropy deficit even on normal data. Hence the observer's growing aperture and number of observations must be scheduled, as in #816 CT-05 and #820 increments. The full hidden path is deterministic given complete source and k; conditional indeterminacy is a statistical law of finite accessible distinctions. No physical entropy increase theorem or algorithmic incompressibility of pi is claimed.

## RA-05. Orthogonal hidden rails and conjugate phase discrimination (paper proof in declared code)

For each suffix context and record W in the actual finite quotient word histogram, let p=(p_0,...,p_(q-1)) be the empirical conditional law of the next more-significant radix-q digit. Context is the suffix after that digit, not the entire quotient. Prepare the mathematically declared coherent comparison states
    |psi_j(p)>=sum_(a=0)^(q-1) sqrt(p_a) e(ja/q) |a>_A |a>_H,
    j=0,...,q-1.
These encode the observed p; they are not independently derived physical wavefunctions of the talisman. The hidden basis labels are orthogonal. Both one-register marginals are diag(p), regardless of j, so tracing one rail completely removes inter-branch coherence for ANY p. A fully biased p=(1,0,...) has exactly the same hidden-record orthogonality property but zero entropy. Thus maximal path dephasing does NOT entail equiprobable accessible outcomes. A shared hidden record or entanglement alone does not communicate a chosen j; joint readout requires the appropriate channel.

The exact optimal equiprobable phase-label discrimination probability with joint access is
    F(p) = (1/q)(sum_a sqrt(p_a))^2.
Proof: restrict to the q-dimensional subspace span |a,a>. The Fourier orthonormal measurement basis q^-1/2 sum_a e(ja/q)|a,a> gives this probability for each label. For optimality average any POVM under the cyclic phase symmetry, which preserves its average success. A covariant POVM has M_j=Z^j M_0 Z^-j and sum M_j=I, hence diagonal entries M_0,aa=1/q. Positivity bounds |M_0,ab|<=1/q by its two-by-two minors. Therefore <psi_0|M_0|psi_0><=(sum sqrt p)^2/q. Equality attained by the Fourier measurement. F=1 iff p uniform by Cauchy-Schwarz; at a single-path p, F=1/q (all states identical). The averaged phase ensemble is diag(p) in the joint correlated basis, and each codeword pure, so its Holevo quantity is H(p), with maximal log q iff p uniform. This is a quantitative complementary-basis test of the user's scrambling idea: distinguishability of which-path records is insufficient; coherent conjugate phase discrimination saturates only for unbiased weights. All phases are relative to this common calibrated code.

Let K(p)=D_KL(p||u)=log q-H(p), u uniform. Then
    1-F(p)<= K(p) <= 8 q (1-F(p)).
For left bound, Jensen on log under p gives sum sqrt(p_a/q)>=exp(-K/2), so F>=exp(-K)>=1-K. For right, log z<=z-1 gives K<=q sum(p_a-1/q)^2; factor p-u=(sqrt p-sqrt u)(sqrt p+sqrt u), bound the second factor by 2, and sum squares of first factor=2(1-sqrt F)<=2(1-F). The constants are safe, not optimal. Likewise TV(p,u)<=sqrt(1-F) by Cauchy-Schwarz on the factored differences. These are exact entropy/optimal readout comparisons without assuming the source produces a quantum state.

Chain rule in reverse digit order yields
    Delta_(K,L)(W)=sum_(j=1)^L E_context K(p_j).
Define average phase-code failure
    F_fail=(1/L) sum_j E_context [1-F(p_j)].
Then
    F_fail <= Delta/L <= 8q F_fail.
Consequently RA-04 equivalently requires an attainable schedule on which the mean conjugate phase-code failure vanishes. It does NOT require every actual rail at every clock to have uniform branch weights. For any fixed tolerance eta>0, at most F_fail/eta of the empirical digit/context mass can have failure >=eta. Combining with RA-WEYL gives sqrt(16q F_fail) in place of sqrt(2Delta/L) for the actual phase bound. This is a rigorous conditional readout criterion (code prepared from the measured joint histogram). It neither derives a dynamical thermalizing law nor gives a method to enforce uniform weights on the actual source. Adding a new bath, randomized seed, forced uniform amplitudes or unobserved independent phase average would change the witness. Fixed-width Feynman smoothing is already refuted by F-05.

## RA-06. What the E-tower should receive and what remains unpaid (paper deduction)

#822 C-3 supplies L consecutive current symbols for each odd-clock report from a leader 2L original source steps ahead; a bank of K reports shares K+L-1 symbols (10 bits per integer, no metadata/compute budget claimed). Therefore RA-02's U_L is directly computable by the E-tower from that exact source-authenticated record. A fixed finite character of the clock requires only its marked residue. The word histogram can be merged by counts on disjoint start-clock intervals (overlap of the raw leader packets is not independent sample mass). Source seam flags are unnecessary for U_L. If also testing canonical c/m, certify seams via the leader's positive tail; the finite oracle does so. #821's repaired solenoid cofinality supplies a different ability to reconstruct hidden binary address labels; it does not guarantee their entropy or the selected statistical law. #819's renewed prime-component aperture can suppress particular marginal orientations, while #820's signed diagonal and #822 RG-04 exceptional registration can still carry the output bias. Our new target is the entropy deficit of the specific quotient of the combined current, not raw charge entropy, all-path geometric completeness, or a random registration law.

For every fixed tolerance epsilon, RA-WEYL shows persistent actual signed amplitude >=epsilon forces normalized quotient deficit >=(epsilon-o(1))^2/2 when L->infty with L/K->0 and h fixed q-primitive (and fixed clock record if used). For a suitable higher h reduce its q-divisibility by finite shift. In the declared conjugate-phase code this forces a positive average failure >=(epsilon-o(1))^2/(16q); raw hidden dephasing could still be complete. This is a necessary *information-rate obstruction* to selected bias and a sufficient test for the original primitive injection and thermal negativity. It does not bound actual Delta from above. A genuine next arithmetic proof must obtain Delta_(K,L(K))/L(K)->0 for an attainable growing L, or directly bound the selected signed current contraction as #822 T-CURRENT. Possible route: use literal post-birth prime currents and zero-root constraints to bound dependence between consecutive quotient innovations, retaining the endpoint carry and distinguished registration. A bound on the entropy of unrelated hidden rail records, or on all off-diagonal chart characters, is not that estimate. Test every proposed bound against the exact raw-entropy countermodel, same-forcing moving dyadic lock and #822 chirp. If normality holds this rate exists, but its existence is not independently established here.

## Claim ledger / verification scope

RA-01/02 DISCLOSED finite source-constraint and exact entropy identities, inherited #822 decoder proven there. RA-03/04 DISCLOSED paper inequalities and equivalence for the actual source with the stated sampling and limit order. RA-05 DISCLOSED in an explicitly prepared finite comparison code, not a physical source-selected quantum channel. RA-06 DISCLOSED finite payload/reconstruction composition using #822 and #816. REFUTED: raw current entropy rate log q alone forces normality (explicit half-alphabet plus binary carry law); complete dephasing/orthogonal hidden record alone forces uniform output (biased code); arbitrary fixed fine aperture measures asymptotic entropy (sample support bound). OPEN: actual selected entropy-rate upper deficit, primitive injection decay, physical virtual-field state and interaction. No main/source changes, no RH or normality proof, no new external theorem about primes.

