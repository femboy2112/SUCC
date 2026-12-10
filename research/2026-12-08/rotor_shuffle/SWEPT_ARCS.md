# Divide by the measured separation before the two observations coalesce

At fixed compensation order j, let u_k=16a_k^(j), v_k=a_(k+1)^(j), and ℓ_k=u_k−v_k on the **unwrapped** chronological rational tape. The two registers in one edge of the [quartic test](CHRONOLOGICAL_DERIVATIVE.md) approach one another modulo one. The measured differential ℓ_k=−15d_k^(j) is rational and eventually nonzero. No fitted normalization or unknown limiting value is required to divide by it.

Let λ_k be the law obtained by choosing a point uniformly on the real segment joining v_k to u_k and projecting to the circle. Its probability mass is one even if the segment winds more than once. Define the probability M_B=B⁻¹Σ λ_k and the signed differential S_B=B⁻¹Σ (δ_(u_k)−δ_(v_k))/ℓ_k. At an exactly degenerate edge use λ_k=δ_(v_k) and its distributional differential. On every shell with nondegenerate edges all endpoint coefficients are rational. The fundamental theorem of calculus, tested against any smooth periodic f, gives S_B=−∂M_B. Consequently the **exact finite operator identity** is

    ⟨S_B,H⁻²S_B⟩ = 2⟨M_B−Haar,H⁻¹(M_B−Haar)⟩.

It follows either by the Fourier multiplier or periodic integration by parts. The signed left side is evaluated with −B₄/6, the right side with the Bernoulli Green kernel. Shifting one endpoint by a full turn without recording the change in ℓ_k can preserve both endpoint phases while changing the probability on the arc. At an integer-length edge the swept measure is exactly Haar. This is one place where the unwrapped history matters.

Write ν_B for the physical shell law of Θ_(k+1). Every point of the k-th segment is within O_j(B^(−γ)) of Θ_(k+1) on the circle, γ=j+1/4, by the [all-order expansion](COMPENSATED_CHANNEL.md). Coupling it with that point and using the unit Lipschitz constant of B₂ yields

    | ⟨S_B,H⁻²S_B⟩ − 2E(ν_B) | = O_j(B^(−γ)).

This compares the *energies* with no fitted constant and no time taper. In particular the measured, divided-difference charge has vanishing quartic energy on all large shells exactly when π is base-16 normal. Its finite Fourier amplitudes may grow like |h|; H⁻² supplies the summable weights after differentiation. Treating an unresolved zero as if the tangent vanished would discard this observable.

## A constructive upper-bound target and an exact order cutoff

For sufficiently late shells the projected arcs have lengths L_k=|ℓ_k|<1 with L_k asymptotic uniformly to 15|K_j|k^(−γ). Let m_B denote the density of M_B. Its second moment is a count on actual chronological edges:

    ∫ m_B² = B⁻² Σ_(k,l) |arc_k ∩ arc_l|/(L_k L_l).

A uniform upper bound on this scalar for the order-zero observer would prove π normal in base 16. Indeed boundedness in L² gives weakly L²-convergent subsequences. On each such subsequence the physical circle law has the same limit as M_B. Shifting the physical shell by one clock proves invariance under multiplication by 16. Every absolutely continuous invariant probability is Haar: iterate a Fourier coefficient off to infinity and use Riemann–Lebesgue. A bound on the averaged densities sufficient for uniform integrability also works, without requiring an L² estimate.

At order zero the diagonal contribution is O(B^(−3/4)). In particular it suffices that the number of ordered pairs of *distinct* overlapping original rational arcs be O(B^(7/4)); each intersection is at most O(B^(−1/4)). This budget only asks for a constant-factor bound. It does not demand the correct digit frequencies, an asymptotic pair-count constant, or tripling invariance. Establishing it with the four native BBP numerators is open. One can count overlaps by sorting all endpoint events; there is no need to extrapolate a prime average to the distinguished numerator.

The precision choice is consequential. At every fixed j≥1 the total length of all arcs is O_j(B^(1−γ))→0. Their probability is one on that union, so their densities **cannot** be uniformly integrable. Their diagonal L² contribution alone is of order B^(γ−1). The more accurate real registers still have the correct weak-limit criterion from the first part, but this particular density proof is then impossible. For the order-zero instrument very early arcs can wind around the circle many times and their densities can look close to Haar for this elementary reason. The [finite measurement](swept_arcs.py) retains winding and records how many full turns really occurred. The asymptotic overlap target applies after all lengths are below one; small nearly flat density measurements cannot certify it.
