# PRINCIPIA RIGIDITATIS TRANSVERSAE
## Native selected cofactor dynamics, prime-birth Green stress, and a source-selection obstruction

2026-12-17. Stack on HNR #939, `5a134c01e70417eee3827e07fb42e47fa0c3e6dd`.
This packet proves a quantitative **one-direction-at-a-time transverse Green bound**, an exact selected stress criterion, and a fixed infinite hostile source on the actual common local envelopes. The bound is unconditional (PNT and elementary order counting); the selected upper bound is OPEN. No nontrivial zeta zeros, digit fit, or RH/normality promotion.

## TR-01 — Frodo/Samwise: the native selected isometric transducer (PROVED LOCAL)

Use [LC-01–04](../../2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md), [HNR](../principia_fibri_nullius/MANUSCRIPT.md) and the [proof spine](../../../docs/principia/PROOF_SPINE.md). Let b=16, g_n=lcm(3,2n-1), H_0=1, H_n=lcm(3, odd integers ≤2n-1). For literal P and Q, the exact marked null innovation f_n=r_P(n)-r_Q(n) determines the CRT representative γ_n∈[0,1/g_n). γ_1=2/15, γ_n=r_P(n) for n≥2. With V_0=0 and V_n=bV_(n-1)+γ_n, the original U^P_n differs by 3b^(n-1), an integer. Write

    a_n={H_n V_n}/H_n, k_n=[floor(H_n V_n)]_(H_n), v_n=k_n/H_n,
    c_n=H_n(b a_(n-1)+γ_n-a_n)∈Z, d_n=H_n/H_(n-1),
    k_n=[b d_n k_(n-1)+c_n]_(H_n).

Here a_0=k_0=0 and {U^P_n}=v_n+a_n. On uniform-coordinate orthonormal bases define S_n|k>=|[b d_n k+c_n]_(H_n)>. Because b is a unit on the old odd conductor, S_n is an isometry, S_n†S_n=I and S_nS_n† projects onto the image residue k'≡c_n (mod d_n). Its adjoint on this residue is [(k'-c_n)/d_n · b^(-1)]_(H_(n-1)), zero outside. In particular each new prime-power digit of the coset is fixed by the null anchor and the force, not drawn independently. For a probability μ on the old cofactor labels, its pushed phase Fourier coefficient obeys

    μhat_new(h)=e(h c_n/H_n) μhat_old(bh),  e(x)=exp(2πix).

The actual delta seed stays a delta. Thus no one-clock unitary/isometric argument establishes shell mixing. At every prime birth t in the shell B≤t<2B with p=2t-1 prime and p≥5, the common local force difference j/p is allowed by the two **envelopes** since p|g_t. Add it simultaneously to both forces at t, keeping every other force fixed. It leaves the exact unwrapped null and a_n unchanged, and transports the cofactor as

    v_n(j)=v_n+1_{n≥t} b^(n-t) j/p  (mod 1).

This follows because p|H_n for n≥t; both anchors are the same mod 1/H_n. It is an off-passport test variation, not a second literal source. Different birth directions commute. For the suffix feature F_t(j) below, its conditional mean at a fixed prime is a physical-independent discrete group average, not a prior for the selected j=0.

## TR-02 — Sméagol: exact one-birth inverse Fourier stress (PROVED LOCAL)

For integer B≥3, define I_B=[B,2B)∩Z and prime births P_B={p prime: 2B-1≤p≤4B-3}, t=(p+1)/2, m_B=|P_B|. Work whenever m_B>0. For each fixed h≠0, define

    S_(t,h)(j) = B^(-1) Σ_(n=t)^(2B-1) e(h v_n) e(h b^(n-t)j/p).

For a fixed birth p and h not divisible by p, put D_p=ord_p(b). In the complete finite transform in j, the coefficient at residue u is B^(-1) times the sum of e(hv_n) over n with h b^(n-t)=u mod p. Those index classes have spacing exactly D_p. Therefore the mean in j is zero, and orthogonality (even with all other source coordinates frozen at arbitrary values) yields the exact collision identity

    p^(-1) Σ_j |S_(t,h)(j)|²
      = B^(-2) Σ_(n,l≥t; D_p | n-l) e(h(v_n-v_l))
      ≤ (1/B)+(1/D_p).

