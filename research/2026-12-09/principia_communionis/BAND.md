# CM-01–04 — a calibrated steady-state communication band at the zero origin

## Setup and boundary

Inherit #815 CO-02/03/05/06, #814 CNX-07/08, #811 and #809. Literal R_0=0, R_n=bR_(n-1)+g(n), b=16, g(n)=60/(8n-7)-30/(8n-4)-15/(8n-3)-15/(8n-2), beta=15 pi/16. Completed orbit y_n={b^n beta}. Use natural logarithms unless bits explicitly stated, e(x)=exp(2 pi i x), w_h=1/(2 pi^2 h^2) for integer h!=0, and the complex Hilbert feature v_n=Phi(y_n)=(sqrt(w_h)e(hy_n))_h. Inner products use conjugation; the paired +/-h sum makes <Phi(x),Phi(y)>=B_2({x-y}) real, where B_2(u)=u^2-u+1/6. C=||v_n||=1/sqrt(6). Set v_n=0 for n<=0 in causal-start calculations, not as a substituted negative-time orbit. S_B=[B+1,2B], J_B=||mean_(S_B)v_n||^2. Normality of beta is equivalent to that of pi (fixed rational scaling firewall of #795); J_B->0 on all shells or dyadic shells iff normality by CO-06. None of the following assigns a random prior to the literal source.

The origin is a persistent receiver in operational time. Different logical source positions can transmit to it at later operational events. Actual physical latency, frame and source identity are inputs, as in CO-01. There is no signal to the earlier physical birth event.

## CM-01. Origin aggregation with authenticated, possibly delayed packets (paper proof)

Each clock record carries its source identity, index and signed feature; duplicate copies are not new clock samples. In a declared operational schedule, at origin age N let D_N be the set of distinct source indices in [1,N] received and accepted. Let their errors be e_n (in feature norm). If M_N=N-|D_N|=o(N) and sum_(n in D_N)||e_n||=o(N), then the receiver state
    mhat_N = N^-1 sum_(n in D_N)(v_n+e_n)
differs from m_N=N^-1 sum_(n=1)^N v_n by <= C M_N/N+N^-1 sum ||e_n||. Consequently mhat_N->0 iff pi normal. Normalizing by the delivered count instead changes the bound by at most an additional vanishing O(M_N/N) plus its corresponding error normalization. Counts and sums can be maintained under out-of-order arrival; first accepted authentic records are counted once, and replacements subtract the old record before adding the corrected one. In particular a reliable message with delivery index n+d_n and d_n/n->0 suffices for the coverage condition: for every epsilon>0, all sufficiently large n<=N/(1+epsilon) arrive by N, and the finite early backlog eventually arrives. No claim that a specific physical network has this rate.

This is an actual origin state, with time-dependent gain 1/(N+1) in the undelayed case:
    m_(N+1)=N/(N+1) m_N+1/(N+1) v_(N+1).
It is a faithful sufficient-statistic communication interface, not itself an estimate of its selected input. To use finite messages, retain finitely many harmonics and pay tail norm <=sqrt(sum_(|h|>K)w_h)=O(K^-1/2); a phase error delta in circular distance gives exact squared feature error 2 delta(1-delta)<=2 delta by B_2. Thus a growing resolution with vanishing mean feature error is sufficient. Real digits near a carry boundary require the interval certificate in COALITION.md, not rounded phases declared exact. The receiver need not hold infinitely many harmonics or process an actually infinite computation at any finite stage. Missing late reports with positive density, double-counted favorable intervals, altered seeds and unauthenticated model outputs are not admitted.

## CM-02. Robust causal-filter steady-state equivalence (paper proof)

For each B let k_B(j), j>=0 be real absolutely summable weights (may be signed). Extend by zero at negative lags; tau k is its one-step shift. Assume
    M=sup_B sum_j |k_B(j)| < infinity,
    g_* = inf_B |sum_j k_B(j)| > 0,
    A_B=sum_j j |k_B(j)|=o(B),
    V_B=||tau k_B-k_B||_1 ->0.
Define X_(B,n)=sum_(j>=0)k_B(j)v_(n-j) and S_B(k)=B^-1 sum_(n in S_B)||X_(B,n)||^2. Then
    pi base-16 normal iff S_B(k)->0.                         (CM-BAND)
This holds for all integer shells or through all dyadic shells, and for every such schedule. Each shell's parameters are fixed during its stated computation; this is not a claim that an arbitrary time-varying feedback controller meets the hypotheses.

Necessity of selected cancellation from energy decay: g_B=sum k_B(j). Shifting a B-term interval by j changes a bounded-feature average by <=2C min(j/B,1). Hence
    |g_B| sqrt(J_B) <= sqrt(S_B(k))+2 C A_B/B.
Jensen bounds the mean of X by the energy. The DC lower bound is essential.

