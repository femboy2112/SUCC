# A selected BBP shell consists of cyclotomic units at every pair gap

Write e(x)=exp(2πix), U₀=0, Uₙ=16Uₙ₋₁+r(n) with the four original BBP poles. For B≤n<2B put ξₙ=e(Uₙ), and take D to be the least common multiple of the positive odd integers up to 16B. All ξₙ belong to Q(ζ_D). The dyadic halves in the individual BBP terms cancel in their sum, and each reduced odd denominator through the shell divides D. For n≠l write d for the reduced denominator of U_l−U_n. The uniform raw-gap conductor bound in [HG-08](https://github.com/femboy2112/SUCC/blob/b4b60ef7ea8ddbe4159644bcb909517833d387f4/research/2026-12-08/interferentia_harmonic_dual_seam/MOVING_TUBE.md) gives a constant c>0 such that log d≥cB on every sufficiently late shell, for *all* distinct pairs. This is the source-dependent input. The statements below concern the raw rational register before rounding to the cofactor.

## Finite valuations and the primitive factors

**Theorem.** Fix 0<η<c. Uniformly for all positive integers m≤exp(ηB) and all sufficiently late shell pairs, 1−(ξ_l/ξ_n)ᵐ and ξ_lᵐ−ξ_nᵐ are algebraic units. The full Vandermonde on the ξₙᵐ is a unit as well. Every finite-place absolute value of each of these units equals one.

Indeed, the order of (ξ_l/ξ_n)ᵐ is d'=d/gcd(d,m)≥exp((c−η)B). Every prime power in the reduced order is at most 16B because d' divides D. Thus d' has at least (c−η)B/log(16B) distinct prime divisors. For d'>1 the norm of 1−ζ_{d'} in its cyclotomic field is Φ_{d'}(1). This equals p at a prime power pᵃ, and equals one when d' has at least two prime divisors. Evaluate the geometric sum at a prime power, then use ∏_{r|d',r>1}Φ_r(1)=d' inductively. Multiplying by a root of unity and adjoining more roots of unity preserve the unit conclusion. The same reasoning applies after each pair is raised to any frequency that satisfies the displayed bound. [Classical cyclotomic identities](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B4756673CB50E3EC1613BC4A779E7E95/S0008414X00017661a.pdf) · [Earlier selected Vandermonde question](../../2026-11-05/pauli_fekete/PROOFS.md)

Consequently the product over complex embeddings of the absolute value of the Vandermonde is exactly one. The modulus at the physical embedding a=1 can still differ from one. This gives a precise finite/infinite-place separation without assigning a common complex phase to the primes.

## Conditional averages after retaining a packet of prime information

Each a in (Z/DZ)× acts on the full cloud by ξₙ↦ξₙᵃ. This is one common observation frequency. Choose any divisor L of D and any unit b mod L. Condition on a≡b mod L. Fix η<c and assume log L+log m≤ηB. With constants depending on η and the HG-08 bound, uniformly in the coset, frequency and distinct pair,
$$
\left|\mathbb E_{a\equiv b\ (L)}\log|1-(\xi_l/\xi_n)^{ma}|\right|
 \le e^{-c_1 B}
$$
for some c₁>0 and all sufficiently large B. At L=1 the expectation is exactly zero. The mean is over a finite uniform set of embeddings; each original Uₙ remains fixed.

**Proof.** Factor d'=fg, where f contains the full primary factors above primes dividing L. Then f≤L exp(o(B)) uniformly: the extra powers above the first divide the product of all prime-power parts of D at primes ≤√(16B), whose log is O(√B log B). It follows that log g≥(c−η)B−o(B). Also log D=O(B) by the prime number theorem. Fix the remaining choices at f. The Chinese remainder theorem leaves a uniform primitive gth root times a fixed primitive fth root ω. For g>1 its product of 1−ωζ over all primitive gth roots ζ is Φ_g(ω). If f=1 this is one eventually. Otherwise
$$
 \log|\Phi_g(\omega)|=\sum_{j\mid g}\mu(g/j)\log|1-\omega^j|.
