# FR-19–23 — Gamma and zeta as orthogonal sectors of one logarithmic heat carrier

2026-12-12 (America/New_York). Additive continuation of PR #916, pinned predecessor ec9d4509092b5c55c5fb6055d2bca1ee71885825, Main XXIX 4f36fefefd779962d8dd1f76a36e103bd8972408. Author cue: "gamma and zeta ... two orthogonal basis of reading the same causal axis." Strong faithful interpretation: identify a common marked carrier, a norm and an exact coordinate transport in which the two readings are orthogonal; determine what survives pole removal and reflection. No main, archive, canonical claim ledger, other branch or literal BBP source changes.

## Provenance and scope

Read pinned AGENTS.md and REFLECTION.md FR-15–18. The genuine unit-lattice heat spectrum E_n=π n², n>=1, and its single removed zero mode are inherited; FR-01's rooted integer enumeration is unchanged. The classical theta Mellin formula is NIST DLMF 20.10.2, https://dlmf.nist.gov/20.10.E2; Gamma infinite products DLMF 5.8.1–3, https://dlmf.nist.gov/5.8; polygamma series DLMF 5.15.1, https://dlmf.nist.gov/5.15.E1; Euler product and derivatives DLMF 27.4, https://dlmf.nist.gov/27.4. These entries were inspected this round. The zeta distribution's classical compound-Poisson representation is also explicitly recorded in "On infinitely divisible distributions related to the Riemann hypothesis," Statistics & Probability Letters (2023), https://www.sciencedirect.com/science/article/pii/S016771522300113X (search excerpt inspected; not using its RH equivalences or zero data). Standard probability, product Hilbert spaces, Lévy–Khintchine and uniqueness of Fourier transforms of finite measures are classical. All formulas below are directly deduced from the source spectrum and classical Gamma/Euler products. No priority claim for the identities or probability distributions. Not a physical field identification, physical heat law, or a proof of RH, π normality or Collatz.

## FR-19 — exact source-preserving separation and Hilbert orthogonality (PROVED LOCAL)

For real σ>1 put a=σ/2 and Λ(s)=π^(-s/2) Γ(s/2) ζ(s). The normalized positive heat ensemble on (n,t) in N_{>0} × (0,∞) is

    dPσ(n,t)= Λ(σ)^-1 t^a exp(-π n²t) dt/t.

The sum over n is counting measure. The choice of n>0 absorbs the factor 1/2 from the even full integer theta trace and omits the vacuum. This is a declared mathematical ensemble on the genuine spectrum, not a probability law on the selected BBP trajectory. Define U=π N² T. Since dt/t=du/u in each mode and n is retained, the map is invertible and has unit multiplicative-Haar Jacobian. Its exact pushforward is

    Pσ(N=n,U∈du) = [n^-σ/ζ(σ)] [u^(a-1) exp(-u)/Γ(a) du].

Thus N and U are independent; N has the zeta law and U a unit-rate Gamma law. Equivalently, in the Hilbert space ℓ²(N_{>0})⊗L²((0,∞),dt/t), the normalized heat amplitude

    Ψσ(n,t)=Λ(σ)^-1/2 t^(σ/4) exp(-πn²t/2)

is transformed by the unitary coordinate change to the product

    [n^(-σ/2)/sqrt(ζ(σ))] [u^(σ/4) exp(-u/2)/sqrt(Γ(a))].

The unitary is a conditional coordinate shear, not a fixed local basis change acting independently on the old n and t factors. The choice of tensor factors matters. No physical quantum entanglement conclusion follows from the representation.

Set C=(1/2)log T, G=(1/2)log U, Z=-log N. Then

    C=G+Z-(1/2)log π.

In L²(Pσ), centered observables δG and δZ are orthogonal by independence. In fact all centered functions of U are orthogonal to all centered functions of N. Conditional-expectation projectors onto these coordinate subspaces commute, with product the projection onto constants. They are distinct sectors, not two complete orthonormal bases of the same full Hilbert space. Joint functions can contain additional tensor-product directions. The induced norm split is

    Var C = Var G+Var Z
          = (1/4) ψ₁(σ/2) + (log ζ)''(σ)
          = (log Λ)''(σ).

Differentiation under the positive sum/integral is justified by moments of logarithms on compact σ-subintervals of (1,∞); the Gamma log moments are derivatives of log Γ. In contrast the raw coordinate covariance is

    Cov(log T,log N)=-2 Var(log N).

Its negative sign follows directly from log T=log U-log π-2log N. Thus claiming raw axes are orthogonal would be false even in this precise model.

