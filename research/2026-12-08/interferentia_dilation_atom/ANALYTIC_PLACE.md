# DA-05–07 — Local orientation, the continuous cell, and global completion

## DA-05. What is really true at z = −1

For real a>1 define the scalar local factor L_a(z)=(1-a^-z)^-1. Its algebraic reflection is
    L_a(−z)=−a^-z L_a(z),
so L_p(−1)=−1/(p−1). The sign is an orientation reversal of the denominator after inversion of the magnitude, not an actual imaginary Mellin phase p^-i tau. At z=−1 the value p^1 is positive real. No common real tau can put all primes at phase −1, since already tau log2 and tau log3 would both have to be odd integer multiples of pi, contradicting unique factorization (log2/log3 is irrational). Nor is there a nonzero common tau putting all prime phases at 1. This separates a local signed reciprocal from the author's stronger clock-phase hypothesis.

For a finite prime set S let M=prod_(p in S) p (squarefree). Exactly
    prod_(p in S) L_p(−1)=mu(M)/phi(M).
Indeed phi(M)=prod(p−1) counts the unit classes modulo M by CRT. This is the signed reciprocal of the finite unit support, and equivalently the reciprocal signed Lefschetz count on the product of the corresponding dilation circles. Its magnitude tends to zero as the cutoff increases, not to zeta(−1)=−1/12. The product formula for zeta at Re z>1 cannot be substituted at −1. This warning was already explicit in #136.

There is nevertheless a real global reflection:
    Lambda(z)=pi^(−z/2) Gamma(z/2) zeta(z), Lambda(z)=Lambda(1−z).
In particular Lambda(−1)=Lambda(2)=pi/6 and zeta(−1)=−1/12, using Gamma(−1/2)=−2 sqrt(pi) and zeta(2)=pi²/6. This is an analytic continuation with the Archimedean factor, not a product of independently continued prime probabilities. For the DA-04 shifted ratio the completed meromorphic function C(z)=Lambda(z−1)/Lambda(z) satisfies C(2−z)=1/C(z) as a meromorphic identity. The uncompleted ratio zeta(z−1)/zeta(z) is zero at z=−1, while the completed ratio there equals Lambda(3)/Lambda(2), finite and positive. Thus the shifted arithmetic factor has a real global completion condition, not an uncharged termwise evaluation.

The actual BBP endpoint, by #688 I1, is x=pi/16=L(1,chi_4)/4, where chi_4 is the genuine primitive odd character modulo four. Its Euler factors differ from those of zeta and its global completion has Gamma((z+1)/2) and conductor 4. The classical functional equation has root number +1. Here L(−1,chi_4)=0, unlike zeta(−1); the Gamma pole cancels the zero to give the nonzero completed value at 2. Explicitly L'(−1,chi_4)=2 L(2,chi_4)/pi. This is a decisive control against inferring the global analytic value or zeros solely from the common local denominator grammar. The proof of the derivative formula is the functional equation at −1: near −1 the Gamma factor is 2/(z+1)+O(1), while at 2 the prefactor (4/pi)^(3/2) Gamma(3/2) is 4/pi. The character, local conductor and Archimedean parity are load-bearing. No GRH or RH implication is inferred.

## DA-06. An exact continuum cell that cancels every arbitrary discrete dilation seam

For a>1 and Re z>0, partition (0,1] into annuli (a^(-j-1),a^-j], j>=0. Change variables u=a^-j v in each. Then
    int_0^1 u^(z−1) du
       = [int_(1/a)^1 v^(z−1) dv] sum_(j>=0) a^-jz
       = [(1-a^-z)/z] L_a(z)
       = 1/z.
