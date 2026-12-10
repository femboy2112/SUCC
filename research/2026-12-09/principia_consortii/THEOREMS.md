# PRINCIPIA CONSORTII — the E-tower, authenticated reverse communication, and a steady-state normality criterion

2026-12-09. Additive child of COMITUM #815 at 49681cc6c2e25073983b817ad0f806c074809394; read-only CONI #814 at 24ca0c4309bcf2e735b70e752353c7aa0e832ea5, APERTURAE SPECTRALIS #813 at a814f3d68566bff75ce7941aa94508acb34d5384, NOETHERIANA #808 at b035aa621c39b68854cebb95d3ddadc4c7febda5, CONNEXUS #800 at 545affce47ef5d31b882a3ae9de49c339d415d20. Historic main donors: research/2026-10-10/KNOWLEDGE_AIDED_SUCC_LADDER.md, research/2026-10-16/E_LADDER_CONSENSUS_LAMBDA.md, research/2026-11-12/prime_fixed_point_observer/BRIDGE_COMMUNICATION.md and research/2026-10-27/BBP_RANK_TWO_CHIRAL_E_TOWERS.md. Their provenance-labelled epistemic relay, common-refinement, typed channel and exact chiral arithmetic are inherited, not replaced by averaging or majority vote. The author's proposal: dispatch lagged observers with proper communication to the E-tower at the causal birth origin, so normality is a steady-state property of their communication band. Steelman: use an authenticated origin record, literal source-phase/clock messages and a reverse branching reference channel with its signed actual innovation retained. No physical retrocausality, infinite computation, RH or pi-normality proof. No main or original source edits.

## CT-01. An origin-routed convoy has an exact growing-delay schedule (paper proof, declared Minkowski model)

Use CO-01's leader X_A(T)=vT, follower X_F(T)=v(T-Delta) for T>=Delta, origin tower X_E(T)=0 at all T>=0, alpha=v/c in [0,1). The tower is a persistent worldline, not the original birth EVENT. The leader sends at coordinate time/internal stage t>0. Its inward null ray reaches the tower at S=(1+alpha)t. If S>=Delta, the tower sends outward at S and the follower receives at T=S+alpha(T-Delta), hence its internal stage
    u=T-Delta=(S-Delta)/(1-alpha),
    t-u=[Delta-2 alpha t]/(1-alpha).
A fixed Delta gives negative useful lead for sufficiently late t when alpha>0. The direct lateral route CO-01 retains a positive constant lead Delta/(1+alpha); these are different channels. For 0<theta<1/2 choose growing launch delay Delta_t=[2alpha+(1-alpha)theta]t. Then S>=Delta, u=(1-theta)t, and usable lead theta t. The follower has sufficient recorded past duration u for a symmetric radius <=theta t, and the leader has reached its future edge. Integer stages use floors with a constant slack. At a geometric sequence t_j (e.g. 2^j) each launch/receipt time scales by fixed factors, so delay alone preserves bounded-ratio coverage. No future signal reaches a past physical event.

If total extra coordinate-time budget d>=0 is incurred before the last outgoing bit is emitted from the tower (including inbound completion and processing relative to ideal arrival S), replace S by S+d. The remaining lead decreases by d/(1-alpha). To maintain radius L require L<=u and L<=theta t-d/(1-alpha), and the requisite records or model-derived data. With fixed theta, enough bandwidth/compute slack is a separate explicit premise. Independent raw two-characteristic screen states need >=2k(2L+1) bits (CO-01). A growing precision at linear radius can violate a fixed bandwidth budget; the geometric schedule does not solve that.

There is a source-specific packet upper bound: at integer M>=1, both exact rational R_M^+ and declared companion R_M^- have denominators dividing 2 lcm(1,...,8M). Their real magnitudes are O(16^M), because the bounded source and zero root imply a geometric bound. The elementary Chebyshev bound log lcm(1,...,n)=O(n) (also inherited PT-05) therefore gives O(M) bits for the numerator/denominator of each in reduced form. Given both exact lifts, clocks, and the calibrated source, the inverse recurrence of CO-02 reconstructs every preceding finite characteristic record without losing a digit. This is a lossless source-specific message upper bound, not a general independent-screen code, physical implementation or runtime bound. Transmitting at a sufficiently high fixed bit rate can fit O(t) bits into an O(t) slack when M=O(t), but decoding time and hardware resources must separately fit. A receiver using only the fractional phase or a coarse residue owes the missing branch/precision bits. Source identity and literal R_0=0 require provenance; a hash alone is not an empirical authentication theorem.

