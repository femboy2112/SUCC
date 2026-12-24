# PRINCIPIA ELLIPTICA SPECTRALIS II — signed shear, two-scale spectral aperture and the angular counterfeit

2026-12-19 · Continuation of [the elliptic solenoid packet](ELLIPTIC_SOLENOID.md) and exact predecessor [#309](https://github.com/femboy2112/SUCC/blob/8e9d8a4d7d42bb0931f899ac221f27fccf090b36/research/2026-10-26/FOUR_POLE_ATOMIC_SUBSTRATE.md). Main XXXI 58fc90ef; independent draft #976. Main XXXII consolidation #975 untouched. The original negative-sign recurrence in the initial #976 draft was incorrect; corrected in-place on the draft via a new commit, with both canonical orbit implementations checked, never rewriting the previous commit (see §8 erratum of ELLIPTIC_SOLENOID.md).

**Verdict:** the actual source has a strictly rotating two-lane forcing vector for EVERY pair of distinct times, a sharp adjacent signed-area law, a positive but increasingly anisotropic dyadic history Gram, and two distinct moving-character apertures. These are exact source-relative results. However a family of rational polynomial sources has precisely the same pointwise angular field, same sign, endpoint orders, limiting Gram and signed shear, arbitrarily small uniform relative error, and is provably nonnormal at depth-dependent frequencies. An affine solenoid shift is unitarily mixing under Haar yet cannot establish decay for the selected point. The source-based geometry has exposed the missing spectral information, not proved normality.

## 1. Source and sign convention (SS-00)

Use the fixed authentic denominator atoms A=2−x², B=x²−2x+2 and H=1/(AB), 0≤x≤1. The original coefficient compiler, not an inserted dynamical sequence, has

    R_C=−x/(4A),       R_D=(2−x)/(4B).
    S=R_C+R_D=(1−x)H,
    D=R_D−R_C=g(x)H,     g(x)=1−x²+x³/2.

Here D in this paper denotes the scalar DIFFERENCE kernel, not the second atom matrix. S and D are the two declared common/contrast axes. For J=C, atom D, S, or contrast D, use moments T_J(n)=∫₀¹ x^(8n) R_J(x) dx and forcing r_J(n)=16 T_J(n−1)−T_J(n) (n≥1). The last equality follows from the original block-return coefficient series. In particular the source weights for r_S,r_D are x^(8(n−1))(16−x^8) times S,D. Use subscripts + and − below to avoid ambiguity: T_+=T_C+T_atomD and T_−=T_atomD−T_C, r similarly. No random ensemble has been placed on the selected orbit.

The canonical zero-seed recurrence is U_(n+1)=16U_n+r(n+1), not minus. In the repaired decomposition let Z_n=U_C(n)+i U_atomD(n); Z_(n+1)=16Z_n+R_(n+1) with R_n=r_C(n)+i r_atomD(n). Write L_n=T_C(n)+i T_atomD(n); then L_(n+1)=16L_n−R_(n+1) and Z_n=16^n L_0−L_n. The first sum projection is exact U_n=Re((1−i)Z_n). The independent canonical modules bbp_natural_carrier.orbit_state and succ_internal_matrix_walk.original_state verify the repaired code at each of 64 indices. The sign mutation fails at n=1. Earlier receipt only self-compared a negative orbit; that part is RETIRED. The old Git version is preserved. No change to any older SUCC source or module.

## 2. An all-time signed orientation theorem (SS-01)

Define rho=S/D=(1−x)/g(x). On [0,1], g≥1/2, 1≤A,B≤2, and

    rho'(x)=−[(1−x)^2+x²(3/2−x)]/g(x)^2 <0.

For every integers m>n≥0 consider the probability measure proportional to x^(8n) D(x) dx. Multiplication by x^(8(m−n)) strictly tilts toward larger x; hence E[rho] strictly decreases. Explicitly

    Cov(f(X),h(X))=(1/2) E[(f(X)−f(Y))(h(X)−h(Y))],

with independent copies X,Y; f=rho strictly decreasing and h=x^(8(m−n)) strictly increasing yield a strictly negative integral (positive density on (0,1)). Thus

    T_+(n) T_−(m) − T_−(n) T_+(m)>0.

The very same proof with density x^(8(n−1))(16−x^8)D proves, for every m>n≥1,

    r_+(n) r_−(m) − r_−(n) r_+(m)>0.

The signed original lane determinant is half the right-hand contrast determinant, by the invertible coordinates (C,D_atom)=((+−−)/2,(++−)/2). In particular NO two distinct actual forcing vectors are collinear, strengthening ES-09's n=1,2 witness to every pair. This is a source-weighted moment calculation, not positivity assumed from a geometry. The same statement holds for tail vectors with their own measure. It is not a proof that actual integer seam carries visit all fibers. A rank-one replacement with constant rho fails the inequality identically.

## 3. The asymptotic source shear is sharp (SS-02)

For a continuous positive endpoint weight w with w(1)>0, the distribution proportional to x^m w(x) dx obeys E[(1−x)^j]~j!/m^j for each fixed nonnegative integer j. To see this, the beta integral is j!/[(m+1)...(m+j+1)], the measure off any endpoint neighborhood is exponentially small compared to this power, and on that neighborhood w(x) approaches w(1). Normalizing by the j=0 expression proves the claim. Apply it to w=D or w=(16−x^8)D using m=8n or 8(n−1). Taylor polynomials of degree one with bounded second derivatives give rho(x)=2(1−x)+O((1−x)^2), x^8=1−8(1−x)+O((1−x)^2). The covariance of these two functions is −16 Var(1−x)+O(m^−3) (use moment bounds through degree four). Var(1−x)~1/m². Therefore the adjacent ratio drop in either source family is

    T_+(n)/T_−(n)−T_+(n+1)/T_−(n+1) ~ 1/(4 n²),
    r_+(n)/r_−(n)−r_+(n+1)/r_−(n+1) ~ 1/(4 n²).

The identity is −Cov(rho,x^8)/E[x^8] and E[x^8]→1; no differencing of uncontrolled asymptotic error. The individual endpoint moment limits are

    n² T_+(n) → 1/64,       n T_−(n) → 1/16,
    n² r_+(n) → 15/64,      n r_−(n) → 15/16.

Consequently the actual original-lane adjacent determinants satisfy

    n⁴ det(L_tail(n), L_tail(n+1)) → 1/2048,
    n⁴ det(L_force(n),L_force(n+1)) → 225/2048,

where L_tail and L_force are the two real lane vectors before complex encoding. Signs follow §2. This quantifies a persistent signed shear at every scale, despite all raw source increments shrinking. It is not a claim that unweighted cumulative signed area diverges; these n^−4 local areas are summable.

## 4. Dyadic history Gram: one direction almost shadows the other (SS-03)

For n∈[N,2N) write v_n=(T_+(n),T_−(n)) and G_N=(1/N)Σ v_n v_n^T. Define the same matrix for forcing. This is a **declared Euclidean history Gram**, not the source-authenticated historical action of CUCC. Strict orientation implies positive definiteness for N≥2. If a=1/64, b=1/16 (tail), or a=15/64, b=15/16 (forcing), then

    diag(N²,N) G_N diag(N²,N) →
      [[7a²/24, 3ab/8],
       [3ab/8,  b²/2]].

This follows from uniform endpoint asymptotics on [N,2N) and Riemann sums of t^−4,t^−3,t^−2. Determinant limit after multiplying by N⁶ is a²b²/192. The normalized squared correlation tends to 27/28, while the Schur residual in the selected lane, multiplied by N⁴, tends to a²/96. Thus the normalized fraction of selected squared amplitude not explained by the contrast is 1/28. Eigenvalues are asymptotic to b²/(2N²) and a²/(96N⁴), and condition number~768 N². These values are independent of the common factor 15 and are NOT probabilities of a theorem being true. One can have positive rank at every scale and nevertheless progressively ill-conditioned source directions. In particular the forcing Gram has no scale-uniform coercivity on the selected channel in raw coordinates.

## 5. Growing-frequency source aperture (SS-04)

For m=8n, H≤1, |H'|≤4, H(1)=1, g(1)=1/2, 0<g≤1 and |g'|≤2 on [0,1]. This proves |(gH)'|≤6. Direct beta integration gives

    0 ≤ 1/((m+1)(m+2)) − T_+(n)
        ≤ 8/((m+1)(m+2)(m+3)),
    |T_−(n)−1/(2(m+1))| ≤ 6/((m+1)(m+2)),
    0<T_−(n)≤1/(m+1).

For a real linear phase (a U_C+b U_atomD), put p=(a+b)/2 and q=(b−a)/2. For torus characters a,b are integers; dyadic rational values also occur at finite solenoid depths. The source phase error relative to the pure lifted clock (16^n L_0) is EXACTLY

    e(−p T_+(n)−q T_−(n)),  e(t)=exp(2 pi i t).

Thus on [N,2N), the pointwise discrepancy between the two unit characters is bounded by

    min(2, 2 pi [ |p|/((8N+1)(8N+2)) + |q|/(8N+1) ]).

In particular expanding widths |p|=o(N²), |q|=o(N) retain vanishing uniform error. The selected sum axis enjoys an entire extra order of visible frequency. For full prefixes [1,N], split at floor(epsilon N). Early errors are at most 2 epsilon+O(1/N); late errors obey the displayed bound with N replaced by epsilon N. First N→infinity and then epsilon→0 proves the same sufficient growing-width budget for average error. More explicit single-channel estimates follow from Σ min(2,A/n²)=O(sqrt(A)) for A≥1, and Σ_{n≤N} min(2,B/n)=O(B(1+log(N/B))) for 1≤B≤N, by splitting at sqrt(A) or B and integral comparison. These are transport, not absolute estimates on selected Weyl sums. No normality follows.

Sharp moving-frequency calibration on a dyadic shell: let p_N/N²→alpha and q_N/N→beta, with p_N,q_N from actual character lattice (choose integer roundings). Uniformly for t∈[1,2] with n=floor(Nt),

    e(−p_N T_+(n)−q_N T_−(n)) →
    e(−alpha/(64 t²)−beta/(16 t)).

Its shell mean tends to the integral over [1,2] of the right side. This limit is nontrivial whenever either parameter is nonzero; if the limit phase were identically 1, the continuous exponent would be constant integer, and differentiation implies alpha=beta=0. The limit therefore witnesses that the two scales cannot generically be enlarged for *pointwise* vanishing transport error. It does not prove the discrepancy of two Weyl averages is bounded below: unknown pure-clock phases can cancel. This is a source-relative phasor comparison with declared orientation and sign, not a truth probability.

## 6. Same angular field, same asymptotic shear, still nonnormal (SS-05)

The inherited #309 positive finite compiler gives H_M(x)=1/4 Σ_{j<M} Σ_{k=0}^j u(x)^k v(x)^(j−k), u=x−x²/2,v=x²/2, 0≤u,v≤1/2. Hence H_M/H≥1−rho_M and ≤1 with rho_M=(M+2)/2^(M+1), using the normalized independent geometric-packet tail bound at u=v=1/2. At x=1 equality holds. Normalize

    h_M=H_M/(1−rho_M),  S_M=(1−x)h_M,  D_M=g h_M.

All are positive rational polynomials (S_M vanishes at the endpoint); 1≤h_M/H≤1/(1−rho_M). Their **entire pointwise angle ratio S_M/D_M equals S/D**, not merely leading slope, everywhere. Also S_M'(1)=−1, D_M(1)=1/2, original C_M=(S_M−D_M)/2≤0 (strict x>0), original D_atom,M=(S_M+D_M)/2>0. Thus every control satisfies strict all-time orientation (§2), identical asymptotic signed shear and Gram (§3–4), same moving-frequency aperture and critical scale profile (§5; differentiability suffices). Its pointwise unsigned radial amplitude tends uniformly relatively to the true value as M→infinity. For all n and both positive channels, r_J(n)≤r_{J,M}(n)≤r_J(n)/(1−rho_M) and similarly T_J. This follows by integrating positive weights, preserving the actual time schedule. The base-16 expansion and Gaussian solenoid construction, canonical sign, zero seed and reconstruction law apply to the controls exactly as to the original.

Yet each fixed M is provably nonnormal: alpha_M=∫S_M is a rational number a_M/b_M as the integral of a rational polynomial. Zero-seed U_(M,n)=16^n alpha_M−T_(+,M)(n), with T_(+,M)(n)→0. At integer h=b_M one has e(h U_(M,n))=e(−h T_(+,M)(n))→1, not 0. In M=1 the seed is 1/2 and all sufficiently late base-16 pure-clock phases are integers; M=2 yields 1/3 and fixed nontrivial resonance. Higher M controls approach the source without making the fixed M orbit normal. This is a stronger mutation of the inherited #309 fixed-depth warning: even the EXACT angular field, the extra signed channel, noncollinearity at all times, and sharp endpoint shear/Gram are shared. The missing information must involve the authentic radially weighted source at unbounded resolution, or another criterion which rejects these controls.

For finite horizons the controls approach the original even at actual phases, since for the selected lane

    0≤ U_(M,n)−U_n≤rho_M/(1−rho_M) U_n
       ≤[rho_M/(1−rho_M)]16^n T_+(0).

Thus a growing M_N with 16^N rho_(M_N)→0 makes fixed-frequency finite prefixes indistinguishable in the limit; e.g. M_N=5N. This does NOT contradict the fixed-depth resonance: h_M grows with M, and these quantifiers cannot be interchanged. It is a concrete source/probe distinction, not an appeal to finite evidence. No claim that a genuine growing-depth compiler is normal.

## 7. Carry transport is not a dissipative Fourier map (SS-06)

Let A=[16] be the solenoid automorphism, X_n=s(Z_n). The original inhomogeneous dynamics is F_n(X)=A X + s(R_(n+1)); translations and A preserve Haar measure. With Y_n=X_n+s(L_n), where L_n is the actual complex Green tail, one has

    Y_(n+1)=A Y_n,    Y_0=s(L_0).

This is the exact moving-translation reduction and L_n→0 (every fixed solenoid projection). The cohomology of this deterministic affine forcing removes the forcing entirely from the time-dependent map; arithmetic specificity lives in the source-generated initial boundary, not in a uniform dissipative operator. On the dual D=Z[i][1/2] and χ_t, each pullback is

    χ_t ∘ F_n = e(Re(t R_(n+1))) χ_(16t).

No mode shrinks in modulus. A sequence of such steps maps each character to a scalar times χ_(16^n t). For Haar initial distribution the two-time correlation with χ_s is exactly zero unless 16^n t=s (orthogonality). For fixed nonzero t and s, eventually no equality; extension by trigonometric polynomial density and unitarity proves mixing of these correlations under Haar, EVEN for arbitrary deterministic translation forcing. For the point-selected initial state, every instantaneous character value has modulus one, regardless of forcing. This separates ensemble decorrelation from the selected time average and explicitly refutes using the compact-group mixing property alone to infer normality. Rational controls in §6 have the same Haar mixing and complete solenoid arithmetic while their selected orbit resonates. These facts require no randomness substitution. A source-induced NONLINEAR coupling or signed work estimate would have to be derived, rather than naming Haar mixing a contraction.

The holomorphic/antiholomorphic tangent contraction at coefficient time concerns a different typed object from the base-16 solenoid Koopman map at arithmetic time. Neither may be used to infer the other's spectral radius or mixing. The actual carrier retains all arithmetic state, but compact-coordinate reparametrization alone cannot erase its point-orbit bias.

## 8. Radial memory has a sharp resolution threshold (SS-07)

The exact-angle hostile family provides a stronger quantitative lamp than uniform radial approximation. Let tau_M(x)=1−H_M(x)/H(x), the normalized omitted packet mass. For every fixed x<1, max(u(x),v(x))=c<1/2; summing (j+1)c^j over j≥M shows tau_M(x)/rho_M→0, while 0≤tau_M/rho_M≤1 globally. Therefore

    (h_M/H−1)/rho_M = (1−tau_M/rho_M)/(1−rho_M) → 1

almost everywhere, bounded above by 4 for M≥1. Dominated convergence against S, contrast D, or either integrable signed lane gives

    (T_(J,M)(0)−T_J(0))/rho_M → T_J(0).

In particular for alpha=T_+(0)=pi/16>0, alpha_M−alpha~rho_M alpha. The normalization at the endpoint moves the full radial seed at order rho_M, even though it preserves both exact direction and limiting signed shear. For any M,N→infinity, use the exact canonical recurrence with zero seed:

    U_(M,N)−U_N
       =16^N (alpha_M−alpha) − (T_(+,M)(N)−T_+(N))
       ~ alpha 16^N rho_M.

Indeed the magnitude of the last term divided by 16^N rho_M is ≤T_+(N)/(16^N(1−rho_M))→0, by the uniform relative bound. This is a sharp **unwrapped** history error, not a lower bound on a wrapped phase discrepancy for all M,N.

Set d_N=M_N−4N−log₂N, with integer M_N→infinity. Since 16^N rho_(M_N)=(M_N+2)2^(4N−M_N−1):

- If d_N→+infinity, the unwrapped error vanishes. Even if M_N grows much faster than N, the exponential beats the linear factor (for instance 4N+log₂N+s with s→infinity gives the smallest asymptotic envelope up to bounded rounding).
- If d_N→−infinity, the unwrapped error diverges. To verify even when M_N/N is not close to 4, split M_N≤2N (obvious exponential growth) versus 2N<M_N≤4N+log₂N, where (M_N+2)/N≥2. This does NOT exclude fortuitously close phase aliases.
- Along any subsequence d_N→d∈R, (M_N+2)/N→4 and the exact unwrapped difference tends to 2^(1−d) alpha. At each fixed character h the relative phasor tends to e(h 2^(1−d)alpha). This is a genuinely source-specific analytic scalar, not an inferred normality estimate. For N=2^k and M=4N+k+d with integer d, no rounding ambiguity occurs.

For any fixed lag j the near-horizon difference at time N−j has corresponding factor 16^−j. Thus one can distinguish a compiler tracking the unwrapped actual arithmetic through a critical limiting profile, as opposed to one merely matching instantaneous angular geometry. At N=32 the exact probes with d=−2,0,2 find normalized differences within 0.15% of the asymptotic alpha multiplier (rational interval arithmetic, no digits supplied).

For time-average transport a vanishing final-point error is more than necessary: if liminf M_N/N≥4 then for every fixed epsilon>0 the source relative bound tends exponentially to zero on n≤(1−epsilon)N, while the remaining epsilon N terms cost at most 2epsilon in normalized average. This yields vanishing fixed-frequency **average** transport error, not cancellation. These distinct aperture/approximation quantifiers are important for the user's finite observers. Rational approximants can approximate any finite history arbitrarily well and still resonate at their own depth-dependent frequency. Neither direction of this approximation theorem asserts normality.

## 9. Next verdict-changing lamp

A candidate source-specific action should discriminate the original R_C,R_atomD from all h_M radial controls while preserving actual signed source, zero seed, harmonic observation and integer seam labels. At each horizon require a quantitative, signed separation with the correct growing-frequency aperture; a bound purely from direction, endpoint orders, positive Gram, small relative radial error or abstract Haar mixing is REFUTED by §6–7. Investigate curvature of the actual **radial** compiler history across resolution, preserving source-dependent tails; all moments determine a continuous kernel by polynomial density after x→x^8, but equality/similarity at finite depth does not establish orbit cancellation. In particular selected energy must still involve the phase of 16^n L_0, rather than a standalone moment or positive source cylinder law.

No pi normality, RH or Collatz advance is claimed as a solved theorem. We have sharpened the source maps and excluded an entire insufficiency class under the actual geometry. The next gap is a signed, source-sensitive discriminating estimate, not another change of coordinates.
