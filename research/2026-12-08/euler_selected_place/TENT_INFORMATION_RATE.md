# A signed excess on a selected shell costs a positive information rate

Use natural logarithms and the [prime-17 tape](PRIME17_TAPE.md) b_n=floor(U_n) mod 17. For each doubling shell take the empirical law of the right-infinite strings (b_n,b_{n+1},…) over all its starts. Along any weakly convergent subsequence write ν for this law's limit. It is stationary, since shifting a full shell changes two endpoints out of B. Its support lies on the allowed graph, since the true forbidden count is O(B/log B) and stationarity applies at all offsets. Write h(ν)=lim_m H_ν(b₀,…,b_{m−1})/m and δ=log 16−h(ν). These are properties of a limiting empirical observer law. They assign no independent random inputs to the original chronology.

**Theorem.** Let E be the limit of the normalized ordered signed PS far tent on this subsequence. Then E exists and

    δ ≥ c₁₆ E,        c₁₆ = (16 log 16−15)/225.

Thus positive signed occupation forces a linear, explicitly bounded entropy-rate deficit in the original integer observation channel. The proof covers diffuse biases as well as atoms.

First put d_i=(b_i+b_{i+1}) mod 17 on the allowed graph; it takes values 0,…,15. The L successive edge digits are determined by L+1 vertex labels, and along with the first vertex they determine those L+1 labels. The difference of the two finite block entropies lies between 0 and log 17, so the stationary digit law has the same entropy rate h(ν). Let μ be the circle-valued distribution of x=Σ_{i≥0}d_i/16^{i+1} modulo one. Along the chosen original shells its empirical completed phases tend to μ. Indeed the raw arithmetic has the exact telescoping representation from the tape theorem; truncating k digits has uniform O(16^(−k)) circle error, including on the finite original sequences where some κ=16. For fixed k the empirical digit blocks converge to those of ν. This proves the pushforward claim by uniform continuity.

For a translated grid let p_j(t)=μ([t+j/16,t+(j+1)/16)) on the circle, 0≤j<16. Keep the entire stationary digit future (d_1,d_2,…) and replace d_0 by a uniform independent digit. The relative entropy of the true joint law with respect to this comparison is exactly δ. Indeed H(d₀|d₁,…,d_k) is H(d₀,…,d_k)−H(d₁,…,d_k) and decreases to the entropy rate by stationarity. Conditional on any fixed future, the sixteen values of x in the comparison are equally spaced and have one representative in every half-open cell of any translated sixteen-cell grid. Passing to the cell index by the log-sum inequality then gives

    D(p(t) || uniform₁₆) ≤ δ

at every translation, including when a candidate hits an endpoint. The comparison only modifies a probability law used to measure predictive information.

For 0≤r≤16 one has r log r−r+1≥c₁₆(r−1)², with 0 log 0=0. For r>0 the ratio away from r=1 equals the Taylor integral ∫₀¹(1−t)/(1+t(r−1))dt, which decreases with r, reaching the claimed coefficient at 16. Insert r=16p_j(t) to obtain D≥c₁₆·16 Σ_j(p_j−1/16)². Finally the identity

    16 ∫₀¹ Σ_j(p_j(t)−1/16)² dt
       = ∬ [16(1−16‖x−y‖)₊−1] dμ(x)dμ(y) = E

follows by measuring the translations of a width-1/16 interval containing both x and y. The tent is continuous, including on its support boundary, so weak convergence of the product empirical laws gives the limit. Omitting the PS near pairs costs o(1) and transporting completed phases to the authenticated cofactor grid costs o(1), by Main XXVII. Integrating the preceding information bound proves the theorem. A point mass on a fixed orbit has E=15 and δ=log16; this verifies the normalization and shows why δ and E cannot generally be identified.