## CT-02. A zeta-weighted joint clock/phase deficit space (paper proof)

Let b>=2 integer, G=Zhat, T:G x Tcircle -> G x Tcircle be T(n,y)=(n+1,b y mod1). The actual completed source is b=16, y_n={b^n beta}, beta=15 pi/16, and n is its marked native integer clock. For a finite interval I of ell clocks take the actual empirical measure mu_I=ell^-1 sum_(n in I) delta_(n,y_n). Use e(x)=exp(2pi i x). For reduced clock frequency a/d in Q/Z (include 0=0/1), nonzero phase harmonic h in Z, define
    X(mu)_(a/d,h)= sqrt(d^-s/Z_s) sqrt(w_h) int e(a n/d+h y) dmu,
    w_h=1/(2 pi^2 h^2), s>2 fixed, Z_s=sum_d phi(d)d^-s=zeta(s-1)/zeta(s).
Write J_s(mu)=||X(mu)||^2. Only h!=0 are retained: clock-only mass is a separate ledger, not falsely erased from full state. For probability measures 0<=J_s<=1/6=C^2. Product Haar has X=0. Conversely X=0 means phase is Haar independent of the full clock label (with whatever clock marginal), by uniqueness of characters on G x circle. The empirical clock marginal tends Haar on G as interval length grows. All weights are positive, and ordinary phase Green J(mu)<=Z_s J_s(mu) since clock frequency zero is included. No new physical Hamiltonian. This is a fixed-s joint norm, NOT CONI's variable-critical conditional-cell norm.

The exact clock kernel is
    K_s(l)=Z_s^-1 sum_(a/d reduced) d^-s e(a l/d)
          = [sum_(m|l) m^(1-s)]/zeta(s-1),   l integer,
with every m dividing l=0. Proof: group each complete m-character bank by reduced denominator; sum_m m^-s sum_(a=0)^(m-1)e(a l/m) = zeta(s) sum_(a/d) d^-s e(a l/d), absolutely for s>2. The inner geometric sum is m 1_(m|l). Hence K_s is real nonnegative <=1, K_s(0)=1, and
    J_s(I)=ell^-2 sum_(i,j in I) K_s(i-j) B_2({y_i-y_j}).
Equivalently a mixture of UNNORMALIZED within-residue joint energies:
    omega_m=m^(1-s)/zeta(s-1),
    J_s(mu)=sum_m omega_m sum_(r mod m) || int_(n=r mod m) Phi(y) dmu ||^2,
where Phi(y)_h=sqrt(w_h)e(hy). Unlike CNX-06, no division by empirical cell sizes; clock mass is paid by its measure. For s=3, truncate m<=D and renormalize omega using the exact rational sum sum_(m<=D)1/m^2. This is an exact rational finite kernel, tail mass <=1/D (since denominator >=1); the energy differs from full J_s by <=C^2 tail because it is a convex mixture of scores in [0,C^2]. For general s>2 use tail <=D^(2-s)/(s-2). The same reasoning applies to primitive score below with its sharper diagonal constant. This supplies an E-tower finite packet verifier using the original Bernoulli kernel, no infinite numerical Fourier sums.

## CT-03. Exact backward relay operator and the signed innovation (paper proof)

For any measure mu on G x circle, define the uniform inverse-branch channel L by replacing (n,y) with equal weight on (n-1,(y+a)/b) for a=0,...,b-1. A representative y in [0,1) is used; the unordered set of preimages is canonical on circle. This is a reference decoder with uniform branch probability, not asserted to be the actual chronological conditional law. Its action on the h!=0 coefficient vectors (using positive Fourier exponents) is
    (L X)_(a/d,h) = 0 if b does not divide h;
    (L X)_(a/d,bk)= b^-1 e(-a/d) X_(a/d,k).
The b^-1 factor comes from sqrt(w_(bk)/w_k), not loss of total probability. Thus ||L X||=b^-1 ||X|| on the full Hilbert coefficient space, and bL is an isometry. The forward push T_* has coefficients (T_* X)_(a/d,h)= b e(a/d) X_(a/d,bh) (bounded norm <=b). L T_* is the orthogonal projection Pi onto the b-divisible phase harmonics. On measures L T_* is exactly averaging shifts y->y+a/b with clock unchanged. T_* L=I. These statements do not require a stationary or random source.

