# Reduced numerators on the actual Meixner denominators

Let a_k/q_k=P_(0,k) be the reduced source fraction in [the address reconstruction](ADDRESS_RECIPROCAL.md), with 0<a_k<q_k for sufficiently large k. All denominators q_k are odd, log q_k=Θ(k), and q_k≥c 16^(2k) 2^(−2 popcount(k)). The actual numerator is selected by the four labelled moment computations. We compare its incomplete orbit to every reduced numerator on that very denominator. The starting clocks, period and denominator remain fixed.

## A single rational target

For a reduced residue a modulo q_k put r_i=[16^i a] modulo q_k in [0,q_k), 0≤i<k. Define

    C_k(a;q_k) = 1/6 − Σ_{i,j} [r_i−r_j]_q (q−[r_i−r_j]_q)/(k² q²),    q=q_k.

**Exact logical target.** π is normal in base 16 if and only if C_k(a_k;q_k)→0. The statement uses one sequence of rational numbers, computable by sorting k integers. The first k exact circle phases of P_(0,k) and those of π/16 are within O(log(k+1)/k) in average circle distance: the signed real error is O(k^(3/4)16^(−k)); cap the multiplied error at one for the last ⌈log₁₆ k⌉ positions and sum the geometric bound before them. Lipschitz continuity of the Bernoulli kernel transfers the energies with the same error. The [Bernoulli proof](BERNOULLI_GAPS.md) then applies to prefixes. This is an equivalent test. The comparison estimates below hold independently of how the genuine numerator performs.

## What the denominator and the primitive period already buy

Take a uniform reduced numerator a mod q, q>1 odd, and abbreviate Q_h=q/gcd(q,16^h−1). Define rad(1)=1 and ω(1)=0. Exactly

    mean_a C_k(a;q) = 1/(6k)
      + [1/(3k²)] Σ_{h=1}^{k−1} (k−h)(−1)^ω(Q_h) rad(Q_h)/Q_h².

Indeed a lag h sends a uniform unit of q to a uniform unit of Q_h after division by its gcd and multiplication by a unit. Inclusion-exclusion and Σ_{j=0}^{N−1}B₂(j/N)=1/(6N) give the unit mean (−1)^ω(Q)rad(Q)/(6Q²), including Q=1. The diagonal contributes the first term. Every member of this ensemble has the same primitive period ord_q(16) as the selected fraction. The correction is bounded by (3k²q)⁻¹Σ_h(k−h)16^h=O(16^k/(k²q)). On the actual q_k this is exponentially small. An exact small mean over numerators on one denominator does not bound its distinguished term.

## Exponential sparsity even when genuine CRT information is fixed

Fix 0<η<1. For each k retain any divisor D of q=q_k with D≤16^((1−η)k) and require a≡a_k mod D. Sample uniformly from the reduced residues satisfying that requirement. The distribution of the entire k-digit initial hexadecimal word of a/q has total variation distance at most

    16^(−η k+o(k))

from k independent uniform digits, uniformly in this choice of D and the unit residue. The k-tick empirical frequencies of any prescribed finite digit word therefore admit exponential concentration on these same constrained ensembles.

Here is a direct finite bound. Write t for the number of primes in q that do not divide D, ρ for the product of (1−1/p) over those primes and M=(q/D)ρ for the exact ensemble size. In a real interval I⊂[0,1), count integers a with a/q∈I, a≡a_k mod D and gcd(a,q)=1. Inclusion-exclusion over the t primes leaves progressions of step De for squarefree e coprime to D. Each count differs from q|I|/(De) by at most one, since I is half-open. The signed sum differs from M|I| by at most 2^t. Apply this to the 16^k equal half-open cells and sum to get TV≤16^k 2^t/(2M). For any ε>0, 2^t/ρ≤C_ε q^ε: factors 2/(1−1/p)≤p^ε for sufficiently large p, and there are only finitely many smaller primes. The two height bounds on q_k give the stated exponential estimate. Exact behavior for large k is an arithmetic deduction, without a prime independence assumption.

For a fixed word of length m and tolerance ε>0, split its k−m+1 allowable starts into residue classes modulo m. Indicators within each class are independent for uniform digits. Hoeffding's inequality and a union bound give deviation above ε in absolute value with probability at most 2m exp(−2⌊(k−m+1)/m⌋ ε²) plus the preceding TV error. The k digit statistics here are for the numerator ensemble. The normality target for the individual true numerator uses the continuous energy above, avoiding any guess about which early digits survive a boundary carry. [Hoeffding, 1963](https://doi.org/10.1080/01621459.1963.10500830)

**Finite binary constraint, with its price exposed.** More generally fix a modulus L≥1, including even powers, and a residue c with gcd(c,gcd(L,q))=1. Work with canonical representatives 0≤a<q and put ρ=∏_{p|q,p∤L}(1−1/p), t=#{p|q:p∤L}. The actual ensemble size N is qρ/L+O(2^t), with error at most 2^t. The same interval count gives discrepancy at most 2^(t+1)/N and word TV at most 16^k 2^t/N whenever N>0. Thus one can retain the *exact* binary numerator valuation λ_k by fixing a≡2^λ_k mod 2^(λ_k+1), with further odd residues if desired. The bound is useful when the resulting quotient q/L is large enough. The proven lower height estimate by itself does not guarantee this for the full λ_k. The finite probe reports the available margin on actual initial fractions. There is no uniform distribution assumption about their integer quotients.

**Verdict.** Positive-density real word bias occupies an exponentially small fraction of allowed reduced numerators under the stated CRT budget, even though every comparison has the source's true denominator and primitive period. Proving that the four-lane rule selecting a_k escapes these exceptional sets for every word and tolerance remains open. The signed Bernoulli energy gives an exact alternative for testing this selection.

**Opposite finite outcomes in the same class.** The very same bound shows the count in each individual word cell is at least M/16^k−2^t, strictly positive for all sufficiently large k under the stated divisor budget. Hence even the all-zero prefix and every maximally prescribed word remain possible on that denominator with the selected residue and exactly the same primitive period. The sparsity conclusion and this exact possibility statement are compatible. The [probe](bernoulli_prefix.py) also counts all cells at the first three orders after fixing both the actual numerator's binary valuation and its residue mod 17.
