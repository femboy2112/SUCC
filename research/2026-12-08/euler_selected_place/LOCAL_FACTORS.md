# The same radix carrier has two Euler products

## Why the factors in the question recur

In [CP-01](https://github.com/femboy2112/SUCC/blob/d28a00b1a6e4145392daa0303a945c6215d94453/research/2026-12-08/interferentia_causal_sieve/CAUSAL_PRECISION.md), E advances the integer clock, b=16, and the completed growing solution is bⁿπ/16. Applying Eˢ−1 multiplies this solution by bˢ−1. On the native tail integrand t⁸ⁿ it multiplies by t⁸ˢ−1. These are values of the *same* polynomial on two clock modes. With K copies of the step and backward shift A=sK, the repeated-order normalization is (1−16⁻ˢ)⁻ᴷ. If the displayed upper K and lower k are independent, retain the extra multiplier 16^[s(K−k)] in front of (1−16⁻ˢ)⁻ᵏ. With u=t⁸ and q=16⁻¹ the tail factor is (1−uˢ)/(1−qˢ). An unadorned s is a positive integer clock in these expressions; below w denotes a complex Dirichlet exponent.

For |x|<1 one has (1−x)⁻ᴷ=Σ_{m≥0} binom(m+K−1,K−1)xᵐ. Each coefficient counts ways of distributing m repeated ticks across K distinguishable slots. The one-step cancellation (1−x)Σ_{m≥0}xᵐ=1 explains why the reciprocal accounts for the repeated support. Independently labelled primitive generators with unique factorization produce a product of such series. A relation between generators changes the count. Treating 2 and 4 as freely generated atoms, for instance, counts 4 twice. These are precise conditions for the proposed inference from a differential to all realizations.

**An exact half-coordinate and phase test.** Put t=2^(−x) and Q_s(x)=(1−2^(−8sx))/(1−2^(−4s)). For every step Q_s(1/2)=1, since both clock modes have the same value at t=1/√2. This is the unique positive real x with this property. For real y and any finite nonempty list of steps,
$$
\left|\prod_j Q_{s_j}(1/2+iy)\right|^2
 =\prod_j\left(1+\frac{4\,16^{-s_j}}{(1-16^{-s_j})^2}
                  \sin^2(4s_j y\log2)\right).
$$
Its minimum is one. Equality holds exactly when y is a multiple of π/(4g log 2), where g=gcd(s_j). This follows by taking the squared modulus of each factor and using Bézout for the simultaneous phase condition. The log slope at the real crossing is 8s log(2)/(16ˢ−1). More generally the mth derivative of log Q_s there is (−1)^(m+1)(8s log 2)^m Σ_{j≥1} j^(m−1)16^(−sj), m≥1, by differentiating the convergent logarithmic series. The half-coordinate uses the declared t=2^(−x) chart and the actual exponents 8 and 4. The Riemann critical line has its own functional equation.

## Where this same geometric factor actually gives zeta at minus one

Set q=16⁻ˢ. The second log derivative at the half-coordinate is −(8s log 2)² times q/(1−q)². The geometric series with one distinguished occurrence has exactly this value:
$$
 \sum_{m\ge1}m q^m=\frac{q}{(1-q)^2}=\frac{16^s}{(16^s-1)^2}.
$$
Introduce a continuous scale τ by q=exp(−τ), so the native clock samples τ=s log 16. In the exponential cutoff coordinate one obtains
$$
 \frac{e^{-\tau}}{(1-e^{-\tau})^2}
 =-\frac{d}{d\tau}\frac{1}{e^\tau-1}
 =\frac{1}{\tau^2}-\frac{1}{12}+O(\tau^2).
$$
Thus subtracting τ⁻² and taking τ↓0 gives ζ(−1). For a direct analytic check, the Mellin transform of this geometric kernel is Γ(w)ζ(w−1) on Re w>2 by termwise integration. Subtracting the displayed small-τ terms continues it past w=0; the residue −1/12 there equals ζ(−1) because Γ has residue one. The two computations agree. The continuous limit uses a deformation of the native discrete clock. In the coordinate h=1−q the very same rational function is h⁻²−h⁻¹ and its Laurent constant is zero. Naming the observation coordinate is essential to the claimed finite part. [Bernoulli generating function](https://dlmf.nist.gov/24.2) · [Zeta at integers](https://dlmf.nist.gov/25.6)

## A counting object visible to both the ordinary and the dynamical Euler products

[DA-02–04 in #754](https://github.com/femboy2112/SUCC/blob/957a2edd10d1564aaa8ec402e361a5a383130c44/research/2026-12-08/interferentia_dilation_atom/DILATION_ATOMS.md) derives the circle zeta and the totient Euler product. We use these as common inputs and keep an extra label for each point’s reduced denominator and dyadic preperiod.

Use the actual completed BBP map T(x)=16x modulo one, on the circle. Give each rational point its least nonnegative preperiod and then the length of its cycle. For a reduced denominator d=2ᵃe, e odd, these are τ(d)=ceil(a/4) and ord_e(16), with ord_1(16)=1. Indeed each tick removes up to four powers of 2, then multiplication by 16 permutes the remaining units. There are φ(d) points of denominator d, including zero at d=1. Thus the finite set whose preperiod is at most A and period divides s consists exactly of the denominator classes dividing 16ᴬ(16ˢ−1). For A=0 and w complex its conductor-weighted count is
$$
F_s(w)=\sum_{d\mid16^s-1}\varphi(d)d^{-w}
 =\prod_{p^a\parallel 16^s-1}
 \left[1+(1-1/p)\sum_{j=1}^a p^{j(1-w)}\right].
$$
This is a literal finite prime product with no restriction on w. At w=0 it counts all 16ˢ−1 fixed points of Tˢ. The number of primitive cycles of period s is s⁻¹ Σ_{j|s} μ(s/j)(16ʲ−1). Equivalently, for |v|<1/16 or as a formal power series,
$$
\frac{1-v}{1-16v}
 =\exp\!\left(\sum_{s\ge1}(16^s-1)v^s/s\right)
 =\prod_{e\ \mathrm{odd}}(1-v^{\operatorname{ord}_e(16)})^{-\varphi(e)/\operatorname{ord}_e(16)}.
$$
The second equality groups the primitive orbits by their reduced denominator. Taking logarithms counts repeats of each orbit and recovers each fixed-point count. In this last product a primitive atom is a cycle. In F_s it is an ordinary integer prime. The two readings meet on the same rational points. Their gradings differ because the period of coprime denominator components combines by least common multiple. The completed irrational π orbit needs its own occupation estimate. [Ruelle on dynamical Euler products](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B105%5D.pdf) · [DLMF on arithmetic Euler products](https://dlmf.nist.gov/27.4)

## Which observer is analytically continued to minus one?

First keep *one point, one count*. Along the nested clocks s=k!, every odd denominator eventually divides 16ˢ−1. Dominated convergence on Re w>2 gives
$$
\lim_{k\to\infty}F_{k!}(w)=
\sum_{e\ \mathrm{odd}}\frac{\varphi(e)}{e^w}
 =\frac{1-2^{1-w}}{1-2^{-w}}\frac{\zeta(w-1)}{\zeta(w)} .
$$
The shift w−1 comes from φ(pʲ)=pʲ(1−1/p), a count of reduced numerators. The meromorphic continuation of this odd-denominator point-count is zero at w=−1 because ζ(−2)=0 and ζ(−1)≠0. At the same w the original positive finite sums F_{k!}(−1) grow without bound. Evaluation after continuation and a limit of positive finite counts are different operations here.

Now keep *one denominator, one count*, which assigns each of its rational points weight 1/φ(d). Also mark its transient length by u. For Re w>1 and |u 16⁻ʷ|<1, with x=2⁻ʷ, summation over odd e and dyadic exponent a gives
$$
\mathcal A(u,w)
 =(1-x)\zeta(w)\left(1+\frac{u(x+x^2+x^3+x^4)}{1-u x^4}\right).
$$
The orbit construction itself produces the factor 1/(1−u16⁻ʷ), since one tick can clear four dyadic exponents. The right side supplies the meromorphic continuation. At w=−1 and u≠1/16 it reads
$$
\mathcal A(u,-1)=\frac{1+14u}{12(1-16u)}.
$$
The periodic-denominator observer gives +1/12 at u=0. Including all transient lengths gives −1/12 at u=1, where the whole formula reduces to ζ(w). The underlying map and the rational points are the same in each experiment. A change of observation weight changes the analytically continued value.

For the usual ζ(w) the Euler product converges absolutely for Re w>1. At w=−1 its local argument p⁻ʷ=p is a positive real number of phase zero. The partial products of (1−p)⁻¹ tend to zero in modulus. The continued −1/12 comes from the global analytic continuation. Even a common imaginary translation y giving phase −1 at both 2 and 3 is impossible: an odd-over-odd relation between log 2 and log 3 would contradict unique factorization. A clock phase is meaningful once its operator and frequency have been specified, as in the half-coordinate experiment above. [DLMF, zeta at integers](https://dlmf.nist.gov/25.6) · [DLMF, Euler product and its domain](https://dlmf.nist.gov/27.4)

## A joint orbit that uses both 37 and 73

At an odd finite grid H, let R_H(v) be the dynamical Euler product on its cut endpoints i/H under T. The denominator classes d|H give the finite subproduct of the orbit formula above. For distinct odd primes p and r, write e_p=ord_p(16), e_r=ord_r(16). The endpoints of exact denominator pr form (p−1)(r−1)/lcm(e_p,e_r) primitive cycles, all of length lcm(e_p,e_r). Thus the number of *joint* cycles per choice of a primitive p-cycle and a primitive r-cycle is gcd(e_p,e_r). The extra choices are relative starting phases modulo a shared clock, by the Chinese remainder theorem.

| Grid | Mixed cycle length | New cycles using every prime in the grid |
| --- | ---: | ---: |
| 37 | 9 | 4 |
| 73 | 9 | 8 |
| 43 | 7 | 6 |
| 37·73 | 9 | 288 |
| 37·43 | 63 | 24 |

In particular R_{2701} R_1/(R_{37} R_{73})=(1−v⁹)⁻²⁸⁸. This gives a measure of the interaction of the two clocks with an explicitly declared phase and probe. It counts cut endpoints. The [lag-nine winding readout](PRIME_WINDING_WORDS.md) weights collisions of observed words and consequently has a different spectrum. The [return-address computation](PRIME_CARRY.md) tests whether a particular finite prime actually divides the numerator on the zero-seeded path.

**Two limits of the authentic chronological observer.** Its old conductor H_n contains every odd integer ≤2n−1. Thus gcd(H_n,16ʰ−1)=16ʰ−1 whenever h≤floor(log₁₆(2n)), and in particular eventually at each fixed h. The boundary correction R_{H_n} converges to the full circle orbit zeta on |v|<1/16. With h₀=floor(log₁₆(2n)), the logarithmic error on |v|≤r<1/16 is bounded by (16r)^(h₀+1)/[(h₀+1)(1−16r)]. Sum the tail of the fixed-point series, using the previous exact coefficients. On the other hand, if n is fixed, gcd(H_n,16ʰ−1)/(16ʰ−1) tends to zero as h→∞. The two iterated limits of this ratio are respectively one and zero. In the actual growing-lag regime h comparable with n the [selected numerator order bound](../chronological_tent/SELECTED_NUMERATOR.md) gives log gcd(H_n,16ʰ−1)=o(n). Eventually exhausting every fixed period therefore leaves a quantifiably different problem when the return clock grows with the observer.