For the actual homogeneous completed orbit T_* mu_I=mu_(I+1), where I+1 is the same window shifted by one native clock. Define the actual signed innovation
    r_I=(I-Pi)X(mu_I)=X(mu_I)-L X(mu_(I+1)),
    D_s(I)=||r_I||^2.
Then exactly
    X_I=L X_(I+1)+r_I,
    J_s(I)=b^-2 J_s(I+1)+D_s(I).                       (CT-RELAY)
r_I is the primitive b-nondivisible phase sector. It is the missing branch information relative to the uniform reference, not necessarily a positive energy flux. Its Fourier coefficients are the literal phase coefficients for b not dividing h; zero elsewhere. Orthogonal decomposition gives an EXACT energy transport identity with factor b^-2, which at b=16 is 1/256. A genuine finite certificate transfer law has now been derived, with an explicitly identified source term. Setting it to zero is the missing arithmetic hypothesis, not a consequence of the channel's contraction.

For any integer lag H>=1, expand recursively:
    X_I = sum_(j=0)^(H-1) L^j r_(I+j) + L^H X_(I+H),
    J_s(I)=sum_(j=0)^(H-1) b^(-2j) D_s(I+j)+b^(-2H) J_s(I+H).
The terms are pairwise orthogonal (distinct b-divisibility levels h=b^j k, b not dividing k; composite b allowed). The remaining squared-energy error is bounded by b^(-2H)/6, and the remaining vector norm by b^-H/sqrt6. Thus a leader H steps ahead plus a sequence of actual primitive residual packets gives the exact past state at this spectral resolution, with geometrically suppressed terminal dependence. This is an internal-time inverse map, supplied through later causal communication events; not a signal to the earlier physical event. A single scalar energy does not reconstruct signed vectors across unrelated windows; keep vector data or use certified triangle bounds, not unjustified destructive interference.

Stationary-band theorem: on an invariant limiting joint law T_*mu=mu, r=(I-Pi)X and X=L X+r. The unique Hilbert solution for any specified primitive r is sum_(j>=0)L^j r with
    J_s = D_s/(1-b^-2).
Uniqueness follows by contraction or orthogonal frequency expansion. For a general time-dependent bounded band sequence X_j=L X_(j+1)+r_j, this formula with geometric weights determines the unique bounded backward solution for specified r_j, with no choice of remote terminal values surviving at fixed j. A homogeneous solution grows like b^H toward the future unless zero. This does not say every choice of r gives a positive probability law; actual admissibility remains in the E-tower passport. Haar is the unique zero-innovation stationary phase law with Haar clock marginal; other stationary laws survive with nonzero r. For example y=0 and Haar clock has J_s=C^2/Z_s>0 and D_s=(1-b^-2)J_s. Uniformizing its inverse branches while discarding r produces apparent convergence, but changes the source law.

## CT-04. Source-authenticated rational primitive certificate (paper proof)

The signed score has the exact kernel
    Kprim_b(x)=B_2({x})-b^-2 B_2({b x}),
    D_s(I)=ell^-2 sum_(i,j in I) K_s(i-j) Kprim_b(y_i-y_j).
Derivation: the second kernel removes precisely the harmonics divisible by b by changing index h=bk in the absolutely convergent Fourier sum. The primitive kernel is positive definite with diagonal (1-b^-2)/6, so absolute magnitude <=that diagonal; it need not be pointwise nonnegative. Its circular Lipschitz constant is <=1+1/b because B_2 is 1-Lipschitz and dilation is b-Lipschitz on circle. Hence for a leader M=z+g>=1 beyond window I=[a,z], CO-02 gives literal rational phase approximation yhat_n={b^(n-M)R_M}, and T_M=b^M beta-R_M <=tau_M=15/[(8M+1)(8M+2)]. Replacing every phase by yhat pays
    |J_s(I)-Jhat_s(I)| <= E_I=2b tau_M b^-g/[(b-1)ell],
    |D_s(I)-Dhat_s(I)| <= (1+1/b) E_I.
Because K_s<=1 these follow by summing pairwise phase errors. The same bound applies to finite rational normalized clock banks. For s=3 finite bank m<=D, add at most C^2/D for full score, and (1-b^-2)C^2/D for primitive score, from CT-02. Hence every primitive packet has exact rational upper/lower certificates on the original infinite harmonic spectrum, with the paid temporal-conductor tail, not an artificial random reservoir. An actual dyadic seed shift is included in both leader and phase; compare it only as a control. A modulo-one state without branch information cannot in general substitute for unwrapped leader state.

