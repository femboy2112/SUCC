# Two endpoint measurements recover eight bits hidden from the binary history

Fix the first lane numerator at four. Vary the remaining constant numerators x=(x₄,x₅,x₆) in the integers. The physical clock k starts at zero, with source W(t)=4+x₄t³+x₅t⁴+x₆t⁵ and rational kick Σⱼ cⱼ/(8k+j). The real endpoint in the BBP convention is 16∫W(t)/(16−t⁸)dt. A parameter modulo 2ᴷ means an integer specified to K low bits. The following finite results hold entirely by rational arithmetic. The [binary anchor theorem, #733](https://github.com/femboy2112/SUCC/pull/733) treats selection by the full backward reference in a larger rational model.

## A pair of real boundary observations and one binary reading

Read the value and derivative of the **source numerator** at t=1. After subtracting the fixed lane these give

    V=x₄+x₅+x₆,       T=3x₄+4x₅+5x₆.

For the authentic source the terminal readings W(1), W′(1) are 0 and −15. Equivalently the normalized lane density W/(16−t⁸) has value zero and slope −1 at t=1. At any one clock k, read four times the rational source kick after subtracting the known first lane. Its row is

    A(k)=(4/(8k+4), 4/(8k+5), 4/(8k+6)).

These entries have odd reduced denominators and 2-adic orders 0,2,1 respectively. Modulo 2 the three readings have rows (1,1,1), (1,0,1), (1,0,0). Their determinant is odd. For every K≥1, reduction modulo 2ᴷ therefore gives a **bijection** on the 2³ᴷ possible weight triples. The inverse is rational row elimination with an odd determinant, valid uniformly in the clock. The same argument applies to the scaled zero-seeded raw state through k, since its previous rows carry a factor of 16. This gives an explicit finite reconstruction using the same source in both views.

In particular, after the exact value and slope agree with the authentic ones, any remaining integer perturbation has the form (a,−2a,a). Four times its kick is a times an odd 2-adic unit at every clock. Equality of K low bits to the authentic response holds exactly when 2ᴷ divides a. If |a|≤H, this final port selects the authentic source exactly when 2ᴷ>H, sharp against a=2ᴷ. With three independent weight intervals of width less than 2ᴷ, the three K-bit ports recover each exact integer. Removing any one of the ports leaves 2ᴷ or more indistinguishable classes on the full modular cube. In fact each of the three two-row reductions has rank two modulo 2, so the count is exactly 2ᴷ. A height bound or an infinite exact reading has to be specified to identify unbounded integer weights.

## Even every clock is a weaker fixed-resolution instrument

At K-bit resolution the entire chronological stream A(0)x,A(1)x,… contains exactly as much information as the first three rows. Over the 2-adic integers the matrix of those three consecutive rows has Smith factors with valuations (0,2,6). Consequently every nonempty fiber of the infinite chronological observation on weights modulo 2ᴷ has size

    2^[min(K,2)+min(K,6)].

That is 256 possible triples at every K≥6, per compatible history. The two extra endpoint readings resolve exactly eight bits on such a fiber when those triples are equiprobable. Equality of K+6 low bits at the three clocks suffices to force equality of K low bits of every weight, and that six-bit excess is sharp. The same clock statements hold for the whole scaled raw register stream from the known zero seed: subtract 16 times the preceding state to recover each kick, or accumulate kicks to recover the states.

For the proof use the Cauchy determinant of A. An entry is a unit. For two rows k,l and columns j,h, the determinant has valuation

    4+3+v₂(l−k)+v₂(h−j)−2v₂(j)−2v₂(h).

The smallest value is 2, attained by adjacent rows and columns 4,6. For three distinct integer rows k,l,m using all columns, the valuation is

    7+v₂((l−k)(m−k)(m−l)) ≥ 8.

At least two of the three integers share a parity, and three consecutive rows attain equality. The elementary-divisor exponents follow from these determinantal valuations by invertible row and column operations over the 2-adic integers. For each further row, solve its expression in the basis of the first three by Cramer's rule. Every numerator determinant has valuation at least eight and the denominator has valuation exactly eight, so every coefficient is 2-adically integral. Thus future observations add no constraints at that fixed precision. Applying the Smith diagonal modulo 2ᴷ gives the fiber formula and the sharp six-bit precision penalty. The statement concerns the whole stream at each *fixed* precision. Observing all precisions determines the weights.

## What the binary zero anchor alone buys

Let B(x) be the change in four times the backward binary anchor relative to the authentic triple. It is the convergent sum Σₘ₌₀^∞16ᵐ A(−1−m)·Δx. Its three coefficients have 2-adic orders 0,2,1. Terms after the first carry a factor 16, and all entries of a column have the same valuation. The single K-bit anchor is surjective on the modular cube and each possible reading leaves exactly 2²ᴷ triples. Among weights of bounded integer height |Δxⱼ|≤H, a nonzero exact K-bit alias exists whenever (H+1)³>2ᴷ: two vectors in {0,…,H}³ have the same reading and their difference is an admissible alias. For a fixed finite height, repeated tests eventually isolate the authentic triple by #733's all-depth rational uniqueness. This counting argument alone supplies no uniform sufficient upper bound at the lower-bound scale.

If both boundary data are supplied, B(a,−2a,a) has exact valuation v₂(a) by the unit argument. The finite precision threshold above then holds for the backward anchor itself. It can be implemented without an infinite sum. Through precision K only m with 4m<K are needed. Alternatively at the return time n=2ʰ (events numbered from 1), four times the raw state agrees with the full scaled anchor modulo 2ᴷ whenever h+1≥K and 4n≥K. For every original denominator with j∈{1,4,5,6}, translating its row by n changes its scaled reciprocal by a multiple of 2ʰ⁺¹ since 4·8n/[(8k+j)(8(k+n)+j)] has valuation at least h+1. The missing earlier terms in the raw state are multiples of 16ⁿ. This compares actual clock readings with the mathematical limit and prices either path.

These conclusions require that the same constant weights generated every clock and that the observer can read the integer boundary jet or its low bits. Varying the row gains at sparse times is the different program family of [#732](../scalar_twins/SPARSE_NORMALIZATION.md). Within the stated finite grammar the observations can pin the actual numerator and hence its integral π. Its hexadecimal digit distribution remains open. [Exhaustive modular fibers, missing ports and clock holdouts](binary_observer.py)