The cell factor F_a(z)=(1-a^-z)/z is entire with removable value log a at z=0. It cancels every artificial nonzero lattice pole of the geometric resolvent at z=2pi i k/log a; only the intrinsic Mellin pole at 0 remains. This identity has meromorphic continuation as a PRODUCT OF THE MATCHED CELL AND ITS DILATION SUM. At z=−1 the cell integral is genuinely a−1 and the continued geometric factor is −1/(a−1), with product exactly −1. This realizes the user's one-unit inversion intuition in a completely specified analytic place: for every positive scale, its inverse degree is canceled by the continuum cell it subdivides. It is not legitimate to multiply these independent descriptions of the SAME integral over all primes; that would count the same continuum infinitely many times. Nor is F_a the Tate Gaussian factor for arbitrary a.

For general smooth tests near 0, a finite Taylor subtraction gives the same phenomenon term by term. For instance write f(u)=sum_(j=0)^(M−1)c_j u^j+O(u^M) on (0,1]. Then
    int_0^1 u^(z−1) f(u)du = sum_(j<M)c_j/(z+j)
         + int_0^1 u^(z−1)(f(u)−sum_(j<M)c_j u^j)du.
The last term is holomorphic for Re z>−M with domination on compact subsets; the poles of the displayed continuation are tied to the Taylor coefficients, not any chosen a. Each monomial has the matched cell/geometric cancellation with z replaced by z+j. For the Gaussian exp(−pi u²) the only possible poles are at 0,−2,−4,...; for a parity-odd Gaussian test u exp(−pi u²), at −1,−3,..., consistent with the actual Gamma factors. This is an explicit sense in which the analytic local data are not determined by an arbitrary finite clock partition.

For comparison the genuine unramified finite-place local Tate integral with multiplicative measure giving Z_p^times mass one is
    int_(Q_p^times) 1_(Z_p)(x)|x|_p^z d^times x
      = sum_(j>=0)p^-jz=L_p(z), Re z>0.
Here the shells really are discrete valuation levels and the unit group is normalized, not integrated across a real logarithmic continuum. Changing to the Archimedean test and measure gives a different local factor; the actual completed functional equation is a global Fourier/Poisson statement. The annular toy model alone is not Tate's functional equation.

## DA-07. A precise interpretation of a continuum without finite-prime atoms

Positive rationals under multiplication form the free abelian group on primes, by unique factorization (integer exponents of finite support). Their image under log is the subgroup sum_p Z log p of R. The log p are linearly independent over Q, by clearing denominators and applying unique factorization. The subgroup is dense because positive rationals are dense in positive reals and log is a homeomorphism. Its completion for distance |log x−log y| is R_+^times, isomorphic under log to the divisible group (R,+). There is no least positive log step; every nonzero positive number has real nth roots. The prime generators are NOT a Hamel basis of R over Q or an independent atomic factorization of arbitrary real numbers. In the real field all nonzero elements are units, so an integer prime does not define a prime ideal there. The same field-versus-valuation-ring distinction applies at Q_p. The integer prime p does define the maximal ideal p Z_p in its local integer ring.

For rational r≠0 the classical product formula is exactly |r|_infinity prod_p |r|_p=1. It states a finite sum of nonzero log-valuation costs and their opposite real cost, not a phase synchronization theorem. This and DA-06 are constructive versions of the user's intuition that no privileged finite-prime dilation atom survives as an intrinsic generator of the real continuum. The Archimedean place itself is a place, not a prime number or a uniquely identified analytic primal field object. Any stronger SUCC "primal at infinity" conjecture needs a declared category, probes, and a separating property; it does not follow from completion alone.

References: NIST DLMF https://dlmf.nist.gov/25.2, https://dlmf.nist.gov/25.4, https://dlmf.nist.gov/25.6, https://dlmf.nist.gov/25.15. Earlier SUCC #113 finite-place descent, #136 UPS, #172 OM, #289 product formula/vacuum, #688 Euler/BBP. The exact elementary local and annular formulas above are derived, not assumed as a replacement for the global Tate hypotheses. No RH, normality or new analytic continuation conjecture claimed proved.