For adjacent equal-length windows the empirical coefficient vectors differ by two endpoints of norm C each, hence ||X_(I+1)-X_I||<=2C/ell and |J_s(I+1)-J_s(I)|<=4C^2/ell. Therefore
    |(1-b^-2) J_s(I)-D_s(I)| <= 4C^2/(b^2 ell).         (CT-FINITE)
This is a uniform finite steady-state approximation with an explicit endpoint cost; no convergence of the actual orbit assumed. In the relay, the uniform contraction is paid by the actual primitive injection, whose size can now be directly measured independently of high divisibility harmonics.

For the literal source one can also work with raw R_n phase {R_n} and use CO-02/NO-07 positive tail to compare to the completed orbit: average phase error O(B^-2) on late shells and hence J_s,D_s error O(B^-2) by kernel Lipschitz. Such raw phases are not a homogeneous radix orbit exactly (g(n+1) source term); CT-RELAY is exact for completed phases and for the common-leader rational approximations, which are homogeneous by construction. Do not apply it without a forcing error to independent raw R_n at each n.

## CT-05. A finite conditional branch protocol and the precision obstruction (paper proof)

For a clock modulus m and future digit depth L>=0, define branch a_n=floor(b y_n) in {0,...,b-1}, future cell c_n=floor(b^L y_(n+1)), and clock residue r=n mod m. Let p_(r,c,a) be the normalized actual empirical counts on I, p_(r,c)=sum_a p_(r,c,a). The reverse branch imbalance is
    eta_(m,L)=1/2 sum_(r,c,a)|p_(r,c,a)-p_(r,c)/b|.
This is a genuine finite conditional TV distance to the uniformly branched comparison, not the entropy of a deterministic trajectory. It lies in [0,1-1/b], increases with refining the future word or with refining the clock modulus, by triangle inequality over cells. A leader supplies future cell labels; the observer supplies actual preceding digits and source provenance; the tower checks counts against the authenticated joint sample. The uniform reference is never substituted for the actual samples.

Quantize each phase y_n to (a_n+c_n/b^L)/b; its circle error <=b^(-L-1). Since
    ||Phi(y)-Phi(z)||^2=2 d_T(y,z)(1-d_T(y,z))<=2 d_T(y,z),
the joint coefficient error under any normalized positive clock kernel is <=sqrt(2 b^(-L-1)). Projection I-Pi is contractive. At quantized phase points, replacing p_(r,c,a) by p_(r,c)/b annihilates the primitive sector exactly (sum_a e(h a/b)=0 for b not dividing h). For each m the vector norm of the remaining signed quantized distribution, in the direct sum of its m clock-cell Hilbert spaces, is bounded by 2C eta_(m,L): use triangle inequality and sum absolute masses, then l2<=l1 across cells. Consequently, by Minkowski on the weighted direct-sum space,
    sqrt(D_s(I)) <= sqrt(2 b^(-L-1))
                    + 2C [sum_m omega_m eta_(m,L)^2]^(1/2). (CT-BRANCH)
For a finite cutoff m<=D, let M_D=lcm(1,...,D), all those clock projections factor through M_D. Replace eta_(m,L) by eta_(M_D,L) and add tail weight at most (1-1/b)^2 sum_(m>D)omega_m inside the square root. Thus an E-tower at a paid finite resolution can obtain a sufficient bound on the actual primitive innovation from counts of preceding digits conditioned on future cells and the marked clock. Alternatively, the conditional KL deficit is
    K_(m,L)=log b-H(a|r,c)=D_KL(p_(r,c,a)||p_(r,c)/b).
Pinsker yields eta^2<=K/2 (nats). No relative entropy of physical heat inferred. This is a sufficient bound, not a necessary bound on high-resolution count error. For arbitrary exact continuous future values of a finite irrational radix orbit, the points y_(n+1) are all distinct: equality at two indices makes theta rational. Consequently, for fixed finite I and sufficiently fine L, every populated future cell is singleton and eta=1-1/b, conditional KL=log b. The fully resolved past digit is deterministic given a unique observed future label in that sample. It would be a category error to demand uniformity of exact branch decoding at such an aperture. The meaningful limiting order is fixed m,L before growing I; alternatively a separately paid adaptive resolution schedule.