The left side is real and nonnegative; the inequality follows by counting at most 1+floor((B-1)/D_p) partners per n. If p|h the character is unchanged and the bound 1 suffices. This is a one-dimensional orbit transform, not global CRT typicality or a source-decoupling hypothesis. It applies to **any** base phase cloud. In particular literal cofactors need not be independently distributed within the classes.

## TR-03 — Gandalf: average transverse inverse-Hamiltonian stress decays (PROVED LOCAL)

The circle inverse Hamiltonian H=-1/2 ∂² on mean-zero periodic functions has eigenvalues 2π²h². Let Ψ(x)=(e(hx)/(sqrt(2)π|h|))_(h∈Z\\{0}), with norm C=sqrt(1/6), and

    F_t(j)=B^(-1) Σ_(n≥t) Ψ(v_n(j)),
    R_(B,p)=p^(-1) Σ_j ||F_t(j)||²,   R_B=m_B^(-1) Σ_p R_(B,p).

Complex Hilbert coordinates conjugate in the inner product. Summability of 1/h² permits all sums. By TR-02 and the exact weight of the p-multiple subspace, R_(B,p)≤C²(1/B+1/D_p+1/p²). In particular the harmonic tail is paid uniformly, with no truncation claim.

**Elementary order-density estimate.** For X≥1, every p∈P_B with D_p≤X divides the positive integer ∏_(1≤d≤floor X)(b^d-1). Its log is at most (log b) X(X+1)/2. Thus the number N_B(X) of these primes is O(X²/log B) (for X≥1). The PNT gives m_B~2B/log B and therefore

    N_B(X)/m_B ≤ min(1, K X²/B),
    m_B^(-1) Σ_p 1/D_p = ∫_1^∞ (N_B(x)/m_B) x^(-2) dx = O(B^(-1/2)).

The integral is the identity 1/D=∫_D^∞ x⁻² dx (the endpoint has measure zero); split at sqrt(B). It follows that

    R_B=O(B^(-1/2)).                     (TR-GREEN)

No RH is needed, no average over digit positions was assumed, and the estimate is uniform over the entire phase cloud. This improves the informational geometry of LC-09: freeze every coordinate except *one* freshly entering prime; the mean inverse-Hamiltonian energy of its transverse response, averaged across available births, still decays. It does not bound F_t(0).

**Exact rational Green field.** The Fourier kernel of Ψ is G(x)=B_2({x})={x}²-{x}+1/6. Averaging G(x+jr/p) over j gives G(x) if p|r and p⁻²G(px) otherwise, by the Fourier expansion (or the Bernoulli multiplication identity). Here r=b^(n-t)-b^(l-t), so its vanishing is exactly D_p | n-l. Therefore

    R_(B,p) = B^(-2) [Σ_(n,l≥t; D_p|n-l) G(v_n-v_l)
                       +p^(-2) Σ_(n,l≥t; D_p∤n-l) G(p(v_n-v_l))],
    σ_(B,p) = B^(-2) Σ_(n,l≥t; D_p∤n-l) [G(v_n-v_l)-p^(-2)G(p(v_n-v_l))].

This is an exact Fraction-computable signed carry-pair kernel including seams. The diagonal cancels exactly, and the weighted prime-cut mask is chronological, not fitted to the output. The local averaged reference is PSD even though the individual two-point summands can be negative. The order filter is a concrete inverse-Hamiltonian upgrade of LC-10's selected cross terms.

## TR-04 — CUCC: a selected pointwise transverse stress criterion (PROVED equivalence; OPEN upper bound)