An independent-parameter extension clarifies the metric: assign Gamma shape a>0 and integer weights n^-b, b>1, independently. The product normalizer Γ(a)ζ(b) has Fisher metric diag(ψ₁(a),(log ζ)''(b)) in the parameters (a,b). This follows from centered log U and -log N scores. The source Mellin family is the restriction (a,b)=(σ/2,σ) with the scale factor π^-σ/2. The diagonal is a choice of source parameter path in the two-parameter family, not an extra degree of physical freedom. Both blocks are positive and the mixed term vanishes. This is a concrete metric matching for the declared probabilistic instrument, not an automatic enriched Yoneda theorem.

## FR-20 — continuous Gamma and atomic prime-power spectra on the SAME log axis (PROVED LOCAL)

For real τ,

    Eσ exp(iτ C)=Λ(σ+iτ)/Λ(σ)
      =π^(-iτ/2) Γ(a+iτ/2)/Γ(a) · ζ(σ+iτ)/ζ(σ).

The first identity is the normalized Mellin transform; the second also follows independently from FR-19. Both factors are nonzero on this real τ line. No zeros in the critical strip are used or inferred.

On the arithmetic side, unique prime factorization makes the valuations V_p=v_p(N) independent geometric variables,

    P(V_p=k)=(1-p^-σ)p^(-kσ), k>=0.

For any finite set of primes this follows by factoring the absolutely convergent sum over the remaining coprime positive integers using the Euler product. Since Σ_p p^-σ<∞, only finitely many V_p are nonzero almost surely, consistent with an ordinary finite integer. The centered prime log-observables -(V_p-E V_p)log p are orthogonal to each other and to δG. Their variances sum to (log ζ)''(σ), as can also be proved by differentiating the absolutely convergent Euler logarithm. In particular

    (log ζ)''(σ)=Σ_(p,m>=1) m(log p)² p^(-mσ).

On the Gamma side, Euler's product, centered by the actual digamma slope, gives

    log Γ(a+iτ/2)-log Γ(a)-(iτ/2) ψ(a)
      = Σ_(k>=0) [iτ/(σ+2k)-log(1+iτ/(σ+2k))].

For example derive this by expanding the classical Euler product for the ratio with its first derivative removed; the terms are absolutely summable O_τ((σ+2k)^-2). Choose the continuous log equal to zero at τ=0. Each term equals ∫_0^∞ (e^-iτx-1+iτx)e^(-(σ+2k)x) dx/x, by differentiating in τ and checking at zero. It is also the characteristic exponent of a centered negative exponential jump variable with rate σ+2k. The independent centered exponential series converges in L² because the variance series is finite. On the prime side the Euler logarithm gives the compensated exponent directly from p^(-mσ)/m.

Thus the normalized common log-clock law has the following exact centered characteristic exponent,

    log Eσ exp[iτ(C-Eσ C)]
      = ∫_0^∞ (exp(-iτx)-1+iτx) dνσ(x),

where x>0 is the magnitude of a negative jump and

    dνσ(x)=dνΓ,σ(x)+dνζ,σ(x),
    dνΓ,σ(x)=exp(-σx) dx/[x(1-exp(-2x))],
    dνζ,σ(x)=Σ_(p,m>=1) p^(-mσ)/m δ_(m log p)(dx).

At zero the continuous density behaves as 1/(2x²), so use the stated compensated integrand, not an uncompensated finite-rate jump interpretation. The prime component has finite total mass log ζ(σ), while the Gamma component has infinite small-jump activity. Both second moments are finite: for Gamma integrate x exp(-σx)/(1-exp(-2x)), for primes bound by Σ_(n>=2) (log n)² n^-σ. The compensation is valid at infinity as well. This proves the Lévy representation with no Gaussian term, and supplies an independent-increment model of the log-clock distribution, not a claim that the original arithmetic successor itself follows such a random process.

These two measures are mutually singular: all prime-power locations form a countable set of zero Lebesgue measure. Hence their decomposition is the unique absolutely-continuous versus pure-atomic split of νσ. On the finite second-moment measure x²νσ, the corresponding support sectors of L² are orthogonal. This is a second exact realization of the user's "orthogonal readings of the same causal axis," stronger than just naming the factors. The shift σ multiplies both measures by the SAME exponential regulator e^-σx.

For Re s>1 the same calculation gives

    (log Λ)''(s)=∫_0^∞ x² e^(-(s-σ)x) dνσ(x).

