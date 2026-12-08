# A growing prime-constrained frequency test on the original finite shells

Use the actual ordinary and shuffled empirical laws ν_B,ρ_B, with σ_B=ν_B−ρ_B. Fix a stride p≥1, a nonzero integer h and 0<κ<1/4. Let D=D(B)→∞ with pD≤κ log₁₆ B. Write e(x)=exp(2πix) and define the finite signed statistic

    C_B(h,p,D) = (2/D²) Σ_(d=1)^(D−1) (D−d) Re σ̂_B(h(16^(pd)−1)).

**Finite-shell theorem.** The original four-lane BBP source satisfies

    C_B(h,p,D) ≥ |ν̂_B(h)|² − O_(h,p,κ)(√(log(2D)/D)).

With any such horizon, base-16 normality of π is equivalent to C_B(h,p,D)→0 for every fixed positive h with 16∤h. This gives a simultaneous shell and lag limit. The [unweighted infinite-lag identity](ARITHMETIC_ECHO.md) has its own iterated limit. The triangular weights here supply the finite lower bound.

## The shifted path pays for its whole frequency sequence

For the actual shuffled readings z_k, the [finite clock filter](UNIFORM_CLOCK_FILTER.md) also gives, uniformly over fixed complex numbers |w_d|≤1,

    mean_k |D⁻¹ Σ_(0≤d<D) w_d e(h16^(pd) z_k)|²
        ≪_(h,p,κ) log(2D)/D.

Here is the stride and weight extension of that proof. Write z_k=16^(k+1)β+F(k)+O(B⁻¹ᐟ⁴), where F has derivative of size comparable to B⁻¹ᐟ⁴ throughout the shell and traverses T comparable to B³ᐟ⁴. On blocks of length m freeze F at its left endpoint and use Plancherel on the original sequence e(h16^(k+1)β), with a filter supported at the taps pd. The boundary costs O(pD/m+m/B). The squared outputs are bounded by the supremum of the squared trigonometric polynomial in those taps. As its phase parameter traverses the circle, its supremum is the same as for taps indexed by d (substitute t↦pt). For Haar input angle v, the factors e(h16^(pd)v) are bounded reverse martingale differences after removing the largest power of 16^p dividing h. Multiplying each by w_d e(dt) preserves the martingale differences and bounds each real and imaginary increment by one. The same mesh of D² phase values, derivative bound O(D²), and exponential moment estimate give an integrated squared supremum O(D log(2D)). Dividing by D² gives the term above. The periodic normalized squared supremum is Lipschitz in v with constant O_h(16^(pD)). Freezing and replacing the block Riemann sum by an integral cost O_h(16^(pD)mT/B). The initial source remainder costs O_h(16^(pD)B⁻¹ᐟ⁴). With m=⌊B^δ⌋ for fixed 0<δ<1/4−κ all the other errors are power-small up to logarithms. The monotone change of variables costs a bounded multiple of 1+1/T. All estimates are uniform in the chosen weights.

Now choose w_d to remove the phase of ρ̂_B(h(16^(pd)−1)), with w₀=0. Factor out e(−hz_k) and apply Cauchy–Schwarz to the shell mean. Thus the *mean of the absolute values* of these shifted coefficients for d=1,…,D−1, divided by D, is O(√(log(2D)/D)). The shifted path cannot on its own sustain the requested positive-density witnesses in this growing range.

## The ordinary path retains the bias

On the same shell the ordinary register a_k is within O(B⁻¹ᐟ⁴) of x_k=16^(k+1)β, uniformly. The points x_k obey x_(k+1)=16x_k modulo one exactly. Replacing a_k by x_k in any indicated character costs O_h(16^(pD)B⁻¹ᐟ⁴). Let v_j=e(hx_j) and W_k=D⁻¹Σ_(r<D) v_(k+pr). Expanding the square and shifting the summation window by at most pD clocks gives

    mean_k |W_k|² = 1/D + (2/D²)Σ_(1≤d<D)(D−d) Re ν̂_B(h(16^(pd)−1))
                   + O_h(pD/B+16^(pD)B⁻¹ᐟ⁴).

