# One source address can disclose a clock after any blind delay

The concurrent [PR #723](https://github.com/femboy2112/SUCC/pull/723) supplies this construction. The [LD-04 source-address construction at 35ef76dc](https://github.com/femboy2112/SUCC/blob/35ef76dc51f329276c95f7779cfd58468ced5eb9/research/2026-12-06/interferentia_latent_defect/RANK.md) provides a port with no future plateau cutoff. Choose a **fixed** bank of m distinct primes p_i≡1 mod 4, fix d=16 and an integer shell B≤n<2B with n≡0 mod 4. Set K_i=floor(log_{p_i}(8B)), Q_i=p_i^{K_i}, and t_i=ceil(Q_i/8). The single original denominator address Q_i is active with weight w_i in {4,−1}, a p_i-unit. It is already born by B. Its return contribution is

    X_i(n)={(16^d−1)16^{n−t_i}w_i/Q_i}.

The measurement follows this **same denominator address** at every later clock. New injections elsewhere do not affect the summand. A whole p-primary BBP state would require accounting for those injections. This distinction makes the delay quantifier stronger than for the [natural primary-return observer](PRIMARY_DIGIT_DISCLOSURE.md).

Use LD-04's k=m+1, θ=(2k+1)/(2k(k+1)), M=lcm(4,ord_{p_i}(16) for all i), c_i=v_{p_i}(16^M−1), s_i=floor(θ log_{p_i}B), and Δ=M∏p_i^{s_i−c_i}. For all sufficiently large B this is an integer, s_i≥c_i, and Δ≍B^{mθ} with bank-dependent constants. Keep only Λ=n mod Δ. Its occupied cells have clocks n_j=n₀+Δj, 0≤j<L_λ, with L_λ=B/Δ+O(1)≍B^{1−mθ}, using Δ divisible by four. Write ν_i=v_{p_i}(16^d−1) and r_i=K_i−ν_i. At large B the reduced denominator of the chosen X_i is p_i^{r_i}; let a be the reduced canonical numerator at n₀.

Fix any one i. At clock n_j+g, for **any known nonnegative integer g**, possibly growing arbitrarily with B, the canonical numerator in modulus p_i^{r_i} is

    R_g(j)=[16^g a (16^Δ)^j]_{p_i^{r_i}}.

The first s_i low digits are the same for every candidate at this delay; Λ, g and the source specify them. Read the next e base-p_i digits from the low end, namely floor((R_g(j) mod p_i^{s_i+e})/p_i^{s_i}), with e≤r_i−s_i. If the unreduced native denominator Q_i is used instead, skip ν_i+s_i low positions. The schedule g must be common to the candidates in the cell, or otherwise announced without an uncharged hidden-clock input.

**Exact decoding law.** Two candidate clocks have the same report precisely when their indices agree modulo p_i^e. Indeed v_{p_i}(16^Δ−1)=s_i by lifting the exponent, so multiplying the difference of the two geometric powers by the common unit 16^g a gives valuation s_i+v_{p_i}(j−j') before reduction. At full precision the exact period in the fiber index is p_i^{r_i−s_i}≍B^{1−θ}. For m≥2, its ratio to the cell size grows as B^{(m−1)θ}. For every sufficiently large shell set e_λ=ceil(log_{p_i} L_λ). Then e_λ≤r_i−s_i, every actual clock in every occupied cell is identified, and the declaration is valid **for every delay g at once**, with no excluded source times, tail limit or rare seam. Transmitted capacity e_λ log p_i differs from log L_λ by less than one p_i digit. This counts the port output; computing it is a distinct resource.

At intermediate depth e the exact posterior for the uniform clock is uniform over one residue class of j mod p_i^e. The classes have floor(L_λ/p_i^e) or ceil(L_λ/p_i^e) members. Thus the clock entropy remaining under the registered observations is ((1−mθ)log B−e log p_i)_+ + O(1), for fixed bank and uniformly in g and the allowed e. Write F for that port output. Once a single delayed port and Λ decode N, **every** deterministic current source mark T(N) satisfies the exact realized identity log[P(F|Λ,T)/P(F|Λ)]=−log P(T|Λ). As in [LD-06/07](https://github.com/femboy2112/SUCC/blob/35ef76dc51f329276c95f7779cfd58468ced5eb9/research/2026-12-06/interferentia_latent_defect/MOONSHOT.md), a normality deduction still needs control of the actual signed complementary signal.

For m=1 the ratio of full period to fiber size is only bounded above and below by positive constants. There may be aliases even at full depth. With p=5, d=16, M=4 and B=1,000, the actual retained address is 3,125, the single cell in the stride-four sample has 250 clocks, and the within-cell numerator period is 125. Each full read has two possible clocks at every delay. The unrefined one-prime formula guarantees a bounded list, and hence O(1) residual clock entropy. If exact recovery is desired one can add a fixed coprime index factor to Λ: replacing Δ by hΔ with h prime to p preserves s_i and the period and cuts the fiber size by h up to endpoints. Any such h sufficiently large in terms of the fixed prime and d removes all aliases for large B, at an O(1) information cost.

**Independent arithmetic check.** With B=25,000 and p=5,13 the [finite calculation](permanent_address.py) enumerates every stride-four clock in three occupied cells, the candidate words on both primes and all intermediate prefixes at delays 0, 137 and 10^100+39. It uses modular exponentiation of the exact original denominator-address term. It also retains the m=1 persistent-alias control. This finite B need not meet the sibling's asymptotic Weyl exponent hypotheses; the elementary decoding test uses only the displayed integer periods and finite cell sizes.

## A constructive decoder and the exact joint precision threshold

Write p for a chosen prime, s for its known depth, G=16^Δ and A for its known numerator at the first candidate clock after the delay. A report with e additional low digits supplies R=A G^j modulo p^{s+e}. Suppose an index jₖ congruent to j modulo p^k has been recovered, starting with j₀=0. At precision p^{s+k+1} put U=A G^{jₖ} and Dₖ=(G^{p^k}−1)/p^{s+k}. The latter is a p-unit by the valuation formula above. The next digit of the rank is

    cₖ = ((R−U)/p^{s+k}) (U Dₖ)^{-1} mod p,
    jₖ₊₁ = jₖ+cₖ p^k.

Indeed the binomial expansion of (1+p^{s+k}Dₖ)^{cₖ} reduces to its constant and linear terms at this precision. All the input quantities can be reduced modulo p^{s+k+1} before the divisions. This directly reconstructs the index without enumerating the clocks in the fiber.

In a bank of distinct primes, eᵢ additional digits on each measured address recover the common rank modulo P=∏pᵢ^{eᵢ} by the Chinese remainder theorem. On a fiber of length L the number of distinct readouts is exactly min(P,L). Every rank is recovered precisely when P≥L. If P<L, ranks 0 and P give an explicit indistinguishable pair at every known delay. This supplies the sharp tradeoff for a bank of partially read addresses.

A [separate exact implementation](address_rank_decoder.py) checks the rank updates against the two original source-address terms at the return endpoints. It uses 5 and 37 on six fibers on shells 2¹⁹ and 2²⁰, with a delay of 10³⁰ among the four tested. For the 2,913-clock fiber the minimal pairs of extra base-5 and base-37 digits are (0,3), (1,2), (3,1) and (5,0). For the 5,826-clock fiber they are (0,3), (1,2), (4,1) and (6,0). The probe checks 48 actual collisions at the first insufficient single-prime precisions. Shared endpoints and alternative precision schedules reuse clocks. [Exact counts and tested fibers](address_rank_decoder_receipt.json)
