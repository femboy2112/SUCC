# A rational BBP observable equidistributes over the reals while tending to zero in the binary completion

Use P_k=P_(0,k) from the [common address-moment construction](ADDRESS_RECIPROCAL.md). Its inputs are the four original lane labels and geometric address moments. Set

    α=π/16,   Y_k=16^k P_k,   e_k=16^k(α−P_k),   I_k=Y_(k+1)−16Y_k.

The rational sequence I_k satisfies two unconditional laws:

1. Its fractional parts are uniformly distributed on the real circle.
2. Its exact binary valuation is 12k−2 popcount(k)+3 at every k≥1.

Both conclusions concern the very same rational numbers and every calculation uses the literal source. The remaining physical question can be asked using a second rational sequence. The ordinary consecutive differences Y_(k+1)−Y_k equidistribute on the real circle **if and only if** π is normal in base 16.

## Locating the drift to absolute precision

Write p=15/16 and q=1/16, C=Γ(1/8)² p^(7/4)/30. The leading relative asymptotic in the address construction can be sharpened to the absolute expansion

    e_k = C k^(3/4) − π/64 + D k^(−1/4) + O(k^(−1/2)),
    D = −13 C/192 − Γ(5/8)² p^(3/4)/120.

In the single-lane notation of that note, for fixed z>0 the relative coefficient of 1/k in e∞(z) is

    −[z²+q(z−1)²]/p,

with a relative O_z(k⁻²) remainder. Here are details for retaining the constant and phase. The denominator D_k(z)/16^k is E[(z)_L/L!] at a binomial (k,p) variable L. Put r=z−1. Its leading term (pk)^r/Γ(z) has first relative correction [qr(r−1)+zr]/(2pk). This follows by using Γ(L+z)/Γ(L+1)=L^r[1+zr/(2L)+O_z(L⁻²)] and Taylor-expanding at pk. On |L−pk|≤pk/2 a fourth-order remainder after the cubic term costs O_z(k⁻²) relatively, since the third centered moment is O(k) and the fourth is O(k²). The discarded tail is exponentially small by the binomial bound, including L=0, where the original expression is finite.

For the integral numerator set v=pkt. The logarithm of the k-th power is k log[(1−t)/(1−qt)]=−v−(1+q)v²/(2pk)+O(v³/k²). The extra factor (1−qt)⁻¹ contributes qv/(pk). Integrating against v^(z−1)e^(−v) gives the relative term [qz−(1+q)z(z+1)/2]/(pk). For a remainder bound, restrict first to v≤k^(1/8); the expanded integrand has error dominated by k⁻² times a fixed polynomial in v times v^(z−1)e^(−v). On the complement use (1−t)/(1−qt)≤exp(−pt) for 0≤t≤1. Subtract the denominator correction to get the claimed coefficient. At z=1/8 it is −13/192. The lane z=1/2 has weight −2 and contributes the constant −2Γ(1/2)²p/120=−π/64. The z=5/8 lane gives the other term in D. The lane z=3/4 first contributes at order k⁻¹ᐟ². These powers belong to the four actual addresses.

Thus e_(k+1)−e_k=(3C/4)k^(−1/4)+O(k⁻¹ᐟ²), and if h_k/k^(1/4)→u≥0 then e_(k+h_k)−e_k→3Cu/4. Short fixed lags have vanishing phase difference even though the fractional parts of e_k are uniform.

## Checking the two places

For each nonzero integer m and real a≠0, the shell average of exp(2πima k^(3/4)) for N≤k<2N is O_(m,a)(N^(−3/4)). Indeed the successive phase increments Δ_k=ma[(k+1)^(3/4)−k^(3/4)] have one sign and decrease in magnitude, between constant multiples of N^(−1/4). For large N their magnitudes are below 1/2. Telescope the consecutive exponentials using 1/[exp(2πiΔ_k)−1]=−1/2−(i/2)cot(πΔ_k). The two endpoints and total variation of this monotone imaginary part cost O_(m,a)(N^(1/4)) for the sum. Weyl's criterion and the absolute expansion give equidistribution for e_k. Since

    I_k=16e_k−e_(k+1)=15C k^(3/4)−15π/64+O(k^(−1/4)),

the same argument gives an O_m(N^(−1/4)) shell-average bound for every nontrivial integer character of the rational I_k. Conversely, v₂(P_k)=λ_k=8k−2 popcount(k)−1, and λ_(k+1)−λ_k=6+2v₂(k+1)>0. Thus v₂(I_k)=4(k+1)+λ_k, as asserted. The angle distribution and the binary zero are both theorems on the original rational construction. Adjacent P_k increase: the [Wronskian](PRIME_ORDER_DIGITS.md) expresses each lane increment as 15·16^k/[(k+1)D_k(z)D_(k+1)(z)], positive and decreasing in z. The signed weighting therefore preserves positivity.

## Which consecutive readout still contains the original digits?

The ordinary difference satisfies

    Y_(k+1)−Y_k = 15·16^kα − (e_(k+1)−e_k).

The error tends to zero at the displayed rate, so all limiting averages of continuous circle observables are the same on these two sequences. Equidistribution of 15·16^kα is equivalent to that of 16^kα. To see the less immediate implication, take any subsequential empirical limit μ of the latter. It is invariant under multiplication by 16, and multiplication by 15 sends it to Haar if the former equidistributes. Since multiplication by 15 maps Lebesgue-null sets to null sets, μ is absolutely continuous. Its nonconstant Fourier coefficients are invariant along the 16-ladders and tend to zero at large frequency by Riemann–Lebesgue. Hence μ is Haar. This establishes the claimed normality criterion using just two adjacent rational approximants per measurement.

A changed seed s replaces α by α+s and P_k by P_k+s. Every I_k and every drift e_k stays the same, while s=−α gives a constant completed orbit. Such a change need not leave the approximants rational. It shows why equidistribution of the radix difference, established above for the genuine rational data, cannot by itself settle the ordinary difference. The [selected numerator experiment](SELECTED_PREFIX.md) isolates the additional source information needed.
