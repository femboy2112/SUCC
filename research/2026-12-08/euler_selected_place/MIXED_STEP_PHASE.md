# The binary clock selected by a mixed BBP difference

The normalized factor in CP-01 retains the growing real mode. The same factor has an exactly classifiable binary value on the zero-seeded BBP source, including mixed odd steps. In one parity class there is a unique binary clock at which all orders of divisibility meet. Its displacement from a half-clock center records both the second BBP pole and the radix applied to the preceding state.

## Source and precision

Write E for clock advance, D=E−1, Δ_s=Eˢ−1. The zero-seeded source has U₀=0, Uₙ=16Uₙ₋₁+r(n) and
$$
r(t)=4/(8t-7)-2/(8t-4)-1/(8t-3)-1/(8t-2).
$$
Its restricted analytic extension is F(t)=Σ_{a≥0}16ᵃr(t−a) on the binary integers, agreeing with U at every nonnegative integer. The exact unit-step calibration is v₂(DʲF(t))=j−1+v₂(j!) for j≥1. These are inherited [HG-02 and BC-3a](https://github.com/femboy2112/SUCC/blob/b4b60ef7ea8ddbe4159644bcb909517833d387f4/research/2026-12-08/interferentia_harmonic_dual_seam/HARMONIC_GREEN.md). The earlier [one exceptional lag after unit steps](https://github.com/femboy2112/SUCC/blob/0fef4c27bd0191354959e0fa30a7808a6897d35f/research/2026-12-08/chronological_tent/SELECTED_NUMERATOR.md) determined the first bit with that step pattern. The [CP-01 normalized filter](https://github.com/femboy2112/SUCC/blob/d28a00b1a6e4145392daa0303a945c6215d94453/research/2026-12-08/interferentia_causal_sieve/CAUSAL_PRECISION.md) allows every positive integer step.

For a fixed vector of K≥1 such steps let S=Σᵢsᵢ, e=K−1+v₂(K!)+Σᵢv₂(sᵢ), and L(t)=∏ᵢΔ_{sᵢ}F(t). Put v₂(0)=∞. The results below are finite-difference and 2-adic theorems with the given source. They leave the real signed occupation of the selected BBP orbit open.

## Exact mixed valuation, root and frequency

**Theorem.** Except when K is even and an odd number of the sᵢ are even, v₂(L(t))=e at every t in the binary integers. On that exceptional parity, there is one α in the binary integers such that
$$
v_2(L(t))=e+1+v_2(t-\alpha)\qquad (t\in\mathbb Z_2).
$$
For j≥0 the clocks with valuation at least e+1+j therefore form one residue class modulo 2ʲ, even along the genuine natural history. On any block of 2ʲ consecutive integer clocks the scaled outputs L(t)/2^(e+1) occupy all 2ʲ residues once each. To apply this at CP-01's clock n and advance A, use t=n−A and add 4A to the output valuation. All the factors 16ˢ−1 in that normalization are odd units.

**Proof.** Expand each Δ_s=Σ_{a=1}^s binom(s,a)Dᵃ. The composition a₁=⋯=a_K=1 has valuation e. For any composition, put d=Σ(aᵢ−1). Its valuation excess is exactly
$$
\sum_i\left(a_i-1-v_2(a_i)+v_2\binom{s_i-1}{a_i-1}\right)
+v_2\!\left(\frac{(K+d)!}{K!}\right).
$$
This follows from binom(s,a)/s=binom(s−1,a−1)/a and the unit-step calibration. Every term is nonnegative. A component aᵢ≥3 strictly gains. A total d≥2 strictly gains since two consecutive integers include an even one. The only other terms at the leading bit have one aᵢ=2, with K even and sᵢ even. Adding the units produces a tie precisely in the exceptional case. There L(t)/2^(e+1) is integral everywhere.

Write G=L/2^(e+1) on that case. Appending any positive step h raises the rank to odd K+1, whose valuation is exact by the preceding calculation. Since K+1 is odd this gives v₂(G(t+h)−G(t))=v₂(h). Density of positive integer steps and continuity give the distance identity on all of ℤ₂. In particular the induced map on every finite ring ℤ/2ʲ is injective, hence a permutation. The nested preimages of zero give a single α with G(α)=0, and the distance identity gives the claimed valuation. At finite precision α is computable by testing the two lifts of each root class. No independence of clocks enters this argument.

## The four-pole calculation locates the root

**Source-specific theorem.** On the exceptional parity S is odd. At the integer midpoint t₀=(1−S)/2, the full root satisfies
$$
v_2(\alpha-t_0)=\min(K-1,4).
$$
In particular its next bit after those matching bits is forced to differ. The order of the steps can be permuted without changing this result.

**Proof.** The four rational lanes c/(1−bt) have parameters
$$
(c,b)\in\{(-4/7,8/7),(1/2,2),(1/3,8/3),(1/2,4)\}.
$$
For a lane with v₂(b)=u≥1, its jth unit-step difference is c j! bʲ/∏_{i=0}^j(1−b(t+i)); prove this by subtracting successive rational fractions. The denominator is a binary unit. If u≥2, every nonleading composition in the preceding expansion gains at least one more bit. The exact mixed valuation of this lane alone is therefore v₂(c)+Ku+v₂(K!)+Σv₂(sᵢ), uniformly in t.

For the slope-two lane P(t)=1/[2(1−2t)], write L_P=∏Δ_{sᵢ}P. It has exactly the same positive-order unit-step calibrations as F and the same exceptional-parity isometry. Its root is exactly t₀. In its mixed sum pair each subset I with its complement. The signed coefficients agree because K is even, while the denominators S−2Σ_{i∈I}sᵢ and their negatives are odd. Thus the members cancel in pairs. It follows that v₂(L_P(t₀−a))=e+1+v₂(a) for every positive integer a.

In the causal series for F at t₀ the dominant immediate pole therefore vanishes. The immediate b=4 lane has valuation e+K. The immediate b=8/3 and b=8/7 lanes have valuations e+2K+1 and e+2K+3. The dominant b=2 lane delayed by one tick has valuation e+5 after its factor 16. Its later terms cost e+1+4a+v₂(a)>e+5 for a≥2. Each delayed higher-slope contribution gains 4a on its stated uniform order. The smallest surviving valuation is e+min(K,5), attained exactly once since K is even. Comparing with the root-distance theorem proves the result. This calculation uses the full Green series on ℤ₂, including the negative integer t₀. Finite-clock statistics and root lifts can also be evaluated from the nonnegative authentic recurrence.

## Checks and interpretation

The [probe](mixed_step_phase.py) tests all multisets of ranks 1 through 8 with steps in {1,2,3,4}. It compares the forward zero-seeded rational recurrence with the original Green series modulo 2¹⁰⁰, tests complete 64-clock periods, and removes earlier inputs as a deliberate change of source. All 22,656 nontied valuations, 8,960 exceptional residue-distance comparisons and 140 centered pole controls passed. For the rank-six bank (1,1,1,1,1,2), t₀=−3 and α=2029 modulo 4096. Their difference has valuation 4. Removing the earlier clocks raises the centered displacement valuation to 5; at rank eight it rises to 7. [Exact receipt](mixed_step_phase_receipt.json)

The repeated appearance of a difference factor has a measurable consequence here. The four-pole source and the integer clock determine an actual distribution of the extra cancellation bit, including its exact nested phase. The occurrence frequency on a single binary clock is fully specified. A bound on the real far tent still needs information about the joint distribution of this clock and the winding selected by the same history.
