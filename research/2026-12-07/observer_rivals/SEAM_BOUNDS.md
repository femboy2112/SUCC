# How much precision can a rounding boundary hide?

For the source-specific proof that every infinite winding tape can be lifted, see [the denominator theorem](SURJECTIVE_WINDINGS.md). The following estimates bound the arithmetic cost and the frequency of even *near* misses. The seed perturbation at the first clock is s. A seam at packet clock n means Vₙ+16ⁿ⁻¹s is an integer; a near seam is within ε of an integer. The winding affected by that seam is the symbol at n−1.

## The last possible exact tie

Let Dₙ be the odd part of the reduced denominator of Vₙ. At an exact seam the odd part of the reduced denominator of s equals Dₙ. This follows by subtracting the integer and observing that multiplication by a power of 16 preserves the odd denominator. For the critical grade M=4n−floor(log₄ n), every prime p≡1 mod 4 in (8n,8n+M) divides Dₙ. The prime number theorem in this fixed progression gives

    log Dₙ ≥ (2+o(1))n.

Consequently, for every η>0 there is an n₀(η) such that if a rational seed has reduced odd denominator d, every exact seam satisfies n<n₀(η) or n≤log(d)/(2−η), for 0<η<2. Every prime factor of Dₙ is at most 8n+2M≤16n from the degree bound and moment denominators. If the same seed is at a seam at n and m≥(4/3+η)n, the later packet has a witness prime strictly greater than 16n once n is sufficiently large, a contradiction. Indeed the upper endpoint 8m+M(m) is 12m+O(log m), and its fixed relative upper subinterval can be taken above both 8m and 16n for all such m. Thus the late exact seams for one candidate must cluster within a bounded *multiplicative* range of clocks. [Fixed-modulus prime number theorem](https://math.mit.edu/classes/18.785/2021fa/ProblemSet9.pdf)

There is an elementary upper height bound as well. The packet coefficients have denominator dividing 2^(M+2), and all integrated monomial denominators divide lcm(1,…,8n+2M). By the ordinary prime number theorem log lcm(1,…,k)=k+o(k). For a fixed rational seed of reduced denominator d₀, every nonzero distance to an integer is therefore at least

    d₀⁻¹ exp[−(16+4 log 2+o(1))n].

This is a rounding margin for an individual rational competitor. The true arithmetic estimates come from the explicit BBP polynomial. Irrational seeds can approach a seam more closely.

## A uniform estimate for nearly tied comparisons

On a power-of-four annulus A≤n<4A the true packet error Eₙ=Xₙ−Vₙ has

    Eₙ=D/√(n/A)+O(A⁻¹ᐟ²),    D=√π/16.

Here is the rate behind the earlier [asymptotic](../ordinal_carrier/CRITICAL_PACKET.md). After multiplication by 2ᴹ, the dominant integral in its proof is ∫₀¹ᐟ² (1−y²)ᴹ⁺¹ f(y)dy with f(y)=1/[4(1−y)(1+y²)]. Replacing f by f(0) costs O(1/M) since |f(y)−f(0)|≤C y. The beta integral, or the Wallis gamma ratio, gives ∫₀¹(1−y²)ᴹ⁺¹dy=√π/(2√M)+O(M⁻³ᐟ²); truncating at 1/2 costs exponentially little. The other terms already have error O(1/M) on that scale. Multiplication by 16ⁿ2⁻ᴹ=√A gives O(A⁻¹ᐟ²), with the substitution M=4n−log₄ A costing O(log A/A). The [positive BBP completion tail](../../../docs/PI_NORMALITY_FRONTIER.md) is O(n⁻²).

For any seed, two ε-near seams separated by d ticks force

    ||Vₙ₊d−16ᵈ Vₙ|| ≤ (1+16ᵈ)ε.

The expression inside equals 16ᵈ Eₙ−Eₙ₊d, independently of the seed. Unless the pair crosses the end of the annulus, a necessary condition is that (16ᵈ−1)D/√(n/A) lie within C16ᵈ(A⁻¹ᐟ²+ε)+O(d/A) of an integer. As t varies in [1,4], this strictly monotone function has absolute derivative comparable to 16ᵈ, and meets O(16ᵈ) integer levels. The allowed intervals have total length O(16ᵈ(A⁻¹ᐟ²+ε)+d/A), and their count is O(16ᵈ), including endpoint intervals. Counting grid times n/A costs at most O(16ᵈ) in addition to A times that length. If the tolerance exceeds one the trivial count suffices.

For 1≤H≤A, the number of near seams lacking a subsequent near seam within H clocks on this annulus is O(1+A/H) by spacing. All others occur in pairs of one of the H delays just counted. Therefore, uniformly over real seeds, their fraction is

    O(1/H + 16ᴴ(A⁻¹ᐟ²+ε) + H²/A).

In particular the fraction of A⁻¹ᐟ⁴-near seams is O(1/log A) by choosing H=floor((log₁₆ A)/8) for sufficiently large A. Splitting at the at most one power-of-four cutoff gives the same order on [N,2N). This is a quantitative source-derived escape from ambiguous rounding. R0 measures concentration of a *different* phase; this bound does not establish R0. The pair test runs directly on rational packet values. A constant-offset comparison has a seed at a seam at every tick, illustrating the role of strict variation of the authentic profile. [Pair and precision checks](seam_bounds.py)