$$
Each ωʲ is a primitive fth root, at distance between 4/f and 2 from 1. Hence the absolute value of this sum is at most 2 raised to the number of distinct prime divisors of g, times log(2f). This is exp(o(B)) since those divisors are primes up to 16B. Dividing by φ(g)≥√g (g odd) proves the uniform estimate. Conversely forcing the whole embedding, L=D, is outside this bound.

Let V be the product of all pair differences in the transformed frequency-m cloud and let J=−2 log|V|/B². The expected value of J under the same conditioning is O(exp(−c₁B)). Every individual J is at least −(log B)/B by Hadamard's determinant bound on the matrix of powers of its B unit points. For any fixed ε>0 the fraction of that coset with J≥ε is consequently at most
$$
 \frac{(\log B)/B+O(e^{-c_1 B})}{\epsilon+(\log B)/B}.
$$
This remains an assertion about the fraction of **embeddings of one authentic source**, even after the observer specifies a residue modulo an L with log L=o(B). The historical a=1 has one specified value.

## An exact selected product test without a singular limit

For 0<r<1 fixed define
$$
 E_B(a;r)=-B^{-2}\sum_{n,l}\log|1-r(\xi_l/\xi_n)^a|
 =\sum_{j\ge1}\frac{r^j}{j}\left|B^{-1}\sum_n\xi_n^{aj}\right|^2 .
$$
Both sums include the diagonal. The right side follows by absolute convergence of the logarithm and is nonnegative for every a. Making r=1/16 ties the attenuation to one BBP tick. Since every Fourier weight is strictly positive, E_B(1;r)→0 on all integer doubling shells if and only if π is base-16 normal. Indeed each fixed frequency of the raw orbit differs from that of the completed radix orbit by O_j(B⁻²); use Weyl's criterion and the equivalence of prefix and doubling-shell convergence (telescope the earlier half-shells, or subtract two prefixes). The infinite tail in j is bounded uniformly by Σ_{j>J}rʲ/j. This proof uses fixed r and takes no limit to r=1.

Under the same conditional distribution on a, but now with log L≤ηB, this energy satisfies
$$
 \mathbb E E_B(a;r)= -\log(1-r)/B + O_r(e^{-c_2 B}).
$$
For a distinct gap condition on its f-part and average over the free primitive g-roots as above, taking m=1 in the factorization. For the jth Fourier coefficient the free average has modulus |c_g(j)|/φ(g)≤gcd(g,j)/φ(g)≤j/φ(g), by the Ramanujan sum formula. Summation against rʲ/j gives the result. Thus the normality requirement is equivalently that the selected a=1 has vanishing excess over this explicit conditional mean, even taking b=1. It is exactly the transfer from a finite arithmetic ensemble to its named real observation that remains open. The log statistic with r=1 has a singularity; the proved equivalence uses 0<r<1.

## What can pass the finite-place checks and fail the real test?

For each shell keep all four original injections. At any finite list of primes other than 3 prescribe arbitrary nonnegative precisions k_p, including any desired binary precision. Set M=∏p^{k_p} over that list. Choose a rational comparison seed s=M a/3ʲ within B⁻⁵16⁻²ᴮ of −π/16. This is possible by taking j large and rounding a on that lattice. A finite rational BBP interval for π/16 suffices if computability of the choice is required. The difference in unwrapped state is exactly 16ⁿs. Thus the comparison matches the zero-seed state to all named local precisions away from 3. Its only possible seed denominator prime was already present in the original source.

For every raw pair the denominator outside 3 still contains **all** original non-3 primary powers because the additional rational is integral there. Those powers together have product at least exp(cB)/(16B). Thus every distinct gap still gives a cyclotomic unit even after multiplication by m≤exp(ηB), and the full product of its absolute conjugate sizes is still one. Yet every completed real phase on this shell is within B⁻⁵ of zero, so E_B(1;r) tends to −log(1−r) along these comparisons. A new seed is chosen for each shell, and heavy denominator depth at 3 is permitted in this control. The conditional norm estimate above was proved for the original bounded prime-power envelope; the counterexample here tests the *unit*, original local precision, and full-norm implications. The example cannot decide the asymptotics of the original zero seed.

[Exact denominator and finite product controls](unit_probe.py) · [Receipt](unit_receipt.json)
