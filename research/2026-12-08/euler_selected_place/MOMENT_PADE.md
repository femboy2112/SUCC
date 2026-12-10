# What exactly 2k unlabeled BBP moments buy

Use u=t⁸ on [0,1] and the positive measure dμ equal to the pushforward of P(t)dt, P(t)=4−2t³−t⁴−t⁵=(1−t)(t²+2)(t²+2t+2). Its moments μⱼ=∫uʲdμ are the authentic rational four-lane totals r(j+1). The target is x=∫dμ/(16−u)=π/16. Assume the observer has only the 2k scalar entries μ₀,…,μ₂ₖ₋₁ and positivity/support as prior information. A retained, labeled decomposition into four analytic lane laws is a strictly stronger instrument. The following theorem prices the two descriptions separately. [Source normalization and Main XXVII conventions](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md) · [Signed Chebyshev comparison in #754](https://github.com/femboy2112/SUCC/pull/754)

**Sharp finite interval.** Write Gₖ(μ) for the k-node Gaussian approximation of x. Compute the monic degree-k polynomial p orthogonal to degrees 0 through k−1 using the rational Hankel moment equations. Then

    Gₖ(μ) = [∫(p(16)−p(u))/(16−u) dμ]/p(16),
    x−Gₖ(μ) = min_{deg h≤k, h(16)=1} ∫ h(u)²/(16−u) dμ > 0.

For the first formula divide the difference polynomial explicitly; it has degree k−1. For the second, the minimizer is h=p/p(16): every admissible variation is (16−u) times a polynomial of degree at most k−1, so the cross term integrates to zero. Also the integral of (h−h²)/(16−u) vanishes by the same orthogonality, giving the first displayed error. The roots of p are simple and interior: if its sign-changing interior roots were fewer than k, their product of linear factors would have degree <k and multiply p to a fixed-sign, nonzero polynomial on the support. Thus p(16)≠0. This construction is the Gaussian (subdiagonal Padé) lower bound for the Stieltjes transform. All its arithmetic can be rational.

Set ν=u(1−u)μ and G₀=0. A paired upper endpoint is

    G⁺ₖ = (μ₀−μ₁)/16 + μ₁/15 − Gₖ₋₁(ν)/(16·15).

This uses exactly the same 2k scalar moments. Indeed the straight line through the endpoint values of 1/(16−u) exceeds that function by u(1−u)/[16·15·(16−u)]. Integrating proves the upper bound including strictness for the BBP density.

Both endpoints are attained by positive measures on [0,1] with those same 2k moments. For the lower endpoint use the roots of p, with interpolatory quadrature weights integrating the degree <k cardinals. Division by p establishes exactness through degree 2k−1; testing each squared cardinal gives positive weights. The resulting finite measure integrates the displayed rational approximant exactly. For the upper endpoint use 0,1 and the k−1 roots of the monic polynomial p* orthogonal for ν. Divide any polynomial of degree ≤2k−1 by u(1−u)p*; the quotient is orthogonal and the remainder is integrated by interpolation. Endpoint weights are positive by testing the degree-(2k−1) polynomials (1−u)p*² and u p*². Interior weights are positive by testing u(1−u)[p*(u)/(u−ξ)]² at the interior node ξ. The associated ν is the Gaussian quadrature measure for ν, so the displayed upper endpoint is attained. For k=1 the endpoint-only quadrature has the same interpretation. Convex mixtures fill the entire interval. This is an information bound for the declared positive moment class at the actual supplied moment values.

**No gain in the leading exponent per unlabeled tap.** Write Aₖ=Tₖ(31), ρ=31+√960. There are constants c,C>0 independent of k such that

    c k⁻⁴ Aₖ⁻² ≤ x−Gₖ(μ) ≤ G⁺ₖ−Gₖ(μ) ≤ C Aₖ⁻².

For the upper bounds try the normalized Chebyshev polynomial Tₖ(2u−1)/Aₖ in the minimum. For the complementary ν-error use degree k−1, with Aₖ/Aₖ₋₁ uniformly bounded (the single k=1 case is finite). For the lower bound the BBP density of μ/(16−u) in u is at least (1−u)/256, from P(t)≥4(1−t)≥(1−u)/2 and dt/du≥1/8. Markov's polynomial inequality gives |h′|≤2k²‖h‖∞ on [0,1]. From a maximum take an interval of length 1/(4k²) to one side inside [0,1]; there |h|≥‖h‖∞/2. Its integral against 1−u is at least half the squared length. Finally Chebyshev alternation gives ‖h‖∞≥1/Aₖ for h(16)=1. These yield the lower bound even for the authentic source, without any asymptotic theorem on orthogonal polynomials. [Classical Markov inequality](https://encyclopediaofmath.org/wiki/Markov-Bernstein-type_inequalities)

Thus log(x−Gₖ)=−2k logρ+O(log k), and the optimal positive-moment interval has the same rate. Applying the interval at target n multiplies its width by 16ⁿ. If m=2k=n+F, the sharp leading transition for enclosing 16ⁿx to a whole Hₙ⁻¹ width is F/n=(2+log16)/logρ−1≈0.15646578, using log Hₙ~2n and strict margins on either side. The equality case depends on subleading terms. One cannot charge only k observations for this scalar Padé construction; its orthogonality equations need the moments through degree 2k−1. A known Jacobi equation for each separated lane can determine its denominator without observing those extra scalar moments. The positive-measure ambiguity just exhibited includes measures outside that structured four-lane family, and therefore provides no lower bound on the stronger observer.

**Bit cost and exact cancellation.** Let D=lcm(1,…,16k), which clears the input moments. The same lower endpoint is lᵀB⁻¹l, where lᵢ=μᵢ and Bᵢⱼ=16μᵢ₊ⱼ−μᵢ₊ⱼ₊₁ for 0≤i,j<k. This follows by minimizing ∫[1−(16−u)q(u)]²/(16−u)dμ over degree <k. B is positive definite, and the reduced denominator divides D det(DB). The diagonal bound Bᵢᵢ≤16μ₀ and Hadamard's inequality give log denominator O(k²), since log D=O(k). The same argument for ν in dimension k−1 works for the upper endpoint, allowing the fixed multiplier 240. The real error bound supplies no automatic binary signature. Already k=1 gives v₂(G₁)=−1 and v₂(G⁺₁)=−4. In finite fixtures the denominators at k=14 were 1822 and 1764 bits; source-specific all-order 2-adic bounds are open for these endpoints.

For any rational-coefficient polynomial H, exact division gives

    ∫ H(u)/(16−u) dμ = H(16)x − ∫[H(16)−H(u)]/(16−u) dμ.

The last term is rational for every such H, including a denominator chosen rationally from input moments. Irrationality of x therefore forbids a zero remainder with H(16)≠0. A polynomial may annihilate scalar source moments exactly while preserving the 16 eigenvalue; annihilating the uncompensated Green remainder is a distinct condition. No finite rational filter achieves the latter with nonzero eigenmode. The selected-winding occupation estimate remains separate from either real enclosure.

[Exact rational source and extremal-measure controls](moment_pade.py) · [Finite receipts](moment_pade_receipt.json)
