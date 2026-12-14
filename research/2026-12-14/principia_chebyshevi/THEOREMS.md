# PRINCIPIA CHEBYSHEVI — reflected prime deficits and the one-pin arithmetic walk

2026-12-14. Continuation of ACUUM (parent 6f4dc2d1f2304ebad4b69ce3015bdc77307bb1d5). User cue: weighted Chebyshev path, zeta(-1) normalization, prime energy deficits and positive memory innovation. The goal is an independent proof mechanism, not evidence that a proof has already been obtained. Original completed conductor-one source, no nontrivial zero coordinates as construction inputs, no calibrated thermodynamic interpretation.

## CH-01 — the legitimate negative-zeta prime bank (CLASSICAL identities + PROVED LOCAL transport)

The ordinary Euler product is valid only for Re s>1 (DLMF 25.2.11). In particular the literal product of (1-p)^(-1) is not an Euler-product representation of zeta(-1). The reflection formula (DLMF 25.4.1), at s=2, gives

    zeta(-1) = -zeta(2)/(2 pi²) = -1/12,
    -2 zeta(-1)=zeta(2)/pi²=1/6.

Thus in the prior inverse-Hamiltonian model on the unit circle, with eigenvalues 2pi²h² for h in Z excluding zero, the positive inverse trace is 1/6. On the genuine probability state

    |psi_2> = sum_{n>=1} n^(-1)|n>/sqrt(zeta(2)),
    U_t|n>=exp(it log n)|n>,

the return is zeta(2-it)/zeta(2). Unique factorization gives prime exponent law (1-p^(-2)) p^(-2k) for k>=0 and log attenuation D_2(t) from NM-03/PA-01. This is an exact reflected normalization, not a physical equality between negative energy and positive heat.

At exterior sigma=2 the derivative deficit weights are b_n=Lambda(n)/n². Completed half-density weights are w_n=n^(3/2)b_n. On the actual marked prime powers up to exp(2R), the diagonal transport norm on ell¹ or ell² absolute coefficient spaces is at most exp(3R). On the full bank multiplication by n^(3/2) is unbounded (single basis vectors at n=p^k). Hence positivity/passivity of the reflected zeta(2) budget is not a uniform upper bound on the completed Weil bank. The scale of the observer frame matters. The Gamma/pole ports of PA-02 are necessary.

Primary sources: https://dlmf.nist.gov/25.2.E11, https://dlmf.nist.gov/25.4.E1, https://dlmf.nist.gov/25.6 . Classical reflection and inverse trace not priority claims.

## CH-02 — exact weighted Chebyshev prime-power recursion (PROVED LOCAL)

On L²(log-coordinate line) let T_a g(x)=g(x+a), C_a=(T_a+T_-a)/2 and E_a=2I-T_a-T_-a=(I-T_a)* (I-T_a). Then 0<=E_a<=4I, C_ka=T_k(C_a) for integer k>=0 (Chebyshev polynomial of first kind), and

    E_(2a) = 4 E_a - E_a².

All operators commute because they are functions of translations. For prime p, a=log p, k>=1, real sigma>0, define the weighted positive rail D_(p,k,sigma)=log(p) p^(-k sigma) E_(ka), weight w=log(p)p^(-k sigma). Thus

    D_(p,2k,sigma) = p^(-k sigma) [4 D_(p,k,sigma)-D_(p,k,sigma)²/w]
                   <= 4 p^(-k sigma) D_(p,k,sigma).

At sigma=1/2 each doubled prime-power rail with p^k>16 contracts as a positive quadratic form (equality threshold 16). At sigma=2 the contraction threshold is p^k>2. A dyadic exponent chain starts at any odd k and visits successive 2^j k; no omitted odd chain can be treated as zero. This is a self-similarity of individual actual rails, not a statement that the completed signed bank is contractive.

The full single-prime shifted-power bank at r=p^(-sigma) is also exactly resummable by the Neumann series (r<1):

    sum_{k>=1} r^k T_k(C_a) = r(C_a-r I)/(I-2r C_a+r² I),
    sum_{k>=1} w_(p,k) E_(ka)
      = log(p) r(1+r)/(1-r) E_a (I-2r C_a+r² I)^(-1).

