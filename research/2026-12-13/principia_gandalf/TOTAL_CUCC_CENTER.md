# PRINCIPIA GANDALF X — total-system CUCC center, mixed moments and quadratic adelic debt

2026-12-13. Additive continuation of [GA-45–49](OBJECTIVE_CUCC_LIMIT.md), parent observed 5153c1443f55f57ff3b7086d19cbfcc281020f0f, PR #921 open draft. Author: track the center of mass of the total system rather than first-order objects. Steelman: retain the actual source, both normalized state and signal, their joint distribution and higher moments, the entire terminal cycle's center and intrinsic spread, and the full arithmetic-place ledger. Do not equate a coordinate mean, graph null mode, or chosen observer measure with a physical center of mass. Read GA-45–49 and [CONVOLUTIONIS CN-02/03](../../2026-12-11/principia_convolutionis/README.md) on the pinned branch. No main/core/archive edits, no new physical identification or open-problem status promotion. Probability, covariance, characteristic functions, affine transport and the rational product formula are classical; their application to the marked quadratic Collatz cycle is the research contribution.

Notation: shortened Collatz C(y)=(3^b y+b)/2, b=y mod2, positive source x. At the actual depth m, y=x_m=C^m(x), b_j=x_j mod2, s_m=sum_(j<m)b_j, A_m=2^m, B_m=3^s_m, c_m=P_(w_m)(3). In particular A_m x_m=B_m x+c_m. The trivial cycle is {1,2}. All source weights, branch orientation and clock labels are retained. Empty word included with A=B=1 and c=0.

## GA-50 — full transported state/signal ledger and conserved mixed-moment contraction [PROVED LOCAL]

Define r_m=A_m/B_m, U_m=r_m x_m, V_m=c_m/B_m. Both normalized coordinates are nonnegative and U_m-V_m=x>0. On one actual step, the exact common increment is

    U_(m+1)-U_m=V_(m+1)-V_m
      = b_m A_m/(B_m 3^b_m).

Thus the orthogonal coordinates q_m=(U_m+V_m)/sqrt(2), p_m=(U_m-V_m)/sqrt(2) separate common translation from a constant differential coordinate p_m=x/sqrt(2). For any positive constant weights a,b summing to one, the barycenter a U_m+b V_m instead gains the common increment. It is not a conserved positive center of mass. In particular do not rename the invariant difference as a physical center. A genuine center-of-mass definition requires mass weights, common coordinates and an identified metric/dynamics. The exact algebra says which combination of these two rails conserves source identity. The common mode carries the growing signal; removing it discards the actual causal record.

On a fixed declared probability law of sources X, push the same law through the two marked rails without independent sampling or reweighting. Then E[X]=E[U]-E[V] and

    Var(X)=Var(U)+Var(V)-2 Cov(U,V).

These identities require the corresponding moments to exist (for second moments, E[X²]<infinity suffices at each fixed m because there are finitely many affine branch coefficients, all finite). On the vector (X,U,V), covariance has null direction (-1,1,-1) because the underlying linear constraint holds pointwise. With the joint characteristic function Phi_m(k,l)=E exp(i(k U_m+l V_m)), the exact anti-diagonal identity is

    Phi_m(k,-k)=E exp(i k X).

This is valid for any probability law, no moments required. Where finite higher moments exist, all orders satisfy E[X^j]=sum_(k=0..j) (-1)^k binomial(j,k) E[U^(j-k)V^k]. No factorization of mixed moments is allowed. Even the whole conserved source distribution is one directional restriction, not the full law of (U,V); recovering all other directions requires the actual retained history. For marked Hilbert vectors, read these diagonal observables against the same source Born weights. The marked isometry of GA-42 transports the entire reconstructed-source diagonal observable and its spectral measure, not just a chosen first moment.

Explicit shuffled-source control: equally weight x=2 and x=3 at m=1. The actual pairs (U,V) are (2,0),(10/3,1/3). Swapping V keeps both marginals and the reconstructed mean 5/2 exactly unchanged; the reconstruction variance changes from 1/4 to 25/36. The correct covariance term is 1/9 and the shuffled term -1/9. Thus first-order agreement is provably insufficient. A larger variance need not mean larger physical energy.

