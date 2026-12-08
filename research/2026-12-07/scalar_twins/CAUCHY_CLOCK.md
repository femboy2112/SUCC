# A rank-four twin whose four lane values approach one

Use the zero-based block index n≥0, pole offsets j=(1,4,5,6) and signed weights c=(4,−2,−1,−1). The original injection at physical clock n+1 is rₙ=Σⱼ cⱼ/(8n+j). The unwrapped update from the zero seed is Uₙ₊₁=16Uₙ+rₙ. The [original source contract](../../../docs/PI_NORMALITY_FRONTIER.md) fixes these scalars. Previous [GEMINI twins](../../2026-12-06/interferentia_gemini/TWINS.md) already use Cauchy invertibility to identify four known-pole weights; the [dual jet source work](../../2026-10-27/BBP_DUAL_JET_SOURCE_RIGIDITY.md) studies how local derivatives retain source information. Here the task is to normalize the actual clock and lane scalars and calculate the first observable cost of truncating the replay.

## Exact normalization and its invariant

Choose 7, the smallest integer larger than all four j. For each n set τₙ=1/(8n+7) and dⱼ=7−j, giving d=(6,3,2,1). Define the normalized lane matrix

    Hₙⱼ=1/(1−dⱼ τₙ),     τₙ₊₁=τₙ/(1+8τₙ),     cⱼ/(8n+j)=cⱼ τₙ Hₙⱼ.

All four lane values tend to one as the compressed clock approaches zero. Every finite clock, lane and source addition retains its original incidence. On every rectangular block the original matrix is diag(τ) H diag(c), so rank and nonzero minors of every row/column submatrix are preserved. A radial factor 16⁻ⁿ may be applied along the same rows for the completed series. The exact readout contract applies each column weight cⱼ before the four-lane sum and multiplies the sum by τₙ before its radix update. Displacing a nonzero residual indexed at time n to time n+1 changes its accumulated gain by a factor of 16 unless one also transports its weight.

For a nonzero kernel on a full rectangular grid, multiplying entire rows and columns by nonzero scalars leaves every rectangle ratio KᵢⱼKₖₗ/(KᵢₗKₖⱼ) unchanged. The converse follows on fixing one row and one column; the ratio condition recovers every remaining cell from them. Equivalently, rescaling scalar values at the vertices of a graph multiplies an edge from u to v by g(v)/g(u). The alternating product round each undirected closed walk is invariant, taking an edge backwards with inverse weight. Agreement of these products suffices: integrate the ratios along a spanning tree and use each remaining edge to close a cycle. A defined boundary scale is an extra condition on the integrated factors.

For the Cauchy kernel Kᵢⱼ=1/(xᵢ−zⱼ), these rectangle ratios are cross-ratios of two clocks and two poles. Two labeled configurations with at least two clocks and two poles and no coincident points are equivalent under row/column rescaling exactly when they differ by a single projective linear fractional map on the line. Indeed a fractional linear transformation g=(ax+b)/(cx+d) changes each reciprocal difference by (cxᵢ+d)(czⱼ+d)/(ad−bc). For the converse, match two clocks and a pole by their unique projectivity. Each other pole is fixed by its cross-ratio with those three, then each remaining clock is fixed by its ratio with the first clock and the first two poles. Use projective coordinates, or charts with all displayed values finite. Our twin uses x=8n, z=−j compressed by t↦1/(7+t). For instance the rectangle ratio between consecutive blocks and offsets j<k is 1+8(k−j)/[(8n+j)(8n+8+k)], strictly greater than one. A constant all-ones matrix erases this observable. It also has rank one.

## How much precision does genuine rank four cost?

Read four nearby clocks n=N+i, i=0,1,2,3, or four separated clocks n=(i+1)N. With k fixed rows and k fixed lanes the multiplicative Cauchy determinant is

    det H[I,J] = Π_{i<s}(τₛ−τᵢ) Π_{j<l}(dₗ−dⱼ) / Π_{i,j}(1−τᵢdⱼ).

