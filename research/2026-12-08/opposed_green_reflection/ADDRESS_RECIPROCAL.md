# Reading the reciprocal through geometrically weighted address moments

Use the authentic zero seed and #756 EG-05–07, with lane labels J=(1,4,5,6) and weights w=(4,−2,−1,−1). Let U_n be the original unwrapped rational register and T_n its real future tail. We construct a rational number P_{n,k} from the labelled polynomial moments and evaluate its two errors. The changed-seed control and the incomplete exponential sum at the end specify the extent of the normality conclusion.

## A common rational readout

On a single lane put z=n+j/8, so the real addresses are 8(z+x) at x=0,1,2,… . The two normalized expectations from EG-06 are

    L∞ f = (15/16) Σ_{x≥0} 16^(−x) f(x),
    L₂ f = −15 Σ_{t≥0} 16^t f(−1−t).

They agree on rational polynomials. For example L binom(x,l)=15^(−l) in either completion by the geometric series. The authentic T_n and −U_n are respectively (1/120) Σ_j w_j L∞[1/(x+z_j)] and (1/120) Σ_j w_j L₂[1/(x+z_j)]. The second identity uses EG-06’s authenticated binary source anchor.

Take the degree-k Meixner polynomial for this geometric weight,

    M_k(x)=Σ_{l=0}^k binom(k,l)(−15)^l binom(x,l),        k≥1.
    D_k(z)=M_k(−z)=Σ_l binom(k,l) 15^l (z)_l/l!,

where (z)_l is the rising factorial. The rational polynomial
q_{k,z}(x)=(1−M_k(x)/D_k(z))/(x+z) has degree at most k−1. Form

    P_{n,k} = (1/120) Σ_j w_j L q_{k,z_j}.

Labels and the geometric law are part of this observer. Converting polynomial moments of x to those of the address 8(x+z) only changes the polynomial basis. This construction applies orthogonality in the discrete address variable. The Jacobi construction on the integral variable in #755 retains different measurements.

The generating functions Σ_k M_k(x)u^k=(1−16u)^x/(1−u)^(x+1) and
L∞[t^x M_k(x)]=(15/16)(1−t)^k/(1−t/16)^(k+1) follow by summing the finite binomial expansion. The latter has a zero of order k at t=1, giving orthogonality to polynomials of degree below k. Orthogonality also holds for L₂ by equality on polynomials. In each completion, the exact reciprocal error equals

    e(z) = L[M_k(x)/(x+z)]/D_k(z)
         = L[M_k(x)²/(x+z)]/D_k(z)².

