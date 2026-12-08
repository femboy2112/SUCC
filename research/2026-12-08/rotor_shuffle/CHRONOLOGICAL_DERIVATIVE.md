# The derivative of the actual radix discrepancy, at every fixed compensation order

This instrument compares the radix image of one rational clock with the next rational clock. Its unscaled discrepancy vanishes automatically. The **rate** records the real digit bias, and every weight in the measurement can be formed from the four original BBP lanes.

Use a_k^(j), d_k^(j), Θ_k, γ=j+1/4 and K_j of the [compensated-register theorem](COMPENSATED_CHANNEL.md). Fix j≥0 throughout. Define the signed empirical charge and the weighted physical observation by

    σ_(B,j) = B⁻¹ Σ_(B≤k<2B) [δ_{16a_k^(j)} − δ_{a_(k+1)^(j)}],
    μ_(B,j) = B⁻¹ Σ_(B≤k<2B) (k/B)^(−γ) δ_{Θ_(k+1)}.

Points are taken modulo one. Write ||τ||_(−s)=||H^(−s/2)τ||₂ on nonconstant modes only. Thus an arbitrary mass contributes zero from its constant component. The energy at s=2 has the rational kernel −B₄({t})/6, with B₄(t)=t⁴−2t³+t²−1/30. Its diagonal value and inverse-square trace are both 1/180. The zero mode is omitted at every order. [Bernoulli spectrum](https://dlmf.nist.gov/24.8)

**Source theorem.** Uniformly as B→∞ at each fixed j,

    | B^γ ||σ_(B,j)||_(−2) − 15√2 |K_j| ||μ_(B,j)||_(−1) |
        ≪_j B^(−1) + B^(−γ/2).

In particular π is base-16 normal if and only if B^(2γ)⟨σ_(B,j),H⁻²σ_(B,j)⟩→0, for any one fixed j. At j=0 this is the one-step scaling B^(1/2) using the **quartic** Bernoulli kernel. It leaves a single scalar, formed from literal rational positions at adjacent clocks. Its required little-o upper bound on the selected orbit is open. The source theorem supplies an asymptotic calibration and an equivalence.

**Proof.** With test e(hx)=exp(2πihx), the two endpoints are Θ_(k+1)−16δ_k and Θ_(k+1)−δ_(k+1), where δ_k=Θ_k−a_k^(j)=K_j k^(−γ)+O_j(k^(−γ−1)). Their exact unwrapped difference is −15d_k^(j). Taylor expansion about the common physical endpoint gives

    B^γ σ̂_(B,j)(h) = −2πih·15 K_j μ̂_(B,j)(h)
                        + O_j(|h|/B + h² B^(−γ)).

Both sides before differencing have magnitude O_j(|h|), by the Lipschitz bound for the exponential and the actual edge length. Sum squared errors against 1/(4π⁴h⁴). Up to |h|≤B^γ the |h|/B term costs O_j(B⁻¹) in norm and the quadratic remainder costs O_j(B^(−γ/2)); beyond that cutoff the O_j(|h|) estimate costs O_j(B^(−γ/2)). Multiplication by 2πih converts the H⁻² norm to √2 times the H⁻¹ norm with the stated rotor normalization. This proves the estimate. The Fourier sign changes with the transform convention, and the calibrated scalar is unchanged.

**Why the taper retains all physical frequencies.** On the real orbit let u_k=e(hΘ_(k+1)) for fixed h≠0. If π is normal then the unweighted prefix averages of u_k tend to zero and summation by parts gives o(1) weighted shell means. Absolute summability of the rotor weights gives ||μ||_(−1)→0. Conversely vanishing weighted energy implies for every such h

    Σ_(B≤k<2B) k^(−γ) u_k = o(B^(1−γ)).

When γ>1 the weighted series is absolutely convergent. Sum the displayed bounds on future shells [2^lB,2^(l+1)B) to get tail sums o(B^(1−γ)); the geometric factor 2^(l(1−γ)) is summable. Summation by parts against k^γ on [B,2B) then gives unweighted cancellation o(B). When 0<γ<1 split the weighted prefix at successive halvings. Integer endpoint rounding gives error O(Σ floor(N/2^l)^(−γ))=O(1) over positive endpoints, and the remaining geometric sum yields weighted prefixes o(N^(1−γ)). Another summation by parts gives ordinary prefix cancellation o(N). In the first case unweighted shell cancellation also implies prefix cancellation by halving. The parent equivalence for the selected sequence {15·16^kπ/16} completes the argument. Here crossing γ=1 literally reverses the direction of the convergent dyadic reconstruction. Neither the unweighted natural numbers nor an infinite physical running time is used as a finite sum.

**What the observer must retain.** The shifted empirical law at k+1 differs from the original unshifted one by (δ_{a_(2B)^(j)}−δ_{a_B^(j)})/B. One may drop this term at j=0 where B^γ/B→0. At j≥1 an exact chronological edge comparison retains it, because scaling can amplify the unpaid endpoint. The weighted comparison μ can also be evaluated with a_(k+1)^(j) in place of Θ_(k+1): displacement O_j(B^(−γ)) changes its inverse-rotor norm by O_j(B^(−γ/2)), by ||δ_x−δ_y||_(−1)²=2d(x,y)(1−d(x,y)). Thus the two sides admit separate rational approximations (real weights may be enclosed), and the left is rational before squaring-root or clock scaling. A locked physical amplitude can have the same derivative scale with a nonzero limiting scaled energy; the single endpoint subtraction does not force a proof.

[Finite four-lane calibrations](compensated_channel.py) · [Exact receipt](compensated_channel_receipt.json).

A second proof shows equivalence on each individual limiting shell, including for a positive taper at exponent one. On a joint subsequence let ν be the ordinary physical shell limit and μ its tapered limit. Then 2^(−γ)ν≤μ≤ν, and both are radix-invariant: shifting the taper and the two endpoints costs O_γ(1/B) against any bounded test. Their total masses are 1 and ∫₁²u^(−γ)du. If either law is proportional to Haar, the other is absolutely continuous and radix-invariant. Iteration of each Fourier coefficient followed by Riemann–Lebesgue forces that law to be proportional to Haar too. The direction reversal in the dyadic series proof describes how that particular reconstruction converges; both reconstructions give the same verdict. The [one-rung calculation](CRITICAL_SCALAR_RESPONSE.md) gives the j=0 case directly without the all-order expansion.
