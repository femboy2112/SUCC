# Which approximation orders activate 37, 43 and 73?

Use the rational approximation P_{0,k}=a_k/q_k in [the reciprocal theorem](ADDRESS_RECIPROCAL.md). Its single-lane denominator before combining the four lanes is D_k(z)=M_k(−z), apart from other possible factors in the associated numerator polynomial. We first count orders k for which p divides the odd numerator of at least one D_k(j/8), then prove an actual reduced-denominator conclusion for k<p. The prime in this calculation observes the approximation order k. The chronological nine-return readouts in #755 observe n at fixed lag.

Let p be an odd prime and x=−j/8 in the p-adic integers. Write x=Σ_i x_i p^i and k=Σ_i k_i p^i. Lucas's rule and Fermat's theorem give the finite product

    M_k(x) ≡ ∏_i M_{k_i}(x_i) (mod p).

Indeed binom(x,l) mod p is the product of binom(x_i,l_i) by reduction to integer representatives; equivalently use (1+u)^(p^i)=1+u^(p^i) in characteristic p through degree l. Terms l with any l_i>k_i vanish in the sum for M_k(x). The powers of −15 factor by digits, giving the formula, including p=3,5 by direct inspection. Digits above the highest nonzero k_i contribute M₀=1.

For x=−j/8 begin with N=−j and iterate digit e=N/8 modulo p in {0,…,p−1}, N←(N−8e)/p. Thus x_i has period dividing the multiplicative order of p modulo eight. The following are all roots k_i in {0,…,p−1} on **any** of the four lanes at the specified digit position. Position zero is the least significant digit.

| Prime | Even positions | Odd positions |
| --- | --- | --- |
| 37 | 10, 11 | 10, 11 |
| 43 | 5, 12, 19, 20, 24, 26, 30, 33 | 9, 12, 16, 18, 22, 23, 30, 37 |
| 73 | 2, 51, 52, 65, 70 | 2, 51, 52, 65, 70 |

The finite sums defining these entries are reproduced in the probe. An order has some vanishing lane factor iff a digit appears in the relevant column. Among 0≤k<p^r the exact proportions with a vanishing lane factor are respectively 1−(35/37)^r, 1−(35/43)^r and 1−(68/73)^r. The column at 37 masks a lane exchange: digits of −1/8 and −5/8 alternate between 23 and 4 in opposite orders, and these digits kill M₁₁ and M₁₀ respectively. At 73 the four lane digits are constant. These are base-p digit rules for explicit source-selected polynomials.

## When a vanishing lane forces a true reduced denominator

Put H_k(z)=L[(D_k(z)−M_k(x))/(x+z)] for one lane, so its readout is H_k/D_k. Its Wronskian is

    D_(k−1) H_k − D_k H_(k−1) = 15·16^(k−1)/k    (k≥1).

To verify, the generating function for M_k gives the recurrence
(k+1)D_(k+1)=(17k+1+15z)D_k−16k D_(k−1). The H recurrence is identical for k≥1 by L M_k=0. At k=0, D₀=1,H₀=0,H₁=15. The Wronskian therefore multiplies by 16k/(k+1) at each step. In particular all H_i(z),D_i(z) for i<p are p-integral when p is one of the table primes. If D_k is divisible by p for k<p, H_k is a unit. At a one-digit root in the table exactly one lane vanishes, as the finite lane table in the receipt verifies. Its nonintegral term survives combination because all the lane weights and 120 are p-units at these primes. Else all four terms are integral.

Consequently for each listed p and 1≤k<p one has **p divides q_k precisely for the k in the even-position column**. Here q_k really is the reduced modulus of the modular Weyl average for π. At k≥p the preceding p^r counts address the D factors; assertions about the full q_k require additional checks on the associated numerators and cancellation between lanes. Identifying a prime of the modulus does not settle the phase or the cancellation of its incomplete sum.
