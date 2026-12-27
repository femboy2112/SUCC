# PRINCIPIA ATTENTIONIS CAUSALIS
## Native chronological attention, signed response, and the endogenous resonance obstruction

Research-only child of DISSIPATIONIS GAMMAE [#1058](https://github.com/femboy2112/SUCC/pull/1058) at d534ea4fdf29c4af5fabc46535804853d954f88e, with GAMMAE COMPUTATIONALIS [#1057](https://github.com/femboy2112/SUCC/pull/1057) at ef86a16cd33af2ef38854164ae42fe9308bcd4ed. The source is the actual four signed BBP lanes (4,-2,-1,-1), raw zero seed, upper reference, rational deck and common chronological history. For the asymptotic transverse theorem we invoke FO-02 as stated at [#1050](https://github.com/femboy2112/SUCC/pull/1050), exact head 751d9c7f4edb4da75146e6ac6d6ffba8e7393c44; see SOURCE_BLOBS. No arbitrary replacement of radix by Euler's e, independent draw of prime histories, learned weights presented as facts, or physical entropy inference.

**Steelman.** A causal attention row measures one marked historical carrier from a new origin. Both the measurement and its support change as the chronological observer advances. A normalized positive routing law can therefore have a signed derivative, and the native Gamma age law can be deformed by source-derived relevance. Does that deformation preserve Gamma transport, and does the signed response inherit genuine arithmetic cancellation? We pay the boundary debt first, then show an exact new obstruction: **even bounded positive attention constructed from the original primitive Green observable can manufacture a nonzero response from a genuinely scattering native age sector.** This is a source-derived resonance, not evidence of the absolute BBP harmonic.

### ACa-01 — Native age kernel, chronological aperture and cemetery

Set b=16. For any declared stride Q>=1 use q=b^(-Q) and the GC-02 normalized law

    k_s^q(a)=(1-q)^s (s)_a q^a/a!,    a>=0, s>0.

At s=0 use delta_0. It is the unique weakly continuous probability convolution semigroup anchored at its geometric order 1 (GC-02). It is a kernel on computational age, not a random source. The parent GC-01 uses q on the reciprocal future shift and b on the unnormalized forward shift; here we orient age toward accessible past labels by the chosen observable chart R_- with real contraction parameter q. This is a new observation kernel, NOT an identification of the actual forward recurrence with a real Markov update. At stride Q, physical residue folds remain GC-03's full set of Q rails and signed factor; choosing a single address cell does not replace all histories.

On a window J,...,J+t, label known indices j=0,...,t; include a distinguished label * for unavailable age a>t. Its mass is tau_t=1-sum_(a=0)^t k_s(a). At J>0 it includes ages before the window as well as those prior to zero. * is a boundary ledger, not a fictitious BBP event. Keep J and the full native source journal (GC-01).

Take any finite real scores l_(t,j) computed from available marks, and a boundary score l_(t,*) (default 0, declared). Define

    mu_t(j)=k_s(t-j), mu_t(*)=tau_t,
    m_t(j)=mu_t(j) exp(l_(t,j)),
    Z_t=sum_j m_t(j),
    A_t(j)=m_t(j)/Z_t.

Scores can depend on the declared current source and all accessible marks, but not an unobserved future. This is exactly softmax of log prior plus content score on positive support; do not evaluate log 0 at s=0. At s>0 every finite source label and boundary label has positive weight. A conventional mask conditioned on known labels is A_t(j)/(1-A_t(*)); report A_t(*) and Z_t if using this representation. Otherwise one has changed the operator and lost a boundary coordinate. For any bounded observable |f|<=C, omitted contribution has modulus <=C A_t(*), and conditional renormalization can differ from the completed report by <=2C A_t(*). Unbounded omitted values require an actual moment envelope, not just a probability bound. There is no analytic source value assigned to *.

**Native finite score.** Adopt IA's primitive angular Green kernel (same as DGm-04 Green truncation):

    B2(x)={x}²-{x}+1/6,
    kappa_b(x)=B2(x)-b^(-2) B2(bx)
               =sum_(h != 0, b not dividing h) e(hx)/(2 pi² h²).

The Fourier series follows by the ordinary Bernoulli Fourier expansion (two integrations by parts); subtraction cancels exactly b-divisible frequencies. The carrier is angular turns, not temporal age. Since |B2|<=1/6, |kappa_b|<=C_b=(1+b^(-2))/6<1 and kappa_b is Lipschitz with constant 1+1/b on the circle (piecewise derivative, continuous across integers). Choose positive content tilt exp(l_(t,j))=1+kappa_b(x_t-x_j) for exact rational lifted upper reference x=V of GC-01, or on an actual IA cell x=reference. Both are authenticated finite reports with distinct types. The phase difference is only the *score*: the complete four-lane signed raw journal, reference anchors, winding, prime marks, interval and uncomputed tail are not replaced by it. The choice of coefficient 1 is a declared model, not a uniquely forced score. Exact polynomial arithmetic gives positive rational weights; no learned or fitted Q/K matrices enter. An arbitrary finite score table factorizes as QK^T but that by itself does not confer small head dimension or training.

The unconditioned prior itself acts on a finite marked window as a lower triangular Markov matrix with absorbing cemetery. Its composition is P_s P_u=P_(s+u) since independent algebraic age increments add, and once an age leaves the available window subsequent nonnegative jumps cannot return. This is a statement about the kernel, not independent BBP histories or the GC common-history tensor. Discarding the cemetery and conditioning each row generally destroys the law; stationary_controls proves a 2-position rational counterexample. Therefore a mask is not a harmless coordinate choice.

### ACa-02 — Chronological derivative with an exact signed carry

Embed adjacent normalized rows in the SAME absolute label basis (*,0,...,t); new arrival has zero old mass. For t>=1 write p=A_(t-1), g=A_t(t), and r=A_t restricted to old labels divided by 1-g. For s>0, g<1 (positive old mass). Then

    A_t - iota p = (1-g)(iota r-iota p) + g(delta_t-iota p).    (ACa-2)

The first summand is old-history revaluation, the second is arrival. Both have total zero; proof expand A_t=(1-g)iota r+g delta_t. Both include the boundary slot; no silent normalization. For arbitrary marks f_t on same labels, subtract outputs by

    <A_t,f_t>-<iota p,f_(t-1)>
      = <A_t-iota p,f_t> + <iota p, f_t-f_(t-1)>.

Extend old payload at the appended zero-mass label arbitrarily. Thus response and payload revaluation are distinct terms, and no temporal gradient is equated with an intervention. For fixed payload and finite common support the signed rows telescope exactly, recovering the cumulative probability change. The total variation of either signed term is bounded by twice its mixing coefficient (l1 convention). This is a finite difference between observational origins, not the calculus derivative with respect to a learned score.

**Native source check.** GC-01 gives v_(j+1)=b v_j-g_j with g=sum of four native signed lanes, both endpoint inverses and complete finite rational order. Feed exact v into ACa-01 and retain the lane-resolved sensitivity below; known source prefix is untouched when future input is modified. At J=0 distinguish literal accrued U_0=0 from nonzero upper V_0. The receipt retains both.

### ACa-03 — Signed susceptibility: conditional Dirichlet form

For a fixed positive prior mu on finite marked support, p=mu exp(l)/Z. Differentiation with respect to a score direction h gives

    D_l p[h] = L_p h,    L_p=diag(p)-p p^T,
    (L_p h)_i=p_i(h_i-<p,h>).

L_p is positive semidefinite on REAL directions, symmetric, row and column sums zero. Pair form

    f^T L_p h = sum_(i<j) p_i p_j (f_i-f_j)(h_i-h_j)
              = E_p(fh)-E_p(f)E_p(h).                     (ACa-3)

Proof expand both sides and sum p=1. Positivity only for f=h real, kernel precisely constants when all p_i>0 (otherwise unseen coordinates become additional null modes). On the quotient by constants rank is support size minus one. The general cross-form is signed; complex bilinear form keeps both quadratures and has modulus bounded by sqrt(Var_p(f) Var_p(h)), with Var_p(f)=E|f-E f|². Equation (ACa-3) is the local row analogue of DGm-01's polarized edge formula; the latter instead uses a translation-invariant SYMMETRIC Gamma difference kernel on an entire temporal cell. Do not identify L_p with that operator or with the original angular Hamiltonian. L_p is a weighted complete-graph Laplacian with edge conductances p_i p_j, no physical stress claim.

The score Hessian of log Z is L_p, and the differential of any fixed observable mean is this paired response. When score and payload depend on a source perturbation both terms must be included:
d E_p f = E_p(df) + Cov_p(f,d l+d log mu), on positive support. For the shape at s>0,

    d_s log k_s(a)=log(1-q)+sum_(m=0)^(a-1) 1/(s+m).

At the cemetery, d_s log tau_t = -sum_(a<=t) d_s k_s(a)/tau_t, not the derivative of a guessed next age. Likewise for q, d_q log k_s(a)=a/q-s/(1-q). These formulas are finite, analytic, and depend on the declared prior. At s=0 use the proper one-sided kernel derivative instead. For finite exact arithmetic the positive linear tilt 1+epsilon h (all entries positive) yields the exact secant:

    p_epsilon-p = epsilon L_p h / (1+epsilon E_p h).

Proof substitute and rearrange. Signed lane directions h_l supplied by GC-01 therefore superpose at first order, while the finite tilt keeps the denominator and mixed response. Both formulas are checked exactly; a nonnegative probability is not a nonnegative cross-susceptibility.

**Common source.** Primary and complement phasors alpha, beta on the same actual IA cell share age and score. E_p(alpha beta)-E_p(alpha)E_p(beta)=alpha^T L_p beta. An independent resampling would drop precisely this generally complex signed term. This parallels GC-04 without asserting the attention deformation is a semigroup; retain both factored common-age product and the two marginal reports. If the cemetery payload is unknown, carry its bound; code uses zero observable there as an explicitly omitted contribution, not a complete phase. Phasor covariance checked on actual marked mixed cells through independent pair/mean outward interval evaluations. For a source-dependent score the derivative does not generally prove a historical token caused an output; test an actual intervention of the declared history/score/payload map.

### ACa-04 — Semigroup rigidity under stationary positive relevance

Let w(a)>0 independent of s, w(0)=1 (global scaling cancels), and assume finite normalizers Z_s=sum k_s(a)w(a) for all s>0. Define P_s(a)=k_s(a)w(a)/Z_s. If P_1*P_1=P_2, then necessarily

    w(a)=c^a, c=w(1)>0, qc<1.

Proof: compare age0 coefficients to get Z_2=Z_1². At age n cancel (1-q)^2 q^n, obtaining sum_(j=0)^n w(j)w(n-j)=(n+1)w(n). For n>=2 subtract j=0,n: (n-1)w(n)=sum_(j=1)^(n-1) w(j)w(n-j). Induction from w(0)=1, w(1)=c gives w(n)=c^n. Finite Z_1 then forces qc<1. Conversely such exponential tilt gives P_s=k_s^(qc), so the whole semigroup holds. If one insists on the authentic order-one q, then c=1. This is on unrestricted stationary age, not a theorem for arbitrary state-dependent space-time Doob kernels. A bounded nonconstant stationary tilt cannot satisfy the law if bounded below by a positive constant (exponential c≠1 violates one bound). Counterexample w(0)=w(1)=1,w(2)=2: second convolution coefficient relative to age0 is 5q² whereas P_2 gives 6q²; no normalization can repair both. Source-specific content dependence is richer, not licensed as a Gamma semigroup.

### ACa-05 — Recoverable observable vs nonrecoverable source marks

At fixed known row ledger A, the map y_t=sum_(j<=t)A_t(j)v_j (cemetery contribution kept separate) is lower triangular with strictly positive diagonal at s>0. Thus the finite scalar/vector carrier has recursive inverse

    v_t=[y_t-sum_(j<t) A_t(j)v_j]/A_t(t).

This is a conditional inverse, not invertibility of the nonlinear source-to-attention map. For any uniform 0<m<=w<=M including boundary, A_t(t)>=m k_s(0)/M, potentially exponentially tiny in s. The norm of the triangular inverse need not be controlled merely by positivity. If the unknown boundary payload enters the output without its own record the inverse can fail. Further p alone determines scores only modulo a constant; the score based on kappa_b of phase differences is also blind to independent integer shifts and a common rotation. Exact winding mutation is in the receipt. Source marks are not recovered by inferring them from a heatmap, and a common rotation is not claimed to be an admissible BBP source mutation. Genuine common rational endpoint shift with winding retained is DGm-06's stronger finite hostile model. Root authentication must be supplied separately. SUCC x FUCC ~ CUCC here means the realized image of one marked GC/IA history under these reports, not a free product and not an identification of attention with every historical operator.

### ACa-06 — Safe restricted attention transfer to the authentic birth-age sector

Use FO-02's common endpoint bank n in [X,2X), J_X=[a_X,a_X+M-1], M growing sublogarithmically, polynomial P fixed nonzero of degree <= prescribed order d. Put phi_a(n)=b^a P(E)T_(n-a), v_a=e(phi_a), using FO's actual BBP analytic tail T_N; E shifts birth-window index, not age. For each fixed nonzero integer h the same theorem applies to hP and gives off-diagonal Gram epsilon_X(h)->0. By DGm-05 take shifted Gamma weights K_a=k_s(a-a_X), with integer s rounded to center the age quotient in the bank, tail tau=O(1/M), and sum K_a²=O(M^-1/2). Define the unnormalized truncated Fourier report

    R_X(h)(n)=sum_(a in J_X) K_a e(h phi_a(n)).

Gram expansion gives ||R_X(h)||_(L² endpoint)<=sqrt(sum K²+epsilon_X(h)) for h !=0. R_X(0)=1-tau exactly. Arbitrarily bounded completion of omitted ages costs at most tau; do not renormalize them away. This explicitly retains the FO birth age/stride vs GC mixed-cell temporal coordinate distinction.

For a score multiplier A(n,a)>=m>0, <=M0, with restricted separable representation on the retained rectangle

    A(n,a)=sum_(r=1)^R f_r(n)g_r(a),
    L=sum_r ||f_r||_infty ||g_r||_infty,

the normalized attention response at h!=0 satisfies

    ||sum K A e(h phi) / Z(n)||_2
      <= [L sqrt(sum K² + epsilon_X(h)) + M0 tau]/m,

with any omitted payload of modulus <=1 and omitted score in [m,M0]. Proof: for each r use Gram estimate for signed/complex coefficients K_a g_r(a), triangle/Minkowski over r, multiply endpoint factors and bound denominator Z>=m. This handles endpoint-dependent normalization, common packet tests, and finite/rank-growing factorizations meeting the explicit decay condition. A uniform approximation error rho in A costs at most rho/m in numerator before denominator effect; if comparing denominators both positive, total normalized response error <=2rho/m. FO packet switching for the extended complementary report is still charged at O(M/log X) in probability, or sqrt of that scale in L2; no raw switch impulse bound inferred. Actual endpoint-independent absolute mode e(h G_n) survives *every* normalized age law when all completed age payloads have the same value. At fixed h this is FO-05, not an absolute Weyl estimate.

### ACa-07 — Native endogenous attention manufactures a primitive resonance

This is the new obstruction to treating attention weights as an innocuous adaptive Gamma history. On exactly the FO-02 bank of ACa-06, choose the bounded positive score multiplier

    w_lambda(n,a)=1+lambda kappa_b(phi_a(n)),
    |lambda| C_b < 1.

The phase is the actual transported birth-age report, not an independent phase or a trained fit. This is an elementary endogenous kernel gate (equivalently log w as the score), distinct from the pair-difference score of ACa-01. For fixed integer h, define T_X(h)(n) as normalized Gamma attention weighted mean of e(h phi_a(n)), including missing ages as ANY bounded completion with w in [1-|lambda|C_b,1+|lambda|C_b] and payload <=1. Then for each fixed h !=0:

    T_X(h) -> lambda * 1_(b does not divide h)/(2 pi² h²)
               in normalized endpoint L².                  (ACa-7)

In particular at h=1, lambda=1, the limiting response is +1/(2 pi²), NOT zero, although R_X(1)->0. For h multiplication divisible by b the response still vanishes. The direction is fixed by the actual signed Fourier coefficient of the primitive Green kernel; it is not asserted that a trained transformer learns it.

**Proof.** Write c_l=1/(2 pi² l²) for nonzero primitive l, zero otherwise, c_0=0. Absolute summability permits evaluating the numerator on the known bank as R_X(h)+lambda sum_l c_l R_X(h+l), and Z_X=R_X(0)+lambda sum_l c_l R_X(l). All fixed nonzero modes tend to zero in endpoint L² by FO-02 and the Gamma Gram bound, with ||R_X(k)||_2<=1 uniformly. First truncate the series to a finite frequency bank, apply convergence mode by mode; then charge its tail by |lambda| sum_|l|>H |c_l|. No exchange of limit with a growing unproved set of harmonics. Only l=-h survives in the numerator, because R_X(0)=1-tau->1. The denominator tends to 1 in endpoint L². Omitted numerator and denominator have norm <=(1+|lambda|C_b)tau. As Z_X>=1-|lambda|C_b, use ||N/Z-c||_2 <= (||N-c||_2+|c| ||Z-1||_2)/(1-|lambda|C_b). This proves the assertion for any such completion. In particular the true normalized kernel does not require an invented pre-origin phase.

At lambda=0 the derivative of the normalized complete mean is the susceptibility Cov_K(e(h phi),kappa_b(phi)). The same mode computation gives its L² limit c_h. For an arbitrary bounded continuation of the missing ages with a differentiable linear tilt of bounded direction (including a fixed zero score/payload) its derivative terms contribute O(tau). Alternatively use bounded finite secants and the explicit linear limiting response in (ACa-7). Thus this is a signed susceptibility from the native angular Hamiltonian kernel acting on the chronological Gamma history: primitive positive/negative harmonics of opposite frequency interact at a **common age**. It is not an independent average. Adaptive attention can undo the apparent transverse cancellation by rotating/co-weighting the complementary history into a zero-mode. The exact positive adaptive two-age control in the receipt refutes a source-free claim of adaptive invariance even under orthogonal marginal histories; ACa-07 proves the stronger actual-source result conditional only on the pinned FO-02 theorem, not numerical extrapolation.

A corrected transverse statistic for this declared tilt is T_X(h)-lambda c_h. Its decay follows from ACa-7. This counterterm removes the created selection bias; it does not remove the original absolute origin phase. If the response is multiplied by a common actual completed harmonic e(k G_n), the induced term is lambda c_h e(k G_n) plus an L²-small error. Its endpoint mean requires the unpaid absolute-origin cancellation. The construction therefore **amplifies/exposes a remaining mode, not proves its vanishing**. It is not enough to see high attention agreement, signed local susceptibility, or stable cross-prime rank-one response. Those may simply reveal the same common source resonance as DGm-02.

**Next lamp:** for a specified native score family transport the full score/phase Fourier cross-spectrum including the l=-h sector; require an origin-sensitive bound after removing the intrinsic score resonance, with both signed lane and winding controls. Prove a source-specific version of the restricted transfer bound for full coupled absolute port histories, not merely FO's transverse coordinates. Use fresh cofinal banks from the literal origin; compare to DGm-06's common rational origin shift with all monitored primary marks held and new wraps recomputed. No arbitrary adaptive score/cutoff can certify pi normality. Absolute selected Weyl bound, RH, Collatz, physical EHHS and the identification with a trained model remain OPEN.

### Carry ledger

Raw zero and upper-reference anchors; exact signed four-lane source; both GC reciprocal endpoints and nilpotent orders; rational lift and integer wraps (not absorbed into probability weights); true BBP source aperture and unresolved analytic tail; prime packet/labels and admissibility exclusions; mixed stride q versus single radix and strobe fold; chronological unavailable-age cemetery with its mass, normalizer and unknown payload; zero padding vs physical history; shape derivative of tail; signed revaluation and arrival terms; complete finite common-age cross-covariance with both quadratures; absolute vs transverse harmonics; selection-induced primitive counterterm; FO prime-switch uncertainty; finite-probe interval bounds and missing-pair/age budgets. Source journal is not overwritten by compressed probability or phase reports. Unknown-unknown carry is acknowledged as unresolved, not populated with a guessed value.

Replay: python research/2026-12-25/principia_attentionis_causalis/probe.py [--full]. See CLAIMS.md, VALIDATION.md, SOURCE_BLOBS.txt. Research-only; no merge or canonical status promotion.