In particular its values at s=σ+iτ are the Fourier transform of the finite positive measure x²νσ, using the negative-exponent convention. Fourier uniqueness recovers the continuous Gamma density and atomic prime powers from that transform, including the weights. Multiplication by exp(A+Bs) changes neither this curvature transform nor the recovered measure, so the original source normalizer and first derivative (or two anchors) are still necessary to recover Λ itself. This connects directly to DAEMONIS's metric-plus-origin distinction: response does not determine its affine integration constants. Prime powers carry their authentic labels; a different atomic spectrum may preserve positivity and even some aggregate moments without preserving the measure. No finite subset of curvature samples gives full uniqueness.

## FR-21 — exact vacuum removal creates a third, signed sector (PROVED LOCAL)

Do not conflate Λ with the entire ξ(s)=s(s-1)Λ(s)/2. On Re s>1 logarithmic differentiation gives

    (log ξ)''(s)=(log Λ)''(s)-1/s²-1/(s-1)².

Since 1/s²=∫_0^∞ x exp(-s x)dx, there is an exact signed boundary-response measure at σ>1:

    dνξ,σ(x)=dνζ,σ(x)+[exp(-σx)/x][1/(exp(2x)-1)-exp(x)] dx.

Its Fourier transform after weighting by x² gives (log ξ)''(σ+iτ). The continuous density has negative sign for all x>=1, even though the prime component is positive. The signed measure is not a positive Lévy measure and not completed Weil positivity. The boundary polynomial is not a third independent positive fluctuation contribution: it subtracts two rate-specific jump measures. A statement about positive log-curvature on the real axis does not repair negative parts of the Fourier measure.

There is nevertheless a separate exact positive convolution identity. From FR-17's positive even kernel K, the entire ξ defines, for real σ, a probability law on x∈R with density

    exp((σ-1/2)x) K(|x|)/(2 ξ(σ)).

It is well-defined because the original positive kernel decays superexponentially, and its characteristic function is ξ(σ+iτ)/ξ(σ). Denote a variable of this law by Cξ. For σ>1, let E_σ,E_(σ-1) be independent exponentials of the indicated positive rates, also independent of Cξ. Then the polynomial relation implies the exact distributional identity

    C  =_law  Cξ - E_σ - E_(σ-1).

Proof: multiply characteristic functions by σ/(σ+iτ) and (σ-1)/(σ-1+iτ), and use their product with the ξ ratio to recover the Λ ratio. This is an independent probabilistic realization of the two pole reservoirs, not a declaration that the original microscopic n,t variables contain those independently accessible reservoirs. In particular

    Var Cξ = Var C - σ^-2 - (σ-1)^-2.

The signed response also supplies a negative control: the law of Cξ at σ>1 is not infinitely divisible. If it were, its finite second moment would give a Lévy–Khintchine second-derivative transform with a finite positive measure (including a possible Gaussian atom at zero). Uniqueness of finite-measure Fourier transforms would identify it with x²νξ,σ, which has a strictly negative continuous part on [1,∞). This is impossible; deleting the countably many prime-power atoms from, for example, [1,2] leaves negative mass. No location of any zeta zero is needed for this argument. It does not say the ξ kernel is not positive, and supplies no RH verdict.

## FR-22 — the observer horizon and the reflection bit (PROVED LOCAL)

The orthogonal unregularized probability model exists for σ>1, not at σ=1 or on the critical line. At σ↓1, for any fixed finite A,

    Pσ(N<=A) -> 0.

Indeed the numerator stays bounded while ζ(σ) diverges. Writing ε=σ-1, the Laplace transform of ε log N satisfies

    E exp[-v ε log N]=ζ(1+(1+v)ε)/ζ(1+ε) -> 1/(1+v), v>=0.

The Laurent pole and the standard continuity theorem for Laplace transforms give ε log N ->_law Exp(1). Meanwhile U ->_law Gamma(1/2,1) and log U remains tight; the joint independence persists in this limit of the RESCALED variables. In the original log clock, -ε C ->_law Exp(1). The real curvature splits sharply:

    (log ζ)''(1+ε)=ε^-2+O(1),
    (1/4)ψ₁((1+ε)/2) -> π²/8.

The first follows by writing ζ(1+ε)=ε^-1(1+γε+O(ε²)) analytically; the second is the classical trigamma series at 1/2. Thus the arithmetic-label direction carries the diverging uncertainty, while the Gamma scale sector remains finite. In the original (log N,log T) frame the correlation tends to -1, by the covariance and variance formulas of FR-19. This is a precise observational horizon, not a physical singularity or proof of a thermodynamic mechanism. FR-21's pole exponential of rate ε isolates the divergence in a different positive convolution model; Cξ remains tight as σ->1 by the positive entire-kernel law.

