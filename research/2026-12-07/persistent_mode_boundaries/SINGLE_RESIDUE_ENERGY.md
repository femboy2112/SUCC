# A biased shell pays polynomial energy on a sparse subset of its own residue class

Write b=16, e(x)=exp(2πix), zₙ={bⁿπ}, and W_B(k)=B⁻¹Σ_{B≤n<2B}e(kzₙ). Fix h with b∤h. Suppose that |W_B(h)|≥η>0. Define

    K_L = { h(1 + b Σ_{i=0}^{L−2} εᵢ bⁱ) : εᵢ∈{−1,0,1} },   L≥1.

Every member is congruent to h modulo b. All 3^(L−1) frequencies are distinct by uniqueness of signed-digit expansions at radix 16. Their maximum absolute value is |h|[1+b(b^(L−1)−1)/(b−1)]. In particular they belong to a single primitive residue and are multiples of h. The following lower bound holds along any sequence of biased shells B→∞ with L=⌊log_b B⌋:

    Σ_{k∈K_L} |V_B(k)|² ≥ B^{13η²/(24 log b) − o(1)}.

Here V_B(k) is the mean of e(kUₙ₊₁) for the genuine unwrapped four-tap BBP register on the same shell. Logarithms in exponents are natural. The same bound holds for W_B and holds in terms of H=bᴸ for every prescribed L→∞ with bᴸ≤B. Thus a subpolynomial upper bound restricted to these signed-digit sets for each fixed primitive h would imply hexadecimal normality. Removing a fixed number of outer digit positions enforces |k|≤B/2 even for a large fixed h, with the same exponent. The lower bound is universal for radix orbits. A matching source-specific upper bound for π remains open.

## Proof on the original shell

Choose ζ of unit modulus so f(x)=Re(ζe(hx)) has mean |W_B(h)| on the shell. Put t=η/2, a=1+t²/2, and

    P_j(x)=∏_{i=0}^{j−1}(1+t f(bⁱx)),     g=½log(1−t²)+η atanh(t).

The logarithm of 1+tv sits above its chord on [−1,1]. The chord is ½log(1−t²)+v atanh(t). Shifting the finite shell by i changes the mean of f by at most 2i/B. Applying Jensen to exp after summing the chord bounds gives

    mean_B P_L(zₙ) ≥ exp(Lg − atanh(t)L(L−1)/B).

Now telescope the product from its earliest factor. Exactly,

    P_L(x)−1 = t Σ_{j=0}^{L−1} f(b^(L−1−j)x) P_j(b^(L−j)x).

Move each summand's starting clock back to n. This costs at most 2(L−1−j)(1+t)^j/B per summand before the outer t factor. The resulting pairing mean_B f(zₙ)P_j(zₙ₊₁) is the real part of ζ times the character expansion of e(hzₙ)P_j(bzₙ). Its frequencies lie in K_L. By Cauchy–Schwarz and Parseval its modulus is at most √E ||P_j||₂, where E=Σ_{k∈K_L}|W_B(k)|² and the norm integrates against circle length. The fixed residue h mod b comes from the leading factor e(hzₙ), including the real part only after the pairing with the real product.

In the squared product P_j² the individual factors have frequencies ℓhbⁱ with |ℓ|≤2, and constant coefficient a. Only the all-zero choice sums to zero since the largest nonzero digit outweighs the preceding ones. Consequently ||P_j||₂²=a^j. Combining the bounds yields the finite inequality

    tL a^(L/2) √E ≥ exp(Lg−atanh(t)L(L−1)/B) − 1 − 2tL²(1+t)^L/B.

The endpoint error tends to zero when bᴸ≤B. The exponential gain is positive because

    2g − log a ≥ 2ηt − (4/3+1/2)t² = 13η²/24.

Indeed log(1−t²)≥−t²/(1−t²), atanh(t)≥t, and t≤1/2. Taking logs of the finite inequality gives E≥exp(L[13η²/24−o(1)]).

Finally, on this shell the genuine four-tap tail satisfies |bⁿπ−Uₙ₊₁|≤1/(15B²). The Euclidean distance between the W_B and V_B vectors over K_L is at most 2π H_L·3^((L−1)/2)/(15B²), where H_L is the greatest absolute frequency. This is o(1) for bᴸ≤B and fixed h. The reverse triangle inequality proves the raw-state assertion. For a fixed nonprimitive mode divide out its radix power, which changes the completed shell mean by O_h(1/B). Vanishing on every fixed mode over shells [B,2B) for all sufficiently large integer B implies vanishing on prefixes by the two-half decomposition and then normality by Weyl's criterion.

[Finite entropy and Fejér bound on the whole primitive bank](PRIMITIVE_ENERGY.md) · [Exact polynomial, clock and hostile-coherence checks](single_residue_energy.py) · [Receipt](single_residue_energy_receipt.json)
