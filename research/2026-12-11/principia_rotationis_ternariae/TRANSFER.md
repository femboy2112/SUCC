# RT-05–06 — Selected complement debt and an exact omitted-bank rational countermodel

## RT-05. The missing signed gate (PROVED LOCAL identity and conditional estimate)

Use RT-01/02's actual shell and Q=3^j,R=Q/3,L=3^(m-j+1), K rotation blocks. For integer ell with R not dividing ell, define a unit character C_n=e(ell y_n), e(x)=exp(2pi i x). On each full R-cycle its sum is zero. For any consecutive subinterval J⊂I of N clocks,

    |sum_(n in J) C_n| <= (4N/L+5)(R-1),

by discarding full cycles and counting unfinished blocks. This is a source-selected phase estimate in the native coordinate, sharper than merely a histogram identity because it gives interval control. If g_n is any complex report with |g_n|<=1, summation by parts gives

    |B^-1 sum_I C_n g_n|
       <= K(R-1)/B [ |g_(2B-1)|+sum_(n=B)^(2B-2)|g_(n+1)-g_n| ].

Proof: write prefix sums S_j of C and telescope, bounding each |S_j|<=K(R-1); the last endpoint is explicit. Thus all slowly varying reports with variation o(B^(1/3)) decouple from this native rail at j=ceil(m/3). This also extends to any fixed low-dimensional partition with paid interval count, and RT-02 proves actual joint product with n mod q for gcd(q,3)=1. An arbitrary report is not assumed slowly varying.

For a desired **fixed real** frequency h!=0, take the authenticated complement

    g_n = e(h x_n - ell y_n), x_n={U_n}.

Then the real selected average is exactly B^-1 sum C_n g_n. A sufficient transport gate would be variation of this actual complement o(B^(1/3)), or a weaker blockwise criterion: partition the uninterrupted rotations into full R-cycles C and incomplete ends of total length <=K(R-1). For each full cycle choose its mean gbar_C. Since the sum of C_n over the cycle is zero,

    |W_B^raw(h)| <= K(R-1)/B
             + [B^-1 sum_full_cycles sum_(n in C) |g_n-gbar_C|²]^(1/2).

Cauchy-Schwarz, with the full-cycle fraction <=1, proves the square-root bound. This is a source-conditioned error budget, not a claim that the complement variance is small. Could also prove signed cyclic correlations cancel rather than require small variance; the displayed sufficient condition is not necessary. On clean transitions the complement obeys g_(n+1)=g_n^16 e(h r(n+1)) for raw phases; for completed phases z replace e(h r) by 1, because y evolves by the same radix without impulse. That gives a concrete coupled object for the next attack. It does not imply slow variation. The strongest next test is to bound this actual complement using the other exact prime-birth supports and chronological carry signs; evaluate raw vs transported and retain omitted-bank/shuffled controls.

A different way to see the price: with M the full odd common denominator through 2B-1, v3(M)=m, k_n=M U_n integer, M'=M/3^m, one has

    e(ell y_n)=e(H_B U_n), with H_B an integer multiple of M/3^j.

More precisely choose an integer v satisfying v M'≡ell mod3^j and put H_B=v M/3^j; then H_B U_n=v k_n/3^j and e(H_B U_n)=e(ell a_n/3^j) exactly. Choose 1<=v<3^j when ell is nonzero modulo R. These are moving, typically huge conductor-dependent frequencies. Every nonzero such H_B is divisible by the odd number M/3^j≥3^(m-j), so even after removing powers of 16 it cannot equal a prescribed fixed h for large m. The standard completion estimate |e(H_B x)-e(H_B z)|<=2pi |H_B| T_n is not a uniform small bound at these conductor-dependent frequencies. Thus selected native cancellation cannot be read as the desired fixed primitive mode. Contrast #897 PIN5 (large family of actual characters with selected exceptional member) and PIN4 (a FIXED integer multiplier can be pulled back by chronological correlations). Here the multiplier depends on B; that fixed-frequency proof does not apply. Large frequencies with vanishing amplitudes also have negligible individual inverse-Laplacian weights, so do not by themselves upper-bound the full real Green energy.

At fixed h, completed-vs-raw W differs by <=2pi|h|/[(8B+1)(8B+2)], so a genuine selected raw estimate on all B would suffice. Even a real cancellation proof just on the special B here needs an additional cofinal coverage argument; arbitrary sparse shell convergence is not the all-shell criterion. No selected real bound tending to zero is asserted from RT-05 alone.

## RT-06. Rational completion while preserving every other primary bank (PROVED LOCAL adversary)

This is a different shadow from #893 V-05 (rational-moment/positive kernel construction), and extends the one-omitted-place principle in #877 VI-06. It retains the entire original 3-primary fractional chronology, not just a finite phase measurement. It does NOT preserve the literal all-clock four-pole rational function or guarantee all its moment/Hankel positivity properties.

