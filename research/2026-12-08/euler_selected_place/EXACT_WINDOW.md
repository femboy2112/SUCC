# Exactly how far the four lane records determine the chronological winding

Let j be one of 1,4,5,6. Under u=t⁸ the jth lane has measure dμ_j=u^(j/8−1)du/8 on [0,1]. Its kth reading is M_{j,k}=∫uᵏdμ_j=1/(8k+j) for k≥0. Take integer m≥1. In this experiment the observer receives **m scalar readings in each of the four lanes**, together with their exact analytic shapes j/8 and the four signed weights (4,−2,−1,−1). The shape determines a rational monic polynomial p_j of degree m orthogonal to every degree <m under μ_j. Its coefficients can be precomputed from j and m without a new scalar reading. A direct formula, normalized at the end to be monic, is
$$
 p_j(u)\ \propto\ \sum_{k=0}^m (-1)^k {m\choose k}
 \frac{(m+j/8)_k}{(j/8)_k}u^k .
$$
This is the shifted Jacobi polynomial. Orthogonality follows by integrating by parts m times in its Rodrigues expression proportional to u^(1−α)(d/du)^m [u^(m+α−1)(1−u)^m], α=j/8. The endpoint terms vanish since α>0. [Jacobi polynomials](https://dlmf.nist.gov/18.5) · [Signed-filter question in #754](https://github.com/femboy2112/SUCC/blob/957a2edd10d1564aaa8ec402e361a5a383130c44/research/2026-12-08/interferentia_dilation_atom/SIGNED_FILTER.md)

**Exact window theorem.** These readings and coefficients linearly reconstruct the complete, unwrapped, zero-seeded BBP register U_n for every 0≤n≤2m. In particular its integer winding, real fractional part, chronological cofactor and every signed comparison of these states are recovered exactly.

Put G₀=0 and G_n(u)=(16ⁿ−uⁿ)/(16−u), a polynomial of degree n−1 for n≥1. The four-pole recurrence gives U_n=Σ_j c_j ∫G_n dμ_j. For each lane reduce G_n modulo its monic p_j, obtaining R_{n,j} of degree <m. The quotient has degree ≤m−1 for n≤2m, so ∫(G_n−R_{n,j})dμ_j=0. Consequently
$$
 U_n=\sum_j c_j\sum_{k=0}^{m-1}[u^k]R_{n,j}\,M_{j,k} .
$$
For exact replay one can propagate uⁿ and Gₙ in each rational polynomial quotient using G_{n+1}=16G_n+uⁿ. The formula also handles a specified nonzero seed by adding 16ⁿ times that seed. The arithmetic cost includes m-order rational coefficients and unbounded integer bit growth. Four accessible lanes and their shape information are part of the instrument. An observer with the full BBP formula can already compute future injections directly. This theorem specifies a uniform linear reconstruction inside the indicated measurement interface.

**First undetermined reading when only this finite information is retained.** Keep the m moments and the m orthogonality identities in each lane as the entire retained information about its measure. In just lane 1 replace μ₁ by its positive m-point Gaussian quadrature measure, supported on the zeros of p₁. For completeness those zeros are simple and interior: otherwise multiplying p₁ by the product of its interior sign-changing factors would produce a nonzero fixed-sign polynomial with zero integral. The cardinal interpolation polynomials ℓ_i at those zeros give weights ∫ℓ_i dμ₁=∫ℓ_i² dμ₁>0, since ℓ_i²−ℓ_i is a multiple of p₁ with a quotient of degree <m. Polynomial division gives equality of the integrals of every degree ≤2m−1. All retained readings and orthogonality tests therefore agree, and the two histories coincide through clock 2m.

At clock 2m+1, G_{2m+1}−p₁² has degree <2m by monicity. The **actual minus comparison register** is exactly
$$
 U_{2m+1}-U^{\rm comp}_{2m+1}=4\int_0^1 p_1(u)^2\,d\mu_1(u)>0.
$$
This is the first observable defect and its exact size relative to this observer. The changed measure fails the full known beta-density law. The boundary pertains to what the finite record preserves; the full source law continues to select one path. At B=m the decoder gives all raw states in [B,2B) from B lane readings apiece. This realizes the finite shell exactly and preserves the need for an asymptotic occupation estimate on its selected real phases.

[Exact moment and boundary controls](window_probe.py) · [Receipt](window_receipt.json)