For the forward implication assume normality. Fix r>=1 BEFORE B grows and put U_n=r^-1 sum_(i=0)^(r-1)v_(n-i). Its empirical squared norm E_(B,r) tends C^2/r: each off-diagonal pair uses the fixed nonzero harmonic h(b^d-1) of the completed orbit, plus an endpoint shift O(r/B); summable w_h justifies dominated convergence. This is the CO-LAG calculation in a past window. Convolution of U with k_B differs uniformly from X by <= C(r-1)V_B/2, since ||tau^i k-k||_1<=i V_B. Weighted Cauchy-Schwarz and shifting the empirical window give
    sqrt(S_B(k)) <= sqrt(M^2 E_(B,r)+2 C^2 M A_B/B)+C(r-1)V_B/2.
For every fixed r take B->infinity, then r->infinity. No moving-harmonic equidistribution is assumed.

Geometric band: k_rho(j)=(1-rho)rho^j with 0<rho<1. It solves X_n=rho X_(n-1)+(1-rho)v_n, initialized at zero before the origin, or the unique bounded forced solution for a declared two-sided input. A difference of two initial states contracts by rho^n. Unit DC gain, A=rho/(1-rho), V=2(1-rho). Thus any H_B=(1-rho_B)^-1->infinity with H_B=o(B) satisfies CM-BAND; e.g. B^kappa, 0<kappa<1. Positive parallel branches and additional delay convolutions are admissible whenever their effective kernel satisfies the same bounds. For example averaging normalized geometric channels with minimum memory->infinity and maximum mean delay plus memory=o(B) gives this (convolution shifts preserve the L1 gradient, and means add). More generally a stable linear time-invariant receiver has effective scalar impulse response k_j=q^T A^j b in a declared state-space realization; its DC gain is q^T(I-A)^-1 b when A is strictly stable. Stability alone does NOT establish the four bounds for a family A_B; check them on actual channels.

Countermodels: the stable high-pass k=(1,-1) has zero DC and annihilates a constant source, with only two endpoint impulses on finite zero extension. Its output cannot be a normality certificate. Conversely k=delta_0 has DC one but no smoothing and energy identically C^2 even for normal orbits. Fixed rho likewise gives positive Haar steady-state energy. Normality permits long exceptional runs: the assertion is averaged energy decay on a growing band, not X_(B,n)->0 uniformly in every n or a pointwise limit along every sliding horizon. No controller gains may be optimized by discarding the input bias.

## CM-03. Scale composition, exact dissipation, stationary spectral mass (paper proof)

For 0<=rho_1<=rho_2<1 define a=(1-rho_2)/(1-rho_1). Generating functions give the exact causal convolution
    K_(rho_2)=K_(rho_1)*Q,  Q=a delta_0+(1-a) tau K_(rho_2).
Indeed transfer functions multiply: (1-rho_2)/(1-rho_2 z) divided by (1-rho_1)/(1-rho_1 z) equals a(1-rho_1 z)/(1-rho_2 z). Q is positive and has mass one. Successive scale changes compose consistently by the same transfer ratios; no DC loss. In a stationary time-shift model (or a periodic finite fixture), stationarity and the Hilbert variance identity imply
    E_(rho_1)-E_(rho_2)
        =(1/2) sum_(i,j)Q_i Q_j E||X_(rho_1,n-i)-X_(rho_1,n-j)||^2 >=0,
where E_rho=E||X_rho||^2. For a finite empirical B-window on a bounded tape the same identity has an endpoint error bounded by 2 C^2 sum_i i Q_i/B=O(H_2/B); no artificial periodic completion of actual clocks. This is a communication-scale energy dissipation ledger. A constant lock has zero dissipation and nonzero retained energy. The identity is not a physical heat law or evidence that the particular source exhausts its defect.

Stationary interpretation: let mu be ANY invariant probability for T:x->b x mod1 on the circle, not an assumed law of pi. On L2(mu;feature Hilbert space) U f=f o T is an isometry. Let F=Phi(x). The future Abel state X_rho=(1-rho)sum_(j>=0)rho^j U^j F has the same stationary squared norm as a past filter (by pairwise stationarity, without needing to give an observer access to future data). It converges in this Hilbert space as rho increases to one to the invariant projection P_inv F. Elementary proof: Fix(U)=Fix(U*) for an isometry (one inclusion by U*U=I, the other by expanding ||Uv-v||^2); hence the orthogonal complement of Fix(U) is closure of range(I-U). The normalized resolvent of U fixes invariant vectors, is norm<=1, and on (I-U)g has norm<=2(1-rho)||g|| by summing the telescoping geometric coefficients. Extend by density.