## GA-51 — the complete cycle's transported center and intrinsic width [PROVED LOCAL]

The shortened 1<->2 cycle has the unique invariant probability on that two-point orbit: equal weights on 1 and 2. Its counterfactual inverse transport along the actual source's marked word is xi_m(t)=r_m t-V_m for t in {1,2}, as in GA-49. This is a reference two-point distribution, not a claim both candidates are realized positive seeds. Its real centroid and internal variance are

    a_m=(xi_m(1)+xi_m(2))/2 = (3/2)r_m-V_m,
    sigma_m²=r_m²/4.

A naive center-agreement or width-collapse criterion is false even on the known cycle. For x=1 and m=2n, y=1, r_m=(4/3)^n, xi_m(1)=1, xi_m(2)=1+r_m. Therefore a_m=1+r_m/2 diverges, as does sigma_m². Even the mean squared discrepancy to both candidates is r_m²/2, not zero. This is legitimate internal reference spread under the changing inverse frame, not nontermination or lost identity.

The quadratic, phase-symmetric cycle discriminator is

    D_m=(x-a_m)^2-sigma_m²
       =(x-xi_m(1))(x-xi_m(2))
       =r_m² (y-1)(y-2).

It subtracts the intrinsic cycle variance, rather than mistaking one phase or the center itself for the whole target. This particular expression is nonnegative on positive INTEGER states (not arbitrary real states between the target points); zero iff y in {1,2}. It does not assume a physical energy. On y>=3,

    D_m=U_m²(1-1/y)(1-2/y) >= (2/9)x²

because U_m>=x, both factors increase for y>=3, and their product at y=3 is 2/9. In particular the lower bound is about the entire two-root quadratic; the cycle's internal spread has already been paid. If arbitrary phase weights replaced the equal weights, a different centroid/inertia normalization would be needed; the factored polynomial is independent of such weights. Equal weights here are justified only by the target's actual two-cycle dynamics, not by a universal uniform source law.

## GA-52 — exact quadratic causal work ledger [PROVED LOCAL]

For the same actual source write D_m=r²(y-1)(y-2), r=A/B at the current marked depth. For an even step, y'=y/2, r'=2r, so D_(m+1)=r²(y-2)(y-4). For an odd step, y'=(3y+1)/2, r'=2r/3, so D_(m+1)=r²(y-1)(y-1/3). Subtraction gives the signed identity

    D_(m+1)-D_m
      = r_m² [ (5/3)b_m(x_m-1)-3(1-b_m)(x_m-2) ].

It is nonnegative on odd steps and nonpositive on even steps, and vanishes at either appropriate trivial-cycle step. Summation gives the exact total quadratic work ledger relative to D_0=(x-1)(x-2). This is an algebraic signed flux, not physical work, an intrinsic mass assignment, or a monotone Lyapunov function. The scale r_m² and state factor are essential. Counting odd and even steps without these weights does not bound the ledger.

## GA-53 — strengthened second-order real, binary, ternary and full-place debt [PROVED LOCAL]

For every noncycle prefix y>=3 put k=(y-1)(y-2)>0. Then D_m=2^(2m) k/3^(2s_m). The normalized p-adic absolute value is |a|_p=p^(-v_p(a)). Consecutive integers imply k even, hence

    |D_m|_2=2^(-2m-v_2(k)) <=2^(-2m-1).

If the orbit has reached the cycle, D_m=0, so the same upper bound remains true with the usual absolute value at zero. Thus D_m->0 in Q_2 for EVERY positive source, even a hypothetical counterexample. In the real place the noncycle lower bound from GA-51 is >=2x²/9.

The reduced denominator of D_m is exactly

    d_m=3^max(0,2s_m-v_3(k)).

