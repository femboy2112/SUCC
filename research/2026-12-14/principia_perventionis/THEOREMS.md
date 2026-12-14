# PRINCIPIA PERVENTIONIS — positive arithmetic memory and vacuum reachability

2026-12-14. Continuation of PHASIS and CHEBYSHEVI; the proposed GCD bank and Nyman–Beurling direction are credited to the user's Fable exchange. Centered circle waves and the genuine half-line Beurling functions are distinct objects. RH is not proved.

## PV-01 — the free circle bank (classical GCD identity, exact factorization)

Let s(x)={x}-1/2 on T=R/Z with normalized Lebesgue measure, s_n(x)=s(nx). Its Fourier coefficients are -1/(2 pi i k), k nonzero, and zero at k=0. Matching frequencies of m and n by writing m=ga,n=gb, gcd(a,b)=1 gives

    <s_m,s_n>=sum_(j!=0) 1/(4 pi² ab j²)=gcd(m,n)²/(12mn).
    K_mn=12<s_m,s_n>=prod_p p^(-|v_p(m)-v_p(n)|).

Indeed, the normalized prime chain admits |0>=|e_0>, |a+1>=p^-1|a>+sqrt(1-p^-2)|e_(a+1)> with all e orthonormal. Its Gram is p^(-|a-b|); the finite-support tensor product over primes has Gram K. This realizes each prime's memory without fake-six as an independent additional prime address: the true 6 address has v_2=v_3=1, not an extra factor. Positive definiteness alone does not exclude fictitious addresses; unique factorization fixes the intended Gram.

The first innovation at each independent prime is 1-p^-2, with product 1/zeta(2)=6/pi². This is NOT a product over all integer steps. Write J_2(n)=n² prod_(p|n)(1-p^-2) and A_nd=1_(d|n). The divisor sum identity sum_(d|r) J_2(d)=r² gives

    K=D^-1 A diag(J_2) A^T D^-1, D=diag(n).
    |v_n>=sum_(d|n) mu(n/d) d |s_d>, <v_m|v_n>=delta_mn J_2(n)/12.

This follows from triangular Möbius inversion and the displayed Cholesky-like decomposition. At step n (all 1..n-1 available), residual of s_n is v_n/n, hence innovation J_2(n)/(12n²). Divisor-incidence maps restrict consistently to initial segments. This is a source-derived positive Yoneda-style bank (compatible finite representers), not the signed Weil pinbed.

## PV-02 — why bare circle reachability is not RH (countermodels)

All s_n are odd and centered. The constant unit target and every even function are orthogonal to their span. Conversely let y=sqrt(2) sin(2 pi x), with ||y||=1. Its overlaps with sqrt(12)s_n vanish except n=1, where b_1=-sqrt(6)/pi. By Möbius inversion,

    dist(y,span(s_1,...,s_N))²
      =1-(6/pi²) sum_(n<=N) mu(n)²/J_2(n).

The sum at infinity is prod_p (1+1/(p²-1))=zeta(2), so this target is reachable unconditionally. Applying integer dilation gives each sine mode, hence the closure is exactly the odd subspace. This is a discriminating negative control: exact Euler factorization, positive innovations, and even complete odd-sector reachability are insufficient for RH. Bare circle waves are not the genuine real-place Beurling functions.

## PV-03 — genuine positive reachability (classical shoulders)

Let H=L²((0,infinity),dx), rho_n(x)={1/(nx)}, chi=1_(0,1), and

    d_N²=min_(c_1,...,c_N) ||chi-sum c_n rho_n||².

