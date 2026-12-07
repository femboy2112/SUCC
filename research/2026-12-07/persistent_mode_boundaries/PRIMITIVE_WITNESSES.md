# Persistent modes force distinct lag frequencies inside prescribed odd congruences

Use the completed orbit zₙ={16ⁿπ}, raw four-tap state Uₙ₊₁, and integer shells B≤n<2B from [the energy bound](PRIMITIVE_ENERGY.md). The following is a direct consequence of chronology, valid with any real orbit in place of π. Only the final, raw measurement uses the BBP source.

## Finite, protocol-preserving witness

Write e(x)=exp(2πix), W_B(k)=B⁻¹Σe(kzₙ), and η=|W_B(h)|, where 16∤h. For stride s≥1 and integer M≥2, put a=s(M−1)/B and w_d=2(M−d)/(M(M−1)). Then

    Σ_{1≤d<M} w_d Re W_B(h(16^{sd}−1))
        ≥ [M(η−a)₊²−1]/(M−1)−2a.

For the original BBP register the same bound holds, with a further loss at most 4π|h|/(15B²), for the directly computable average

    Γ_B(h,t) = B⁻¹ Σ_{B≤n<2B} e(h(Uₙ₊ₜ₊₁−Uₙ₊₁)),  t=sd.

**Proof.** At each base clock average the M unit phasors e(hzₙ₊ⱼₛ), 0≤j<M. Its shell mean has modulus at least (η−a)₊ by the 2js/B endpoint bound. Jensen bounds its mean squared modulus from below by (η−a)₊². The Gram expansion groups off-diagonal terms by index difference d. A pair (j,j+d) contributes the lag character measured on the shell shifted by js. Moving every pair back costs at most 2a per averaged pair. Diagonal terms contribute 1/M. Rearrangement proves the displayed estimate. For the raw state, |16ⁿπ−Uₙ₊₁|≤1/(15B²) for all n≥B. Subtract the two unwrapped readings and use the character's 2π|h| Lipschitz bound. This transfer cost stays independent of t. Multiplying a single raw reading by 16ᵗ−1 would incur a much larger error.

For large B and fixed s, choosing M first as a function of η forces a directly testable positive lag correlation. Taking M of order √(B/s) for fixed h,s yields polynomially many candidate lags with the same genuine base shell. More precisely if η≥η₀>0, M→∞ and sM/B→0 then the liminf fraction of successful lags among 1,…,M−1 with Re Γ_B≥η₀²/2 is at least η₀²/(4−2η₀²). Indeed the bound gives weighted successful mass at least (η₀²/2−o(1))/(1−η₀²/2), and every w_d≤2/M. With d≤B^{1−ε} one can thus force ≫B^{1−ε} distinct labels at one biased shell, but their sizes can grow like 16^{sB^{1−ε}}. The [moving-resolution bound](PRIMITIVE_ENERGY.md) gives a different payoff inside |k|≤B/2.

## Infinite native frequencies and odd alignment