Define C_mu(d)=int B_2({(b^|d|-1)x}) dmu for d in Z. These are the autocorrelation coefficients of F under U, even and real. Construct its positive spectral measure sigma_mu on the temporal frequency circle as the weak limit of
    L^-1 int ||sum_(j=0)^(L-1) e(-j theta) F(T^j x)||^2 dmu(x) dtheta.
All have mass C^2; their Fourier coefficients at d converge to C_mu(d) by finite expansion and invariance. Compactness and trigonometric polynomial uniqueness give a unique limit. Then
    E_rho= int [(1-rho)^2/(1-2rho cos(2pi theta)+rho^2)] d sigma_mu(theta),
and dominated convergence as rho->1 gives
    sigma_mu({0})=||P_inv F||^2 >= ||int F dmu||^2.
Thus the stationary communication band's surviving DC mass is precisely the invariant-factor Green power. It is zero iff mu is Haar: necessity by vanishing of every nonconstant circular Fourier coefficient in int F; sufficiency because for Haar C_mu(d)=0 for d!=0, so sigma_mu=C^2 times Haar on the temporal circle and E_rho=C^2(1-rho)/(1+rho).

Every weak empirical sublimit mu of the actual shell orbit is invariant (endpoint telescoping); along it the finite temporal spectra of CM-04 converge to this sigma_mu by fixed-lag expansion. The actual normality question is whether EVERY such stationary sublimit has zero DC atom. In this radix setting, zero DC also forces the whole stationary temporal spectrum to be flat. This is a stationary solution statement, not a uniqueness assumption on arbitrary dynamics: the map T itself admits many non-Haar invariant measures, including periodic points. Generic stationarity or stable feedback does not select Haar.

## CM-04. Finite spectral localization of the remaining origin bias (paper proof)

For the literal B-shell (or any Hilbert tape of norm<=C on B positions) form the finite positive spectral measure
    d sigma_B(theta)= B^-1 ||sum_(n in S_B) v_n e(-n theta)||^2 dtheta.
Mass is B^-1 sum ||v_n||^2=C^2 for the actual tape. This is computed from actual signed observations, not a frequency distribution assumed independent of the source. Let X be the finite tape extended by zero outside S_B. For H>=2 choose rho=1-1/H. Plancherel, first on finitely supported scalar coordinates and then by nonnegative summation, gives the exact full causal output energy
    Ehat_B(rho)=B^-1 sum_(n in Z)|| (K_rho*X)_n ||^2
              = int |K_rho(e(-theta))|^2 d sigma_B(theta).
A direct all-harmonic rational formula is
    Ehat_B(rho)=(1-rho)/[(1+rho) B] sum_(i,j in S_B)rho^|i-j| B_2({y_i-y_j}).
This follows by summing over output n>=max(i,j), or by expansion of the transfer function. It differs from the actual full-past shell energy S_B(K_rho) by O(C^2 H/B): missing earlier input inside the shell is bounded by C rho^j at distance j from the left edge; after the right edge the finite-input output has norm<=C rho^j. Sum the two geometric error tails. This is a paid finite truncation, not an artificial rejoining at the endpoints. For rational rho and rational relay phases the formula uses only exact rational kernel arithmetic. For completed phases the CO-RELAY distance bound transports the kernel at finite cost; see VALIDATION.

Finite DC estimate, 0<delta<=1/2:
    J_B <= sigma_B({||theta||<=delta})
                +2 C^2 H/B + C^2/(8 H^2 delta^2).        (CM-DC)
Proof: the mean of the finite-input filtered sequence restricted to S_B differs from the input mean by <= C H/B (only left-boundary samples lost); both norms <=C. Thus J_B<=Ehat_B+2 C^2 H/B. The response has gain<=1 and denominator (1-rho)^2+4rho sin^2(pi theta). For ||theta||>=delta, rho>=1/2 and sin(pi delta)>=2delta give squared gain<=1/(8 H^2 delta^2). Split the integral. Choosing H=(B/delta^2)^(1/3) (or max(2,H) for tiny fixtures) yields error O(C^2(B delta)^(-2/3)). The estimate is uniform in every bounded tape.

For ANY prescribed delta_B->0 with B delta_B->infinity, vanishing near-zero spectral mass is equivalent to normality of the actual radix orbit (all or dyadic shells). Sufficiency follows from CM-DC and Weyl/CO-06. Necessity: normality makes every fixed nonzero lag autocorrelation vanish by the actual h(b^d-1) harmonics and summable weights; trimming endpoints costs O(|d|/B). Thus sigma_B converges weakly to C^2 Haar and the mass of any shrinking DC neighborhood tends zero (bound by closed fixed intervals then decrease their length). A persistent fixed harmonic |W_B(h)|>=eta forces DC mass >=eta^2/(pi^2 h^2)-o(1) (both signs). This makes precise what a persistent source bias would look like in the actual communication band, beyond a generic stable receiver. CM-05–07 address the source-specific predictable part of that band. The remaining selected mass is OPEN.
