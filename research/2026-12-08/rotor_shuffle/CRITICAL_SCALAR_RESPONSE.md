# A single rational path detects the real digit law at first order

Use the ordinary, unshuffled scalar a_k=16X_k=16(Y_(k+1)−Y_k) from [the authentic pair](https://github.com/femboy2112/SUCC/blob/54341a59a9de6c85453c936c9d4425e6b32cd351/research/2026-12-08/opposed_green_reflection/DIAGONAL_DRIFT.md). Let q=16, b=15π/16, p_k=q^(k+1)b, and Γ₀=−12C, where C>0 is the first lane drift constant in that paper. The [source expansion](SHUFFLED_CLOCK_WINDOWS.md) gives the unwrapped identity at the precision used here,

    a_k = p_k + Γ₀ k^(−1/4) + O(k^(−1/2)).

Take ν_B to be the uniform empirical circle law of a_k on B≤k<2B. T(x)=qx mod 1. There are two distinct exact normality criteria involving only ν_B.

## A moving depth of the same rational register

Put L=⌊(log_q B)/4⌋. Then π is base-16 normal if and only if the Bernoulli energy of ν_B−(T^L)_*ν_B tends to zero on all shells.

To prove the assertion, pass to a subsequence where θ_B=q^L/B^(1/4) tends to θ∈[1/q,1], and where the joint shell law of (p_k,k/B) tends weakly to (P,t). The marginal t is uniform on [1,2]. Because advancing one clock costs two endpoints and changes k/B by 1/B, the law is invariant under (P,t)↦(qP,t). Advancing by L clocks instead costs O(L/B) of the sample and changes the macroscopic variable by L/B=o(1); thus (q^L p_k,k/B) has the very same joint limit. The two scalar marginal limits are the laws of

    P,       P+Γ₀ θ t^(−1/4).

The smooth monotone shift U=Γ₀θ t^(−1/4) mod 1 has bounded density f on the circle: its real derivative in t is bounded away from zero on [1,2], and its real image wraps only finitely often. The conditional law of P given U is invariant. The normal-points proof for the [static innovation](SHUFFLED_NORMAL_POINTS.md) extends to a bounded-density U. The ladder coefficients are the ordinary Lebesgue Fourier coefficients of f(u)E[e(hP)|U=u], whose squared L² norm is at most ∥f∥∞. The two-time argument then gives full mass to base-q normal points for the later limiting scalar. Its largest common submeasure with the earlier law is exactly the earlier law's mass of normal points times Haar, by the same invariant-fiber decomposition. Hence equality of the two limits forces the ordinary law Haar. Conversely if π is normal, every positive-length subinterval of t has Haar conditional P law by subtracting two normal prefix averages with endpoints proportional to B. Thus P and t are independent in every joint limit. Both scalar limits are Haar. The continuous Bernoulli energy metrizes weak equality of two probabilities on the circle by its Fourier expansion. This proves the criterion.

For any choice with q^L=o(B^(1/4)) and L≥0, the same two laws approach each other weakly for *every* coefficient b in the displayed real drift model, because the amplified displacement tends uniformly to zero and endpoints cost o(1). At the critical choice, the rational differences q^L a_k−a_(k+L) themselves converge uniformly to Γ₀θ_B(k/B)^(−1/4), up to o(1), with no unknown winding. The comparison retains a second rational observable from the same physical register and a signed, measurable angular spectrum for its displacement. It leaves open whether the two selected scalar distributions agree.

## One fixed step and the square of the inverse Hamiltonian

Set σ_B=T_*ν_B−ν_B. Its weak limit always vanishes by stationarity. Let H=−(1/2)∂² with periodic boundary conditions and with its constant mode removed from inverse powers. Then

    π is base-16 normal  ⇔  B^(1/2) ⟨σ_B,H^(−2)σ_B⟩ → 0.

The scale matters. In the original arithmetic ⟨σ_B,H^(−2)σ_B⟩=O(B^(−1/2)) already holds unconditionally. It is the improvement to little-o that detects normality. This signed first response is computed with just ν_B, its one fixed radix iterate and the canonical quartic kernel −B₄({u})/6. Indeed the second derivative of B₄ is 12B₂, its first derivative agrees across the seam and B₄ has mean zero. The trace is −B₄(0)/6=1/180=ζ(4)/(2π⁴). [Periodic Bernoulli Fourier formulas](https://dlmf.nist.gov/24.8)

Here is an effective operator approximation. Define the positive *unnormalized* weighted measure m_B=B⁻¹Σ_(B≤k<2B) (k/B)^(−1/4)δ_(p_(k+1)) and D=(q−1)Γ₀=−180C. Inverse powers project out its constant coefficient. Uniformly at large B,

    | B^(1/4) ∥H^(−1)σ_B∥₂ − √2 |D| ∥H^(−1/2)m_B∥₂ | ≪ B^(−1/8).

To verify it, take the Fourier convention λ̂(h)=∫e(hx)dλ(x), e(x)=exp(2πix). Reindex the second marginal in σ_B by k+1, costing at most 2/B at each harmonic. At every h≠0 the scaled first difference reads

    B^(1/4) σ̂_B(h) = 2π i h D m̂_B(h)
                       + O(B^(−1/4)(|h|+h²) + B^(−3/4)).

In fact q a_k−a_(k+1)=D k^(−1/4)+O(B^(−1/2)). Expand the two exponentials about the common point p_(k+1); their individual offsets are O(B^(−1/4)), so the exponential Taylor errors are uniform O(h² B^(−1/2)). Without a Taylor expansion the scaled difference and its proposed main term each have size O(|h|), by the Lipschitz estimate. Weight the error by (2π²h²)⁻¹ and take the ℓ² norm. Summing squares at 1≤|h|≤B^(1/4) costs O(B^(−1/4)); above that cutoff use Σ h⁻²≪B^(−1/4). Parseval and the reverse triangle inequality prove the estimate, since the main-term multiplier 2π|h|/(2π²h²) is √2 times the H^(−1/2) multiplier. Replacing p_(k+1) by a_(k+1) in m_B costs at most the same stated error by the same split and Lipschitz bound.

Finally vanishing of the weighted rotor norm means exactly m̂_B(h)→0 for every fixed h≠0 by dominated convergence and positivity. Write u_k=e(h p_(k+1)). The latter condition says Σ_(B≤k<2B) k^(−1/4)u_k=o(B^(3/4)). Dyadically telescope to obtain the prefix bound Σ_(k<N) k^(−1/4)u_k=o(N^(3/4)): the errors from arbitrary rounded bisections cost O(log N), and the large-shell bounds sum geometrically. Partial summation with k^(1/4) now gives Σ_(k<N)u_k=o(N). In the other direction cancellation of the unweighted prefixes implies the weighted-shell estimate by partial summation on [B,2B). The Weyl criterion and the parent source's equivalence between 15π/16 and π base-q normality finish the proof.

Under the changed model p_k=0 and a_k=Γ₀ k^(−1/4), the weighted rotor term tends to (∫₁² t^(−1/4)dt)/√6. Thus the O(B^(−1/2)) energy order can be attained with a nonzero leading constant even while unscaled stationarity holds. The genuine arithmetic task is to improve the actual fixed-step quartic estimate or prove equality at the critical depth. The derivative argument gives a calibrated route and does not supply either open estimate.

[Exact quartic-kernel and critical-depth controls](critical_response.py) · [Receipt](critical_response_receipt.json)