**Theorem.** Fix any odd prime q and any finite prefix cutoff L>=1. There exists a computable rational sequence r'(n) with r'(n)=r(n) for n<=L; positive strictly decreasing; odd reduced denominators; |r'(n)-r(n)|<=2^-n (or any prescribed positive computable tolerance sequence, tightened below); and rational completion beta=sum_(n>=1)16^-n r'(n) in (0,1). Let U'_0=0,U'_n=16 U'_(n-1)+r'(n). Then for every n,

    U'_n-U_n ∈ 16^n Z[1/q].

Consequently for every prime p!=q the p-primary fractional parts of the rational states are identical at every clock (difference is p-integral), and the 2-adic difference is divisible by 16^n. At q=5,7,11 in particular the complete selected ternary coordinate of RT-01/02 is preserved exactly for every m,j,n in its scope. The shadow's completed real phase is {16^n beta}, eventually periodic and nonnormal. The same leading tail asymptotics and every fixed polynomial asymptotic order are preserved by exponential force closeness.

Proof: alpha=pi/16 is computable by certified positive BBP partial sums. For n>L choose a positive computable rational tolerance eps_n<=min(2^-n, r(n)/4, (r(n-1)-r(n))/4, (r(n)-r(n+1))/4) and any additional desired positive rational tolerance. The original positive split makes all these bounds strictly positive. Density of Z[1/q] in R permits a computable sequence a_n in Z[1/q] with

    |a_L-alpha| < eps_(L+1)16^(-L-1)/4,
    |a_n-alpha| < min(eps_n16^-n, eps_(n+1)16^(-n-1))/4   (n>L).

For example choose a rational interval enclosing alpha with width below one-quarter of the desired tolerance; floor its lower endpoint to a q-power mesh finer than another quarter. The positive-tail BBP bound guarantees algorithm termination. Make a_L=beta in (0,1), possible by additionally requiring small enough tolerance. Set delta_n=0 for n<=L and

    delta_n=16^n(a_(n-1)-a_n)   (n>L),
    r'(n)=r(n)+delta_n.

Then |delta_n|<eps_n/2 by the two consecutive approximation bounds. The tightened tolerances give r'(n)>0 and r'(n)-r'(n+1)>0, including transition at L. Odd denominators persist because q odd and the literal original denominators odd. For n>L the perturbed head telescopes:
    U'_n-U_n=16^n sum_(k=L+1)^n16^-k delta_k=16^n(beta-a_n).
The identity proves membership in 16^n Z[1/q]; at earlier clocks the difference is zero. Since a_n→alpha, the completed real value is beta by the infinite telescoping sum; the new tail tends to zero. Errors are exponentially small, so any polynomial asymptotic expansion common to the original source and its tails survives. This uses only computed rational enclosures of the original alpha to construct an adversarial source, not an alternate literal BBP solution. QED.

**Stronger crucible for the new positive results.** For q!=3, multiplying the difference by 3^m gives zero modulo 3^j for every j<=m. Thus RT-02's selected native distribution and every clock-conditioned statistic are identical on the shadow. In the RT-03 frozen-head proof, the shadow's extra denominator prime can only be q (arbitrary power); every other prime-primary component is unchanged, and v3 of the reduced denominator is still m. For the extra q-power order, v3(ord_(q^v)(16))<=v3(q-1) since q!=3. For each fixed S and sufficiently large e in the constructive RT-03 progression, this is <=e-1. Therefore the shadow also satisfies the **same exact real frozen-head uniform-grid factor theorem** along those B. Yet its completed real source is rational. This is a constructive disproof of a proof strategy using only the combination of selected native marginal, real full-period cancellation, arbitrary finite literal prefix, and exponentially close small forces. At the actual zero-seeded four-pole source, the omitted q corrections are not legal general force modifications: exact source equality is a load-bearing hypothesis. The shadow deliberately violates it, so it does not refute pi normality or the possibility of a proof using the literal all-clock pole law. It identifies where to seek the extra discrimination: the actual signed complement, joint local support, or a global rigidity estimate beyond these marginal/cycle statistics.

Independent exact Python controls use omitted q=5,7,11 and prefixes L=1,4,10, construct nine beta values, and replay first 24 clocks with exact certified approximation intervals, positivity, decrease, telescope and primary denominator tests. For instance q=5,L=4 yields beta=5992112452/30517578125. The infinite assertions follow from the construction and telescoping proof, not finite simulation. See #877 VI-06 for older omitted-place support violations, #893 V-05 for the stronger positive-moment rational shadow, #894/#896/#897/#898 for vacuum-specific and Gaussian adversaries. No priority claim.

## Verdict

The causal FPGA now has an exact selected ternary gate and exact real frozen-head transfer. Its remaining selected real output obstruction is quantitatively located. We have not found a source-specific inequality controlling the actual complement. The mathematical vacuum can support the correct arithmetic source and a deliberately altered source with all the above local successes; only the literal source constraints and genuinely selected cross-rail statistics can distinguish the normality claims. No physical vacuum law asserted.