**A finite word that splits the models.** Let ν_m be the length-m vertex word law and λ_m the uniform allowed law. With P the reference transition matrix, a stationary marginal p satisfies TV(p,uniform)≤(16/15)√(δ/2): the conditional divergence bound and Pinsker give TV(p,pP)≤√(δ/2), whereas on zero-mass vectors P is a permutation times −1/16. Against a reference Markov path initialized at p, the length-m conditional divergence is at most (m−1)δ by the entropy chain rule and conditioning. Adjusting its initial distribution to uniform costs at most TV(p,uniform). Thus

    TV(ν_m,λ_m) ≤ [16/15+√(m−1)]√(δ/2).

If all subsequential laws maximize the entropy rate at log 16, this inequality gives the full word criterion on the actual observations, hence normality. If the genuine orbit is nonnormal there is a subsequential law and a finite word discrepancy bounded below by a positive constant, hence a strictly positive rate deficit. A stationary limit can pass every fixed bank selected in advance yet have a lower entropy rate, as the finite-order periodic controls in the [tape proof](PRIME17_TAPE.md) demonstrate for each prescribed bank. The open genuinely arithmetic direction is to lower-bound the entropy rate on every zero-seeded shell limit, or to upper-bound its signed energy by a different source-specific argument.

## One conditional entropy budget for all primitive frequencies

Use the same stationary edge digit law, μ, δ and c₁₆. Use e(t)=exp(2πit). Then

    c₁₆ Σ_{r=1}^{15} sup_{k≡r (mod 16)} |μ̂(k)|² ≤ δ.

Indeed, conditional on the future, write q_d for the true first-digit probabilities, X' for the future real phase in [0,1] from its specified digits, and F_r=Σ_d q_d e(rd/16). For k congruent to r, μ̂(k)=E[e(kX'/16)F_r]. Its squared magnitude is at most E|F_r|², a common bound for the entire residue. Finite character orthogonality gives Σ_{r=1}^{15}|F_r|²=16Σ_d(q_d−1/16)². The pointwise entropy inequality from the rate proof applied to q, followed by expectation, proves the assertion. All suprema can be taken together, with no independence between frequencies.

The nonconstant Fourier weights of the signed width-1/16 tent sum to exactly one on each nonzero residue modulo 16 and to zero on residue zero. The coefficients are nonnegative, with decay O(k⁻²). At the sixteen grid samples j/16 the kernel equals 15 for j=0 and −1 elsewhere. Taking the normalized discrete Fourier transform of those samples proves the residue sums by absolute convergence. Thus the bound covers the signed energy, with the stronger ability to choose the largest persistent mode in each residue. Repetition along a radix ladder need not spend a new bit at every rung.

**Exact diffuse check.** For independent identical digits with law p on 0,…,15, let a=Σp_j², t=Σ p_j p_{j+1 mod16}, and let M=Σ_{j,l}p_jp_l|j−l|/(16−a). For independent real draws X,Y from this digit law, E|X−Y|=M: condition on first digits; equal digits retain the scaled tail difference, and unequal digits fix its sign. In the circular tent, equal first digits give conditional positive weight 1−M. Neighboring first digits contribute only in the orientation selected by the future signed difference, with conditional mean M/2 in each direction. Other first digits contribute zero. Hence E=16[a(1−M)+tM]−1. Uniform digits give E=0, a constant digit gives E=15, and p₀=p₁=1/2 gives E=213/31 and δ=log8. The last value refines the lower bound 209/31 from the earlier diffuse [shoulder control](https://github.com/femboy2112/SUCC/blob/0fef4c27bd0191354959e0fa30a7808a6897d35f/research/2026-12-08/chronological_tent/SIGNED_OCCUPATION.md). These are comparison laws. Vanishing of δ on all genuine zero-seeded limits remains open.

**Cost of tracking the actual moving center.** On any subsequence supporting a limiting raw tape law, pass further if necessary so the ordered SP2 far tracking mass P_B has a limit P. The [previous signed occupation inequality](../chronological_tent/SIGNED_OCCUPATION.md) gives E≥85 sin²(π/16) P². Hence the very same limiting prime-17 tape has entropy-rate deficit at least c₁₆·85 sin²(π/16) P² nats per clock. This applies to persistent source tracking at positive pair density and puts a price on the observer's predictive assumption. It gives no positive-density assertion from the four finite clock pairs.
