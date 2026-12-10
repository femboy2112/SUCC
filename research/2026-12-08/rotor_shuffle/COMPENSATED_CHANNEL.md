# A rational correction with two uniform outputs and one surviving Fourier line

Let a_k=16X_k, Θ_k=15·16^(k+1)π/16 and e_k=16^k(π/16−P_k) in the original [four-lane diagonal construction](../opposed_green_reflection/DIAGONAL_DRIFT.md). Work on the unwrapped rationals before projecting to the circle. Let Δf_k=f_(k+1)−f_k and define, for every fixed j≥0,

    a_k^(j) = 15^(−j) Δ^j a_k,
    d_k^(j) = a_k^(j+1)−a_k^(j).

These are two computable rational readings of the same chronological tape. For example the first correction d_k^(0)=(a_(k+1)−16a_k)/15 is obtained from two observations by canceling the expanding radix solution. It needs no oracle for π, Gamma, or its limiting digits. The two readings recombine exactly to the next compensated register.

## How far each corrected register follows π

Since ΔΘ_k=15Θ_k and Θ_k−a_k=16Δe_k, the signed error has the exact expression

    Θ_k−a_k^(j) = (16/15^j) Δ^(j+1)e_k
                = K_j k^(−γ) + O_j(k^(−γ−1)),
    γ=j+1/4,   K_j=(16 C/15^j)∏_(l=0)^j(3/4−l) ≠0,

where C=Γ(1/8)²(15/16)^(7/4)/30. It follows that d_k^(j)=K_j k^(−γ)+O_j(k^(−γ−1)) as well. Each fixed extra difference moves the physically accurate window by a full log₁₆ B digits on B≤k<2B. The constants here are for fixed j; the result does not authorize unlimited order growth on a fixed sample.

Here are the high-order remainder details. In [the lane integral](../opposed_green_reflection/ADDRESS_RECIPROCAL.md) put p=15/16, q=1/16 and z=j_lane/8. All four z lie strictly between zero and one. The binomial denominator has the beta integral

    D_k(z)/16^k = [1/B(z,1−z)] ∫₀¹ u^(z−1)(1−u)^(−z)(q+pu)^k du.

Expand the binomial and use the beta moment (z)_l/l! to check it. The substitution v=−log(q+pu) turns the integrand near zero into exp(−kv) v^(−z) times a real analytic function nonzero at zero. Its far endpoint is integrable and exponentially suppressed. In the numerator of the exact lane error put w=−log[(1−t)/(1−qt)]. Then t=(1−exp(−w))/(1−q exp(−w)) and dt/(1−qt)=dw/(exp(w)−q). The integrand is exp(−kw) w^(z−1) times an analytic function near zero; outside a fixed neighborhood its contribution is exponentially small. In each integral Taylor expansion to arbitrary fixed degree with remainder, followed by integration of exp(−kv)v^a, gives a full asymptotic expansion in powers of 1/k. The leading denominator coefficient is positive, so series division is valid to any fixed order. The resulting lane powers in e_k start at 3/4, 0, −1/4 and −1/2 and each descends in whole steps. The sole leading coefficient C is the one computed in the parent. Taking the expansion sufficiently far *before* differencing makes the bounded sum of shifted remainders O_j(k^(−γ−1)); the constant lane term is killed. The finite difference of k^s has leading term s(s−1)…(s−j)k^(s−j−1), by Taylor expansion at bounded shifts. These estimates prove both the exponent and the alternating nonzero leading coefficients. [Watson's lemma](https://dlmf.nist.gov/2.3)

## The joint law between two consecutive accuracy thresholds

Fix γ<α<β<γ+1. On the shell, sample k uniformly and sample a digit depth r independently and uniformly from the integers α log₁₆ B≤r≤β log₁₆ B. Observe the pair

    (Z,V)=({16^r a_k^(j)}, {16^r d_k^(j)}).

On every sequence of shells along which the true physical phases Θ_k have weak limit ν, the pair law converges to

    (X−U,U),    X∼ν, U∼Haar, X and U independent.

The same conclusion holds without averaging the laws at all depths except a proportion tending to zero, in the sense of weak distance to this limiting law on the given sequence. Thus each coordinate separately is uniform for arbitrary authentic physical limit ν. The sum coordinate carries the complete original digit distribution. In particular **base-16 normality of π is equivalent to independence of these two explicitly rational readings in every limiting shell law**. The second register records the actual correction which would otherwise have been discarded. This assertion does not substitute an ideal external noise source for it.

Proof. For fixed integers m,n the character of the observed pair differs uniformly by o(1) from

    e(mΘ_(k+r)) e((n−m)16^r K_j k^(−γ)).

The uniform phase error is O_(m,n,j)(B^(β−γ−1)). For n=m shift the shell by r=O(log B) and pay O(r/B) to recover the original Fourier moment ν̂_B(m). If n≠m reindex k+r and replace (k−r)^(−γ) by k^(−γ), paying O(B^(β−γ−1)log B+log B/B). The physical factor now is the same vector e(mΘ_k) for every r. Distinct drift vectors have inner product bounded by O(B^(γ−α)). Indeed the phase difference has monotone derivative of magnitude comparable to |16^r−16^s|B^(−γ−1), tending to zero uniformly by β<γ+1. Its shell length times this magnitude grows at least as B^(α−γ). The first derivative estimate from [the parent](../opposed_green_reflection/DIAGONAL_DRIFT.md) gives the claim. For R available depths the normalized squared sum of their correlations with any common unit vector is at most 1/R+O(B^(γ−α)) by the Gram row bound. This proves the vanishing off the line m=n in mean square over r. Combining finitely many characters and approximating continuous functions proves both assertions about depth sampling. The displayed limiting law has exactly those diagonal Fourier coefficients; Fourier uniqueness finishes the proof.

## A selected two-dimensional Hamiltonian calculation

For the limiting law M just obtained, consider the two-dimensional free rotor H₂=−(∂²_Z+∂²_V)/2 on the unit square torus. Its inverse on nonconstant modes weighs the pair (m,n) by 1/[2π²(m²+n²)]. The full two-dimensional inverse trace diverges, while the energy of this **specific limiting charge** is finite:

    ⟨M−Haar²,H₂⁻¹(M−Haar²)⟩ = Σ_(h≠0) |ν̂(h)|²/(4π²h²) = E(ν)/2.

The reason is exact spectral support on the diagonal m=n. In physical units the trace restricted to that diagonal is 1/12=−ζ(−1); in dimensionless positive momentum units the corresponding sum is ζ(2)/2. Here the half factor is the kinetic cost of carrying the same frequency on both observed coordinates. A finite atomic pair law generally has infinite unfiltered two-dimensional energy. Operationally first measure finitely many modes, take the clock limit, then increase the Fourier cutoff. The formula makes no uncited exchange of those limits.

A locked comparison sets Θ_k identically zero, keeps the same signed errors and filters, and yields (−U,U). Both output marginals still equidistribute; the diagonal energy equals 1/12. This comparison changes the physical amplitude and need not retain rationality on the changed orbit. It falsifies an inference from the two marginal laws alone. On the authentic input the unresolved task is to bound the diagonal moments, equivalently the signed frequencies of the **recombined** register. [Selected rational-prefix probe](compensated_channel.py) · [Receipt](compensated_channel_receipt.json)