Parallel [#740, FW-01–03](https://github.com/femboy2112/SUCC/blob/5b94defe64b976ec46d90cabc905388346d5f46c/research/2026-12-07/interferentia_firewall/PRIMITIVE_RESONANCE.md) also derives stationary lag proliferation and a finite commutator count. Here the finite calculation follows the every-tick delayed registers, and the common-subsequence version applies at any fixed stride.

Take a biased subsequence of shells and a weak limit μ, further restricting the subsequence as needed. Shifting chronology by one shows μ is invariant under T(x)={16x}; continuous characters pass to this limit. Let η=|μ̂(h)|>0. For **each fixed s≥1**, the set

    A_s={d≥1 : Re μ̂(h(16^{sd}−1)) ≥ η²/2}

has lower Banach density at least η²/(2−η²). In particular its gaps are bounded for this μ,h,s. No independence of the resulting characters is required.

**Proof.** Let U be composition by T in L²(μ), an isometry, and let f=e(hx). Then μ̂(h(16^{sd}−1))=⟨U^{sd}f,f⟩ with the inner product linear in its first variable. The Hilbert-space mean ergodic theorem for Uˢ gives length-N averages converging to ⟨P_s f,f⟩=‖P_s f‖²≥η², since constants belong to its fixed subspace. The convergence is uniform over the starting lag: the shifted average is U^{as} applied to the unshifted average, and U^{as} fixes P_s f. For a real-valued quantity bounded above by one with mean ≥η²−o(1), the fraction ≥η²/2 is at least η²/(2−η²)−o(1). This proves the assertion for every interval of sufficiently large length.

All indices h(16^{sd}−1) are primitive in the radix sense, are distinct in absolute value for different d, and retain their signal on the same subsequence. For any odd Q, set s=ord_Q(16), with s=1 if Q=1. Every one of these indices is divisible by Q. In particular ord₃₇(16)=9, ord₄₃(16)=7, and ord₇₃(16)=9. Stride 63 hits all three simultaneously. At arbitrary odd moduli and arbitrarily high dyadic precision, one can pick a diagonal sequence of witnesses with k divisible by every fixed odd prime power eventually and k≡−h modulo every fixed power of 2 eventually. For instance choose Q_j as the product of the first j odd primes, each raised to j, and increasing exponents s_j d_j from the theorem. This is an arithmetic routing statement about possible witnesses. It gives no distinct entropic meaning to the primes 37, 43 or 73. Applying this argument to an exponentially increasing shell-specific modulus is a separate proposition: the finite estimate pays sM/B, so a large multiplicative order can exhaust its endpoint budget.

**One coherent set of clocks.** A stronger statement uses *any* infinite prescribed set of clocks. For each 0<ε<η² it contains an infinite sequence t₁<t₂<⋯ for which every pair i<j has

    Re μ̂(h(16^{tⱼ−tᵢ}−1)) ≥ η²−ε.

Color a pair good when it meets this inequality. For any m clocks, the phasors e(h16ᵗx) all have mean μ̂(h). The squared norm of their average is at least η². If all pairs were bad, their Gram expansion would give a strict upper bound 1/m+(1−1/m)(η²−ε), impossible as soon as (m−1)ε≥1−η². Therefore every infinite subset contains a vertex with infinitely many good neighbors: if every vertex had finitely many, repeatedly discarding its good neighbors would build arbitrarily large all-bad sets. Choose a vertex with infinitely many good neighbors, restrict to its later good neighbors, and repeat. For prescribed times 63·2ʲ, all positive differences are distinct by their 2-adic valuations, and every resulting lag frequency is divisible by 37·43·73. The construction forces a common collection of mutually compatible correlations. Their information content can still come from one invariant component.

**Recovering a mode visible only to a clock-conditioned observer.** In the stationary stride-four joining of [GO-04/05](https://github.com/femboy2112/SUCC/blob/a43bfa0a0cbfa4f59dd09ba7737ace36e800978a/research/2026-12-07/interferentia_global_observer/OBJECTIVE_CLOCK.md), the completed return S advances under S↦βS, β=16⁴; the binary clock c advances by one and the macro clock u stays fixed. Let F=e(hS) and g_m=E[F|u,c mod 2ᵐ]. For s divisible by 2ᵐ all functions of this finite-residue/macro field are fixed by the stride-s dynamics. Consequently the lag-average limit for Re E[e(h(β^{sd}−1)S)] is at least ‖g_m‖², even when E[F]=0. The g_m tend in L² to E[F|u,c], so this witnesses any surviving clock-conditioned signal by genuine *unconditioned* two-time correlations at an aligned stride. The clique proof also goes through with η² replaced by ‖g_m‖² on prescribed clocks in sℕ: the projection of every delayed F to this subspace is g_m. Clock alignment can be combined with an odd divisibility constraint by taking a common multiple of the two stride requirements. This application concerns the stride-four return phase and its own [raw/completed calibrations](https://github.com/femboy2112/SUCC/blob/a43bfa0a0cbfa4f59dd09ba7737ace36e800978a/research/2026-12-07/interferentia_global_observer/GLOBAL_FRAME.md); the every-tick four-tap tail constant above belongs to the original orbit.

**Independent radix control.** On the circle put equal masses on j/15 for j=0,1,2,3,4. Each is a fixed point of T. Its first Fourier coefficient is nonzero by the geometric sum, while every coefficient at 3ʳ, r≥1, vanishes by the same sum over the fifth roots. This law occurs along an actual orbit: concatenate the five runs of digits 0ᵐ,1ᵐ,2ᵐ,3ᵐ,4ᵐ for m=1,2,… in base 16. At fixed word length l, only O(l√N) clocks within a prefix N cross a boundary, and the five constant words have proportions tending to 1/5. Continuous character averages converge to the stated circle law. Thus a single real stream can force native lag descendants while killing an entire multiplicatively independent radix ladder.

[Exact group-ring, arithmetic-order and BBP controls](primitive_energy.py)