At most one of the consecutive factors y-1,y-2 is divisible by 3. Therefore 3^v_3(k)<=y-1 (also when v_3(k)=0). The elementary bound x_m+1<=(3/2)^s_m(x+1) follows at each step from equality in x+1 on odd steps and its decrease on even steps. Combining gives the strict inequality

    d_m >= 3^(2s_m)/3^v_3(k) >= 3^(2s_m)/(y-1)
         > 6^s_m/(x+1).

For every hypothetical nonterminating positive source s_m tends to infinity (infinitely many odd steps, by positivity under halving). Thus the ternary debt of the joint quadratic diverges while binary resolution improves and the real gap persists. In particular bounded d_m on an unbounded depth subsequence is equivalent to hitting the cycle, taking d_m=1 for D_m=0. This is a stronger growth rate in the chosen quadratic normalization than the earlier individual lower bound 2^s_m/(x+1); it is not a proof of a new absolute convergence rate. Taking powers changes denominator growth, so compare like normalizations.

For each nonzero D_m the exact rational product formula is

    |D_m|_infty product_(p prime) |D_m|_p=1.

This follows by factoring numerator and denominator, with only finitely many nonunit factors for each rational. Restricting to the real, binary and ternary places yields

    |D_m|_infty |D_m|_2 |D_m|_3
       = k/[2^v_2(k) 3^v_3(k)].

The right side is the positive prime-to-6 part of k; all other prime factors carry the missing contribution. The m-dependent product formula is a conserved LOGARITHMIC SUM of place norms of the SAME nonzero rational, not a sum of coordinates of incompatible local fields. At D_m=0 the multiplicative nonzero formula is undefined as a normalized log ledger; record exact cycle capture separately. One must not take independent placewise minima over different target phases or swap marks, multiply marginal expectations, or silently remove other primes. No theorem forces the logarithmic contribution to any one place to remain bounded. The product formula alone cannot close Collatz.

## GA-54 — bounded total-defect observable and the actual objective limit [PROVED LOCAL equivalence; decay OPEN]

Normalize by the transported full state U_m² rather than the signal alone:

    q_m(x)=D_m/U_m²=(1-1/x_m)(1-2/x_m).

For actual positive integer states, q_m=0 at the cycle, and 2/9<=q_m<1 away from it. The scalar is bounded even when the pulled-back centroid, width and signed work grow. Along a nonperiodic nonterminating orbit x_m->infinity, q_m->1 (if a hypothetical nontrivial periodic orbit exists it may oscillate). Define T_m on counting H as the diagonal projection onto sources not yet in the trivial cycle at depth m. It decreases to T_infty, the nonbasin projection. The diagonal bounded operator Q_m=diag(q_m(x)) satisfies

    (2/9) T_m <= Q_m <= T_m.

Hence Q_m->0 strongly iff T_infty=0, iff Collatz. For every declared probability law mu on X with full support,

    (2/9) mu(tau>m) <= E_mu q_m <= mu(tau>m),

where tau is the first hit time of {1,2}, infinite when absent. By monotone convergence of survival indicators, E_mu q_m->0 iff universal Collatz for full support (for a restricted law only almost-sure termination in that law). This is a single bounded ensemble observable with an explicit gap; it is not a bound proving its decay. Full support of mu is load-bearing. The true unnormalized E_mu D_m also satisfies the stronger lower bound (2/9)E_mu[X² 1_(tau>m)] where its moment exists, but do not claim the converse convergence without a separate uniform-integrability/dominating bound on the unnormalized transported defect. The arbitrary reference measure does not select a random parity law for an individual fixed source.

## GA-55 — genuine global barycenter requires a finite-moment measure and a transport law [PROVED LOCAL]

The convenient weight omega(x)=1/[x(x+1)] in GA-47 has total mass one, but E_omega X=sum_x 1/(x+1)=infinity, hence no finite real barycenter or second moment of the integer position. It is suitable for the zero-mode criterion, not for a global center-of-mass calculation. For a declared alternative choose mu_p(x)=x^-p / sum_(n>=1)n^-p with p>3; it has finite first and second moments and full support. The weighted pullback K f(x)=f(C(x)) remains bounded, since each endpoint has at most two predecessors and x>=y/3 on each admitted edge, so mu_p(x)/mu_p(y)<=3^p and ||K||²<=2*3^p. The weighted Hamiltonian L=(I-K)^*(I-K) retains its component-constant kernel and exact graph connectivity equivalence independently of these particular weights.

