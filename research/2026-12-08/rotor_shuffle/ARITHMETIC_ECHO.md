# A persistent digit bias makes positive-density signed echoes on prescribed prime multiples

Take any limiting pair of the actual ordinary and shuffled shell laws, ν and ρ. The first is invariant under T:x↦16x. The second gives probability one to numbers normal for T^p, for every fixed positive integer p. For the latter, apply [the shuffled normal-points theorem](SHUFFLED_NORMAL_POINTS.md) directly with radix 16^p: invariance of the joint law under (X,I)↦(16X,I) implies invariance under its pth iterate, and I remains Haar. Write σ=ν−ρ and e(x)=exp(2πix); take Fourier coefficients with positive sign. For any h≠0,

    lim_(D→∞) D⁻¹ Σ_(d=1)^D σ̂(h(16^(pd)−1))
        = || E_ν[e(hX) | invariant events of T^p] ||²
        ≥ |ν̂(h)|².

In particular the limit is real and nonnegative. To prove it, write e(h(16^(pd)−1)x) as the product of the conjugate of e(hx) and the dth iterate of e(hx) under T^p. The mean ergodic theorem in L²(ν) gives the squared norm on the right. Under ρ the iterated Weyl averages go to zero almost surely by normality for T^p; dominated convergence kills the ρ term. This proof permits nonergodic ν. In an ergodic component for T^p the limiting mass is the squared magnitude of that component's mode.

Suppose a=|ν̂(h)|>0. Since Re σ̂≤2, the lags d with Re σ̂(h(16^(pd)−1))≥a²/2 have lower asymptotic density at least a²/(4−a²). This follows by bounding the mean above by a²/2 plus (2−a²/2) times the exceptional proportion. Distinct positive lags give distinct nonzero angular modes for h≠0. Thus a single stationary digit bias forces infinitely many *positively signed* discrepancies. The repetition does not consume independent information. It follows from a positive projection of the same function onto time-invariant events.

**One prescribed arithmetic progression of modes already suffices.** Pick any odd modulus M and p with 16^p≡1 mod M. All these teeth are multiples of M. If ν differs from Haar, stationarity allows removing every factor 16 from some h with ν̂(h)≠0. Then every tooth has 16∤h(16^(pd)−1), and its exact binary valuation is v₂(h)∈{0,1,2,3}. On the true BBP shells the necessary and sufficient upper bound can therefore be restricted to

    Σ_(k≥1, M|k, 16∤k) |σ̂_B(k)|²/k² → 0.

For sufficiency, follow any convergent subsequence of the joint shell laws, and use positivity to conclude every fixed Fourier coefficient in the selected set vanishes. A non-Haar ν would give the contradiction above. Necessity follows from the original J_B criterion. The argument works for each fixed odd M even when only angular discrepancies on increasingly sparse multiples are retained. Arbitrarily changing M with B would require a new uniform estimate: for M(B)→∞ the displayed statistic is O(M(B)⁻²) for every source whatsoever.

For the proposed witnesses, ord₃₇(16)=ord₇₃(16)=9 and ord₄₃(16)=7. Take p=63. Every one of the positive-density teeth is simultaneously divisible by 37, 73 and 43. For positive d, the odd-prime lifting formula also gives v₃(16^(63d)−1)=3+v₃(d). This result concerns harmonic *indices* of the actual signed scalar comparison under a hypothetical bias; it makes no claim about the prime divisors of any individual BBP numerator. The probe also takes the exact four-lane rational readings on shells B=4,8,16 and applies the actual first three indicated h=1 frequencies modulo each denominator. Both signs occur in the finite measurements. The reported trigonometric values are rounded and the denominator reductions are exact. Taking p to be a still larger fixed multiple imposes arbitrarily many additional odd arithmetic constraints, independently of decimal digit reversal. [Executable exact controls](arithmetic_echo.py) · [Receipt](arithmetic_echo_receipt.json)

To use this as a normality proof still requires a source bound on the indicated coefficients. A decay estimate for their Cesàro real part in the stated order, first the shell subsequence and then the lag, would also suffice at every primitive h. Switching these limits or inserting a growing prime cutoff inside the shell is a different assertion.

The [finite triangular theorem](FINITE_ARITHMETIC_ECHO.md) proves a growing-lag estimate directly on the actual shells under an explicit cutoff. It gives one exactly rational dyadic-shell criterion.