The denominator is positive invertible with spectrum >=(1-r)². These identities are norm-convergent for a FIXED p. Summing over p at the critical half-density is not justified in operator norm. In particular the signed normalization counterterm of PA-03 cannot be dropped before summing a finite source window. The local contraction also holds for fake independent composite phases, so it does not enforce source authenticity (PA-01 and UZ-1 distinguish the fake contact; NM-07 b=2,6 is the matched artificial non-Euler countermodel with common conductor 36, not genuine conductor one).

## CH-03 — Archimedean deficit and a rigorously paid initial patch (PROVED LOCAL)

For g,h in C_c^infty(R) as PA-03, write A_±(g)=integral exp(±x/2)g(x) dx, P(g,h)=conj(A_+(g)) A_-(h)+conj(A_-(g)) A_+(h). The completed boundary explicit formula (Bombieri, Sections 2–3, cited in ACUUM) plus the digamma integral DLMF 5.9.12 gives

    Q(g,h) = P(g,h)+c_0 <g,h>
       + integral_0^infty nu(a) <g,E_a h> da
       - sum_{n>=2} Lambda(n)/sqrt(n) <g,(T_log(n)+T_-log(n))h>,
    c_0=psi(1/4)-log(pi)=-gamma_E-pi/2-3log(2)-log(pi),
    nu(a)=exp(-a/2)/(1-exp(-2a)).

Indeed Re psi(1/4+it/2)-psi(1/4)=2 integral_0^infty nu(a)(1-cos(at))da. Plancherel and polarization yield the stated E_a integral; convergence near zero follows from ||(I-T_a)g||<=a||g'|| and nu(a)=O(1/a). The pole rank-two form is retained; it vanishes only for the declared two moment constraints, not automatically. In a finite support the formula equals PA-03's source-derived counterterm plus positive prime deficit bank. This makes the exact Gamma energy contribution explicit, rather than assigning a generic positive energy to it.

There is a provably positive starting patch with no prime crossings. If support is contained in [-R,R] and R<=1/4096, then every log n>=log 2>2R; the prime term vanishes by disjoint support. For all a>2R, <g,E_a g>=2||g||². Furthermore P(g,g)>=-4 sinh(R)||g||² by Cauchy-Schwarz. For a in [2R,1], exp(-a/2)>=1-a/2 and 1-exp(-2a)<=2a. Thus

    Q(g,g)/||g||² >= c_0 - 4 sinh(R) + log(1/(2R)) -(1-2R)/2.

This gives > 1/2 for the chosen patch: gamma_E<1, pi/2<11/7, log2<7/10, log pi<7/6 (compare finite exp Taylor with 22/7); log 2>2/3 by the artanh series, log(1/(2R))>=11 log2>22/3; 4 sinh(R)<8R<=1/512 and the end correction >-1/2. Substituting rational bounds yields >1/2 (exact probe). These elementary constants are deliberately loose. This recovers the classical small-support positivity phenomenon (Yoshida, Bombieri 2000 Sec. 12), on an explicit patch including poles. It neither transports PSD to larger supports nor treats individual translated patches as orthogonal in Q. Off-diagonal correlations between separated patches remain the obstacle.

## CH-04 — an explicit single smooth pin blind to NO point of the strip (PROVED LOCAL)

The countable full pinbed of ACUUM has a more economical diagnostic. Choose R>0 and lambda>1/2. The construction works in the rigorously positive initial patch R<=1/4096 of CH-03; the numerical diagnostic instead uses R=1/8, lambda=1 for a wider moving shell, without assuming positivity there. Set r_j=R 2^(-j), j>=1. Let eta be the probability density of the sum of independent uniforms on [-r_j,r_j]; the sum converges absolutely with support [-R,R]. Its Fourier transform in the convention h_eta(t)=integral eta(x)exp(itx)dx is

    h_eta(z)=product_{j>=1} sinc(r_j z), sinc(z)=sin(z)/z, sinc(0)=1.

The product is entire by compact local convergence (sum r_j² finite). Its only zeros occur at zeros of individual factors, all real: away from those, the sum of |sinc(r_j z)-1| converges, so the product is nonzero. For any strip |Im z|<=B, the product is rapidly decreasing in |Re z|, since any chosen N initial factors are each bounded by exp(r_j B)/(r_j |z|), while all remaining factors are bounded by exp(r_j B) using the uniform integral. Fourier inversion of the characteristic function now gives a nonnegative C^infty compactly supported density (all derivatives exist from integrability of polynomially weighted Fourier transform).

