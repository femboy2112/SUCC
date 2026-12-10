# Sixteen independent phases and the first unavoidable relations

Use the zero-seeded rational innovations I_k=Y_(k+1)−16Y_k from [the diagonal theorem](../opposed_green_reflection/DIAGONAL_DRIFT.md). With C as in that theorem, A=15C and b=−15π/64,

    I_k = A k^(3/4) + b + O(k^(−1/4)).

These are genuine rational quantities. Dilation d in this note sends the approximation order k to dk; it is a different map from multiplication of the observed circle value by d.

**Theorem.** The sixteen real fractional parts of I_(2^a 3^b' k), 0≤a,b′<4, equidistribute jointly with the independent uniform law on the sixteen-dimensional torus. The same holds on each order class k≡r mod M, uniformly in r and 1≤M≤B^(1−ε) for each fixed ε>0 on B≤k<2B. For all nonnegative a,b′ the additional coordinates lie asymptotically on explicitly translated integer multiples of these sixteen circles. In particular the shuffle of the two order clocks has exact torus dimension sixteen.

Proof: Q(2^(1/4)) has degree four by Eisenstein. The only prime dividing the discriminant of the defining polynomial X⁴−2 is 2, so every prime above 3 in the number field has ramification index one. At any such prime X⁴−3 is Eisenstein, proving degree four for the next extension. Hence the sixteen monomials 2^(a/4)3^(b′/4) with a,b′<4 are a rational basis. Multiplying their exponents by three merely permutes the exponent classes modulo four and introduces nonzero rational factors. It follows that any nonzero integer combination of the sixteen drift coefficients (2^a3^b′)^(3/4) is nonzero. The associated Fourier character is a constant times exp(2πi c k^(3/4)) plus O(k^(−1/4)), with c≠0. Apply the [order progression derivative estimate](../opposed_green_reflection/CLOCK_CONDITIONING.md) and Weyl's criterion. This gives the full product measure, rather than just uniform individual projections.

Write d=2^a3^b′=u⁴ d₀ with the exponents of d₀ between zero and three. Then I_(dk)−u³ I_(d₀k)→(1−u³)b in the ordinary reals. Thus the clocks first close when passing from 1 to 16 or to 81 along each prime axis:

    I_(16k)−8 I_k → 105π/64,       I_(81k)−27 I_k → 390π/64.

In particular multiplying the first rational difference by 64/105 gives a rational approximation of π; its square divided by six tends to ζ(2). The second dilation recovers the same boundary constant on the same source. Both have O(k^(−1/4)) error. This extraction is slower than direct BBP evaluation; it identifies the boundary constant carried by the real lane j=4. Their binary valuations are v₂(I_k)+3 and v₂(I_k), respectively, since v₂(I_(dk)) is strictly larger for these fixed d. Both rational sequences therefore tend to zero in the binary place.

**Control of larger frequency banks.** Take any finite set of *distinct* positive d, including orders beyond the sixteen basis elements. For fixed h≠0 the phase sequences e(h I_(dk)), e(t)=exp(2πit), are pairwise orthogonal in the limit on doubling shells: each difference in leading frequencies is nonzero. For any sequence |Z_k|≤1 and simultaneous subsequential limits c_d=lim average Z_k conjugate(e(hI_(dk))), finite-dimensional Bessel gives Σ_d |c_d|²≤1. Hence at most ε⁻² distinct order dilations can retain an absolute correlation ≥ε along the same limiting shells. This bound is for a common probe Z_k. The zero-seed Weyl condition from #758 picks d=1 and a specified Z_k. A bound on the number of exceptional directions still allows that very one to be exceptional.

**A rational changed-source control.** To retain binary precisions as well as this entire limiting torus, fix H≥1 an integer and let e_k=16^k(π/16−P_k) as in the parent. Pick an odd integer q≥2^((H+8)k) and an integer m with

    |Y_k+2^(Hk)m/q + e_k| ≤ 2^(Hk)/q.

Rounding the real target constructs such an m (any unit error suffices). Set Y*_k=Y_k+2^(Hk)m/q. Each new register is rational and agrees with Y_k modulo 2^(Hk) in the binary norm. The computed innovations I*_k satisfy I*_k−I_k=O(2^(−8k)) in the real norm and tend together in binary precision. Indeed the comparison is exponentially close to −e_k and 16e_k−e_(k+1)=I_k exactly. Yet Y*_(k+1)−Y*_k=−(e_(k+1)−e_k)+o(1) tends to zero in the reals. The comparison changes the literal moment construction. It demonstrates that even exact joint equidistribution of these sixteen limiting coordinates, along with arbitrarily prescribed linear binary precision, cannot force the selected ordinary difference to be normal. The original arithmetic still specifies which rational path is taken.