Báez-Duarte, [A strengthening of the Nyman-Beurling criterion](https://arxiv.org/abs/math/0202141), theorem 1.1, proves RH iff lim_N d_N²=0. No separate linear constraint in this half-line version. All rho_n and chi are in H. Choice of target -chi instead flips all coefficients.

Let P_N project onto the first N functions; e_n=(I-P_(n-1))rho_n / ||(I-P_(n-1))rho_n||. Independence follows from jumps (PV-06). Then

    d_(n-1)²-d_n²=|<e_n|chi>|²>=0.
    d_N²=1-sum_(n<=N)|<e_n|chi>|².
    RH iff sum_(n>=1)|<e_n|chi>|²=1.

No indefinite norm is used, no zeta zeros are assumed. This differs from the earlier signed pinbed: positivity is already paid; total reachability is not. An upper bound tending to zero suffices; an asymptotic rate is stronger than necessary.

Burnol, [A lower bound in an approximation problem involving the zeros of the Riemann zeta function](https://arxiv.org/abs/math/0103058), theorem 1.3, proves a liminf lower bound for the squared continuous-parameter distance times log(1/lambda), at least the sum of m_rho²/|rho|² over distinct nontrivial zeros (if RH fails, the lower bound is automatic because the distance does not tend to zero). Since the discrete span is contained in the continuous span with lambda=1/N, this applies to liminf d_N² log N as well. If all zeros are on the line and simple, this sum is 2+gamma-log(4pi) (the completed xi logarithmic derivative identity). Do not promote the lower bound to an asymptotic equality; no simplicity assumption here. Bettin–Conrey–Farmer, [An optimal choice of Dirichlet polynomials for the Nyman–Beurling criterion](https://arxiv.org/abs/1211.5191), prove the sharp conjectured constant assuming RH and a quantitative bound sum_(|Im rho|<=T) |zeta'(rho)|^-2 << T^(3/2-delta) for some delta>0; their mollifier is the log-tapered Möbius polynomial. This is a classical shoulder and a precise example of an extra unpaid arithmetic condition, not an unconditional proof.

## PV-04 — exact folding into the weighted circle (proved)

Let t=1/x so dx=dt/t², rho_n={t/n}, target 1_(t>1). For P=lcm(1,...,N), write t=u+kP, 0<u<P, k>=0. Set

    W_P(u)=sum_(k>=0)(u+kP)^-2=P^-2 psi_1(u/P).
    F_P(u)=sum_(k>=0)(u+kP)^-2 1_(u+kP>1)/W_P(u).

Thus F_P=1 on (1,P) and 1-u^-2/W_P on (0,1). Conditional expectation in the weighted sheet fibers gives the exact Pythagorean identity

    d_N² = A_P + min_c integral_0^P W_P |F_P-sum c_n {u/n}|² du,
    A_P = integral_0^P W_P F_P(1-F_P) du <= zeta(2)/P².

On (0,1), W F(1-F) <= sum_(k>=1)(u+kP)^-2; integration gives the stated bound. On other cells it vanishes. This accounts for the observer's unresolved sheet rail, not a lost norm. For v=u/P, the weight is psi_1(v)/P and rho_n={ (P/n)v }=s_(P/n)(v)+1/2. Those last two terms separately fail to be square-integrable at zero: retain their cancellation. Multiplication by sqrt(psi_1(v)/P) is an isometry into ordinary L²(T,dv), where the whole weighted state has a Haar wave-packet representation (PHASIS FP-08–10). P changes with N; compatibility is transported through the original t line rather than identifying different folded frames.

The original Mellin transform gives the complementary FUCC spectral view: for 0<Re(s)<1,

    integral rho_n(x)x^(s-1) dx = -zeta(s)/(s n^s),
    integral chi(x)x^(s-1) dx = 1/s,
    d_N²=inf_c (1/(2pi)) integral_R |1+zeta(1/2+it) sum c_n n^(-1/2-it)|²/|1/2+it|² dt.

The transforms follow by integration by parts across the fractional-part jumps (or the classical integral for zeta); Mellin Plancherel is ordinary Fourier Plancherel after log coordinate with half-density. This is an exact positive phase-interference problem. Unlike the unweighted circle metric, the phase weight is not a product of independent prime memories.

## PV-05 — exact finite Gram (proved)

Write L=lcm(m,n), h=L/m, k=L/n, so gcd(h,k)=1. Fold one pair as in PV-04:

    G_mn=<rho_m,rho_n>
       = (1/L) integral_0^1 {hu}{ku} psi_1(u) du.
    b_n=<rho_n,chi>=(log n+1-gamma)/n.
    d_N²=1-b^T G^-1 b.

For b: substitute t=1/x then y=t/n; integrate {y}/y² from 1/n to infinity. The portion below 1 gives log n, and summing integrals on [j,j+1] gives 1-gamma. The Gram has this exact finite evaluation, with psi the digamma, not Chebyshev psi:

    L G_mn = (h+k)log(2pi)/2 - gamma
             + (k log h+h log k)/2
             + sum_(i=1)^(h-1) {ki/h} psi(i/h)
             + sum_(j=1)^(k-1) {hj/k} psi(j/k).

Proof: integrate piecewise by parts twice, using psi_1=psi' and psi=(log Gamma)'. The piecewise product p(u)={hu}{ku} has p''=2hk between breakpoints, p(1-)=1, p'(1-)=h+k, p(0+)=p'(0+)=0. Interior breakpoint i/h has left-minus-right jump {ki/h} in p and jump k in p'; j/k similarly with h. Since psi(1)=-gamma, log Gamma(1)=0, Raabe's integral is log(2pi)/2, and Gauss multiplication gives sum_(i=1)^(h-1) log Gamma(i/h)=(h-1)log(2pi)/2-log(h)/2, the formula follows. When h=k=1 the sums vanish, as required. The Gram and target generate all finite distances without any zeros or quadrature approximation.

This reduces to the classical Vasyunin Gram formula (see Bettin–Conrey, [A reciprocity formula for a cotangent sum](https://aimath.org/~kaur/publications/77.pdf)). Indeed r_i={ki/h} has r_(h-i)=1-r_i; digamma reflection psi(1-u)-psi(u)=pi cot(pi u), and the multiplication formula gives sum_(i=1)^(h-1) psi(i/h)=-(h-1)gamma-h log h. Therefore with V(k/h)=sum_(i=1)^(h-1) r_i cot(pi i/h),

    sum r_i psi(i/h)= [-(h-1)gamma-h log h-pi V(k/h)]/2.
    L G_mn=(h+k)(log(2pi)-gamma)/2
        + (k-h)log(h/k)/2 - (pi/2)(V(k/h)+V(h/k)).

The digamma expression is an alternate derivation and rational-enclosure route, not a priority claim for the known Gram.

## PV-06 — coercivity and rigorous numerical enclosure (proved)

For f(t)=sum_(n<=N)c_n{t/n}, f is affine on every integer interval. For any affine complex f on a unit interval, either endpoint's squared absolute value is <=4 times the unweighted squared norm there (complete the square). At integer k<=N the jump is -sum_(n|k)c_n. Thus sum_(k=1)^N |jump_k|² <=16(N+1)² ||f||²_(dt/t²), since each adjacent interval is counted at most twice. Möbius-inverting the jumps, the inversion matrix has entries of magnitude at most 1 and operator norm at most N. Consequently

    G_N >= [16 N²(N+1)²]^-1 I.

For any rational trial c, q=1-2b^Tc+c^TGc, r=b-Gc. Completing the square gives d_N²=q-r^TG^-1r, hence q-16N²(N+1)²||r||² <= d_N² <= q. This is a rigorous a posteriori certificate independent of the Cholesky proposal accuracy.

The script certified_distances.py uses outward integer arithmetic on a 10^-24 grid, positive atanh log-series with bounded tail, Machin pi with alternating arctan remainder, and [DLMF 5.11(ii)](https://dlmf.nist.gov/5.11#ii) positive-real digamma asymptotic remainder, shifted by 16 and bounded by the first neglected term. The float Cholesky only proposes rational coefficients on a 10^-15 grid; the certificate uses none of its floating-point residuals. All 200 bounds are in the JSON at 17 decimal places. e.g. N=200: 0.00892072538346996 <= d_N² <= 0.00892072538346997. These are rigorous enclosures of exact transcendental matrix expressions, not exact terminating decimal values, and not an asymptotic test.

## PV-07 — the exact sea/well ledger and its Haar baseline (proved)

In v=u/P, psi_1(v)=v^-2+S(v), S(v)=psi_1(1+v). Monotonicity of the series gives A=zeta(2)-1<=S(v)<=B=zeta(2), and integral_0^1 S(v)dv=psi(2)-psi(1)=1. The smooth sea is **comparable** to Haar, not invariant under dilation and not exactly Haar or prime-factorized. The singular well is not itself the only source of off-diagonal coupling.

A useful exact reference is Haar measure on the uncentered periodic functions q_n(v)={ (P/n)v }. With P a common multiple, their uniform Gram is

    U_mn=1/4+gcd(m,n)²/(12mn).

The additive constant is indispensable. Transform by the divisor-triangular map w_n=sum_(d|n) mu(n/d)(d/n)q_d. Their centered parts are orthogonal by PV-01 (the dual indices P/n have the SAME GCD normalized kernel as n), and mean M_n=phi(n)/(2n), where phi is Euler's totient. Thus

    <w_m,w_n>_Haar=D_n delta_mn+M_m M_n,
    D_n=J_2(n)/(12n²).

Schur complement or rank-one inversion gives Haar innovation at n exactly

    I_n^H=D_n+M_n²/(1+sum_(j<n) M_j²/D_j).

Original q_n and w_n differ by an earlier span vector. This proves the Haar baseline innovation depends on the arithmetic divisor data, and the actual sea-only innovation is between A I_n^H/P and B I_n^H/P. The pure centered baseline is D_n, not the above rank-one-corrected number. The comparator is uniform in n for a fixed common frame P.

For the actual full projection let a be coefficients of projecting q_n onto earlier q_j in the *combined* folded metric, r=q_n-sum a_j q_j. Define

    I_s=(1/P) integral S |r|²,  I_w=(1/P) integral v^-2 |r|².
    I=I_s+I_w,
    B_s=(1/P) integral S conj(r) F_P,
    B_w=(1/P) integral v^-2 conj(r) F_P.
    d_(n-1)²-d_n²=|B_s+B_w|²/(I_s+I_w).

Here use the same P for both steps; the alias target residual cancels exactly. This is the requested sea/well innovation law. Norm costs separate additively; the *target gain* includes 2 Re(conj(B_s)B_w) and must NOT be computed by adding independently optimized sea and well gains. The latter are different projections. The actual sea cost I_s need not equal its sea-only minimum; it is bounded below by A I_n^H/P. The remaining coupled projection and phase are the unpaid terms. The scaling 1/P is essential: huge LCM means the bounded sea as defined in this particular fold can become tiny; no claim of invariant energy allocation between changing P frames.

## PV-08 — prime-power contacts and the precise remaining gate

For integer t=k, jumps are -sum_(d|k)c_d. The target 1_(t>1) has its only jump at 1. Exact matching at every integer would require c_d=-mu(d); equivalently for every t>0 off integers the finite sum over n<=t of mu(n) floor(t/n)=1_(t>1). (For the infinite fractional-part expansion the linear tail is separate.) This is the algebraic source of a Möbius-shaped ansatz, but an optimal weighted L² projection need not match point jumps. In particular the least-squares coefficient of a squareful n need not be zero, and the gain of its orthogonalized contact is not weighted by mu(n)^2.

For an arbitrary candidate c, on each interval t in (k,k+1), all q functions yield

    chi(t)-sum_(n<=N)c_n {t/n}
      = 1_(k>=1) - t C_N + sum_(n<=N)c_n floor(k/n),
    C_N=sum_(n<=N)c_n/n.

This is an exact arithmetic piecewise-affine residual: even before the first jump, t in (0,1), the debt contributes |C_N|² to the squared distance. On k>=1 put A_k=1+sum c_n floor(k/n). The cell energy equals

    |A_k|²/[k(k+1)] - 2 Re(conj(A_k) C_N) log(1+1/k) + |C_N|².

The sum converges (f bounded for fixed coefficients); do not sum the terms separately. This makes both coin injection and return observable in the same measure, and yields a direct non-spectral criterion. The hard issue is to construct c(N) that makes the combined energy tend to zero, including all cells beyond N; exact Möbius inversion of the initial jump list does not control the linear drift, weighted tail or reoptimization. A zero-locus proof must not be assumed to establish this gate.

## PV-09 — repeated primes are real digit rails, not fake independent primes (proved)

Write q_n(t)={t/n} in the true measure dt/t². For any integer p>=2,

    j_(p,n)(t)=floor(t/n) mod p in {0,1,...,p-1},
    q_(pn)=(q_n+j_(p,n))/p.

This follows by Euclidean division of floor(t/n); it is a pointwise Chebyshev-address analogue for real-place fractional-part arithmetic, not an equality of the cosine polynomials. The digit j vanishes for 0<t<n and is bounded, hence belongs to the same Hilbert space. At stage M=pn, q_n is already in the memory span. With P=P_(M-1), r=chi-P chi,

    (I-P)q_M = (I-P)j_(p,n)/p,
    d_(M-1)²-d_M²=|<r|(I-P)j_(p,n)>|²/||(I-P)j_(p,n)||².

There is no factor mu(M); the residual digit norm is positive by PV-06. In particular p=2 yields a binary flag q_(2n)=(q_n+b_n)/2, exactly the extra bit of the enlarged address. Higher prime powers give new digits even when Möbius coefficients vanish in the formal inverse. For the actual positive observer these are digit contacts; orthogonalize them with the true weighted metric rather than asserting that the raw bits are mutually orthogonal. The sea/well law PV-07 applies to this same digit residual.

On the x line U_a f(x)=exp(a/2) f(exp(a)x) is unitary and sqrt(n)rho_n=U_(log n)rho_1. Thus every prime action is an integer dilation on the same carrier, and repeated prime powers are repeated powers of its unitary clock. Mellin phase U_a is e^(-ita) at s=1/2+it. The orbit Gram is induced by |zeta(s)/s|², not the free GCD memory. This is an unconditional unitary representation of the input geometry, NOT a proof of a positive Hilbert realization of the completed zero spectrum.

## PV-10 — an off-line zero is an explicit unavailable-memory witness (proved)

All the input functions lie in the closed subspace H0 = L²(0,1) direct sum span of x^-1 on (1,infinity), as does chi. For 1/2<sigma=Re(s)<1 write w_s(x)=x^(conj(s)-1) for 0<x<1 and (1-conj(s))^-1 x^-1 for x>1. For f in H0 with tail C/x,

    <w_s|f>=integral_0^1 f(x)x^(s-1) dx+C/(1-s).
    ||w_s||²=1/(2sigma-1)+1/|1-s|².

This is a bounded evaluation functional (Cauchy–Schwarz). PV-04 gives <w_s|rho_n>=-zeta(s)/(s n^s). If zeta(s)=0 with sigma>1/2, w_s is orthogonal to every arithmetic memory pin while <w_s|chi>=1/s. Hence for every N

    d_N² >= 1/[ |s|² (1/(2sigma-1)+1/|1-s|²) ] > 0.

An off-line zero thus carries a specific positive residual direction, independent of N. By the functional equation any off-line zero in the strip has a partner on the right, so any bound d_N²->0 rules them all out. This provides the necessity direction directly, not the sufficiency direction of the deep classical theorem. On the critical line the witness is not L² at 0; its truncated norm grows logarithmically, which is consistent with (but does not independently prove) Burnol's bound. It identifies why positive memory and no fake rail do not alone establish RH.

## PV-11 — discrimination: actual minimizer and innovation receipts

Predictions tested: (A) the coefficient sign on squarefree n for target -chi matches mu(n); (B) innovations vanish at squareful n. The exact certified distance intervals bound each drop by subtracting the neighboring interval in outward order. All 200 drops are strictly positive, including all 78 squareful steps. Step 4 buys 0.02870835983708304..0.02870835983708306; step 6 buys 0.00011528246503098..0.00011528246503100. Thus (B) is refuted as an exact law; the more qualified 'small on average' is empirical, depends on range, and is not an asymptotic conclusion.

At N=200 the floating optimum for target -chi has c_6=+0.7441654246 and c_4=-0.07640129794; the log-taper c_6 is +0.6618248124. All 122 squarefree coefficients match the Möbius sign (observed finite scope); Pearson correlation with that taper is 0.89418769, RMSE 0.16960436. Largest absolute squareful coefficient is 0.87783957. The target +chi has all opposite signs. The floating coefficient diagnostic is not an exact coefficient certificate, unlike the rigorously bounded gains and distances. On steps 100..200, the median squareful gain is 5.3670e-6 and median squarefree gain 6.2156e-6; their orders are comparable. Independent pair-period numerical quadrature checks seven Gram entries including m=n and coprime/noncoprime cases. Raw coefficient vectors and gain bounds retained; neither coefficient resemblance nor finite improvement justifies extrapolation to RH.

At N=200, d_N² log N is about 0.04726483422; 2+gamma-log(4pi)=0.04619141793, about 2.32% smaller. This is numerically consistent with the conjectural simple-zero constant, not evidence of asymptotic dominance of one error term. In particular, the open obligation is reachability, not necessarily the sharp rate.

**Fresh certified ablation.** The innovation probe also bounds each N=200 optimal coefficient error by 0.000083415880871 using the same integer residual and coercivity estimate (Euclidean norm controls every coordinate). Thus the 122 squarefree sign matches are certified, not merely floating observations. Restricting to only squarefree n<=200, the principal submatrix retains the coercivity bound, yielding independently enclosed optimal squared distance [0.00927414892958142, 0.00927414892958144]. In the full bank it is [0.00892072538346996, 0.00892072538346997]. The squareful rails therefore provide an additional strictly positive improvement of roughly 0.00035342355 after *all* squarefree pins are already available. This ablation is different from adding squareful sequential gains (which depend on order). It proves the extra digits are load-bearing in this finite optimum, not that squarefree-only reachability is impossible in the limit.
