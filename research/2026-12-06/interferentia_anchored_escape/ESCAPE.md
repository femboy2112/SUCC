# AE-01–04 — Observer-anchored escape, common law, and invariant signed defect

Parent #723 at 5c35462d2e7815661a0e7f6235ce5213dbbbd253. Authorial direction: construct a counterexample form anchored to an observer so that its compensating structure can move beyond every fixed observation, and investigate the reversed/rotated continuum history. The new theorem is an obstruction to a proposed proof shortcut; it does not prove that the literal pi source is nonnormal or that a nonnormality proof witness exists.

## AE-01. Exact finite BBP decomposition, with a common limit

Retain LD-04/05's literal zero-seeded four-pole recurrence U and fixed d=16, shell I_B={B<=n<2B:n=0 mod4}. Use the same nested fixed bank of distinct primes p_i=1 mod4, genuine address Q_i=p_i^floor(log_(p_i)(8B)), coefficient w_i=4 or -1, and birth t_i=ceil(Q_i/8). At each sufficiently large B for a fixed rank m, define unwrapped return atoms

    a_(B,i)(n) = w_i(16^d-1)16^(n-t_i)/Q_i,
    X_(B,i)=frac(a_(B,i)),
    V_B=frac(U_(n+d)-U_n),
    Y_(B,m)=frac(V_B-sum_(i<=m) X_(B,i)).

Every selected address is literally in the source and has entered by B. LD-05 gives unconditioned joint Haar convergence of every fixed finite bank, by averaging its stronger fiber-wise estimates. The full law of V_B is not assumed uniform.

Embed the finite lists into T^N x T (for definiteness put X_i=0 when p_i>8B; this does not affect any eventually fixed finite bank). These spaces are compact metrizable. Every sequence of shells going to infinity has a further subsequence whose empirical joint law converges weakly to a single law mu. Its X marginal is product Haar by uniqueness of all finite-dimensional marginals. There is no independence assumption between the complete X record and V. If pi is nonnormal, start with the fixed-h nonzero Weyl witnessing subsequence of LD-06, and choose the joint subsequence so that E_mu e(h V)=z_* !=0. The circle-character observable is continuous, so this equality is preserved.

Moreover mu is invariant under simultaneous multiplication by b=16^4. On I_B, each unwrapped atom advances exactly by b at the next sampled clock, and the completed return R_n=frac((16^d-1)16^n pi/16) does so too. Raw V_B and R_n have uniform circular distance O(B^-3), inherited from the positive source kernel. Testing against any continuous finite-coordinate function, the mean of the shifted sample differs by O(1/N_B) from the unshifted mean, plus a vanishing tail correction from V. Then pass to mu and use density of continuous cylinder functions. The same argument applies to the solenoid history lift in HISTORY.md. This is stationarity of a subsequential distribution, not a claim that the actual finite sequence is random.

## AE-02. Orthogonal escape theorem

More generally let G be a compact abelian group with Haar measure H_G, and let a law mu on G^N x G have X marginal H_G^N and arbitrary (possibly dependent) last coordinate V. Write group operation additively. For m>=0 set Y_m=V-sum_(i=1)^m X_i. Fix any nontrivial character chi of G. Define Z_m=chi(Y_m). For l>m,

    Z_l conj(Z_m) = prod_(m<i<=l) conj(chi(X_i)).

The integral is zero because the product-Haar marginal integrates each nontrivial coordinate character to zero. The norms are exactly 1. Hence {Z_m:m>=0} is an orthonormal sequence in the fixed full-record L2(mu), regardless of the V law.

For ANY fixed A in L2(mu) (may depend on ALL X_i and V), Bessel applied to the conjugate orthonormal family gives

    sum_(m>=0) |E_mu[A chi(Y_m)]|^2 <= ||A||_2^2.       (AE-1)

In particular every fixed such correlation tends to zero. For any fixed finite test bank A_1,...,A_J and tolerance epsilon>0, the number of ranks with at least one correlation >epsilon is at most epsilon^-2 sum_j ||A_j||_2^2 (integer rounding harmless). For compact metrizable G=T or the dyadic solenoid, all continuous functions on G are uniformly approximable by finite character sums. Hence the joint law of (X,V,Y_m) converges weakly to mu x H_G, by density of products of continuous functions on the compact product. This statement extends to bounded measurable fixed tests A(X,V) times continuous functions of the residual by the same character argument.

But exact recomposition gives, for the MOVING observation F_m=prod_(i<=m) chi(X_i),

    E_mu[F_m Z_m]=E_mu chi(V),   ||Z_m||_2=1.          (AE-2)