Crucial distinction: conserving total mass under an auxiliary graph heat evolution does not automatically conserve its barycenter in the native integer coordinate. With N(x)=x in L²(mu_p), L1=0 but <N,LN>=sum_x mu_p(x)(x-C(x))²>0, so LN!=0. For a density f_t=exp(-tL) f_0, d/dt <1,f_t>=0, while d/dt <N,f_t>=-<LN,f_t> in the real pairing and is not identically zero for all initial densities. Thus graph diffusion is not a justified physical center-of-mass conservation law.

Nor can one choose a stationary full-support probability of the actual deterministic forward Collatz map to avoid this issue. Invariance would give mu({1,2})=mu(C^-1({1,2}))=mu({1,2,4}), hence mu(4)=0. More generally for a nonperiodic state x, its exact-depth preimage sets are pairwise disjoint (an intersection would imply a return of x to itself), so invariance of their probabilities forces mu(x)=0. Stationary probabilities of a countable deterministic map are supported on finite cycles; this is not a proof there are no additional cycles. The suitable mass model here is instead to transport a declared initial full-support law on the actual marked history, with its common source/signal correlations, or to work pointwise without a probability claim. No canonical physical mass over R,Q_2,Q_3 is introduced.

## Verification and limitations

[verify_total_cucc_center.js](verify_total_cucc_center.js) executed in the JavaScript tool runtime with exact reduced BigInt fractions, then committed as a Node script at 54dea14b775a4113c8c4e31de99426196c18317f. It compares the affine c/B signal with the independently accumulated odd-step increments, reconstructs the cycle center and variance and computes the quadratic both by their subtraction and by the product of discrepancies, checks the exact valuation and denominator formula, normalized gap and partial product formula. Actual x=1..256,m=0..64: 16,640 seed/prefix cases; 8,253 odd and 8,131 even transitions; 7,219 noncycle and 9,421 cycle states; 7,219 nonzero three-place product/debt checks; 33 explicit even-tick cycle-center drift controls on seed 1. For two source weightings on x=1..64 at depths 0,1,2,4,8,16,32,64 (16 ensembles), checked exact mean/covariance, positive semidefinite covariance determinant and 64 mixed moment contractions of orders 1..4. Shuffled mean/variance control verified exactly. 1,333 predecessor weight-ratio cases up to endpoint 1000 checked for p=4. Exact preimage set of the cycle checked; general bound and invariance argument proved above.

[verify_cucc_quadratic_work.js](verify_cucc_quadratic_work.js) separately executed with exact BigInt fractions and committed at 5c286e35c99df835ba6bbd0a829e7f815571df89. For the same 256 seeds and 64 steps it independently constructs quadratic D from A,B,y alone, checks both signed work formulas and telescoped ledger, bounded normalized gap and absorbing cycle support. 16,384 steps, of which 8,253 odd, 8,131 even and 9,212 already in the cycle. Same sample provenance, not blind holdouts or independent proof of the infinite conclusions. These are finite calibration receipts only; full repository checkout, provenance/unittest/foundations/ordinal checks and hosted CI not run.

GA-50–55 PROVED LOCAL / DISCLOSED within the stated marked source, target law, Hilbert-space and rational arithmetic domains. Neither a native physical mass nor canonical positive global center-of-mass conservation is established. The quadratic defect and all-place ledger sharpen the observer diagnostic; universal strong decay / Collatz and any BBP transfer remain OPEN. Next discriminator: derive an actual marked bound on the weighted odd-step quadratic injection relative to even-step repayment for a putative noncycle source, or on the joint denominator/height ledger contradicting unbounded ternary debt. Preserve the real state and other prime factors. A bound only on the center, separate marginals, binary convergence, or graph heat mass is insufficient; the shuffled-rail and known-cycle drifting-centroid controls must distinguish those cases. No main merge.
