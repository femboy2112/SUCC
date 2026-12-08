# Which Fourier rivals can hide in future packet windings?

For the original zero-seeded BBP source, let Xₙ=16ⁿ⁻¹π, yₙ={Xₙ}, and let Vₙ be the critical rational packet with grade 4n−floor(log₄ n). At every sufficiently late clock Eₙ=Xₙ−Vₙ lies strictly between 1/32 and 1/8. The [two-byte lift](../ordinal_disclosure/PACKET_DECODER.md) recovers Kₙ=floor(Vₙ₊₁)−16floor(Vₙ) from consecutive rational bytes. The [one-symbol theorem](../ordinal_disclosure/WINDING_DIGITS.md) identifies its neutral value 15. The [November fixed-face classification, LMF-02](../../2026-11-12/frontier_rungs/LIMIT_FACES.md) classified the invariant limits at which a Fourier coefficient has modulus one. Here a finite instrument on literal rational BBP reports recognizes approach to each such face, with a quantitative estimate on every late interval.

## A future signed radix expansion and its finite test

Put qₙ=Xₙ−floor(Vₙ)−1 and cₙ=Kₙ−15. Then Eₙ−1≤qₙ<Eₙ, |qₙ|<1, and qₙ represents the true phase modulo one. Direct subtraction and iteration give

    16qₙ=qₙ₊₁+cₙ,
    qₙ=Σₖ₌₀ᵐ⁻¹ cₙ₊ₖ/16ᵏ⁺¹ + 16⁻ᵐ qₙ₊ₘ.

Thus the centered signed windings represent the genuine phase as a convergent future radix series. A finite prefix leaves a terminal offset. Adding a constant one to every c shifts the infinite reconstruction by 1/15, which is itself a fixed phase under multiplication by 16. The packet's lift interval selects the correct reconstruction.

Take a fixed nonzero integer h and an anchor j/15 with j in 0,…,14. Use m=ceil(log₁₆(256|h|)) consecutive windings and let Sₙ be the displayed finite sum. The rational escape bit is

    Fₙ(h,j) = 1{ ||h Sₙ−j/15|| ≥ 1/32 }.

Here || · || is distance to the nearest integer. This test uses m+1 consecutive packet bytes, only five at any of 37, 43 and 73. It has no real-phase or clock input. Write dₙ=||h yₙ−j/15||, a=7/256 and b=9/256. Since |h(qₙ−Sₙ)|<1/256, a flag forces dₙ≥a and a quiet reading forces dₙ<b. The cutoffs leave enough space for exact forward propagation: on successive quiet clocks the nearest signed representatives satisfy δₙ₊₁=16δₙ, since their difference from this equality is an integer of magnitude <17b<1. We used 16j/15=j/15 mod 1. A run of s≥1 quiet readings therefore forces dₙ<b 16¹⁻ˢ.

**Finite-interval theorem.** On any sufficiently late interval of L consecutive physical starts, let R be the number of flags and A the sum of dₙ². Then, with C=b²/(1−16⁻²),

    a² R ≤ A ≤ (1/4+C)R+C.

Each flagged time contributes at most 1/4, the quiet run immediately before it contributes at most C, and a final unterminated quiet run contributes at most C. No independence enters. If W=L⁻¹Σ exp(2πihyₙ), then 8A/L≤1−Re(exp(−2πij/15)W)≤2π²A/L. In particular on intervals with L→∞, approach to the anchored face is equivalent to vanishing flag density. Sparse defects can persist forever on a sequence of genuine observations without making every finite observation identical.

The choice of anchor can itself be made quantitative. Put Zₙ=exp(2πihyₙ), δ=1−|W| and λ=W/|W| when W≠0. Then mean |Zₙ−λ|²=2δ. Telescoping the shift of an interval, using Zₙ₊₁=Zₙ¹⁶ and |u¹⁶−v¹⁶|≤16|u−v| on the circle, gives |λ¹⁵−1|≤16√(2δ)+δ+2/L. The nearest fifteenth root λⱼ satisfies |λ−λⱼ|≤(π/30)|λ¹⁵−1|, by the elementary chord bounds. The mean squared distance to that root is O(δ+L⁻²). Conversely 1−|W|≤1−Re(conj(λⱼ)W) for every root. Combined with the finite theorem, this gives

    minⱼ R(h,j)/L ≪ 1−|W|+L⁻²,       1−|W| ≪ minⱼ R(h,j)/L + L⁻¹.

The case W=0 satisfies these estimates trivially. The implied constants are absolute and the only h-dependence of the detector is the number of future bytes. The finite Hamming counts implement the earlier invariant-limit classification. A nonuniform nonatomic Bernoulli digit law supported on {0,1} supplies a hostile case: every nonzero harmonic has modulus strictly below one, since equality would force support in a finite level set of that character. This family of tests controls maximal Fourier resonance. Normality further requires all nonzero Fourier coefficients to tend to zero.

For π specifically, a quiet run at n also implies ||15h16ⁿ⁻¹π||≤15b 16¹⁻ˢ. The [published irrationality-exponent bound](https://doi.org/10.2140/moscow.2020.9.407) gives s≤a′(n−1)+Oₕ,ₐ′(1) for every a′>μ(π)−1. Thus every fixed harmonic and fixed anchor has at least one flag on each sufficiently late [N,8N], and at least logarithmically many by time N. The required sufficiently late N can depend on h. This is an extension of the [single-winding reset bound](../ordinal_disclosure/WINDING_DIGITS.md). The density required for R0 remains open.

## The 37/73 and 43 reports must agree on the underlying phase

This is a real Fourier test on the same physical clocks. The relations 2·37−73=1 and 13·37−6·73=43 hold exactly. At zero anchors write Aₕ for the sum of ||h yₙ||² on the interval. Circular triangle inequalities give

    A₁ ≤ 5(A₃₇+A₇₃),       A₃₇+A₇₃ ≤ (37²+73²)A₁.

The sum of the two measured zero-anchor flag densities and the base R0 energy therefore bound one another up to fixed factors and an O(1/L) endpoint allowance. A uniform positive lower bound for that sum on dyadic shells would prove R0. One prime can supply the escapes on some shells and the other on others.

For general anchors let j be the 37 label and k the 73 label. At each time,

    ||(73j−37k)/15|| ≤ 73||37yₙ−j/15|| + 37||73yₙ−k/15||.

Incompatible labels, k≢4j mod 15, force A₃₇,ⱼ+A₇₃,ₖ≥L/[225(73²+37²)] on every interval. They cannot both have vanishing flag density on one sequence of long intervals. For compatible j,k put ell=2j−k mod 15. Closeness at both harmonics implies closeness of y to ell/15 by the first Bézout identity. Conversely closeness of y to ell/15 controls both harmonic energies since 37ell=j and 73ell=k mod 15. The second identity gives the 43 anchor 13j−6k, which equals k modulo 15 under compatibility. This explains a precise role for the arithmetic coincidence 43≡73 mod 15. A seven-cycle with initial phase 1/43 is perfectly quiet on the 43 zero-anchor test while visiting ordinary phases bounded away from zero. These Fourier observations use different state functions from [43-adic digit-register recovery](../ordinal_disclosure/RADIX_MEMORY.md).

The [exact probe](harmonic_escape.py) checks rational winding words on fresh physical ranges and separately encloses the underlying phases using BBP and Machin series. Its fixed-point controls cycle through all 15 anchors and detect a one-unit mutation of the winding. A seven-cycle distinguishes selective periodic locking from locking of the original phase. [Probe receipt](harmonic_escape_receipt.json)