Let P_p denote averaging over that single prime direction and evaluate at the unperturbed selected origin. Define the signed stress

    σ_(B,p) = ((I-P_p)||F_t||²)(0) = ||F_t(0)||² - R_(B,p),
    Σ_B = m_B^(-1) Σ_p σ_(B,p),
    E_B = ||B^(-1) Σ_(n∈I_B) Ψ(v_n)||².

TR-GREEN gives an explicit vanishing reference. With f_B=B^(-1)Σ Ψ(v_n), norm η_B=√E_B≤C, reverse triangle inequality gives ||F_t(0)||≥η_B-C(t-B)/B. If along a subsequence η_B≥η>0, every prime in the initial α=η/(2C) fraction of the shell has ||F_t(0)||≥η/2. By the PNT the fraction of prime births there tends to α. Hence along it

    liminf Σ_B ≥ η³/(8C)>0.

Conversely, base-16 normality of π gives uniform o(B) prefix differences of each fixed character on subintervals of [B,2B); the cofactor error relative to completed π/16 is at most H_B⁻¹+(8B+1)⁻², so the same statement holds for v by a fixed-h Lipschitz bound. Dominated summation of Ψ weights gives sup_t ||F_t(0)||=o(1). This proves Σ_B→0. In the other direction limsup Σ_B≤0 implies E_B→0 by the previous lower bound. Since each fixed harmonic has a strictly positive weight in E_B, the every-integer shell Weyl criterion (proof spine §4, or dyadic subdivision of prefixes) gives normality. Thus the outstanding arrow may now be written

    TARGET TR: limsup_(B→∞) Σ_B≤0  on the literal source.

This is equivalent to TARGET PS, not a proof of it. Persistent selected bias requires **macroscopic positive transverse source stress at a positive fraction of true prime-birth cuts**, not just one exceptional Galois label. The exact local response is a coset projection on a legal arithmetic variation *before* enforcing the small-force interval. A bound on a product-ensemble mean or on R_B does not give the sign at j=0. In particular the selected positive stress is not an actual Weil form. Any RH-to-TR bridge must provide a sign/compensation inequality at this zero-selected source, not an additional transverse averaging theorem.

## TR-04b — complementary rail sewing and chronological stress flux (PROVED LOCAL)

Use v_n^Q=floor(H_n{U_n^Q})/H_n, the separately anchored Q cofactor. The actual common translations of TR-01 act on both rails by exactly the same circle offset. HNR-01 and WBT-03c give ||v_n^P-v_n^Q||_circle=O(B⁻¹)+2/H_B on I_B. The Green feature obeys the *exact* finite-distance metric

    ||Ψ(x)-Ψ(y)||²=2(G(0)-G(x-y))=2d(1-d), d=||x-y||_circle.

Consequently every suffix response satisfies ||F_t^P(j)-F_t^Q(j)||=O(B⁻¹/²) uniformly over all j and prime cuts, including seams. Define mixed stress with Re⟨F_t^P,F_t^Q⟩ in place of ||F_t^P||² in TR-04. It differs from σ_(B,p) by O(B⁻¹/²), by the Hilbert inequality and the uniform C norm cap. Moreover its averaged reference has absolute value bounded by sqrt(R_B^P R_B^Q)=O(B⁻¹/²), by Cauchy–Schwarz first on the prime/residue bank and TR-GREEN on both rails. Thus the genuinely mixed stress has the same selected criterion. The norm identity 2 Re⟨P,Q⟩=||P||²+||Q||²-||P−Q||² explicitly pays the null mismatch; positive alignment alone does not enforce zero stress.

Define E_t=||F_t^P(0)||² for every t∈[B,2B] (E_(2B)=0), and w_n=m_B⁻¹ #{p∈P_B : (p+1)/2≤n}. The exact time-divergence/cumulative-birth law is

    Σ_B+R_B = Σ_(n=B)^(2B-1) w_n (E_n-E_(n+1)),
    E_n-E_(n+1) = B⁻² [C²+2 Re⟨Ψ(v_n), Σ_(l>n) Ψ(v_l)⟩].

