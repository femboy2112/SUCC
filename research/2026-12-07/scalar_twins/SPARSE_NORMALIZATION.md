# Normality from sparse scalar changes that preserve every odd principal part

This result concerns the actual BBP four-lane graph with a specified family of changes to the scalar multiplying a whole row. It proves a normality theorem for the comparison family. All zero gates recover the literal π computation. Its normality remains open.

## A dyadic pulse on the literal source

Take k≥0, J₀={1,4,5,6}, c=(4,−2,−1,−1), r(k)=Σⱼ cⱼ/(8k+j), and let

    P(k)=∏ⱼ(8k+j),     p(k)=P(k)r(k)=960k²+1208k+376.

Multiplying out yields 15x²+151x+376 at x=8k. The cubic term cancels because Σcⱼ=0. The BBP endpoint is Σ16⁻ᵏr(k)=π. Choose an arbitrary sufficiently late starting annulus J*. On each annulus B=16ᴶ≤k<16B, J≥J*, take as eligible gates the multiples of an integer dⱼ≥1 (subscript J here and below denotes the annulus). Give each eligible clock a bit ξₖ, with zero at all other clocks. Replace the common row gain one by

    γₖ=1−ξₖ P(k)/16^(10J).

Choose J* large enough that γₖ>0 throughout; for example J*≥4 suffices from P(k)≤(128B+6)⁴. The tap on lane j changes by −ξₖ cⱼ [P(k)/(8k+j)]/16^(10J). Every tap difference is a dyadic rational. At every odd prime it is integral, so its principal part (the class modulo the local integers) is exactly zero. This remains true for every partial state and every history at subsequent clocks under the usual multiplication by 16. In particular the reduced odd denominator of each literal tap is unchanged. Congruence to arbitrarily many *positive* p-adic digits is a stronger measurement. All four original edges, signs, radix carry rule and clock addresses survive. Every square minor of the clock-by-lane matrix is multiplied by the product of its positive row gains, and every rectangle ratio is identical. The largest size of a relative change on an annulus is O(B⁻⁶). The four input edges still feed their original sum; computing the replay gain is an explicit extra scalar program.

For any fixed real baseline α study the translated endpoint

    x(ξ)=α−Σₖ 16^(−k−10J(k)) p(k) ξₖ.

The original shape with the row change above is α=π. Every isolated intervention at k has finite lifetime on the completed circle: for n≥k+10J(k), its contribution to 16ⁿx is integral. For k>n the total modulus of the unwrapped future contribution is O(n⁻⁸), uniformly in the bits, by p(k)=O(k²) and 16^(−10J(k))=O(k⁻¹⁰). The raw register Uₙ₊₁ includes the edits through row n. The O(n⁻⁸) estimate compares the completed displacement to its raw-register displacement. The original register has its own O(n⁻²) tail from r(k)=p(k)/P(k). The Weyl estimate below uses the completed deterministic baseline. The expansion of a pulse's numerator, quadratic in k, is important even though the four consumer arrows and all their relative ratios look identical.

## Positive theorem

Assume independent fair bits at the eligible gates and J/dⱼ→∞. Then for **each fixed α**, almost every resulting x(ξ) is hexadecimal normal. This includes the literal comparison α=π. The same draw works for any fixed countable list of baselines with probability one. There cannot be one displacement that sends every real baseline to a normal value.

If also dⱼ→∞, the set of eligible clocks has natural density zero. The entire set of attainable displacements has Hausdorff dimension zero: by time n there are o(n) choices of binary positions, and after fixing them the remaining tail has diameter O(16⁻ⁿ n⁻⁸). Cover by 2^o(n) intervals at that scale. For example dⱼ=ceil(√J) works. More generally dⱼ≈J/L(J) works for L(J) increasing to infinity arbitrarily slowly with L(J)=o(J). No π digits guide the gate decisions.

**Characteristic-function estimate.** Fix an integer harmonic h≠0. Use e(z)=exp(2πiz). On an annulus, write t=n/B. Remove O(J) early n so that k=n−8J−s remains in the same annulus for 0≤s<K=floor(J/2). The eligible s form a single residue class modulo dⱼ, given n mod dⱼ. There are at least floor(K/dⱼ) of them. The argument contributed by this bit, apart from its sign, is

    h 16^(n−k−10J) p(k) = h 16ˢ p(k)/B²
                          = 960h 16ˢ t² + O_h(16ˢ J/B).

For a fair bit the absolute expectation of its unit phasor is |cos(π·argument)|. Other independent factors have modulus at most one; an arbitrary deterministic baseline contributes only a unit phase. In this product, replacing the true phases by their approximations costs O_h(J16ᴷ/B) since |cos| is Lipschitz and the bounded product error is at most the sum of errors.

Average the resulting product over n, splitting by residue modulo dⱼ. In one class the chosen s are fixed. The model function of t has Lipschitz constant O_h(16ᴷ) on [1,16]. Its class grid sum divided by B is its integral divided by dⱼ with total error across classes O_h(dⱼ16ᴷ/B), uniformly for every subinterval of this annulus. Change variable z=960h t². Its derivative is bounded away from zero for this fixed h. Finitely many unit periods bound the integral by a constant times the full-period integral of the product. For any subset S of the sampled s,

    ∫₀¹ ∏_{s∈S} cos²(π16ˢ z) dz = 2^{−|S|}.

Expand each factor into modes 0 and ±16ˢ. Any largest nonzero signed power dominates the sum of all preceding ones, so only the constant choice contributes. Cauchy–Schwarz now bounds the integral of the absolute product by 2^{−|S|/2}. The modulus of the expectation of any normalized partial-annulus Weyl sum is consequently at most

    C_h [2^(−floor(K/dⱼ)/2) + (dⱼ+J)16ᴷ/B + J/B + B⁻⁸],

which tends to zero. This cancellation is paid by the genuine k-dependence of p(k) over the shell.

**From the mean to one infinite program.** Omit the uniformly negligible future k>n. At n in this annulus the truncated character depends only on bits in [n−10J,n], because every earlier bit has expired. For a deterministic baseline these truncated variables at separation >10J are independent. Their normalized sum over any subinterval has variance O(J/B), by counting the overlapping pairs; normalize by B throughout. This bound is summable over B=16ᴶ. Chebyshev and Borel–Cantelli give almost sure convergence of centered sums for every rational partial endpoint t and every integer h≠0 simultaneously. A fixed fine grid in t and bounded summands give uniform convergence of the normalized partial-annulus sums. Summing earlier annuli geometrically yields vanishing ordinary prefix averages. Weyl's criterion for the radix orbit proves the theorem. No independence of the true π digits or of the times on its orbit has been assumed. [Classical BBP source and normality interface](../../../docs/PI_NORMALITY_FRONTIER.md)

**Controls and scope.** Replacing the polynomial payload by 960·16^(2J) on each annulus retains its order of growth and expiration envelope. With dⱼ→∞ the payload then has a bounded number of nonzero radix digits per active clock. Outside density-zero buffers around those locations the displacements have vanishing circular effect. For example take a fixed buffer of L clocks, bound the tail of remaining future payloads by O(16⁻ᴸ) (shifted locations k+8J are distinct), then send L→∞. From baseline zero this mutant fails normality for every gate setting. The true profile t² restores an estimate lost by freezing the scalar. The [sharpness result](GATE_THRESHOLD.md) treats finite local populations of fair bits; [effective selection](COMPUTABLE_MASK.md) handles computable baselines. [Exact source checks, finite product and moment controls](dyadic_pulses.py)
