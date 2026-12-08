# A direct zeta(−1) calibration of the selected BBP pair test

Use the original four injections, zero seed and unwrapped rational register U_n of EG-02. For B≥1 take x_i={U_i}, B≤i<2B, and put d_ij=‖x_i−x_j‖ on the unit circle. Define the following rational number, with ordered pairs including the diagonal.

    C_B = 1/6 − B⁻² Σ_{i,j} d_ij(1−d_ij).

**Theorem.** Base-16 normality of π is equivalent to C_B→0 over integer B→∞. At every finite B one has C_B≥1/(6B²). For dyadic B and any common odd denominator H of the raw phases, one has the sharper bound

    C_B ≥ 1/(6B²) + (B²−1)/(6B²H²).

The reference 1/6 is the exact Bernoulli value B₂(0)=−2ζ(−1). No Euler product is evaluated outside its convergence domain. This use of ζ(−1) is at the original reciprocal forcing and on the selected chronological pairs. It complements its occurrence in the unweighted analytic continuation at spectral exponent −2. The limiting criterion alone is a reformulation. The results below give a finite, two-sided comparison to the 16-cell observable, an exact rational rank computation and a strict lattice correction.

## Proof by Fourier series and sorting

The continuous periodic kernel b(x)=B₂({x})=1/6−‖x‖(1−‖x‖) is 1-Lipschitz in circle distance and has zero mean. Its coefficient at integer h≠0 is 1/(2π²h²), by two integrations by parts. Hence its energy C(μ)=∬b(x−y)dμ(x)dμ(y) is the positive sum Σ_{h≠0}|μ̂(h)|²/(2π²h²). A probability measure has zero energy exactly when it is Haar, by uniqueness of Fourier coefficients. The actual completed phases are {16ⁿπ/16}, individually at circle distance at most the real tail T_n from x_n, with T_n=O(n⁻²) by the four injections. The energies of the two empirical laws differ by O(B⁻²). Weak convergence on all doubling shells is equivalent to prefix equidistribution. One direction follows by subtracting prefixes. For the other, repeatedly bisect a prefix counted backwards, rounding at each step, then make the remaining initial segment arbitrarily small relative to the prefix. Compactness and the continuous kernel now give the assertion. [Bernoulli series](https://dlmf.nist.gov/24.8) · [Zeta integer arguments](https://dlmf.nist.gov/25.6)

Sort the B rational phases as x_(1)≤…≤x_(B), with ties in any order. Set u_j=x_(j)−j/B and let ū be its mean. Then exactly

    C_B = 1/(6B²) + (2/B)Σ_j(u_j−ū)².

Indeed for i<j use the unsigned linear difference x_(j)−x_(i) in d(1−d), which is invariant under d↦1−d. Its sum over i<j is Σ_j(2j−B−1)x_(j); the sum of the squared differences is BΣ_j(x_(j)−x̄)². Substitution gives the formula. Equality in the first bound holds just for rotated equally spaced configurations. This is a rescaling of the classical circular Watson statistic. Sorting costs O(B log B) comparisons and the variance takes O(B) rational operations; rational bit lengths still matter. [Watson, *Goodness-of-fit tests on a circle*, 1961](https://doi.org/10.1093/biomet/48.1-2.109)

All raw register denominators are odd: the two even-address contributions in r(n) combine to −(3n−1)/[(2n−1)(4n−1)]. Write x_(j)=k_j/H. For dyadic B, the B numbers BH u_j=B k_j−jH have different residues modulo B, since H is odd. B distinct integers have variance ≥(B²−1)/12: sort them, use differences at least as big as the corresponding rank differences, and sum the squared pair differences. Applying this to the preceding variance formula gives the claimed correction. For H≥B coprime to B it can be attained among grid configurations by taking k_j=⌊jH/B⌋ for j=0,…,B−1. The lower bound tends to zero and supplies no obstruction to normality.

## Finite comparison with the signed tent

Put b₀=16, w=1/b₀. The normalized signed tent K(x)=b₀(1−b₀‖x‖)₊−1 is the exact second difference

    K(x)=b₀² [ b(x)−(b(x+w)+b(x−w))/2 ].

Use the piecewise quadratic formula for b, or its Fourier series. Write E(μ)=∬K(x−y)dμ² and T(x)=16x mod 1. On modes divisible by 16 the second difference vanishes; the sum of their contributions to C is 16⁻² C(T_*μ). On other modes, 1−cos(2πh/16) lies between γ=1−cos(π/8) and 2. Hence

    γ [256 C(μ)−C(T_*μ)] ≤ E(μ) ≤ 2 [256 C(μ)−C(T_*μ)].

This is valid for every probability on the circle. For the actual raw shell the following finite comparison uses only the known rational kicks:

    γ [255 C_B−ε_B] ≤ E_B ≤ 2 [255 C_B+ε_B],
    ε_B=(B−1)/(2B²)+(2/B)Σ_{i=B}^{2B−1} |r(i+1)|.

To prove it, couple T x_i with x_(i+1) in chronological order before sorting. Their distances are at most |r(i+1)|, so the energy change costs at most twice the mean displacement. Shifting the shell one tick then replaces just one point. The self-pair contributes no change and the kernel range is 1/4, which gives the first term in ε_B. A zero lower bound is also available by Fourier positivity. This finite comparison concerns all ordered raw pairs. Removing an o(B²) mask changes the normalized bounded statistics by o(1), and the Main XXVII far mask has this property. [Selected tent and near-pair conventions](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md)

**Debt.** Arithmetic must upper-bound the variance of the sorted u_j for the actual source. A locked seed has persistent limiting C=1/6. Uniform grids attain the universal finite floor, while an odd grid can force the strictly positive finite correction even with nearly uniform ranks. Neither finite saturation nor a long negative-moment lock pays the asymptotic variance estimate.
