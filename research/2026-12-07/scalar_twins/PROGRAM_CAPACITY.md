# A sharp budget for writing a chosen endpoint with sparse scalar pulses

The [one-bit row construction](SPARSE_NORMALIZATION.md) produces normal comparison values on a set of Hausdorff dimension zero. Here the *same* sparse addresses and dyadic row rule are used to write an arbitrary endpoint in a small interval. The change is the number of available scalar values at each gate.

Take the ordered eligible clocks k₁<k₂<⋯ using d_J=ceil(√J), after a sufficiently late first annulus. A fixed earlier integer k₀ can be taken one clock before k₁. Write Jᵢ=floor(log₁₆ kᵢ), bᵢ=16^(kᵢ+10Jᵢ), qᵢ=p(kᵢ)/bᵢ and Rᵢ=bᵢ/bᵢ₋₁. Choose an integer zᵢ between zero and Rᵢ−1, inclusive. At that gate set the row multiplier to 1−zᵢ P(kᵢ)/16^(10Jᵢ); the resulting endpoint is

    π−Σᵢ zᵢ qᵢ.

The gaps kᵢ−kᵢ₋₁ are O(√Jᵢ), also across annulus boundaries. Thus zᵢ≤16^O(√Jᵢ)=kᵢ^o(1). Each relative row edit is at most kᵢ^(−6+o(1)), all rows remain positive after the chosen start, and each edited lane differs from the true lane by a dyadic rational. Every odd principal part is unchanged at every finite clock; the exact signed ratios of the four taps are unchanged as well.

## Which targets and how much instruction capacity?

**The entire closed interval [π−S,π] is attainable**, with S=Σ(Rᵢ−1)qᵢ>0. All terms converge since (Rᵢ−1)qᵢ<p(kᵢ)/bᵢ₋₁ and the gates cannot skip a macroscopic fraction of the clock. After gate i the remaining capacity satisfies

    Σ_{j>i}(Rⱼ−1)qⱼ = Σ_{j>i}p(kⱼ)(1/bⱼ₋₁−1/bⱼ) > p(kᵢ)/bᵢ=qᵢ.

The strict inequality uses the genuine increasing quadratic numerator. Therefore the intervals for adjacent integer choices at gate i overlap. Choose a digit retaining the desired target inside the remainder interval, and repeat. The remainder tends to zero, proving exact realization. For an interior computable target and the computable clock schedule, strict open overlaps give an algorithm: approximate π and the relevant tails until one child contains the current target strictly; continue inside that child. The two extremes have the all-minimum and all-maximum codes. For example the interior contains rationals and also computable normal endpoints obtained by prefixing any prescribed hexadecimal cylinder to the base-16 Champernowne word. Both choices retain the same arbitrarily long initial source prefix. A claim about the specified all-zero code is a separate arithmetic statement.

The number of possible program prefixes through gate i uses exactly

    Σ_{j=1}^i log₂ Rⱼ = 4(kᵢ+10Jᵢ−k₀−10J₀)

bits of fixed-width instruction capacity. These count programs, which need not yield distinct arithmetic states. The average capacity is four bits per physical clock despite the vanishing gate density. There is a matching leading lower bound. For any family with a uniform polynomial upper bound C(1+k)^D on each allowed unscaled row edit, the contribution after clock K lies in an interval of width O(16⁻ᴷ(1+K)^D) independently of the prefix. Covering any fixed-width interval of attainable outputs then requires at least 4K−O(log K) bits of possible program prefixes through K. This proves sharpness of the leading constant *for writing arbitrary real values*. Selecting one normal endpoint needs much less information.

## What a low-rate online machine can observe

For a general bounded dyadic row kick δₖ→0, its lifetime from clock k is Lₖ=max(0,ceil(−v₂(δₖ)/4)) if it is nonzero. It is invisible on the real circle once n≥k+Lₖ. Off the union of [k,k+Lₖ) the real phase difference is bounded by the tail Σ_{k>n}16^(n−k)|δₖ|=o(1). If those intervals have natural density zero then the perturbed and original orbits have the same limiting continuous-test averages along every prefix subsequence. This explains the value of a bit placed at a particular time and precision.

A finite-state synchronous machine given only blank clock pulses and a density-zero set of gate symbols cannot produce a normal output on a rational baseline by itself. At length m, all but a vanishing fraction of windows see only the blank input. From its finite set of starting states such a window can produce at most the number of states in distinct words. Choosing 16ᵐ larger leaves a missing word in every limiting law. The sparse normalizing machine genuinely uses its arithmetic clock and the varying quadratic payload. [Exact mixed-radix coverage and timing controls](program_capacity.py)