At the center of ξ, use that separate bilateral positive-kernel law at σ=1/2 and write a sampled signed coordinate as B X with X>=0 and B∈{+1,-1}. Symmetry implies B is fair and independent of X (the absolutely continuous law has no atom at zero). This gives exactly log 2 of conditional orientation entropy, under THIS declared centered distribution. Under tilt z=σ-1/2, conditional orientation probabilities become exp(±zX)/(2cosh(zX)); they are not generally independent of X. Thus the FR-12 semantic bit has an explicit normalized probabilistic realization after vacuum removal, but the two original Gamma/zeta independent sectors cannot be continued as the same positive probability factors to the critical strip. Analytic continuation of Λ and the normalized ensemble are different constructions.

## FR-23 — discriminator and scope

The FR-19 separation generalizes to any positive discrete spectrum E_n with a convergent spectral sum Σ E_n^-a: u=E_n t gives independent label and unit-rate Gamma clock, and the discrete weights become E_n^-a. This proves that generic separation alone does NOT identify the true natural spectrum or its Euler product. Removing odd labels or replacing E_n by a shifted/mutated spectrum can preserve this factorization while changing the arithmetic response. A cutoff on intrinsic u preserves factorization, whereas a fixed raw t interval gives a mode-dependent u interval and generally couples the retained variables. These controls distinguish true source factorization from a representation or sampling artifact.

The arithmetic interpretation supported here: Gamma and zeta are orthogonal centered coordinate sectors under a specified source-preserving transform; their common log-clock fluctuation has unique continuous and atomic response sectors; the genuine completion subtracts a signed vacuum response. The comparison to a common causal axis is a model interpretation, not a theorem identifying physical causality with a probability space. A common inner product is declared rather than derived uniquely from arbitrary arithmetic. No automatic orthogonality in the original chart, no exact positive decomposition at the critical line, and no RH or normality proof.

Fellowship: Frodo retains actual integer spectral labels; Sam retains original zero mode, π normalization, positive convergence half-plane, coordinate shear, and the polynomial subtraction. Smeagol proposes a factorization; Gandalf checks conditional independence, signed boundary and Fourier uniqueness in the declared measure; CUCC compares on the common marked spectrum. Gollum replaces source atoms or extrapolates the positive Γ/ζ fluctuation model through its pole. The next relevant discriminator is a source-authenticated transport of these signed responses into the actual completed Weil test form, with all domain, half-density, prime-source and negative controls; positivity in this right-half-plane model cannot stand in for that theorem. The prior Tate reflection divergence remains consistent with this horizon.

## Validation

Executed sector_probe.py locally (Python, mpmath at 45 decimal digits). 27 finite prime-exponent box models; 3,219 exact Fraction label-factorization checks and 63 exact cross-covariance checks. Nine complex compensated Gamma/prime series comparisons with σ=2,3,5 and τ=0.3,1.5,6; three separate continuous variance integrals; 15 direct raw-heat mode integrations using log-time quadrature and three finite ensemble shear-covariance checks. All assertions passed. These quadratures and special-function comparisons are numerical smoke checks, not interval certificates.

Explicit analytic remainder bounds used by the probe: |e^-iy-1+iy|≤y²/2 gives a Gamma tail after k=0,...,K-1 of at most (τ²/2)[1/(σ+2K)²+1/(2(σ+2K))], by decreasing-series integral comparison. For prime powers n=p^m>M, replace weight 1/m by 1 and bound the remaining sum by Σ_(n>M)(log n)² n^-σ. If M>=exp(2/σ), integration gives the bound (τ²/2)M^(-(σ-1))[(log M)²/(σ-1)+2log M/(σ-1)²+2/(σ-1)³]. The two centered exponents have nonpositive real parts, so the same sum of bounds controls the difference of their exponentials. At K=2000 and M=5000, the largest observed Gamma exponent truncation error was 0.00224943703 and largest prime exponent truncation error was 0.00119722996, both inside the derived bounds. The analytic proofs do not depend on these floating evaluations. Source Git blob 9b7ad88c19f183fc8327f95777ea02f457ec4492 matches the actual locally executed script.

FR-19–22 are scoped proofs, FR-23 is the explicit interpretation and firewall. Classical ingredients credited; priority unverified. No full project, provenance, observer/ordinal or Lean suite run in this round. No hosted CI result claimed. Additive draft only.