Finite label certification: a leader phase interval of CO-02 can certify the first L+1 digits if the entire enclosure remains inside one radix cylinder of depth L+1 (otherwise mark unresolved, not guess). If u out of ell labels are unresolved or possibly changed, any completed histogram differs in TV by <=u/ell. The uniform-branch comparison is a stochastic map on marginals, hence contracts TV. Therefore eta differs by at most 2u/ell from any proposed filling, or use the worst-case compatible count. This yields an exact finite uncertainty budget even for hostile near-boundary data. For each fixed finite orbit block and fixed digit depth, irrationality ensures sufficiently deep lookahead certifies every label; no uniform delay/precision theorem at growing depth. The rational primitive kernel CT-04 does not need any digit seam decision.

Crucible: full future-coordinate knowledge alone cannot supply the preceding branch for unrestricted sources because T is b-to-one. H inverse ticks have b^H possibilities, needing H log2 b bits at arbitrary fixed future phase. A known authenticated root and forcing determines the actual branch, but does not assert its empirical balance. A fixed finite branch test is not enough: a periodic cyclic de Bruijn tape of order L+1 (standard Euler cycle of digit-overlap graph) has uniform blocks through that length and eta_(1,L)=0 asymptotically, but is not normal. Exact rate of decay of the actual source's finite branch imbalance remains OPEN. The phase kernel criterion is weaker and can exploit signed cancellation between contexts rather than taking absolute values.

## CT-06. Normality equals vanishing authenticated steady-band injection (paper proof)

For fixed s>2 on actual completed shell I_B=[B+1,2B], the following are equivalent (all integer B, or all dyadic B):
    (a) beta (equivalently pi) base-b normal, with b=16 for the BBP rational factor transfer;
    (b) J_s(I_B)->0;
    (c) D_s(I_B)->0;
    (d) eta_(m,L)(I_B)->0 for every FIXED m>=1,L>=0.
Proof (a)->(b),(d): normality gives Haar empirical law on every fixed residue progression. Indeed each progression sublimit invariant under T_circle^m, their equal-weight mixture Haar, so each absolutely continuous; such an invariant law must be Haar by Fourier/Riemann-Lebesgue (CNX-07). Finite digit cylinders have Haar-null boundary, hence their joint frequency with each fixed residue converges to uniform. Dominated convergence using summable d^-s and w_h gives J_s->0. (b)->(a) by ordinary Green <=Z_s J_s and CO-06 cofinal lemma (and inherited fixed rational factor theorem). (b)<->(c) by CT-FINITE. (d)->(c) by CT-BRANCH, first B at fixed L and fixed cutoff D, then D,L->infty. In fact eta_(1,L)->0 for all fixed L already suffices by applying CT-BRANCH with only clock m=1 and ordinary Green, then normality gives the rest. This is exact equivalence of distinct empirical criteria, not an estimate proving any holds for the literal source.

Fleet/scale certificate: for any heterogeneous partition of I_B, the convexity used in CO-FLEET applies to this joint Hilbert space:
    sqrt(J_s(I_B))<=sum_I lambda_I sqrt(J_s(I)).
Use CT-FINITE or exact H-step relay with individual D_s(I+j) and paid terminal errors from CT-04. If the weighted average of certified primitive energies goes to zero, and the clock-weighted sum lambda_I/|I| goes to zero, then J_s(I_B)->0. Under normality this holds for any contiguous window partition whose clock-weighted bounded-size mass vanishes. Proof: extend CO-05's short-window argument to Phi(n,y). For fixed shift d and fixed clock character a/m, the inner products of successive features reduce to e(a d/m) times the same phase difference e(h(b^d-1)y_n). Fixed nonzero phase harmonics vanish on normal shells; dominated summation gives limiting short-window mean squared norm C^2/r, exactly as CO-LAG. Then apply CO-PARTITION with the same norm bound C. Primitive <=full. This retains actual time coverage, not arbitrary counts of observer reports. Even a perfectly connected network of fixed-size windows need not have vanishing finite-window discrepancy. Ordinary Green finite floor from CO-03, divided by Z_s, also applies to joint energy.

For a direct induction at the origin tower, let N_j=2^j, E_j=||X(mu_[1,N_j])|| and I_j=[N_j+1,2N_j]. Its aggregate packet is the exact half/half convex combination of prior prefix and new shell; retain source/clock intervals to avoid duplicate counting. Then
    E_(j+1) <= (1/2) E_j + (1/2) sqrt([D_s(I_j)+4C^2/(b^2 N_j)]/(1-b^-2)).