Subtract the two expressions and use orthogonality to q_{k,z}. This is the familiar Gaussian quadrature identity applied to the actual pair of opposite Green expectations. [Classical Meixner polynomials](https://dlmf.nist.gov/18.19) · [Generating functions](https://dlmf.nist.gov/18.23)

## The signed real error and the −1 power

For real z>0 the first expression becomes

    e∞(z)=(15/16)/D_k(z) ∫₀¹ t^(z−1) (1−t)^k/(1−t/16)^(k+1) dt.

It is positive and strictly decreasing in z. Indeed the positive numerator integrand decreases with z and the positive polynomial D_k(z) is increasing. The positive lane has weight four and the three later lanes have total negative weight four, so T_n−P_{n,k}>0 for every n≥0 and k≥1.

At fixed z, as k grows,

    e∞(z) ∼ Γ(z)² (15/16)^(2−2z) 16^(−k) k^(1−2z).

For the denominator divide the finite sum for D_k(z) by 16^k. It is the mean of (z)_L/L! for a binomial (k,15/16) variable L, hence asymptotic to (15k/16)^(z−1)/Γ(z) by Stirling, binomial concentration and the polynomial growth bound. In the integral put t=v/k. The rescaled integrand is dominated by a constant times v^(z−1) exp(−15v/16), since (1−t)/(1−t/16)≤1−15t/16. Dominated convergence yields the other Γ(z) and power of 15/16. The smallest z=n+1/8 dominates the signed sum for fixed n. In particular, for C=Γ(1/8)²(15/16)^(7/4)/30,

    π/16−P_{0,k} ∼ C·16^(−k) k^(3/4).

Here the test function on the address is its reciprocal, exponent −1 as an ordinary power. The exponent family in #756 writes the same test as a^(−s) at s=1. The calculation uses the full geometric lattice and lane labels.

## The exact opposite-place residual and a binary isometry

All valuations below are v₂. Each z=n+j/8 satisfies v₂(z)=−d for d=3,1,3,2 on the successive lanes. Every z+x with x integral has that valuation. In D_k(z) the unique smallest-valuation term is l=k, whence v₂(D_k(z))=−dk−v₂(k!). On the backward addresses the generating function gives

    M_k(−1−t)=Σ_{l=0}^{min(k,t)} binom(k,l) binom(t,l) 15^l 16^(k−l).

In particular its valuation is at least 4 max(k−t,0), and M_k(−1−k) is odd. In the binary squared-error numerator L₂[M_k(x)²/(x+z)], the tth valuation is at least 4t+8 max(k−t,0)+d. The unique minimum 4k+d is attained at t=k. This locates the controlling address in the genuine backward tower; no sum of unnamed units can cancel it. After dividing by D_k(z)² the lane error has valuation

    4k+d+2dk+2v₂(k!).

The factor 1/120 and the lane weights make j=4 the unique minimum in the full signed combination for k≥1. Define B_{n,k}=P_{n,k}+U_n. With s₂(k) the number of ones in the binary expansion of k, we obtain

    v₂(B_{n,k}) = 6k+2v₂(k!)−1 = 8k−2s₂(k)−1 =: λ_k.

There is an exact lag law as well. For h≥1 the difference of the two squared-error numerators has unique minimum 4k+2d+v₂(h), since the difference of the reciprocal factors is −h/[(x+z+h)(x+z)]. For each summand in D_k(z), replacing z by z+h multiplies (z)_l by a unit congruent to one modulo 2^(d+v₂(h)); the leading-term bound then shows the same congruence for D_k(z+h)/D_k(z). Squaring gains at least one more bit. Consequently the difference from changing D_k(z)^(-2) has strictly larger valuation than the changed reciprocal numerator. Each lane’s error difference has valuation exactly d+v₂(h) above its valuation at one clock. The j=4 minimum survives, giving

    v₂(B_{n+h,k}−B_{n,k}) = λ_k+1+v₂(h).

After subtracting B_{0,k} and dividing by 2^(λ_k+1), this rational register preserves every binary distance between nonnegative integer clocks. On each full cycle of length 2^a, its residues modulo 2^a are a permutation. This is an exact occupation theorem in the binary observation coordinate. Changing the original seed by one shifts the binary error at clock zero by one, immediately breaking the asserted valuation.

## A long rational orbit carrying the actual Weyl test

Write P_{0,k}=a_k/q_k in lowest terms. Its denominator is odd and v₂(a_k)=λ_k. Since P_{0,k} tends to the nonzero finite π/16, q_k≥c·2^λ_k for sufficiently large k. The minimal period of the rational orbit under multiplication by 16 is ord_{q_k}(16); since q_k divides 16^ord−1,

    ord_{q_k}(16) ≥ log₁₆(q_k+1) ≥ 2k−s₂(k)/2−O(1).

There is also a matching order-of-growth upper bound log q_k=O(k). Write D_k(j/8) in lowest terms as A_(k,j)/2^b. Indeed for every odd prime p, binom(−j/8,l) is p-integral by continuous approximation by nonnegative integers. The binary valuation above gives b=dk+v₂(k!), and the real fixed-z asymptotic gives log A_(k,j)=O(k). Evaluate q_{k,z} at 0,…,k−1 and take Newton differences. The odd part of the common denominator of those k evaluations divides A_(k,j) times lcm(1,…,8k), since M_k is integer-valued there. Integrating the Newton coefficients introduces at most 15^(k−1). Thus the odd reduced q_k divides the odd part of 15^k lcm(1,…,8k) times the product of the four A_(k,j). The elementary Chebyshev bound log lcm(1,…,8k)=O(k) suffices. Consequently k is comparable to log q_k from both sides. The [prime order-digit calculation](PRIME_ORDER_DIGITS.md) determines individual denominator factors at 37, 43 and 73.

Let e(t)=exp(2πit). For any fixed nonzero integer h one has the quantitative comparison

    (1/k) Σ_{n=0}^{k−1} [e(h16^n π/16)−e(h16^n a_k/q_k)] = O_h(log(k+1)/k).

Indeed |π/16−a_k/q_k|=O(16^(−k)k^(3/4)). Discard the last ceil(log₁₆ k) clocks at cost O(log k/k); sum the Lipschitz bounds on all the earlier clocks by the geometric series. The right side can therefore serve as an exact rational triangular criterion: π is normal in base 16 precisely when the modular averages for a_k/q_k tend to zero for each fixed h≠0. One may use the same estimator through any shorter prefix with the corresponding explicit truncation error.

The approximants come from the zero-seeded moment germ, so recovering π as an unspecified limit of rationals is not an input assumption here. Distinctness of the first (2−o(1))k points and uniform binary residue counts still allow strong real bias in the observed first k positions. The open arithmetic step is cancellation in these specific incomplete modular sums, weighted by the selected starting numerators a_k. Neither the period bound nor the unweighted complete orbit determines those sums.
