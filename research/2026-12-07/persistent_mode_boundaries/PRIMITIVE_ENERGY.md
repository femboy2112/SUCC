# One persistent mode forces a polynomial amount of energy beyond its radix copies

Write b=16, e(t)=exp(2πit), zₙ={bⁿπ}, and W_B(h)=B⁻¹Σ_{B≤n<2B}e(hzₙ). The genuine unwrapped register Uₙ₊₁ starts from U₀=0 and includes the four signed taps through zero-based row n. Its shell transform is V_B(h)=B⁻¹Σ e(hUₙ₊₁). A frequency with b∤h is called radix-primitive here; this includes even h such as 2. Invariant-limit identities propagate a fixed h to hbʲ. The following result counts only separate representatives, on the actual finite source shell.

## A moving-resolution finite inequality

Choose any integer 1≤L≤⌊log_b B⌋, and set M=bᴸ and H=M/2. Fix a nonzero radix-primitive h. Let

    S_B(H)=Σ_{0<|k|<H, b∤k}|V_B(k)|²,
    D=[L|W_B(h)|−L(L−1)/B−2π|h|/(b−1)]₊²/(2L),
    E=√(2H)[2L/B + 2πH/(15B²)].

Then

    (√2/π) exp(D/2) ≤ √[1+(L+1)S_B(H)] + E.

**Positive-power amplification.** For any such resolutions with L→∞, along any sequence B→∞ with |W_B(h)|≥η>0 one has S_B(H)≥H^{η²/(2 log b)−o(1)}, with natural logarithm in the exponent. At L=⌊log_b B⌋ this is B^{η²/(2 log b)−o(1)}. In particular a subpolynomial bound S_B(H)≤B^{o(1)} on every sufficiently large shell would imply hexadecimal normality of π. This replaces the older all-frequency o(log B) sufficient condition with a weaker, primitive-only requirement. The same implication holds at any one prescribed diverging resolution H≤B/2 if S_B(H)≤H^{o(1)}, even H of order log B. Establishing such an upper bound from the actual four-tap coefficients remains open. Allowing a source-dependent, arbitrarily slow schedule gives an exact characterization: under normality every finite set of raw harmonics vanishes, so a diagonal choice L(B)→∞ makes S_B(H)→0. If a nonprimitive fixed harmonic survives, removing its fixed radix power costs only O_h(1/B). Uniform vanishing over dyadic shells implies prefix vanishing by geometric backward decomposition (or iterate the two-half prefix identity, allowing a constant rounding error per level).

**Proof, entropy from the observed phasor.** Let p_u be the shell masses of the M half-open equal digit cells. Spread each cell's mass uniformly inside that cell to obtain a measure σ. Its relative entropy against circle length is D(σ‖dx)=log M+Σp_u log p_u. Orient the unit real phasor f(x)=Re(ζe(hx)) so the observed mean is |W_B(h)|. The mean of f(bʲx) on the empirical measure differs from |W_B(h)| by at most 2j/B by shifting the shell. Moving a point within its cell changes it by at most 2π|h|bʲ/M. For the sum S=Σ_{0≤j<L}f(bʲx) this gives

    ∫ S dσ ≥ L|W_B(h)|−L(L−1)/B−2π|h|/(b−1).

Under circle length the digit preceding any fixed future is uniform. Conditional on bʲ⁺¹x, f(bʲx) has mean zero, since b∤h, and lies in [−1,1]. Its conditional exponential moment is at most cosh t≤exp(t²/2) by convexity. Integrating out these digits successively gives ∫exp(tS) dx≤exp(Lt²/2). Jensen applied to relative entropy (or the nonnegativity of entropy relative to the tilted density) now gives D(σ‖dx)≥t∫S dσ−Lt²/2. Optimize over t≥0 to get D(σ‖dx)≥D. Real-calibrated fixed moments thus force linearly growing word-entropy loss at a finite moving depth. This proof neither assumes independence of source digits nor needs a Shannon entropy limit.

**Proof, collisions and removal of the repeated copies.** Jensen gives Σp_u²≥exp[D(σ‖dx)]/M. The Fejér kernel K_H(t)=H⁻¹|Σ_{j=0}^{H−1}e(jt)|² is at least 4H/π² when ||t||≤1/(2H), by the elementary sine bounds. Two points in one cell have this distance. Positivity everywhere else and the Fourier expansion therefore give

    Σ_{|k|<H}(1−|k|/H)|W_B(k)|² ≥ (2/π²)exp(D).

For k≠0 uniquely write k=bʲs with b∤s. Shifting chronology costs |W_B(k)−W_B(s)|≤2j/B. For n≥B≥1 the literal source r(n)=(960n²+1208n+376)/∏_{l∈{1,4,5,6}}(8n+l) is positive and ≤1/n². The completed tail gives 0≤bⁿπ−Uₙ₊₁=Σ_{j≥1}b⁻ʲr(n+j)≤1/(15B²). Hence |W_B(s)−V_B(s)|≤2π|s|/(15B²). Replace each Fourier coordinate by V_B(s) and keep the zero coordinate one. The weighted ℓ² error is at most E. Each primitive representative occurs at most L+1 times. The triangle inequality proves the claim. At H≤B/2, E=o(1) while D≥Lη²/2−O_h(1) on the specified subsequence. Taking logarithms against log H=L log b+O(1) yields the exponent.

[Earlier critical-scale transport and radix-copy estimate](../../2026-11-06/epoch_critical_transfer/THEOREMS.md) · [Original four-tap polynomial](../scalar_twins/SPARSE_NORMALIZATION.md) · [Earlier entropy/collision approach](../../2026-11-08/lambert_entropy_forge/CLAIM_LEDGER.md)

## Complementary limit statement and a serious obstruction

For any radix-invariant limiting measure μ let h(μ) be its standard digit entropy rate in bits and Δ=log₂ b−h(μ). The same Fejér/collision calculation on the stationary cell masses, using H(cell)=L h(μ)+o(L) in bits and exact copying μ̂(bk)=μ̂(k), gives Σ_{0<|k|<bᴸ/2,b∤k}|μ̂(k)|²≥2^{LΔ−o(L)}/(L+1)−1/(L+1), up to an absolute positive constant on the exponential term. This is an iterated-limit result; the preceding finite inequality directly prices the shell when L grows with B.

A subpolynomial estimate at moving resolution is a sufficient source theorem. There are normal inputs with near-maximal critical-scale energy along sparse shells. Take any normal stream, choose very sparse Bⱼ tending to infinity, e.g. Bⱼ=16^{2ʲ}, and replace the first floor(Bⱼ/log Bⱼ) digits after position Bⱼ by zeros. The changed positions have density zero, preserving every fixed word frequency. At least a constant times Bⱼ/log Bⱼ orbit readings in that shell now lie in the first cell of depth L (discard L clocks at the end of the run). The Fejér lower bound alone gives energy ≫Bⱼ/(log Bⱼ)². Removing the repeated radix copies as above leaves primitive completed energy ≫Bⱼ/(log Bⱼ)³. This obstruction concerns generic normal sources; the designated BBP source would need its own estimate. It explains why a large finite energy reading cannot by itself certify persistent bias at a fixed mode.

[Reproducible exact arithmetic controls](primitive_energy.py)
