# Sharp gate spacing for fair dyadic row pulses

Let B=16ᴶ, J≥1, and take gates at multiples of a positive integer dⱼ in [B,16B). At gate k a fair independent bit selects either zero or the endpoint perturbation −16⁻ᵏ⁻¹⁰ᴶ p(k), where p(k)=960k²+1208k+376. Start after any fixed block and fix any deterministic baseline x₀. These are the dyadic pulses of the row-scaled comparison sources. Define x=x₀ plus their sum.

**Sharp threshold.** For every fixed x₀ the resulting x is almost surely normal in base 16 if dⱼ=o(J). If dⱼ/J fails to tend to zero, x₀=0 gives an almost surely nonnormal counterexample to this universal-in-baseline conclusion. When dⱼ/J→∞, *every* bit tape preserves the limiting shell statistics and hence the normality verdict of its baseline. The universal-in-baseline quantifier allows a different probability-one set for each fixed baseline.

## Finite random memory removes the summability requirement on the gate count

At time n, old pulses with n≥k+10 floor(log₁₆ k) contribute integers. Future k>n together have absolute contribution O(n⁻⁸), uniformly in the mask. Indeed p(k)≤2544k² and 16⁻¹⁰ᴶ≤16¹⁰k⁻¹⁰ on a shell; sum the remaining geometric factor 16ⁿ⁻ᵏ. On n∈[B+10J,16B), drop that tail and take the circle phase using only k∈(n−10J,n]. Let Zₙ be its hth character, h a fixed nonzero integer. This variable depends on a window of at most 10J consecutive addresses, with the deterministic baseline multiplier included. Two such variables at distance at least 10J are independent. On any partial shell, therefore,

    E |B⁻¹ Σₙ (Zₙ−E Zₙ)|² = O(J/B).

Count the overlapping pairs; the absolute covariance is bounded using Cauchy–Schwarz. The omitted first 10J clocks cost O(J/B) in the mean and the future tail changes characters by Oₕ(B⁻⁸). The variance bounds are summable in J for every spacing. Markov's inequality and the first Borel–Cantelli lemma make the centered averages tend to zero almost surely. No summability of the *expected* character bound in terms of J/dⱼ is required here.

For clarity the single-time expected-magnitude estimate applies even with arbitrary baseline phases. Select all gates k=n−8J−s for integers 0≤s<J/2; after discarding an initial 10J clocks these belong to the same shell and lie in the live window. The modulus of E Zₙ is at most the product of |cos(πh16ⁿ⁻ᵏ⁻¹⁰ᴶp(k))| over the selected s. On each residue class n mod dⱼ these s are fixed; their count is at least J/(2dⱼ)−2. Their phase arguments without π are

    960h·16ˢ (n/B)² + Oₕ(16ˢ J/B).

The total product error is Oₕ(J/√B) since Σₛ16ˢ=O(√B). For t=n/B∈[1,16], the approximating product has total variation Oₕ(√B), from the finite product inequality and the bounded derivative of 960h t². Summing the residue-class Riemann errors weighted by lattice spacing dⱼ/B costs Oₕ(dⱼ/√B), also on partial shells. The continuum integral over any such interval is at most Cₕ·2⁻ˢᐟ² with s now the number of chosen gates. Change variables to 960h t², use its bounded inverse Jacobian on this domain, then bound by finitely many full unit periods and Cauchy–Schwarz. On one period the integral of the squared cosine product is exactly 2⁻ˢ, because no nonempty signed sum of distinct powers of 16 can be zero. Thus the absolute expected shell average tends to zero whenever dⱼ=o(J), including arbitrarily slow growth of J/dⱼ. The proof uses no digit-frequency hypothesis on x₀.

Apply this reasoning simultaneously to countably many h and rational partial endpoints T∈[1,16]. Moving T changes the sum divided by B by at most |T−T′|+1/B. A finite mesh followed by refinement gives uniformity in partial endpoints. Summing the preceding full shell contributions geometrically gives the prefix Weyl criterion.

## What persists below the threshold

Suppose J/dⱼ≤K along an infinite subsequence. Work away from the first 10J clocks and put Dₙ=1 exactly when every live bit is zero. At most ceil(10J/dⱼ) gates are live, and

    E Dₙ ≥ η=2⁻ᶜᵉⁱˡ⁽¹⁰ᴷ⁾.

On those clocks the changed phase is within O(B⁻⁸) of its baseline. For any fixed nonnegative continuous circle test f, use Dₙ f({16ⁿx₀}) in the same overlapping-window variance bound. Almost surely on the chosen subsequence the mean differs from its expectation by o(1), which implies

    mean f({16ⁿx}) ≥ η mean f({16ⁿx₀}) − o(1)

over complete shells normalized by their length. Uniform continuity controls the small future tail. Taking a countable dense family of nonnegative tests shows that every joint weak limit of changed and baseline shell measures satisfies μ_changed≥η μ_baseline. For x₀=0 the changed limit has an atom of mass at least η at zero. No such limit is Haar. The obstruction also retains any singular component of a fixed baseline limit on those shells.

Finally, without randomness, the fraction of clocks in any shell that might see an active pulse is O(J/dⱼ+J/B). Each of the O(B/dⱼ+1) addresses covers at most 10J such clocks and the shell entrance costs O(J) further times. If dⱼ/J→∞ this fraction vanishes, the complementary clocks have only the O(B⁻⁸) tail, and all fixed character averages agree asymptotically for every mask, including partial shells when normalized by B. Sparse counts by themselves do not determine smoothing: dⱼ→∞ together with dⱼ=o(J) gives a zero-density but smoothing regime.

[Exact overlapping-window, finite memory and non-dyadic mutation checks](gate_threshold.py)

## An oppositely directed comparison on the same gate addresses

If the scalar payload may be any positive rational row multiplier, there is a nonnormal comparison on **any** prescribed infinite increasing gate sequence g₁<g₂<⋯, however sparse, with any prescribed relative tolerances εᵢ>0. Use the original zero-seeded positive BBP taps r(k)=4/(8k+1)−2/(8k+4)−1/(8k+5)−1/(8k+6), k≥0. Their integral with the factored nonnegative numerator shows that r(k) decreases. Choose increasing integer cutoffs M₀,M₁,… with Mᵢ₋₁>gᵢ and (16/15)16^(gᵢ−Mᵢ₋₁−1)<min(εᵢ,1/2). Keep every ungated row. At gate gᵢ subtract from its raw kick the rational number

    Σ_{k=Mᵢ₋₁+1}^{Mᵢ} 16^(gᵢ−k) r(k).

The subtraction is smaller than εᵢr(gᵢ) by monotonicity and the geometric sum. Thus it is implemented by scaling the entire current row by a positive rational within εᵢ of one. After weighting by 16^(−gᵢ), every original term past M₀ is subtracted exactly once. Absolute convergence gives the rational endpoint Σₖ₌₀ᴹ⁰ 16⁻ᵏr(k). M₀ may be increased arbitrarily, and the first gate can follow any retained finite raw prefix. The scalar compiler uses finitely many named *future taps* per gate; in a model that counts compiler dependencies these are additional lookahead edges. The weights can be tabulated from the literal BBP formula without a π oracle. This companion belongs to the shared positive row-gauge family, while the smoothing theorem restricts its payloads to two preassigned dyadic pulses. It makes no opposite-verdict assertion for the binary alphabet at the particular π baseline.
