# Reading the BBP gap energy with two successor counters

Use the actual zero-seeded BBP fractional phases on a doubling shell from [#758](https://github.com/femboy2112/SUCC/blob/54341a59a9de6c85453c936c9d4425e6b32cd351/research/2026-12-08/opposed_green_reflection/BERNOULLI_GAPS.md). Write μ for their empirical probability, or for a weak shell limit, e(x)=exp(2πix), and f(h)=|∫e(hx)dμ(x)|². Let b(x)=1/6−‖x‖(1−‖x‖), C(μ)=∬b(x−y)dμ(x)dμ(y). The old Fourier identity reads

    6 C(μ) = Σ_{h≥1} f(h)/(ζ(2) h²).

The reflection formula gives ζ(−1)=−ζ(2)/(2π²), and Bernoulli evaluation gives ζ(−1)=−1/12, hence ζ(2)=π²/6. Ordinary partial sums 1+⋯+R=R(R+1)/2 diverge, whereas the exponential-cutoff kernel Σ_n n exp(−nt) has constant term −1/12 after subtracting t⁻². These formulas use different limits. [Riemann reflection](https://dlmf.nist.gov/25.4) · [Integer values](https://dlmf.nist.gov/25.6) · [Bernoulli Fourier series](https://dlmf.nist.gov/24.8)

## Why reciprocal squares are the natural weights for one observer

Walk positive integer pairs in increasing order of a+b, finishing each diagonal before the cutoff. Let Ω_R={(a,b): a,b≥1, a+b≤R+1}; its size is exactly 1+⋯+R. Every pair has a unique primitive direction and multiplier H=gcd(a,b). The proportions with H=h converge to 1/(ζ(2)h²). In fact the total variation error is O(log²(2R)/R). Thus, for any diverging integer R(B), however slowly it grows,

    average_{(a,b)∈Ω_{R(B)}} f_B(gcd(a,b)) = 6 C(μ_B)+o(1).

The law of two independently divisible coordinates produces the power two. Uniform convergence in all bounded f makes the order of the two increasing scales explicit. After #758, vanishing of this one positive reading along the actual raw shells is equivalent to base-16 normality of π. The pair traversal is deterministic. On a *single* diagonal a+b=p prime, every gcd is one; keeping only such diagonals gives a different measurement.

Proof of the bound: put x=R+1. The number with h as gcd is Σ_{d≤x/(2h)} μ_M(d) binom(⌊x/(hd)⌋,2), where μ_M is Möbius. Its leading term is x²/(2ζ(2)h²); the error is O((x/h)log(2+x/h)) uniformly for h≤x/2. This follows from binom(⌊y⌋,2)=y²/2+O(y+1) and Σ_{d>D}d⁻²=O(1/D). Summing the errors over h, adding the tail h>x/2 and dividing by |Ω_R| proves the claim. In the limiting gcd law, v_p(H) has masses (1−p⁻²)p⁻²ʲ and every finite vector of these prime exponents is independent by unique factorization. The chance that neither 2 nor 3 divides H is (1−2⁻²)(1−3⁻²)=2/3. The contribution of all remaining primes is still present: Σ_{gcd(d,6)=1}d⁻²=π²/9.

## The same walk on the authentic four address lanes

Change only the pair addresses to 8(a−1)+d and 8(b−1)+e, with d,e in {1,4,5,6}. Their common binary exponent is exactly min(v₂d,v₂e). Their odd gcd has limiting probabilities 8/(π²g²) for g odd, with the same O(log²(2R)/R) error uniformly in the sixteen lane pairs. For an odd m, both linear addresses fix one class modulo m in each coordinate. A triangle on two such residue classes contains x²/(2m²)+O(x/m+1) pairs for x=R+1, uniformly in the classes. Odd Möbius inversion now runs to 8x/g, giving O((x/g)log(2+x/g)+1) per g≤8x; the odd leading constant is ∏_{p odd}(1−p⁻²)=8/π². This gives the asserted total variation estimate. In particular selecting both addresses divisible by 3 has asymptotic density 1/9 in each pair of lanes.

For r≥0 define A_r=Σ_{g odd}8 f(2^r g)/(π²g²). With the actual ordered pair weights w_d w_e and w=(4,−2,−1,−1), the limit of the signed reading at multiplier 2^r is exactly

    S_r = −9 A_r +5 A_(r+1)+4 A_(r+2).

Indeed the total pair weight is zero. The pair weights at binary depth at least one total (−2−1)²=9, and those at depth at least two total (−2)²=4. The three exact grades therefore have sums −9,5,4. The conditional odd law is the same on every lane pair. This reading preserves the lane signs; applying absolute values would produce a different observer.

All four A_r are elementary on the circle:

    A_r = 1−4∬‖2^r(x−y)‖dμ(x)dμ(y).

Twice integrating the cosine series or subtracting the even subsum of b's Fourier expansion gives Σ_{g odd}8cos(2πgu)/(π²g²)=1−4‖u‖. The A_r are nonnegative, even for atomic measures. Each A_r is also the parity-prediction energy E_t[(2μ({x: {2^r x−t}<1/2})−1)²], where t ranges uniformly on one circle. This follows by multiplying two translated square waves and integrating the overlap. The orbit-scale test therefore has a concrete reading in the fraction of points in a moving half-circle.

If μ is any weak limit of actual raw BBP shells, it is invariant for multiplication by 16; the real tail displaces raw phases by o(1) there. Thus A_(r+4)=A_r and decomposing all h into 2^r times odd integers gives

    6C(μ)=(64A₀+16A₁+4A₂+A₃)/85,      |6C(μ)−A₀|≤max_{0≤r<4}|S_r|/17.

For the latter, write d_r=A_(r+1)−A_r cyclically. Then S_r=9d_r+4d_(r+1), so 5 max|d|≤max|S|. The weighted distances of indices 0,1,2,3 to 0 around the cycle are (64·0+16·1+4·2+1·1)/85. This proves the inequality. On any finite shell (or any circle measure) the first equality has an exact additive correction 6[C(T_*μ)−C(μ)]/255 on its right for T(x)=16x. It follows by splitting the infinite binary grades after the first four, and #758 gives a rational finite upper bound for that correction on actual data.

Consequently π is normal in base 16 exactly when the four mean distances tend to 1/4 over its true shells. Equivalently on every limit one may check one unsigned anchor A₀=0 and the vanishing of the signed S_r. The signed readings alone erase precisely the constant direction in the four energies. The locked point mass has A_r=1 for every r and S_r=0, just as Haar has S_r=0. There are also non-atomic examples in the blind class: a biased independent binary-digit law is multiplication-by-two invariant and non-Haar, and has all A_r equal with C>0. The formulas derive a typed observer and its exact gap; no source-specific convergence of the four real readings is inferred here.

## Put the squared BBP period on the same pair addresses

Let c_(8i+d)=w_d16^(−i−1) for i≥0 and c_a=0 at other addresses. Put F(q)=Σ_{q|a}c_a/a and α=F(1)=π/16. The absolutely convergent series yields

    ζ(2) = (128/3) α²
         = (128/3) Σ_{g≥1} (1/g²) Σ_{gcd(u,v)=1} c_(gu)c_(gv)/(uv).

The primitive-pair expression uses the very same gcd decomposition as the unweighted observer. Its inner coefficient now depends on g. No term occurs for 8|g. The exact signed layer at g equals Σ_{l≥1} μ_M(l)F(gl)² by divisor inversion. Exponential decay of c bounds all interchanges, including summing divisor counts. A second, computationally different construction uses harmonic lanes. For i≥0 set r_i=Σ_d w_d/(8i+d), H_(t,d)=Σ_{i=0}^t 1/(8i+d). Then

    ζ(2)=(128/3) Σ_{t≥0} 16^(−t−2) Σ_{d,e} [2 w_d w_e H_(t,d)/(8t+d+e)].

To see this, on i+j=t write 1/(ab)=(1/a+1/b)/(a+b) with a=8i+d, b=8j+e and interchange the lane labels in the second sum. This is an independent exact convolution evaluation using the four actual rational lanes.

The period's 2- and 3-gated projections are arithmetically coupled. Specifically

    α² F(6)² > F(2)² F(3)².

All even active terms are negative, |F(6)|≥1/96 from address six, and |F(2)|≤(1/15)(2/4+1/6)=2/45. The first octave contributes −1/96 to F(3); the remaining absolute mass is ≤(8/9)Σ_{i≥1}16^(−i−1)=1/270. Meanwhile α≥47/240 by the positive first block and positivity of every later signed block. These rational bounds already separate both sides before squaring. In fact F(3)<0 and the unsquared determinant αF(6)−F(2)F(3) is strictly negative. Independence of local divisibility in the geometry of the first observer survives as a theorem for the walking addresses. Inserting the physical BBP amplitudes changes the gates. This rules out an attempted proof of normality by direct signed-period factorization over 2 and 3.

See [the exact finite probe](successor_basel.py) and [its receipt](successor_basel_receipt.json). The estimates and reductions are paper results. The individual zero-seeded occupation upper bound remains open.
