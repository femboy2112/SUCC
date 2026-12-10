# EG-08–10 — Exact shifted Euler continuation and the missing jet's cutoff law

Keep the weighted X(z) distinct from the unweighted R(z). #705 ZS-03/04 previously gave R(0)=15/8, R(-1)=-31/16 and the m=0 logarithmic cutoff transition. #710 SL-05 gives the full Dirichlet-character decomposition; #755 LOCAL_FACTORS gives a marked geometric heat finite part for zeta(-1). Here the original signed denominator grammar is expanded in shifted copies of genuine Riemann zeta, and the noncommuting evaluation is proved at EVERY negative integer with two distinct cutoff laws. It is not a new analytic continuation of zeta itself.

## EG-08. Exact infinite shifted-zeta expansion with a residue-carry grade

Set M_j=sum_i w_i c_i^j, with c=(7,4,3,2), M_0=0, M_1=15, M_2=151, M_3=1209. For j>=1 put
    A_j(z)=(z)_j M_j/(j! 8^(z+j)),
where (z)_j=z(z+1)...(z+j-1) and the positive real log of 8 is used. Since c_i/(8n)<=7/8, the binomial expansion is exact:
    r_z(n)=sum_(j>=1) A_j(z) n^(-z-j).
For Re z>0 the sums can be exchanged absolutely; more generally compact z sets have coefficient bounds |A_j(z)|<=C (j+1)^C (7/8)^j by the elementary product estimate for (z)_j/j!, and zeta(z+j) is bounded for sufficiently large j. Thus
    R(z)=sum_(n>=1) r_z(n) = sum_(j>=1) A_j(z) zeta(z+j)  (EG-8)
in Re z>0, and the right side extends ENTIRELY after the removable poles are filled. At z=1-j, A_j has a simple zero canceling the simple pole of zeta(z+j), with residue one. Local uniform convergence of the large-j tail, and finite removability of the earlier summands, prove analyticity. This agrees with #705's Hurwitz continuation by the identity theorem. It is a sum of shifted zeta functions with explicit coefficients, NOT a single Euler product of the BBP recurrence.

For integer m>=0 set kappa_m=(-1)^m M_(m+1)/(8(m+1)). All A_j(-m) for j>m vanish. But at j=m+1 the zero and pole meet. Exactly
    R(-m)=sum_(1<=j<=m) A_j(-m) zeta(j-m)+kappa_m,    (EG-9)
since A'_(m+1)(-m)=kappa_m. All M_j>0 for j>=1 by the ordered c_i and signed weights. The missing grade is nonzero. This is the concrete zero-germ/pole multiplication of EG-01 inside the authentic four-pole continuation. It gives:
    R(0)=15/8,
    R(-1)=(-15) zeta(0)-151/16 = -31/16,
    R(-2)=(-240) zeta(-1)+151 zeta(0)+403/8=-41/8.
At z=-2, a genuine copy of zeta(-1) occurs explicitly in the original expansion. The functional equation gives zeta(-1)=-zeta(2)/(2 pi²). Thus that term equals
    (120/pi²) prod_p (1-p^-2)^-1 =20,
where the product is legitimately convergent. The other terms are the continued zeta(0) and the retained pole-zero grade. This is an actual authenticated connection to the Euler product, not an arbitrary equation of scalar -1, the weighted X(-1)=-1, and zeta(-1)=-1/12. At z=-1 the direct shifted factors are zeta(0) and the pole at 1, not zeta(-1). The distinction matters. References: https://dlmf.nist.gov/25.2, https://dlmf.nist.gov/25.4, https://dlmf.nist.gov/25.11.

The original weighted endpoint additionally has exact finite-radial expansion for |q|<1:
    sum_(n>=1) q^n r_z(n)=sum_(j>=1) A_j(z) Li_(z+j)(q).
This follows by absolute convergence using the same coefficient bound. At q=1/16 it is X(z). For q<1 the polylog at order one is finite, so the zero at z=-m kills the j=m+1 grade. This is why the weighted -1 value is an ordinary integer and the unweighted continuation includes kappa_m. See https://dlmf.nist.gov/25.14 for Lerch/polylog connections. No unjustified exchange at q=1 is permitted.

## EG-09. Chronological truncation of the evaluated germ

For N>=2 define the residual after removing the first m analytic grades,
    D_(N,m)(z)=sum_(n=1)^N [r_z(n)-sum_(j=1)^m A_j(z)n^(-z-j)].