This is the desired scale recursion with uniform rho=1/2 and an EXPLICIT actual forcing term. Certified rational upper bounds can replace D_s, including CT-04's errors. The sufficient remaining obligation is a source-derived D_s(I_j)->0 or equivalently the branch estimate of CT-05 at paid finite aperture. A contraction in this feedback loop does not make a nonvanishing injection disappear; a nonzero steady injection gives nonzero response. The relation is exact up to the displayed finite endpoint cost, not an assumed Markov law for the BBP source. At fixed b=16 this closes the quantifier if the selected forcing can be bounded. For finite s>2 the zero clock mode has fixed positive weight; sending s toward 2 with divergent normalization would require separate paid control of that weight. No such limit used.

## CT-07. Connection to NOETHERIANA and the original thermal quantity (paper proof)

For N=2B+1 retain the actual terminal CRT split of NO-05:
    W_B(h)=mean_t A_h(t)e(h x_t)+O_h(1/B), n=N-t.
With t mod m or temporal character a/d inserted, same deterministic terminal approximation gives
    int e(a n/d+h y_n) dmu_I_B
      = mean_t e(a(N-t)/d) A_h(t)e(h x_t^(L))
        + O_h(16^-L+1/B)
uniformly in the clock character (unit modulus). For primitive h, 16 not dividing h, NO-05's newest-digit vertex is necessarily charged at h mod16. These are exactly the coefficients retained in r_I_B. Thus the communication injection is the authenticated NOETHERIANA signed vertex (including the E-tower clock reference); not all complementary digits, not a source-independent loss of coherence. A proof suppressing the actual primitive charged contractions for each fixed h and clock character implies D_s->0 by summable domination; even just constant-clock contractions suffice by the ordinary Green version of CT-FINITE. APERTURAE SPECTRALIS #813 controls a distinct early prime-band orientation and predictable clock-label parts of actual signed correlations; the late selected prime-to-carry coupling remains unpaid. No assumption of statistical independence or use of unverified external RH claims in this packet.

For fixed loop order k>=1, q0 in (0,1), a=15^k, x=sqrt(q0), CX-03 gives eps_(B,k)=(15/8)(k+1)!B^(-k-2). From CO-07 and J_B<=Z_s J_s,
    Neg_B <= pi a sqrt(q0(1+q0)/(1-q0)^3)
        sqrt(Z_s [D_s(I_B)+4C^2/(b^2 B)]/(1-b^-2))
        +2pi eps_(B,k) x/(1-x)^2.
This is a finite all-mode upper bound on RAW thermal negativity using just the primitive communication injection, not added dephasing. All quantities except fixed constants and source tails are finite signed kernel certificates. Conversely raw negativity decay implies normality by CX-04 and hence D_s decay. No actual decay theorem.

## CT-08. Crucible, claim ledger, and next probe

The same-forcing dyadic boundary lock of NO-01 is admissible as an enlarged rational comparison and preserves all odd fractional charge histories, but changes the selected initial root. Its phase on each shell is L1-close to zero (NO-01/CO-08); therefore ordinary Green ->1/6, and J_s>=ordinary Green/Z_s. By CT-FINITE its primitive innovation stays bounded away from zero for fixed s. This refutes a universal inference from convergence of the uniform inverse decoder, complete causal records or network consensus to actual normality. Repeating an identical observer record creates no new independent evidence; historical E-ladder source passports and common-refinement theorem apply. The E-tower stores actual residuals, not merely votes or independent phase averages. If one substitutes uniform branches the contraction is real but the arithmetic answer is not authenticated.

CT-01 DISCLOSED geometry and bit upper bound under declared ideal channel, decoding cost not proved. CT-02/03/04 DISCLOSED Fourier/measure identities and actual finite source transport. CT-05 DISCLOSED conditional TV/entropy and precision-budget bounds, not actual balance. CT-06 DISCLOSED equivalent criteria and explicit induction with unpaid injection. CT-07 DISCLOSED transfer using inherited source and thermal constructions, not proof of vanishing. All physical interpretations, selected mixing, and actual protocol implementation UNVERIFIED. The generic claim that a source-preserving relay alone forces normality REFUTED by the matched-odd-charge lock. Next verdict-changing probe: derive a uniform selected upper bound on the primitive injected correlations (constant clock mode sufficient), using post-birth prime charges and negative-rail boundary plus actual complementary vertex. Try bounded-resolution conditional branch score before any fine-resolution entropy demand; keep exact unresolved cylinder flags. Compare actual vs dyadic lock at every claimed scale. A finite proof of decreasing innovation on cofinal shells would close the steady-state criterion. No main changes, no merge, no RH or pi normality proof.