The sum telescopes because w_n increases by 1/m_B exactly at common prime births; it is a genuine discrete integration by parts. The PNT implies w_n=(n−B)/B+o(1) uniformly (convergence at each fixed relative cut and monotonicity). Since Σ_n |E_n-E_(n+1)|≤2C²+C²/B, replacing the weights by (n−B)/B costs o(1). This provides a chronological mixed-work formulation for the earlier [RR-02/03](../../2026-12-16/principia_routing_rigidity/MANUSCRIPT.md) gradient/cycle and rank-current balances: the owed bound is a nonpositive limsup for this specific weighted signed flux on the actual literal source. The diagonal burden is O(1/B); all unpaid work is the selected off-diagonal field. No assertion is made that RR's rank compensation already gives this inequality.

**Native Hodge-rank identification, including the tie debt.** Reuse [IT-01](../../2026-12-16/principia_stress_transport/MANUSCRIPT.md) (not a new priority claim). With L=2B−t, midranks R_i and multiplicities c_g on the suffix, set ρ_i=v_i−mean(v)+1/2−R_i/L. Expanding the Bernoulli pair polynomial or integrating the sorted quantile squared gives exactly

    E_t = (L/B)² [2 L⁻¹ Σ_i ρ_i² + (6L³)⁻¹ Σ_g c_g³].

The key is to pay the ties on the *actual* history. [Selected pair SP1](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md) bounds the number of exact distinct-clock coincidences on the entire shell by O(B²/log B), by refractory separation at each lag. Including the O(B) diagonal and restricting to any suffix does not increase this bound. Since c_g≤L, the scaled tie term is at most Σ_g c_g²/(6B²)=O(1/log B), uniformly even for short suffixes. Therefore

    Σ_B = (2/m_B) Σ_(p∈P_B) ((2B−t)/B)² ||ρ_(t,2B)||² + O(1/log B).   (TR-RANK)

This closes the *algebraic transport* between the fresh prime transverse response and the native rank-displacement field of IT/RR, with a paid one-sided error. In particular liminf Σ_B≥0, and persistent selected stress cannot hide in exact ties or null mismatch. It entails genuine bulk rank curvature, not just the Green tie floor. The RR temporal neutral budget cannot make this weighted bulk term vanish by itself; a strict source-sensitive compensation (or other selected bound) is still needed. The proof uses the literal monotone force to pay the tie floor, not a generic envelope-compatible phase cloud.

## TR-05 — source stiffness from the literal small-force passport (PROVED LOCAL)

For n≥2, every common additive force perturbation respecting the instantaneous P/Q denominator envelopes is j_n/g_n with integer j_n. The authentic γ_n=r_P(n) lies in (0,1/g_n); hence enforcing that interval on the perturbed force forbids all j_n≠0 (LC-03). In fact for n≥4 there is a uniform normalized **signed quadratic gap**, even if negative forces are allowed. Write s=8n-7,

    r_P(n)=6/[s(s+3)] +4/[s(s+4)] +5/[s(s+5)].

For n≥5, 2g_n r_P(n)≤90(2n-1)/(8n-7)²≤810/1089<9/10; the rational function decreases there. Direct substitution n=4 gives 2g_4 r_P(4)<9/10. Thus

    g_n²[(r_P(n)+j_n/g_n)²-r_P(n)²]
      = j_n²+2g_n r_P(n)j_n ≥ (1/10) j_n²  (n≥4).

The finite early source must be authenticated separately. In fact n=3 has g_3=15 and γ_3>1/(2g_3); j_3=-1 *lowers* the signed quadratic cost while leaving the positivity interval. This is a hostile calibration against claiming an all-clock signed least-action principle. For admissible nonnegative perturbed forces the only j_n obeying the exact interval is zero; a posteriori Gaussian action on the broader lattice would be counterfactual. The stiffness proves uniqueness and prices changed histories, not the sign of σ at the unchanged history. The missing step is a quantitative comparison between actual source stress and the source force cost; TR-06 shows why ignoring the interval in such a comparison is fatal.

## TR-06 — Gollum: fixed infinite common-null, local-support phase-lock mutant (PROVED LOCAL)