Use the real tilted pin g(x)=exp(lambda x) eta(x). Then

    h_g(z)=h_eta(z-i lambda),     h_g^#(z)=conj(h_g(conj z)).
    f(z)=h_g^#(z) h_g(z).

The former's zeros are all on Im z=lambda; the latter's on Im z=-lambda. Therefore f is nonzero throughout |Im z|<=1/2, is entire and rapidly decaying on bounded strips. The tilt chooses a fixed phase convention, not spectral zeros. A symmetric untilted compact pin can have blind spots; the tilt removes that defect. Its actual autocorrelation phi(x)=integral g(y)g(y+x)dy is smooth, nonnegative, even, supported [-2R,2R]; hat f/(2pi)=phi. The pin is not pole-free, so both poles must be paid.

This explicitly constructs one source-independent smooth compact pin whose completed spectral coefficient at EVERY nontrivial centered zero is nonzero (even if RH is false). The construction is legal for PA-02/03. No zero locations or estimates of the first zero are used.

## CH-05 — exact one-pin growth theorem, and the weighted Chebyshev path (PROVED LOCAL; asymptotic arithmetic bound OPEN)

Use right translation R_a g(x)=g(x-a) (R_a=T_-a). Define the moving one-pin cross correlation

    C(a)=Q(g,R_a g).

By PA-02, with w=delta+i gamma running over distinct centered zeros and multiplicities m_w,

    C(a)=sum_w c_w exp(a w), c_w=m_w f(gamma-i delta).
    sum_w |c_w|(1+|w|)^N < infinity for each N; c_w !=0.

The series is absolute on compact real a-intervals by CH-04 and the classical zero count. Because g is real, f is even and has real conjugation symmetry; the reflected zero set gives C even and real. All positions in the proof are symbolic; computation is via the finite source window below. Let delta_* = sup_w Re w in [0,1/2]. Then

    limsup_(a->+infinity) log(1+|C(a)|)/a = delta_*.

Upper bound immediately follows from absolute convergence. For lower bound, if the limsup were <delta_*, choose beta strictly between them with beta>=0. By continuity |C(a)|<=K exp(beta a) for all a>=0. Hence its Laplace transform is holomorphic on Re z>beta. For Re z>1/2 absolute interchange gives

    integral_0^infty C(a) exp(-z a) da = sum_w c_w/(z-w).

The series is locally normally convergent off the discrete zero set: bounded compact z and large |w| give denominators >=|w|/2; finitely many remaining terms are meromorphic. The right side has a simple pole of residue c_w!=0 at every distinct w. By identity theorem on the connected domain Re z>beta minus the discrete poles, the holomorphic Laplace transform cannot equal this meromorphic function at a pole with Re w>beta. Contradiction by definition of supremum. This proof requires neither a largest real displacement nor absence of phase cancellation, and does not infer a pointwise exponential lower bound.

Therefore for this ONE declared pin,

    RH iff C(a) is bounded (indeed |C(a)|<=Q(g,g) under RH)
       iff C(a) grows subexponentially as a->infinity.

Equivalence is a scalar smoothed explicit-formula criterion, not a claim of a weaker logical theorem or a proof of RH. Its useful reduction is that no Gram positivity checks on arbitrary pin directions, no global independent slot factorization, and no zero-dependent choice of test are inputs to the sufficient bound. The proof supplies the complete analytic lift from this source-side scalar estimate. Standard PNT error criteria are related; novelty here is the explicit compact zero-blindness elimination and optical/prime-power path realization, not a priority claim for smoothed explicit formulas.

**Chebyshev walk.** The evenness of C gives, for any step h>0,

    C(kh)=Q(g,T_k((R_h+R_-h)/2)g), k=0,1,... .

This follows from the exact Chebyshev operator identity, without assuming Q PSD. It is the full polynomial walk along a fixed translated pin. Looking only at dyadic exponents can miss growth by phase aliasing: the synthetic even real quartet response sinh(delta a) sin(pi a) vanishes at every integer a and has positive exponential limsup for delta>0. It is not an actual source counterexample; it rejects a sampling inference based only on a=2^j.

