# A uniform Fourier bound for the observer's advancing clock

Set b=16, e(t)=exp(2πit). On true limiting shell laws the projected coordinate X and the innovation I obey (bX,I)≡(X,I) in distribution, with I Haar. Write ρ for the law of X+cI, c a fixed nonzero integer (c=10 in the scalar shuffle). For z on the circle let

    W_(N,h)(z) = N⁻¹ Σ_(s=0)^(N−1) e(h b^s z),       h∈ℤ, h≠0.

There is a universal constant C such that, at every N≥1 and uniformly in h,

    ∫ |W_(N,h)(z)|² dρ(z) ≤ C log(2N)/N.

Thus the expected inverse-rotor energy of the N observations {b^s z} relative to Haar is at most (C/6) log(2N)/N, summing the nonnegative Fourier weights. The same probability and Borel–Cantelli argument used for the [normal-points theorem](SHUFFLED_NORMAL_POINTS.md) now works on N=j². The observed distributions of the two finite scalar paths require their own transfer estimates below. The constant in the bound is uniform over all choices of the conditional b-invariant laws of X; dependence between X and I is allowed.

## Why no invariant choice can follow all the phases

Write a_s(i)=e(ch b^s i), M_N(i)=sup_t |Σ_(s<N) a_s(i)e(st)|. Conditional on I=i, the law μ_i of X is invariant under x↦bx at almost every i. Under this law the sequence f_s(x)=e(h b^s x) has stationary autocorrelations r(j). Its spectral measure has mass one because |f_s|=1. Consequently

    ∫ |Σ_(s<N) a_s(i) f_s(x)|² dμ_i(x) ≤ M_N(i)².

An elementary proof uses the positive densities m⁻¹∫|Σ_(k<m) f_k(x)e(−kt)|² dμ_i(x) dt. They have total mass one, and each fixed Fourier coefficient tends to the corresponding autocorrelation as m→∞ (the factor is 1−|j|/m). Integrating the finite trigonometric polynomial |Σ a_s(i)e(st)|² and taking the limit proves the bound.

For uniform i, factor ch=b^a r with b∤r. The functions e(r b^(s+a)i) are bounded reverse martingale differences: given b^(s+a+1)i mod 1 the b preimages are equally likely and their r-character sums to zero. Reversing their finite order gives ordinary bounded martingale differences even after multiplying by fixed phases e(st). The increments of each real or imaginary part lie in [−1,1]. Thus at fixed t,

    Pr_i(|Σ_(s<N)e(ch b^s i+st)|>u) ≤ 4 exp(−u²/(4N)).

