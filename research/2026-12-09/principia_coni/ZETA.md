# CNX-04/05 — the positive zeta observation semigroup and completion

## CNX-04. Exact operator and trace (paper proof)

Let G=Zhat with Haar probability; Fourier characters chi_(a/d) are indexed by reduced a/d in Q/Z, d>=1 (a=0,d=1 for the constant). Let P_m be conditional expectation given x mod m, equivalently Haar averaging on the closed kernel m G. These are orthogonal conditional projections. Fourier expansion gives
    P_m chi_(a/d)=1_(d|m) chi_(a/d),
    P_m P_n=P_gcd(m,n).
For real s>1 define the norm-convergent positive Markov contraction
    K_s=(1/zeta(s)) sum_(m>=1)m^-s P_m.
Then K_s chi_(a/d)=d^-s chi_(a/d), since the sum over multiples of d is d^-s zeta(s). Thus K_s K_t=K_(s+t) for s,t>1, and the spectral definition extends to a strongly continuous self-adjoint contraction semigroup for all s>=0, K_0=I. The nonnegative generator L has eigenvalues log d with multiplicity phi(d) (domain of square-summable coefficients weighted by log^2 d). It is a conductor-resolution generator, not the physical prime occupation Hamiltonian log n in #812 or the inverse circle Hamiltonian. The inverse of K_s for s>0 is densely defined but unbounded (multipliers d^s); no bounded backward semigroup for negative s on all L2. Strong limit K_s -> P_1 as s->infinity; strong limit ->I as s decreases to zero by dominated convergence in the Fourier expansion. For s>0 the latter convergence is not operator-norm convergence: sup_d(1-d^-s)=1.

Trace class exactly for s>2, with
    Tr K_s=sum_(d>=1) phi(d)d^-s=zeta(s-1)/zeta(s).
Proof of equality: sum_(d|n)phi(d)=n and nonnegative rearrangement for s>1. If s<=2 the same convolution and divergence of sum n^(1-s) show failure of trace class for 1<s<=2; monotonicity handles s<=1. On finite quotient Z/LZ the projected kernel has weights on d|L and exact trace sum_(d|L) phi(d)d^-s. These are classical divisor/Fourier identities combined into a resolution-observation instrument. It is not a new physical partition of spacetime.

## CNX-05. Monotone prime-coordinate completion, finite and infinite observations

Choose independent exponential random variables E_p of rate log p, on a declared comparison probability space. For s>0 put v_p(s)=floor(E_p/s). Then Pr(v_p>=k)=p^-sk. Define the supernatural resolution M_s=prod_p p^v_p; in G the closed subgroup H_s=prod_p p^v_p Z_p defines a legitimate conditional observation (possibly infinitely many prime factors). Its Fourier survival probability is exactly
    Pr(d divides M_s)=prod_(p^a||d)p^-sa=d^-s.
Hence the expectation of the corresponding conditional projections is K_s for every s>0 (weak operator or Fourier dominated expectation). For s>1 the sum_p p^-s is finite; almost surely only finitely many primes activate, each with finite exponent, so M_s is a finite integer. The exact probability Pr(M_s=m)=m^-s/zeta(s) follows by independent geometric factors and the convergent Euler product. For 0<s<=1 the prime sum diverges: at s=1 use divergence of the harmonic sum and log Euler product, bounding the k>=2 terms by a convergent sum; for smaller s use comparison. Independence and Borel-Cantelli give infinitely many active primes almost surely. This extends the positive Markov model past the divergence of the finite-integer partition without assigning a normalized zeta law to integers at s<=1.

Under this common coupling M_s grows in divisibility as s decreases. For each finite d all its powers are eventually present almost surely since E_p>0; a countable intersection gives this for every d. Thus the completed observer's entire congruence algebra is the strong identity limit. Each finite requested conductor can be included after finitely many prime-power activation steps in a deterministic walk. The simultaneous completion of infinitely many questions is a mathematical limit, not finite elapsed physical traversal. There is no derived relation between s and proper time or the chronology of BBP's literal prime births. The reference random activations are not a probability law of pi or the observer's actual realized carrier.

Critical finite observation aperture: at integer shell length B>1 take s_B=1+c/log B with fixed c>0, natural logarithms. Under the finite-integer law M~m^-s_B/zeta(s_B), the integral comparison for decreasing x^-s gives
    Pr(M>=B^theta)->exp(-c theta) for each fixed theta>0.
Indeed zeta(1+epsilon)=1/epsilon+O(1), and the numerator tail is (ceil(B^theta))^-epsilon/epsilon+O(B^(-theta*s_B)); use the integral from the integer cutoff. Thus log M/log B converges in law to Exp(rate c). The mass of resolutions that distinguish every individual clock in a B-window tends to e^-c. NORMALITY.md computes the universal contribution of these singleton observations and the genuinely selected residual. This critical profile is not the physical speed of the cone; it quantifies how the declared reference samples observation scales.