Indeed for r<s, v_(k+ps) times the conjugate of v_(k+pr) is e(h(16^(p(s−r))−1)x_(k+pr)). Jensen gives mean |W_k|² ≥ |mean W_k|² and mean W_k differs from ν̂_B(h) by O_h(pD/B+B⁻¹ᐟ⁴). Subtract the shifted estimate to get the theorem's inequality.

For necessity under normality, fix any shorter length L. Sliding an L-tap mean along each D-tap window changes it by O(L/D) after re-averaging (the terms are bounded). Jensen and shifting the chronological shell by at most pD then give

    mean_k |W_k|² ≤ mean_k |L⁻¹ Σ_(r<L) v_(k+pr)|² + O(L/D+pD/B).

For fixed L, base-16 normality of the physical orbit gives a limit 1/L by orthogonality of its distinct Fourier modes. Let L→∞. This proves the finite signed statistic tends to zero. Conversely vanishing forces the ordinary Weyl coefficients ν̂_B(h) to vanish on all primitive h by the lower bound. Stationarity of each limiting marginal supplies all higher 16-dilates, and the parent criterion gives normality. The limit result needs no rate of normality for the physical orbit.

For p=63 all terms tested are multiples of 37·73·43 and have v₂ exactly v₂(h). On a subsequence with |ν̂_B(h)|≥a>0, for sufficiently late B a positive fraction of the D−1 tested lags have Re σ̂_B≥a²/4: the weighted mean is at least 3a²/4 eventually, each entry is ≤2 and each triangular weight ≤2/D. This forces at least a²D/8 such lags, a conservative bound. Finite shells in the numerical receipt are far below the growing-window regime at stride 63. For example D=2 already requires B≥16^(126/κ); finite examples measure the registers but cannot test this asymptotic implication at that stride. The remaining source estimate is to bound C_B from above on the ordinary physical branch. [Lag and arithmetic controls](arithmetic_echo.py)

## One exactly rational statistic on dyadic shells

Take the original tent K(t)=16(1−16‖t‖)₊−1. Sum the preceding signed statistics with its Fourier weights. The result needs only pointwise evaluations of K,

    G_B = (2/(B D²)) Σ_(B≤k<2B) Σ_(1≤d<D) (D−d)
                [K((16^(pd)−1)a_k) − K((16^(pd)−1)z_k)].

This is a rational number on each shell. It uses B(D−1) pairs of tent evaluations, one ordinary and one shuffled, with no sum over pairs of clocks. This count describes evaluations once the registers are available. It does not bound the bit cost of the rational arithmetic. The weights w_h=16²[1−cos(2πh/16)]/(2π²h²) are positive exactly on 16∤h and sum to 15. The statistic equals Σ w_h C_B(h,p,D). For each fixed h the ordinary block mean square differs from C_B by o(1); both are uniformly bounded over all h as functions of B. By summability, their weighted sums differ by o(1) as well. Finite G_B may have either sign.

**Criterion.** π is base-16 normal if and only if G_(2^j)→0 as j→∞. Choose any admissible growing D at these dyadic shells and any one fixed p, including p=63.

For the forward implication the preceding theorem and dominated convergence suffice. For the reverse implication the weighted sum of the nonnegative ordinary block squares tends to zero. For each fixed primitive h, its individual block square thus tends to zero on these shells. Importantly this controls every partial shell: for B≤M≤2B,

    |Σ_(B≤k<M) v_k| ≤ B (mean_(B≤k<2B) |W_k|²)^(1/2) + O(pD).

Indeed averaging the left-endpoint sum over the p-spaced shifts changes at most 2pD terms, then apply Cauchy–Schwarz on the full shell. Summing completed dyadic shells geometrically and adjoining the final partial shell proves all prefix Weyl means vanish at h. Any multiple 16^r h has the same conclusion by a fixed chronological shift on the exact orbit x_k. It follows that x_k is equidistributed. The [ordinary source identification](../opposed_green_reflection/OBSERVER_INFORMATION.md) transfers this to base-16 normality of π. A vanishing proof for this explicit rational sequence remains open. The exact finite probe computes it on small shells by an independent digit-count formula and a modular stride recurrence.