At z=-m this is identically zero for each finite N, by the exact polynomial expansion. In a fixed sufficiently small complex neighborhood of -m, all terms beyond j=m+1 have a summable O_m(|z+m| n^(-2+delta)) bound for any fixed 0<delta<1 (factor out z+m from their rising factorial and use the geometric coefficient bound). Thus
    D_(N,m)(-m+epsilon)=A_(m+1)(-m+epsilon) sum_(n<=N) n^(-1-epsilon)+O_m(|epsilon|),
uniformly in N. In particular
    D'_(N,m)(-m)=kappa_m h_N+O_m(1).
The hidden derivative grows logarithmically even though every finite value is zero. This is an exact type of history loss under evaluation, with the ordinary harmonic number h_N as the price.

For u in any fixed compact subset of C and epsilon=u/log N, compare sum n^(-1-epsilon) to int_1^N x^(-1-epsilon)dx. The derivative integral over [1,N] gives a uniform O(1) difference for small epsilon; the integral is (1-e^-u)/epsilon with its continuous value at zero. As A_(m+1)=kappa_m epsilon+O_m(epsilon²), we obtain
    D_(N,m)(-m+u/log N)=kappa_m (1-e^-u)+O_(m,compact)(1/log N). (EG-10)
At m=0 this recovers the #705 scaling, now all orders after the exact lower grades have been retained/subtracted. It is a limit in the original chronological source forcing, not selected phase occupation. The all-order germ costs are explicit. A fixed positive epsilon first and then N->infinity recovers the continuation term; setting epsilon=0 first gives zero. No actual scalar information is created: these are different limiting maps.

## EG-10. The genuine prime-product cutoff has a different quantitative transition

For real epsilon>0 let Z_P(1+epsilon)=prod_(p<=P)(1-p^(-1-epsilon))^-1, using genuine primes. The ordinary Euler product for zeta(1+epsilon) is convergent. For u in a fixed compact subinterval of (0,infinity), take epsilon=u/log P. Define E1(u)=int_u^infinity e^-v/v dv. Then
    epsilon Z_P(1+epsilon) -> exp(-E1(u))           (EG-11)
uniformly on that interval. Proof: log(zeta/Z_P)=sum_(p>P) p^(-1-epsilon)+O(1/P), by expanding local logs, all higher powers summable. Use PNT pi(x)=li(x)+o(x/log x) in Stieltjes partial summation against x^(-1-epsilon). Replacing d pi by dx/log x costs o(1) uniformly: bound the boundary error by o(1) times P^-epsilon/log P, and the integral error by o(1) times (1+epsilon) int_P^infinity x^(-1-epsilon)/log x dx, using the supremum relative PNT error beyond P, which tends to zero. The integral equals E1(epsilon log P)=E1(u). Finally epsilon zeta(1+epsilon)->1 by its simple pole of residue one. Classical inputs: https://dlmf.nist.gov/25.2 and https://dlmf.nist.gov/27.12.

For the actual missing BBP grade,
    A_(m+1)(-m+u/log P) Z_P(1+u/log P)
         -> kappa_m exp(-E1(u)).
This is a legitimate prime-product measurement of the SAME pole-zero continuation value, with all arithmetic labels and cutoff regime explicit. At finite P the exact value at -m is zero. The scaled transition is NOT the same as the chronological 1-e^-u. Both increase from zero to one as real u runs from 0 to infinity; they may be matched by a specified nonlinear cutoff reparameterization, but identifying the two finite schedules without that transport would introduce a source-map defect. One cannot replace a genuine Euler prime-tail law by a geometric sum with the same endpoint alone. This gives the user a mathematically concrete version of 'evaluation leaves a virtual degree of freedom' for the actual Euler-product continuation, not a claim of simultaneous imaginary phases or of an ordinary negative-s Euler product.

The actual selected orbit still lives at z=1 with its literal zero seed. EG-8–11 are forcing-level statements also valid for every homogeneous seed. Forcing-only continuation cannot control TARGET PS: the locked seed -pi/16 retains the forcing grammar and all these R identities. The new logarithmic chronological jets in EG-03 retain the genuine rational state/seed and expose its prime ports, but their exact reconstruction does not bound real signed distant-pair occupation. The next discriminating proof must exploit their selected correlations, not equate a nonzero continuation residue with a normality witness. No RH, R0/R1 or normality proof.