One obtains it by clearing denominators and factoring the two alternating Vandermonde products, or by the [classical Cauchy double alternant](https://arxiv.org/abs/math/9902004). For adjacent clocks each difference τₛ−τᵢ is of order N⁻² in magnitude; for separated clocks each is of order N⁻¹. The d differences are fixed nonzero integers. Let a=2 or 1 for the two schedules. The product of the largest k singular values is comparable to the maximum absolute k-minor: the k-th exterior power has those minors as entries, operator norm equal to that product, and fixed dimension. Consequently the kth singular value has order N⁻ᵃ⁽ᵏ⁻¹⁾ for k=1,…,4. The fourth singular value is the exact spectral-norm distance to rank at most three, by deleting the smallest singular value in an SVD and testing any proposed rank-three approximation on a unit vector in its nullspace. Thus the worst-case absolute accuracy needed to distinguish the fourth direction costs 6 log₂ N+O(1) binary places with adjacent clocks and 3 log₂ N+O(1) with separated clocks. This is a perturbation radius in the four-by-four *normalized readings*. It does not bound the complexity of decoding a known exact symbolic matrix.

## Jets, exact weight recovery, and a finite-rank mutation with a predicted failure time

The jet through order L of an individual lane is J_L(τ,d)=Σₖ₌₀ᴸ (τd)ᵏ. For L=0,1,2,3 and four distinct clocks the rank is L+1 by Vandermonde factorization. Every L≥3 retains rank four: by Cauchy–Binet the ordered distinct positive τ and d give a sum of products of generalized Vandermonde minors with fixed sign, including a strictly positive consecutive-exponent term after ordering. For completeness, the determinant of distinct powers 0≤k₁<⋯<k₄ on increasing positive arguments never vanishes, by Descartes' rule of signs applied to nonzero polynomials with those four monomials. Its sign is positive by taking the arguments to be increasing powers of a large real and using the unique greatest permutation exponent. The scalar jets preserve literal rank even before the omitted higher-order corrections are restored.

Writing Mₖ=Σⱼ cⱼ dⱼᵏ gives M₀,M₁,M₂,M₃=(0,15,121,801). These four numbers determine the four weights by an invertible Vandermonde system. The characteristic polynomial (z−6)(z−3)(z−2)(z−1) gives the exact recurrence

    Mₖ₊₄=12Mₖ₊₃−47Mₖ₊₂+72Mₖ₊₁−36Mₖ.

In particular, the equal leading support contributes exactly zero to the original source. The readout recovers rₙ as τₙ Σₖ≥0 Mₖ τₙᵏ. For k≥1 one has (5/2)6ᵏ≤Mₖ≤4·6ᵏ by dividing the subtractions by 6ᵏ and comparing to k=1. The omitted source εₙ,ₗ after degree L therefore satisfies

    (5/2) τₙ (6τₙ)ᴸ⁺¹/(1−6τₙ) ≤ εₙ,ₗ ≤ 4 τₙ (6τₙ)ᴸ⁺¹/(1−6τₙ).

Start the degree-L twin at the exact authentic unwrapped state U_N, then keep its changed source for H ticks. The unwrapped discrepancy D is Σₛ₌₀ᴴ⁻¹ 16ᴴ⁻¹⁻ˢ ε_{N+s,L}. Positivity and monotonicity give 16ᴴ⁻¹ ε_{N,L}≤D≤(16/15)16ᴴ⁻¹ ε_{N,L}. For N≥1 this places D between constant multiples of 16ᴴ τ_N(6τ_N)ᴸ⁺¹ uniformly in H≥1 and L≥0. At the first H where D≥1/64, the preceding discrepancy was below 1/64; one recurrence step gives D<1/4+ε_{N,L}<1/2 for all sufficiently large N uniformly in L. This detects an actual circular phase separation between 1/64 and 1/2, before wrapping can hide it. Its time is

    H = log₁₆[(8N+7)((8N+7)/6)ᴸ⁺¹] + O(1).

In particular the rank-four cubic twin first separates visibly after 5 log₁₆ N+O(1) steps. The estimate concerns a restart at exact state U_N; a preexisting error would propagate too. The exact four parameters generate every jet, so the number L of terms an explicitly truncated local series must emit is a different resource from storing four source coefficients.

## Which differentials do 37, 43 and 73 miss?

Inspecting the formal jet coefficient Mₖ modulo an odd prime illustrates a different kind of lost readout. Exact modular powers over their complete periods give the following zeros for the seven-centered chart.

| Prime | Zero jet indices k≥0 |
| --- | --- |
| 37 | k≡0 mod 36 |
| 73 | k≡0 mod 36 |
| 43 | k≡0 or 15 mod 42 |

Fermat periodicity reduces each row to at most p−1 checks. At k=15 modulo 43 the three positive bases contribute 6¹⁵=1, 3¹⁵=22 and 2¹⁵=2 modulo 43. The signed sum vanishes without all the bases becoming one. All three instruments miss the same slot precisely at multiples of 252. Every positive real jet coefficient still contributes at each of those slots.

The center of the coordinate chart is observable in these results. Replacing 7 by an integer a>6 replaces τ by 1/(8n+a) and d by a−j, preserving the exact four terms and every rectangle ratio. The moment transforms as Mₖ(a+1)=Σᵢ binom(k,i)Mᵢ(a). With a=8, the 73 probe vanishes exactly at multiples of 72, the 37 probe at 0,8,31 modulo 36, and the 43 probe at 0,18,23,25,30 modulo 42. For either chart, each d is a unit at all three primes. More generally for every center with all d units at these primes, simultaneous vanishing is guaranteed at every multiple of lcm(36,42,72)=504 by Fermat and M₀=0. This is sharp as a chart-independent schedule: the common-zero schedules for centers 7 and 8 intersect only at multiples of 504 (use the 37 condition at 7, the 73 condition at 8, and the intersection of the two single-prime 43 schedules). No p-adic convergence of the real jet series is needed to observe the individual integer coefficients.

**Status.** The projective equivalence, readout conditioning and first circular separation are source-specific deductions using the literal pole data. The normalized shell matrices and their rank-four cubic mutation share their constant limiting row, ranks and readout addresses. Their differing causal outputs locate a missing signed weight. Neither the rank calculation nor an individual observed error estimates the authentic digit frequencies on all late shells. [Exact probe](cauchy_clock.py) · [Receipt](cauchy_clock_receipt.json)