Stronger source-control than a dyadic wrong-denominator perturbation: retain both literal pole forces plus the SAME rational addition e_n at a sparse set of true common prime births, preserving the exact unwrapped P-Q null, zero seeds, all local odd denominator **envelopes**, a_n, and any prescribed finite authentic prefix. There exists a single fixed infinite such mutated source whose cofactor fails equidistribution. It does **not** satisfy the original numerator, small-force interval or full source passport.

Fix a through-clock N of prior changes; choose arbitrarily large B>N and primes q with 2N-1<q≤2B-1, q≥5. Write M=∏q. By the PNT log M~2B as B→∞ with N fixed. At t_q=(q+1)/2∈(N,B], choose e_(t_q)=j_q/q, |j_q|≤(q-1)/2. Every desired residue j/M mod 1 of the common additional phase at clock B is reached exactly: choose

    j_q ≡ j [b^(B-t_q)(M/q)]^(-1) (mod q).

The Chinese remainder theorem verifies this after multiplying by M; all injections respect q|g_(t_q). No changes on (B,2B]. With previous additions frozen, choose j/M nearest the negative of the completed original phase plus previously transported offset at B. Its circle distance is ≤1/(2M). This is an existence choice from the actual source, not a random or predictive digit model. It is also computable from a sufficiently long certified rational lookahead, with ties resolved by accepting a 1/M bound. For n=B+k with 0≤k<L=floor(log_b(M/B)), the completed reference phase plus the added offsets has distance ≤1/B from zero. Raw and actual cofactor differ from that ideal by at most T_n+1/H_n, which tends to zero. For large B, 0<L<B and L/B→2/log 16≈0.721347. Therefore the real part of the first selected harmonic on that shell has lower bound

    (L/B) cos(2π(1/B+T_B+1/H_B)) - (1-L/B),

whose liminf is ≥4/log 16-1≈0.442695>0. All remaining clocks may be arbitrary. This argument uses only the full causal conductor generated by new prime births, not the larger endpoint-only G or E.

Iterate: after locking a shell, set N=2B and choose the next B sufficiently large that log M/B approaches 2 (e.g. error <1/j at stage j). Preserve all previous clocks, and choose no changes between N and the next set of births until required. The resulting indefinitely extended single sequence has infinitely many biased shells. Its force series converges absolutely with geometric weights since |e_n|<1/2; even its completed orbit agrees with the raw locked phases up to o(1) on the locked prefix of each shell, because later additions occur after 2B and L/B<1. The literal source is distinguished by the actual small-force gate, not by parity, exact marked null, denominator envelopes, cofactor anchors, or the uniform transverse Green estimate (which remains valid on this mutant). Finite-prefix dependent controls are not mistaken for a fixed infinite counterexample here: the recursive extension preserves all earlier tested shells.

## TR-07 — final verdict and next discriminating arrow (OPEN)

The fellowship now supplies exact selected isometric dynamics, single-coordinate Fourier inversion, quantitative averaged transverse Green decay, a pointwise transverse stress equivalent to the target, and an authentic-envelope hostile orbit. We do not have the load-bearing sign on the small-force ground state. To close it, seek a literal numerator/height-sensitive calibration that acts on σ_(B,p)(0) and supplies Σ_B≤o(1), perhaps through the mixed Hodge compensation or the original selected signed pair stress. A theorem quantifying only over envelope-compatible histories is refuted by TR-06; a theorem that enforces only a finite prefix is also refuted. Any proof using completed Weil positivity must show a source-specific transport into the selected stress, not identify the positive Green baseline with it. No theorem of Weil positivity ⇒ π normality is claimed.

The algebraic statements and hostile finite constructions are checked by exact Fraction arithmetic with an independent direct P/Q recurrence; the ordinary PNT and finite-character orthogonality are the only analytic inputs to TR-GREEN. The infinite mutant and asymptotic deductions are paper proofs, not conclusions from the finite checks. See [validation](VALIDATION.md).
