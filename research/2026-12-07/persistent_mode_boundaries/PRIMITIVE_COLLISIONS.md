# One width detects every persistent primitive mode on the BBP rational states

Write xₙ={Uₙ₊₁} for the literal zero-seeded four-tap reading at row n, on the B clocks B≤n<2B. Let d(x)=min_{j∈ℤ}|x−j|. Then hexadecimal normality of π is equivalent to a single exact-arithmetic limit on all integer shells B→∞:

    A_B(16) = (16/B²) Σ_{n,m} (1−16d(xₙ−xₘ))₊ − 1  →  0.

Each summand is rational. Every finite value is nonnegative. In particular the outstanding estimate is an upper bound 1+o(1) for the positive sum before subtracting one. The diagonals contribute 16/B. Equivalently the required off-diagonal estimate is (2/B²)Σ_{d=1}^{B−1}Σ_{n=B}^{2B−d−1} Λ_{1/16}(xₙ₊d−xₙ)≤1+o(1), since positivity of the squared-window statistic gives the reverse asymptotic lower bound. Each pair subtracts two authentic chronological register readings. A rotated width-1/16 window samples continuously many origins. The single fixed partition into 16 digit bins leaves additional possibilities.

## The integrated observer and its Fourier spectrum

Let μ_B be the probability law giving mass 1/B to each xₙ. Write τ_a for translating a measure by a, and Pμ=(1/16)Σ_{j=0}^{15}τ_{j/16}μ. This is the projection onto the measures invariant under translation by 1/16. Set f=μ_B−Pμ_B. For M=16ᴸ, L≥1, put δ=1/M and define

    A_B(M)=M²∫₀¹ |f([t,t+δ))|²dt,
    Λ_δ(x)=(δ−d(x))₊ / δ².

For a.e. t the 16 translates of [t,t+1/16) partition the circle, so at M=16 the integrand is (16μ_B([t,t+1/16))−1)² after scaling. In general the Fourier coefficient of f is V_B(k)=B⁻¹Σe(kxₙ) at 16∤k and zero elsewhere. The normalized window has Fourier magnitude |sinc(πk/M)| with sinc(v)=sin(v)/v. Parseval gives the exact identity

    A_B(M) = Σ_{16∤k} sinc²(πk/M) |V_B(k)|²
           ≥ (4/π²) Σ_{0<|k|<M/2, 16∤k}|V_B(k)|².

The equality follows by ordinary Fourier analysis of a bounded piecewise constant function. On the indicated passband |sin(v)/v|≥2/π. In particular the [moving-resolution lower bound](PRIMITIVE_ENERGY.md) applies to this nonnegative rational quantity. Along any subsequence with a persistent fixed primitive bias η, it grows at least as M^{η²/(2 log 16)−o(1)} for any prescribed M→∞, M≤B. An upper bound A_B(M)≤M^{o(1)} at one such resolution is a sufficient arithmetic target.

**Proof of the fixed-width equivalence.** At M=16 every retained integer has nonzero weight. Quantitatively for each 16∤h, A_B(16)≥2 sinc²(πh/16)|V_B(h)|². Hence A_B(16)→0 forces all primitive raw coefficients to vanish. The [genuine tail estimate and shell shift](PRIMITIVE_ENERGY.md) transfer to each fixed completed harmonic: divide out any power of 16 from its index, shift the summation clocks, and pay O_h(1/B). All shell Fourier coefficients vanish; geometric backward partition into such shells gives the prefix Weyl criterion. Conversely, under normality all fixed raw shell harmonics vanish after the same genuine-tail transfer. The sinc² weights at fixed M are summable and |V_B(k)|≤1, so dominated convergence gives A_B(16)→0. This equivalence uses the radix chronology. A cloud supported on one translate of the 16th roots can have zero primitive energy at every resolution; its next radix image is a single point.

## Exact pair computation

For a pair of readings at separation x, two uniform width-δ windows overlap for a proportion (δ−d(x))₊ of the offsets. Expanding the square, and using P²=P and the symmetry of its translation bank, gives

    A_B(M) = B⁻² Σ_{n,m} [Λ_δ(xₙ−xₘ) − (1/16)Σ_{a=0}^{15} Λ_δ(xₙ−xₘ−a/16)].

At M=16 the translated triangular functions average to exactly one, yielding the scalar in the opening display. The tent is 256-Lipschitz at this width. Replacing both raw readings by completed phases costs ≤512/(15B²) for the entire normalized statistic. This estimate applies even as the chronological distance between the two readings grows with B.

The [probe](primitive_collisions.py) implements this exact rational sum through integer pair distances and independently integrates the signed window count by sorting circle endpoints. The two implementations share the raw input records. At B=64,128,256, the respective A_B(16) values, rounded down to nine places, are 0.169382405, 0.135067554, 0.069069515. At B=M=256 the value is 0.986033870. These four values verify finite computations. They establish no asymptotic rate. A single atom gives 15M/16, while a complete translated bank of 16 equally weighted roots gives zero, even when its unsigned collision energy is M/16. The genuine invariant control with repeating hexadecimal word 0123456789ABCDEF has perfectly uniform first-digit frequencies at the ordinary origin, yet its translated-window energy is 1147797409030816545/9838263505978427528. The [receipt](primitive_collisions.json) records full exact fractions.

The origin-averaged hat overlap and sinc² spectrum already appear in [SC-01/02](../../2026-11-03/selected_current_front/PROOFS.md), with a [long-lag application](../../2026-11-10/gaussian_circle_long_lag/LONG_LAG.md). The refinements here are the primitive projection via the folded subtraction, the fixed-width equivalence on the every-tick source, and transfer of the polynomial primitive amplification into an exact pair statistic. Prior SUCC collision methods include [#703](https://github.com/femboy2112/SUCC/pull/703) on moving-mesh entropy and [#739](https://github.com/femboy2112/SUCC/pull/739) on conditional carry-word collisions. Here the arithmetic statistic is the half-open real window at all translated origins on the original, every-tick BBP registers. The open work is to derive its fixed-width limit or its moving-scale upper bound from the signed four-row forcing.