There is a rigorous zero-independent dyadic covering path. For integer m>=1 define the finite mesh a_(m,k)=m+k/2^m, k=0,...,2^m, and H_m=max_k |C(a_(m,k))|. From absolute spectral convergence |C'(a)|<=K_1 exp(a/2) for a>=0, K_1=sum|w c_w|<infinity (existence from proof, not needed as spectral construction input). Every a in [m,m+1] is within 2^(-m) of a mesh point, so

    sup_[m,m+1] |C(a)| <= H_m + K_1 exp((m+1)/2) 2^(-m).

The error decays geometrically since log 2>1/2. Thus limsup_m log(1+H_m)/m=delta_*. All mesh readings are on the full translates of step 2^(-m), and computed from source. This proves a cofinal sampling lift; it does not bound H_m by exp(o(m)). The grid is deliberately dense and can be expensive; replacing it by sparse doublings needs a separate theorem.

## CH-06 — source-only moving shell and the prime powers are discharged (PROVED LOCAL)

For a>2R the original pin and its translate have disjoint support. In CH-03, all local norm and negative-frequency cross terms drop out. Set B=integral phi(x)exp(x/2)dx=h_g(i/2)h_g(-i/2)>0. Then, retaining the exact source,

    C(a)= B (exp(a/2)+exp(-a/2))
          - sum_{n>=2} Lambda(n)/sqrt(n) phi(log n-a)
          - integral_0^infty nu(u) phi(u-a) du.

The last integral is O_g(exp(-a/2)) as a->infinity, by compact support and nu(u)=O(exp(-u/2)) there. The prime sum is FINITE, n in [exp(a-2R),exp(a+2R)]. This is a moving rather than cumulative source measurement; no spectral coordinates in the readout. The positive pole contribution supplies the exact leading comparison, not an external fitted constant.

Let X=exp a and W(y)=y^(-1/2) phi(log y), supported on [exp(-2R),exp(2R)]. Then integral_0^infty W(y)dy=B, and

    C(log X) = X^(-1/2) [B X - sum_n Lambda(n) W(n/X)] + O_g(X^(-1/2)).

In particular the exact exponential growth obstruction of CH-05 becomes the classical square-root scale of a single fixed smoothed prime count. Its Mellin transform has no zero anywhere in 0<Re s<1 by CH-04. The missing bound can be stated exclusively in original source arithmetic:

    for every epsilon>0,
      | sum_n Lambda(n) W(n/X) - B X | = O_(g,epsilon)(X^(1/2+epsilon)).

This is equivalent to RH via CH-05, but it avoids a signed memory matrix, no special choice of zeros, and uses a single positive smooth weight. Standard RH implies it; proving it from ordinary positive prime energies is not justified.

**Remove all higher prime powers from the growth obstruction.** Use the elementary Chebyshev estimate theta(y)=sum_{p<=y} log p <=4(log 2)y for y>=1: primes in (n,2n] divide binom(2n,n)<=4^n, sum over dyadic intervals and compare y with the next power of 2. For the moving half-density sum at a, each contribution at p^k in [Xe^(-2R),Xe^(2R)] is at most ||phi||_infty exp(R) log(p)/sqrt(X). For k=2 summing the Chebyshev bound at e^R sqrt X gives a constant independent of X. For k>=3 only k<=log(X exp(2R))/log 2 can occur, and each upper prime endpoint is at most (X exp(2R))^(1/3). Summing theta bounds gives

    sum_{p^2} log(p)/p * phi(log(p²)-a) = O_g(1),
    sum_{p,k>=3} log(p)p^(-k/2) phi(k log p-a) = O_g((1+a) exp(-a/6)).

Thus all k>=2 are already harmless for exponent delta_*; indeed first powers alone suffice. Independently, as a global L² bounded operator the k>=3 deficit bank is absolutely norm summable, since sum_p log p sum_{k>=3} p^(-k/2) <=constant sum_{n>=2} log(n)n^(-3/2)<infinity and ||E_a||<=4. The k=2 global bank cannot be treated by this absolute estimate (its moving-shell control is enough here).

