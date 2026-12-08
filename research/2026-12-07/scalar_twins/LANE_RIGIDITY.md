# Which changes of the four lane weights really preserve the rank?

Fix the four BBP addresses j=1,4,5,6 and the block radix 16. A scalar clock and its integrated lane kernel for four nonzero complex constants a,b,c,d are

    r(n)=a/(8n−7)+b/(8n−4)+c/(8n−3)+d/(8n−2),
    P(t)=a+bt³+ct⁴+dt⁵,      R(t)=P(t)/(16−t⁸).

Comparison kernels may have arbitrary weights. The authentic polynomial P₀ has weights (4,−2,−1,−1) and the literal raw seed is zero. The four nonzero forcing terms at each time and their dependencies survive in this whole family. Here the *effective rank* is the rank of the infinite Hankel matrix of Taylor coefficients Hᵢⱼ=[tⁱ⁺ʲ]R(t). Equivalently it is the minimal order of an autonomous linear recurrence generating those coefficients. This is a different observable from the number of poles of r(n) in the clock variable. The proper rational function R has simple denominator roots, each with a distinct nonzero geometric mode. Factoring the coefficient Hankel matrix into two Vandermonde matrices and a nonsingular diagonal residue matrix proves that its rank counts the uncancelled roots. The [October factorization and linear realization](../../2026-10-26/FOUR_POLE_ATOMIC_SUBSTRATE.md) and [PF-01/02's eight-lane period quotient](../../2026-12-06/interferentia_path_first/PATHS.md) already give the authentic order and uniqueness for specified cancelled factors. Here the cancelled factors and relative magnitudes are initially unknown.

## The full set of minimum-rank scalar twins

**Theorem.** Every full-support four-lane kernel has effective rank at least four. Up to an overall nonzero scalar, all rank-four kernels are precisely P₀(ζᵏt)/(16−t⁸) for k=0,…,7 and ζ=exp(2πi/8). Every such twin has relative magnitudes 4:2:1:1. For weights on a real projective ray only k=0,4 survive. The latter is the genuine reflection P₀(−t) with weights (4,2,−1,1). The condition P(1)=0 singles out the authentic ray even among complex twins, because the factorization P₀=(1−t)(t²+2)(t²+2t+2) has just one zero on the unit circle. One nonzero calibrated lane fixes the overall scale.

To prove completeness write t=√2 z at a denominator root, so z⁸=1. Set P(√2z)=A+Bz³+Cz⁴+Dz⁵. On either square z⁴=ε=±1,

    zP(√2 z) = εD z²+(A+εC)z+εB.

Since D≠0, at most two roots from each square can disappear. At the minimum rank both disappear in pairs, and the product of either pair is B/D. On the square {1,i,−1,−i}, each of the products ±1 occurs once (an opposite pair), and each of ±i occurs twice (adjacent pairs). Multiplying the square by ζ rotates its products by i and interchanges those counts. Hence there are exactly eight admissible pair combinations. Given the pairs and D, their common product fixes B and their sums fix A+C and A−C. Thus each combination gives at most one projective vector. The authentic factorization supplies one and rotating t↦ζᵏt supplies eight distinct rays, since the constant and cubic terms are both nonzero and 3 is coprime to 8. This attains the upper bound.

The result preserves more than rank. The coefficient at degree m on the rotated kernel is ζᵏᵐ times the authentic coefficient, with ζᵏᵐ meaning ζ raised to k·m. Every finite Hankel section is consequently obtained by unitary diagonal rephasing of rows and columns and has the same singular values (for scale fixed). At the literal denominator address 8l+j the needed phase is ζ raised to k(j−1). The phase depends only on the address modulo eight, for all clocks l. For the real reflected twin, negating the even-address lane contributions recovers the true forcing. In aggregate this subtracts 4/(8n−4)+2/(8n−2) from its kick at time n. Propagating each such correction by 16 per subsequent tick restores the original unwrapped state exactly. One orientation bit after fixing scale suffices if the source is known to belong to the two real minimum-rank rays. That count does not price the source specification or its clocks.

If all four magnitudes are set equal, no phase choices preserve the minimum rank. With signs ±1 and no further phases, **all sixteen** assignments have rank eight. For rational weights the only possible cancellations come in the irreducible factors t²−2, t²+2, t²−2t+2, t²+2t+2. The constant residue at the first two is a+4c, and the linear residue at either of the last two is 2b−4d. Neither can vanish for sign weights. This is a source-specific test for a proposed normalization claiming equivalence of minimal dynamics and correctly distinguishes two meanings of rank.

## A prime-place observer can read the orientation

For n≥1 let ΔUₙ be the reflected raw state minus the authentic raw state at the same physical clock, with both seeds zero. The replay correction above simplifies to

    ΔUₙ = Σₗ₌₁ⁿ 16ⁿ⁻ˡ [1/(2l−1)+1/(4l−1)].

Consequently they have identical principal parts in the rational p-adic quotient Qₚ/Zₚ for every prime p>4n−1. In the next band 2n<p≤4n−1 the only possible multiple of p among the displayed odd denominators is p itself, and only the second summand can contain it. For p≡1 mod 4 the principal parts still agree. For p≡3 mod 4 the orientation is distinguished by the exact residue

    p ΔUₙ ≡ 16^{n−(p+1)/4} mod p.

For example, at clock n=17 the 37 and 73 principal parts are blind to the reflection whereas 43 detects it, with 43 ΔU₁₇≡35 mod 43. Equality of principal parts is a test only of negative p-adic digits. The values can differ at positive precision. This detector uses the genuine forced-state history, independently of the identical coefficient-Hankel singular values.

## Same rank and finite singular values, different endpoint and observation law

Set R₊=P₀(t)/(16−t⁸) and R₋=R₊(−t). Both are positive in the open integration interval. With the normalization under which the true completed value is π,

    16∫₀¹ R₋(t)dt = 2 log 5 + 4 atan(1/3).

Indeed R₋=−t/[4(t²−2)]+(t+2)/[4(t²+2t+2)]. The two logarithmic boundary terms after multiplying by 16 give 2 log 5, and the angular term gives 4(atan 2−atan 1). The last difference equals atan(1/3) on the real branches. These primitive formulas also follow from PF-02. Thus equality of the complete finite singular-value data coexists with different completed real values and literal kick sequences.

There is an exact local reweighting on the shared integration paths:

    L(t)=R₊(t)/R₋(t)
        =[(1−t)/(1+t)] [(t²+2t+2)/(t²−2t+2)].

Inject L at the marked coordinate t to restore every authentic integral against the real twin. It is positive for 0<t<1 and tends to (5/2)(1−t) in the ratio sense at 1. Consequently its inverse is unbounded there. For h=8n, the authentic source tail and the twin tail are the masses T±(h)=∫₀¹tʰR±(t)dt. Normalize each mass to a probability distribution. Then

    T₊(h)/T₋(h) ∼ 5/[2(h+1)],
    TV(tʰR₊/T₊, tʰR₋/T₋) → 1/e.

Use the common zoom y=−(h+1)log t. The normalized densities are proportional to exp(−y)R±(exp(−y/(h+1))). Since R₊(t)/(1−t)→1 and R₋(1)=2/5, (h+1)R₊(exp(−y/(h+1)))→y and R₋(exp(−y/(h+1)))→2/5. The former is bounded by a constant times y and the latter is bounded. Dominated convergence gives the mass ratio and convergence in total variation of the two zoom laws to y exp(−y) and exp(−y) respectively. Their total variation distance equals ∫₁^∞(y−1)exp(−y)dy=1/e. The authentic Gamma-2 limit is inherited from the October atom analysis; the rank-preserving reflection supplies a different law on the identical positive path support.

The finite discriminator uses t≤h/(h+1), a rational cutoff approaching y≥1. Bounds come from integrating the first K geometric denominator blocks; these positive integrands multiply R± by 1−(t⁸/16)ᴷ. The cutoff and full integral therefore each admit a rigorous relative enclosure with factor (1−16⁻ᴷ)⁻¹. The [probe](lane_rigidity.py) compares exact polynomial division, independent Hankel ranks, the 28 root pairs, and the cutoff probabilities. No digit-frequency conclusion for π or its reflected endpoint follows from these identities. To use an estimate on a twin for normality, the marked correction must still be controlled on the original sequence of clocks.