The joint deterministic coupling at every finite m has not disappeared. If E chi(V) !=0 it has become invisible to every fixed correlation test while its matched signed effect is constant. This is weak convergence, not convergence of the exact joint coupling in TV or L2. In the continuous Haar case the deterministic graph (X,V,Y_m) has probability one under its actual joint law and probability zero under mu x H_G; their TV distance is exactly one. Thus a fixed limiting independent report does not describe the full law at any finite rank. No actual physical loss or transfinite computation is asserted. For finite cyclic grids a locked V=0 gives exact independence of Y_m from every proper prefix X_1,...,X_r, r<m; a moving matched sum still reveals the lock. The general theorem is stronger in its weak-test scope.

## AE-03. Finite-shell, horizon-adaptive version

This version works directly on the actual source without requiring a common limiting law. For fixed max rank M, let Z_(B,m)=e(h Y_(B,m)) for 0<=m<=M. For m!=l the inner product is the empirical mean of the nontrivial character of the intervening literal atoms. LD-05 implies the maximum of these finitely many absolute off-diagonal means, delta_(B,M), tends to zero as B->infinity with M fixed. The Gram matrix has diagonal 1 and operator norm <=1+M delta_(B,M), by bounding the off-diagonal quadratic form with Cauchy–Schwarz. Therefore for any test A_B on the same empirical sample, even B-dependent,

    sum_(m=0)^M |E_B[A_B Z_(B,m)]|^2
        <= (1+M delta_(B,M)) E_B |A_B|^2.              (AE-3)

The bound is uniform over A_B. It is a frame/Gram version of Bessel, not a randomness assumption. For J fixed tests of L2 norm <=1, the number of ranks having any absolute correlation >epsilon is at most J(1+M delta)/epsilon^2. Restricting to the last half of the ranks only reduces the count. Thus for a bank of a fixed number of horizon-dependent tests, most ranks become invisible in the iterated limit M->infinity AFTER B->infinity. Equivalently one can choose a nondecreasing integer M(B)->infinity sufficiently slowly that M(B)delta_(B,M(B))<=1 (and all addresses distinct/active); for each fixed M the required threshold exists by LD-05, and choose thresholds increasing. No effective uniform rank rate is claimed. Among ranks in [ceil(M(B)/2),M(B)] some rank has all J absolute correlations <=sqrt(2J/number_of_ranks), by the sum-of-squares bound. This gives actual cofinal escape for such a finite observer bank. The tests may depend on B and on the actual record, but must be the SAME bank across the candidate ranks. A bank that moves each test with the candidate rank, such as the exact witness F_m, is outside that conclusion.

## AE-04. Quantifiers and hostile anchored forms

At the level of the common limiting description, one can take mu=H_G^N x delta_0: V=0, independent Haar strands, Y_m=-sum X_i. For G=T or the dyadic solenoid, this law obeys the joint radix invariance, every strand-mixing statement and all exact recomposition laws. For every fixed test AE-1 holds and the matched witness AE-2 is one. More generally use H_G^N x nu with any radix-invariant output law nu; all these structural statements survive. These are hostile joint-law models, NOT alternate executions of the authenticated BBP recurrence. The actual mu is selected by the source and has not been shown to equal any such model.

One may also anchor at a finite digit-report boundary: given any length-L future prefix and any fixed previous digit archive, retain both and append an eventually sparse nonperiodic future tail (e.g. digit 1 at square positions and zero elsewhere). The resulting completed number is irrational nonnormal, with Weyl averages approaching 1, and it matches the fixed prefix exactly. Alternatively append a normal concatenation tail to obtain a normal endpoint. Taking the prefix from pi yields both families converging in the circle topology to pi/16 as L grows, with the same finite report. This is the cylinder-density obstruction, not a construction preserving the exact four-pole law and literal zero seed. At that full source contract the admissible orbit is a singleton. The earlier #706/#716 and #714 matched-source countermodels preserve much more specified finite or aggregate source data but explicitly relax full forcing.

Quantifier warning: (forall finite observer, exists still-compatible bad model) does not imply existence of a single bad model satisfying every report, nor does (for each fixed test, the defect escapes) refute nonnormality. In fact AE-2 can carry a nonzero persistent witness exactly. The necessary new arithmetic theorem must control that moving signed test on the ACTUAL BBP source. Mere indistinguishability at all fixed ranks is not the missing implication.

Status: AE-01–04 scoped paper deductions using LD-05, compactness, elementary product orthogonality, Gram/Bessel and classical cylinder facts. No selected normality proof. Next discriminating target: a source-specific bound for the transported projection in TRANSPORT.md, or directly for the conserved signed real character. Do not confuse rank escape with elapsed causal time.