The one remaining scalar obstruction is precisely

    R_1(a)=B exp(a/2) - sum_p log(p)/sqrt(p) phi(log p-a).
    limsup_(a->infty) log(1+|R_1(a)|)/a = delta_*.

The difference from C(a) is uniformly bounded for large a, so the exact exponential limsup agrees. This explicitly separates the leading prime activation rail from all prime-power doublings and all Archimedean/pole remainders. Nothing here proves the prime rail has no exponentially coherent defect. Chebyshev's elementary theta bound is only O(X) in the ordinary source; it does not supply the needed signed cancellation at the square-root scale. Ordinary PNT, even with its classical subexponential relative error, does not force the exponent to zero. (Classical von Mangoldt explicit formula and PNT error scale, e.g. Davenport, Multiplicative Number Theory; no external new proof imported.)

## Verdict and next dependency cut

The path paid: reflected zeta(-1) normalization -> actual prime defect ledger -> exact weighted Chebyshev recursion -> legitimate positive initial support -> explicit zero-nonvanishing translated pin -> exact growth-rate theorem and dyadic sampling lift -> all higher prime powers bounded at the relevant scale. The missing link is **a source-derived, genuinely signed estimate of R_1(a) subexponential in a**, equivalently the first-prime smoothed Chebyshev error at square-root scale. This is not a proof of RH; it is a new scoped decomposition of an equivalent criterion. It does not assume or require a largest off-line real part, and has no hidden injected zero positions. A candidate proof must distinguish genuine prime activation from fake composite and matched non-Euler sources, and respect the full completed balance, not merely approximate positive leading density.

Next lamp: seek a cancellation or multiscale carry/renewal estimate for this fixed compact nonnegative weight along dyadic meshes (uniform in k in the stated grids). Compare raw shell, main term and signed remainder at each stage, not only normalized phase or the average PNT density. A weaker growth bound with epsilon arbitrary suffices; a fixed tiny positive exponent does not. Any alleged proof purely from local remapped unitary/deficit positivity fails against NM-07's matched artificial sources. Any proof that uses individual true zeros as input is outside this construction. Genuine primitive non-Euler comparison remains UNVERIFIED. No Collatz closure or physical-energy law asserted.

## CH-07 — mean-square energy path: isolate the unpaid PRIME-PAIR interference (PROVED LOCAL)

Dense dyadic mesh is sufficient, but not necessary. There is a scalar positive energy criterion avoiding exponential sample counts as a proof input. For fixed a_0>2R, use CH-06's first-prime remainder and define

    L(T)=integral_(a_0)^T |R_1(a)|² da, T>=a_0.

The exact growth theorem lifts to

    limsup_(T->infty) log(1+L(T))/(2T)=delta_*.

Upper bound follows from CH-05 and C-R_1=O(1). For lower bound, if the limsup were <delta_*, select beta in between. Then integral_m^(m+1) |R_1(a)|² da <= L(m+1)<=K exp(2 beta (m+1)) for sufficiently large integer m. Since C-R_1 is bounded, Cauchy-Schwarz on each unit interval yields absolute convergence of the Laplace transform of C on Re z>beta, locally uniformly by geometric summation. Its meromorphic series has the same nonvanishing pole at every centered zero as CH-05, contradiction. Consequently the ordinary first-prime smoothed error E(X)=sum_p log(p) W(p/X)-B X satisfies

    RH iff integral_(exp(a_0))^Y |E(X)|²/X² dX = Y^(o(1)) in the upper-bound sense.
    RH implies this integral is O_g(log Y).

This is a subexponential cumulative memory-error criterion, not a pointwise estimate at every frame and not a random-prime hypothesis. Equivalence follows from the exact exponent; no separate uniform signed Schur estimate is needed as input. The stated upper-bound sense is log(1+integral)/log Y ->0; it permits zero integral. A source proof may target this mean square rather than the stronger-looking sup norm.

More concretely put a_p=log p, w_p=log(p)/sqrt(p). Expand the genuine square, all sums finite over p<=exp(T+2R):

    L(T) = B² (exp(T)-exp(a_0))
       - 2B sum_p w_p J_p(T)
       + sum_(p,q) w_p w_q K_(p,q)(T),
    J_p(T)=integral_(a_0)^T exp(a/2) phi(a_p-a) da,
    K_(p,q)(T)=integral_(a_0)^T phi(a_p-a) phi(a_q-a) da.