For instance, each centered real increment has conditional exponential moment at most cosh(v)≤exp(v²/2), by convexity on [−1,1]. Iterate the moment estimate and apply Markov to each sign of each part. The derivative of the polynomial in t is bounded by πN². A uniform mesh of N² points therefore approximates M_N from below with absolute error at most π. A union bound, followed by integration of the tail above a constant times √(N log(2N)), gives ∫M_N² di ≤ C N log(2N), independently of ch≠0. The same bound with a sufficiently large constant and Borel–Cantelli yields M_N(i)=O(√(N log(2N))) for almost every i for all N; each fixed ch is covered simultaneously by countable intersection, with the starting index allowed to depend on i,ch. No stationarity of the chronological innovations is used in the finite statements below. [Martingale concentration](https://ocw.mit.edu/courses/15-070j-advanced-stochastic-processes-fall-2013/4644bbdc15d6af2f574535aa5479ecba_MIT15_070JF13_Lec12.pdf)

## A deterministic finite-window inequality

The following bound applies to a finite source whose real observation has the form

    z_k=b^(k+1)β+F(k)+O(ε_B),   B≤k<2B,

for a fixed real β and differentiable monotone F. Absolute errors are uniform in k; integer translates do not affect the conclusion. At a nonnegative integer digit offset L set φ(x)=b^L F(x), T=|φ(2B)−φ(B)|>0, and suppose a T/B≤|φ′(x)|≤A T/B throughout the interval for fixed a,A>0. For any 1≤N≤m≤B, any integer h≠0,

    B⁻¹Σ_(B≤k<2B) |W_(N,h)(b^L z_k)|²
       ≪_(a,A) (1+T⁻¹) log(2N)/N
               + |h| b^(L+N) ε_B + |h| b^N m T/B + m/B + N/m.

No equidistribution or independence of b^kβ is required.

To prove it, divide the shell into blocks of m consecutive clocks and discard the last incomplete block, costing ≤m/B in the normalized mean. Freeze φ(k) at the left endpoint φ₀ of each block. Replacing W by this frozen approximation costs O(|h|b^(L+N)ε_B + |h| b^N m T/B) uniformly, using the elementary character Lipschitz bound. Squaring changes the error by at most a further factor two. Inside the block, the remaining normalized expression has terms a_s=e(hb^s φ₀) times u_(k+s)=e(hb^(k+s+1+L)β). Truncate u to the m+N−1 needed clocks and extend by zero elsewhere. Fourier Plancherel for this finite convolution bounds the sum of squared unnormalized outputs on the block by (m+N−1) sup_t |Σ a_s e(st)|². This is a bound for every bounded input sequence, including the single specified β.

Let V(v)=N⁻² sup_t |Σ_(s<N) e(hb^s v+st)|². It is ≤1, is 1-periodic, has Haar integral O(log(2N)/N) by the martingale estimate, and is Lipschitz with constant O(|h|b^N) by the triangle inequality for squared moduli. Replacing V(φ₀) in the block Riemann sum by its continuous average therefore costs O(|h| b^N mT/B); the extra block-end convolution cost is O(N/m). By monotone change of variable the normalized integral of V(φ(x)) over [B,2B] is at most (⌈T⌉/(aT))∫₀¹V(v)dv, since φ traverses an interval of length T and |φ′|≥aT/B. This estimate works even when φ traverses less than one turn. It proves the claimed inequality.

## On the actual four-lane source

Use [the genuine drifts and path normalizations](SHUFFLED_CLOCK_WINDOWS.md). In that notation the two paths have the same β=15π/16. The shuffled path z_k has F(x)=150C x^(3/4)−150π/64, ε_B=O(B^(−1/4)); the ordinary path a_k has F(x)=−12C x^(−1/4), ε_B=O(B^(−1/2)), where C>0 is the actual lane constant from #758. Both derivatives satisfy the monotone bounds above with fixed a,A.

1. **Shuffled, starting immediately.** Let L=0 and N=⌊κ log_b B⌋ for 0<κ<1/4. Here T is comparable to B^(3/4). Choose m=⌊B^δ⌋ with 0<δ<1/4−κ. The finite inequality is O_κ(log(2N)/N) uniformly for 1≤|h|≤N, since all remaining terms are power-small up to logarithms.
2. **Ordinary, starting at the crossover itself.** Choose 1/4<β₁<1/2, L=⌊(log_b B)/4⌋ and N=⌊β₁ log_b B⌋−L. Here T is bounded above and below by strictly positive constants, including the floor in L; T need not tend to infinity. Choose m=⌊B^δ⌋ for any small fixed δ>0 with δ<1−(β₁−1/4). Then |h| b^(N+L)ε_B ≪ N B^(β₁−1/2) and |h| b^N m T/B ≪ N B^(β₁−1/4+δ−1). Again the mean square is O_(β₁)(log(2N)/N), uniformly for |h|≤N. The same argument applies at any fixed later starting exponent α∈(1/4,β₁) with L=⌊α log_b B⌋ and the same upper depth, since b^N T≪ B^(β₁−1/4).

By the Erdős–Turán inequality with cutoff N, followed by Cauchy–Schwarz in k, both conclusions give shell mean star discrepancy O((log(2N))^(3/2)/√N). In particular for any fixed ε>0, words of length at most (1/2−ε)log_b N have relative frequency error tending to zero in shell probability, uniformly over those words. At a single frequency the bound gives Pr_clock(|W|>η)≪ log(2N)/(Nη²) for fixed η>0. In the limiting-law version any domination of these exceptional-event probabilities with amplification o(N/log N) and additive o(1) would transfer vanishing at fixed η to the ordinary law.

The explicit inequality can handle a slightly earlier ordinary start when T tends to zero, with the penalty 1/T. For the whole observed window to remain uniformly close to the original real orbit under the supplied tail bound would require b^N T→0. The concentration bound from the first term instead needs N T/log(2N)→∞ when T→0. These two requirements cannot hold together as N grows. Thus the crossover refinement improves the measurement on true rational BBP readouts while leaving the ordinary real digit occupation open. The locked limiting example X=0, I Haar has perfectly normal shifted points while its invariant ordinary law has a fixed real digit, so the time-average estimate for the shifted path alone cannot settle the source selection.