The pair kernel K is PSD, with K_pq=0 for |log(p/q)|>4R; on the interior, J_p=sqrt(p) B and K_pq=(phi*phi)(log(p/q)) whenever the supports of both moving pulses lie completely inside the integration interval. Keep the endpoint windows instead of silently replacing them. This is the genuine prime-pair interference bank, with precisely determined main/pole and cross terms. It can be computed with finite prime addresses, not spectral positions.

The diagonal self-energy is already small at the required scale:

    sum_p w_p² K_pp(T) <= ||phi||²_(L²) sum_(p<=exp(T+2R)) (log p)²/p
                       = O_g((1+T)²).

For the last bound group primes in (2^j,2^(j+1)] and use CH-06's Chebyshev theta bound; each group contributes O(j+1). This establishes a second genuine separation: all repeated prime powers and all individual first-prime self-pair energies are harmless for subexponential growth. The unproved estimate concerns the **combined off-diagonal first-prime correlations minus the exact main and cross terms**, including boundary pulses. Bounding the off-diagonal sum positively by itself is the wrong question: both the pair bank and the main correction can be exponentially large in T. A mere positive Gram of pair kernels, Chebyshev doubling, or diagonal variance estimate does not bound their signed remainder.

This source-side nonnegative scalar integration target changes the possible proof technology (prime-pair correlation, multiscale smoothing, exact finite-window bounds) while retaining the original source and a sharp analytic lift. It remains equivalent to RH, not a proved subexponential estimate or a claimed new priority result.

## CH-08 — a genuinely finite cofinal compiler for the zero-nonvanishing pin (PROVED LOCAL)

The smooth pin of CH-04 is an infinite convolution, but its exact source-shell readout admits a paid finite-depth approximation, independent of RH. Let eta_N be the convolution of the first N uniform densities, for N>=2; g_N=exp(lambda x) eta_N(x), phi_N its real autocorrelation. Let epsilon_N=R 2^(-N), the remaining total support radius. The first two convolutions are Lipschitz with constant at most L=1/(2 r_1 r_2)=4/R² (differentiate the first uniform distribution as two signed endpoint masses and convolve with the second). Convolution with every further probability measure preserves the bound and the sup bound. Since eta=eta_N*mu_tail with mu_tail supported [-epsilon_N,epsilon_N],

    ||eta-eta_N||_infty <= L epsilon_N,
    ||g-g_N||_infty <= exp(lambda R) L epsilon_N,
    ||phi-phi_N||_infty <= 2 exp(2 lambda R) L epsilon_N.

The last inequality expands the difference of the two autocorrelations and uses ||g||_1,||g_N||_1<=exp(lambda R). All supports remain in [-2R,2R] for the correlations. Then

    |B-B_N| <= 4R exp(R) ||phi-phi_N||_infty.

Define the finite pin first-prime remainder R_(1,N)(a) by substituting B_N and phi_N in CH-06. For a>2R, the elementary theta bound in the same finite window gives

    |R_1(a)-R_(1,N)(a)| <= C_(R,lambda) 2^(-N) exp(a/2).

For example all shell weights sum to <=4 log(2) exp(3R) exp(a/2), by lower-bounding each denominator sqrt p and upper-bounding theta(exp(a+2R)). Thus choosing N(a)>=ceil(a) makes the entire smooth-pin approximation error bounded and in fact decaying exponentially for a->infinity. This pays the infinite-memory to finite-stage approximation step; it preserves the exponential limsup and mean-square verdict. Finite-stage convolution densities are compact piecewise polynomials and their tilted autocorrelations are integrals of exponential-times-polynomial pieces; one can evaluate them with certified quadrature if required. Our numerical probe uses a sampled convolution approximation, NOT a certificate for those integrals. The bound isolates how accurate a future finite arithmetic compiler must be and does not bound the true prime error.

This also distinguishes two different depths: the number of local convolution factors needed to represent a pin is O(a), while PA-04's dense pinbed order and CH-05's dyadic sampling grid have different size growth. No hidden infinite write per finite computational step is necessary. The exact limit of the source estimate still requires the unpaid prime-pair cancellation in CH-07.
