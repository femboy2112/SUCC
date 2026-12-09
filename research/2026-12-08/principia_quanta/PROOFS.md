# PRINCIPIA QUANTA — relative granularity, causal resolution, and the selected clock spectrum

Research-only child of #770 at c45d32871662c1d386dfb193889c2d55b0e140aa. Main a050f794e65363fd52d619068240e853390bd98a unchanged. #769 at bccacd194260d4c552561a9f3f0daa193fb84d00 is a read-only sibling (its local time squares and history-square counts are not claimed anew). #766 at d32a9c22f8e81d7ada284b404fa03ee9060b0cf0 supplies the exact positive Oily tail integral; #767 at 82174cf3f150e8eaec836903f58e944588ba87c1 supplies the distinct selected ternary chirp attack. Inherit #768 CV-01/02/04, #765 VF/VT and #770 SS. Original four signed BBP lanes, zero seed, passports, canonical frontier and frozen files unchanged.

Author's question: what is SUCC's observer-relative Planck scale, what is the minimum energy of an observation, and how should causal history trade against analytic knowledge when a local reading approaches vacuum noise? Construct an explicit observation model, give sharp bounds and counterexamples, then attack the selected normality problem through a distinct analytic clock spectrum. No physical Planck constant, quantum energy, or universal law of observers is inferred.

## QN-01 — Grid granularity and the exact quantum of a changed histogram

Use circumference-one circle, b=16, K(t)=B_2({t})={t}^2-{t}+1/6, Phi(x)=Psi(delta_x-m) with ||Phi(x)||^2=1/6 and ||Phi(x)-Phi(y)||^2=2d(1-d), d=||x-y||_T (OP-05/06). Let J(sigma)=||Psi(sigma)||^2, E(mu)=J(mu-m).

An instrument declaring d radix digits has Q=b^d angular cells and length ell=1/Q. Use exact grid representatives j/Q. There is NO universal positive separation in the continuous field or over increasing d. At fixed Q>=2 and fixed integer sample count N>=1, let mu,nu be distinct empirical histograms with N equal-weight observations on that grid. Then the SHARP nonzero separation is
    J(mu-nu) >= 2(Q-1)/(N^2 Q^2) = 2 ell(1-ell)/N^2.            (QN-GAP)
Proof: let u_j be the difference of the two integer cell counts, sum u_j=0, and s_j their cyclic cumulative sums. By the cumulative Green identity, J=2 Var_uniform_j(s_j)/N^2. The integer list s_j is not constant. At least Q-1 unordered pairs have unequal entries (partition into values, and the minimum occurs for a singleton versus Q-1 others), and each squared difference is >=1. The variance is Q^-2 times the unordered pair sum. Moving one observation to the adjacent grid point attains equality. The norm quantum is the square root of QN-GAP, not QN-GAP itself. At Q=1 the histogram space is a singleton, so no nonzero gap exists.

Do not confuse reclassification with adding a sample: for mean amplitude M_N=(1/N)sum Phi(x_i),
    M_(N+1)-M_N = (Phi(x)-M_N)/(N+1).
It may vanish and total E may increase or decrease. Under a declared independent Haar reference draw, the expected squared increment conditional on M_N is (1/6+||M_N||^2)/(N+1)^2, since E_Haar Phi=0. That is a reference average, not energy deposited by physical measurement. A fixed excitation is smaller relative to more accumulated observations; the carrier itself need not change.

For a Fourier cutoff through H>=1 the squared distance of one reclassified sample at angular distance delta is
    J_<=H = (4/(pi^2 N^2)) sum_(h=1)^H sin^2(pi h delta)/h^2.
When H delta<=1/2, elementary sine bounds give
    16 H delta^2/(pi^2 N^2) <= J_<=H <= 4 H delta^2/N^2.
The full energy is 2 delta(1-delta)/N^2. Thus at a fixed spectral aperture, a sufficiently small positional change has quadratic energy, while the full Green norm squared has a linear cusp. Changing resolution and taking delta->0 are different experiments. A grid gap is not a gap for arbitrary signed amplitudes or variable sample weights.

## QN-02 — Joint spatial/count vacuum floor, including the arithmetic mismatch

For the same Q grid and N equal observations, the exact minimum of E(mu) over all integer histograms is
    E_min(N,Q)=1/(6Q^2)+(Q^2-gcd(N,Q)^2)/(6N^2 Q^2).          (QN-FLOOR)
Let lambda_Q be uniform on the grid. At all nonzero frequencies divisible by Q both mu and lambda_Q have coefficient one; all other lambda_Q coefficients vanish. Hence E(mu)=E(lambda_Q)+J(mu-lambda_Q), and E(lambda_Q)=1/(6Q^2). Write C_j for the cumulative integer counts through cell j=0,...,Q-1. Then J(mu-lambda_Q)=2 Var(C_j-N(j+1)/Q)/N^2 by the piecewise constant cumulative field. The fractional parts of the latter list are exactly the Q/g equally spaced residues, each repeated g=gcd(N,Q) times. Put L=Q/g. For any center t, the squared distance of each list entry to t is at least the squared distance of its residue class to t modulo one. Nearest representatives of an L-point equally spaced grid in a centered half-open interval of length one are themselves equally spaced. Their variance is (1-L^-2)/12; their mean-square distance to any center is at least that variance. This gives the lower bound. Choose C_j=floor(N(j+1)/Q); these are nondecreasing integers ending at N, and the deviations are equally spaced in [-1,0] with that very variance. This realizes the optimum, including repeated atoms and Q=1. Q|N recovers the grid floor; N|Q recovers the continuous equal-sample floor from SS-06. The optimum is over histograms, NOT necessarily chronological radix orbit clouds. It is not the independent/Haar reference expectation or a noise variance.

## QN-03 — Exact causal-history resolution law and a hostile hidden grid

For any b>=2, two circle phases x,y and tolerance 0<eta<1/(b+1), their orbit readings have pairwise circular distance <=eta at every integer time 0,...,L iff
    ||x-y||_T <= eta b^-L.
Proof: choose signed representatives z_j of b^j(x-y) with |z_j|<=eta. The difference b z_j-z_(j+1) is integral with modulus <=(b+1)eta<1. It is zero, so z_L=b^L z_0. Conversely the bound on z_0 prevents wrapping and pays every time. This is a statement about all measurements in a window, NOT endpoint-only recovery. For example, x-y=1/b has exactly the same future after one tick and is distinct at tick zero. With bounded independent measurement errors of radius eps, use pair tolerance 2eps for worst-case compatibility; no noise distribution is assumed.

There is also a sharp spectral example. Let lambda_(b^d) be uniform on the b^d grid. It has E=b^(-2d)/6 and all Fourier coefficients at 0<|h|<b^d vanish. After j<=d forward radix steps the law is uniform on the b^(d-j) grid, with E=b^(-2(d-j))/6, and at j=d the entire hidden bias is a point mass of energy 1/6. A cutoff H>=1 first detects it precisely when
    H b^j >= b^d.
Equivalently j+log_b H>=d, up to the integer ceiling for j. This is an exact history/analytic aperture tradeoff on a hostile, nonstationary comparison. It also saturates the amplification factor b^j of A_b^j from OP-07. A locally tiny energy E=b^-2d/6 can require order log_b(1/E)/2 causal steps to become a fixed-size macroscopic Green distinction. It is not true that every near-vacuum field conceals such a bias: Haar is invariant, a fully resolved point is already separated, and a nonexpanding map need not amplify anything. The comparison is a law, not a different solution to the literal BBP seed.

## QN-04 — Hidden solenoid quanta

Use the causal solenoid S_b=(R x Z_2)/Delta Z of CV-02, b=16. Its hidden fiber K is represented by [0,z], z in Z_2; the depth-r reading is -[z]_(b^r)/b^r modulo one. Give depth r the declared weight w_r=(1-gamma)gamma^r, 0<gamma<1. Suppose two states with the same real coordinate differ by a nonzero hidden element z with exact v_2(z)=v. Put d=floor(v/4)+1, a=2^v/b^d in {1/16,1/8,1/4,1/2}. The first distinguishable backward coordinate is exactly d. All depth-r circular differences for r>=d are at least 2^v/b^r, because the residue is a nonzero odd multiple of 2^v, and so is its distance from b^r. The minimum is attained simultaneously by z=2^v (or its negative). Since 2t(1-t) increases on [0,1/2], the exact minimum total weighted squared Green distance on this valuation class is
    Q_gamma(v)=2(1-gamma)gamma^d [a/(1-gamma/b)-a^2/(1-gamma/b^2)].
Proof: sum the two geometric series starting at r=d; before d all differences vanish. The finite depth-D version simply truncates the two sums. Also for all z in the valuation class the distance is <=gamma^d/2. Thus the relative energy of a hidden new digit is of order gamma^d with fixed gamma, bounded above and below by constants depending only on gamma,b, but there is no positive minimum over v. For a fixed tolerance on the weighted squared norm, increasingly deep fiber information is invisible; increasing the retained backward depth can expose it. Forward multiplication by b on the pure binary fiber pushes information to GREATER hidden depth; its inverse brings it toward the real port. This distinction prevents falsely assuming that all directions share the expanding real dynamics.

## QN-05 — Authentic BBP analytic precision buys causal horizon one-for-one

Keep the actual zero-seeded rational source R_n=15 U_n, R_(n+1)=b R_n+g(n+1), g=15r, r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2). Completed phase y_n={R_n+15T_n}={b^n beta}, beta=15 pi/16. The positive Oily tail T_n satisfies T_n=sum_(j>=1)b^-j r(n+j) and T_n~1/(64 n^2). For the last asymptotic, use #766's exact integral T_n=int_0^1 t^(8n)(1-t)G(t)dt, continuous G with G(1)=1. Divide by int t^(8n)(1-t)dt=1/[(8n+1)(8n+2)]; the normalized beta weight concentrates at 1 (on t<=1-eps the numerator is exponentially small). This proves the constant without a digit assumption.

The observer at clock n pays for the first M actual future forcing terms (analytic knowledge):
    t_(n,M)=sum_(j=1)^M b^-j r(n+j).
A proposed completed phase is {R_n+15 t_(n,M)}. Its unwrapped error relative to the true completed phase is EXACTLY
    e_(n,M)=15 b^-M T_(n+M).
The immediate squared Green distance is 2e(1-e) for e<=1/2. If the observer extrapolates the two completed candidates by the free radix law, the first tick L at which their circular difference strictly exceeds eta is
    L=max(0, floor(log_b(eta/e_(n,M)))+1)
for sufficiently late n with e<=eta, and 0<eta<1/(2b); equality on the threshold costs the next tick. Indeed before this tick b^j e<=eta and at first crossing b^L e<=b eta<1/2. Therefore uniformly as n+M grows,
    L=M+2 log_b(n+M)+O_eta(1).
Each extra exact future term buys one radix digit of error suppression and approximately one more causal tick of accurate extrapolation. The factor two in log n comes from the authentic Oily endpoint rank. This is a precise source-specific relation between analytic precision and chronological horizon, not a theorem that time history is universally proportional to abstract analytic knowledge. It models forecasting from a frozen approximation, not a rolling observer recomputing fresh tails after every tick. The zero-seed selection and normality debt remain independent of this horizon calculation. Changed seeds with the same forcing have the same tail correction.

## QN-06 — The temporal spectrum: a new positive analytic normality gate

This section attacks the actual selected source, not just a generic mixing bank. Use K_*(t)=K(t)-b^-2 K(bt) from SS-02 and the primitive Green vector V(x)=Q_b Phi(x), with constant squared norm C=K_*(0)=(1-b^-2)/6=85/512. All Fourier modes in this field are h with b not dividing h. On the actual raw phases x_n={R_n}, use shell n=B,...,2B-1. Write v_i=V(x_(B+i)), 0<=i<B. Complexify the real Hilbert field for the following analytic observation; retain the Hermitian norm, not the holomorphic bilinear square A of #770.

Define the positive clock power density and its purity:
    P_B(theta)=(1/B)||sum_(i=0)^(B-1) v_i exp(2 pi i i theta)||^2,
    L_B=int_T P_B(theta)^2 dtheta.
The integral of P_B is EXACTLY C, for every source and shell, by Fourier orthogonality in the clock variable. Its real Fourier coefficients are
    c_B(d)=(1/B)sum_(i=0)^(B-1-d) K_*(x_(B+i+d)-x_(B+i)), 0<=d<B,
    c_B(0)=C, c_B(-d)=c_B(d).
Parseval yields
    L_B=C^2+2 sum_(d=1)^(B-1) c_B(d)^2.                      (QN-PURITY)
Every quantity here is rational on the literal BBP source. In particular the purity is nonnegative despite signed individual pair contributions. The selected primitive Green energy satisfies
    E_*(mu_B)=P_B(0)/B <= sqrt((2B-1)L_B)/B                (QN-INVERSE)
by Cauchy-Schwarz on the 2B-1 coefficients. This is an all-spatial-modes bound. At dyadic B, the following are EQUIVALENT:
    (i) pi is normal in base16;
    (ii) P_B(theta)dtheta -> C Haar weakly;
    (iii) L_B=o(B);
    (iv) sup_theta ||B^-1 sum_i v_i exp(2 pi i i theta)|| ->0;
    (v) int_(||theta||<=1/B) P_B(theta)dtheta ->0.
Thus a sublinear upper bound on a single positive temporal purity suffices. A bound O(B^(1-delta)) for any delta>0 is sufficient; O(1) is not required.

Proof (forward). On raw late shells d(x_n,y_n)<=15 T_n=O(B^-2) for the completed orbit y_n. K_* is periodic Lipschitz with constant <=1+1/b. For each fixed d>=1 the completed lag coefficient is, up to O(d/B) endpoints, the average of K_*((b^d-1)y_n). Under normality it converges to its Haar mean zero. The raw correction is O(B^-2). Thus every nonzero fixed Fourier coefficient of P_B tends to zero, giving (ii) by Fourier uniqueness and compactness. In fact (ii) implies (iv). Set f_B(theta)=B^-1 sum v_i exp(2 pi i i theta). Then ||f_B||<=sqrt C and ||f'_B||<=pi sqrt C B. If ||f_B(theta_B)||>=a>0, within angular radius a/(2 pi sqrt C B) its norm is >=a/2. Therefore P_B assigns that shrinking arc mass >=a^3/(4 pi sqrt C). A subsequence of centers converges, contradicting the nonatomic limiting Haar law by weak convergence. The same calculation at theta=0 gives the explicit inequality
    E_*(mu_B) <= (4 pi sqrt C int_(||theta||<=1/B) P_B(theta)dtheta)^(2/3).
Indeed a=||f_B(0)||<=sqrt C, so the smaller arc lies inside 1/B. Under (iv), L_B/B<=C sup ||f_B||^2->0 and (v) also follows. By QN-INVERSE or the local arc inequality, (iii) or (v) implies E_*(mu_B)->0.

For the reverse, the actual radix recurrence with g(n)=O(B^-2), and endpoint transport, gives ||(A_b-I)Psi(mu_B-m)||=O(B^-1) (CV-03/OP-07). The stationary ladder bound is
    sqrt(E(mu_B)) <= sqrt(E_*(mu_B)/(1-b^-2))+O(B^-1).
Hence E(mu_B)->0 at all dyadic shells. Their full dyadic prefix averages converge to Haar by geometric summation. For an intermediate prefix [0,N), dominated by at most twice the next dyadic prefix as a positive measure, every subsequential completed empirical limit is invariant under T_b (two endpoints) and absolutely continuous w.r.t. Haar. Its nonzero Fourier coefficients along b^j h are constant by invariance and tend to zero by Riemann-Lebesgue. Thus all prefixes converge to Haar. The factor 15 is removed as in SS-03: an invariant law whose multiplication-by-15 pushforward is Haar is absolutely continuous, since multiplication sends null sets to null sets, and invariant absolute continuity implies Haar. This proves normality, and hence (ii)-(v). No time-frequency randomization of the selected orbit.

A sharper interpretation: along any sequence with completed shell laws tending to a T_b-invariant mu, P_B dtheta converges to the unique positive clock measure S_mu with coefficients int K_*((b^d-1)x)dmu for d>=0. Existence follows from compactness and uniqueness from Fourier; this is the Herglotz measure of the stationary Green vector. Integrating |L^-1 sum_(j<L) exp(2 pi i j theta)|^2 against it and sending L->infinity by dominated convergence yields its atom at zero. By stationarity the same integral equals int ||L^-1 sum_(j<L) V(b^j x)||^2 dmu >= E_*(mu) by Jensen. Therefore
    S_mu({0}) >= E_*(mu)=(1-b^-2) E(mu).
A surviving nonnormal spatial bias must sustain a positive temporal DC atom in some shell limit. If the limiting law is Haar, every nonzero lag coefficient vanishes and S_mu=C Haar. Conversely a zero DC atom for every shell limit implies normality. This does NOT assert that all other spectral atoms measure nonnormality independently, or that physical white noise is quantum vacuum. Classical spectral context: W. Merry, Sixty Lectures of Dynamical Systems, Theorem 22.8 (https://www2.math.ethz.ch/will-merry/files/Merry%20-%20Sixty%20Lectures%20of%20Dynamical%20Systems%20%282020%29.pdf). The positive finite measure derivation above needs no spectral theorem as a black box.

## QN-07 — Exact Haar chronological noise calibration, with the primitive arithmetic depth

Use the completed comparison orbit b^i X with X distributed by circle Haar. This is explicitly a REFERENCE over origins, not a prior on pi or the selected primary numerator. Sample B consecutive clocks. Write q_d=b^d-1. The signed lag feature is K_*(b^i q_d X). Its Fourier support consists of integers having exact b-divisibility depth i, because gcd(q_d,b)=1 and b does not divide any primitive harmonic. Thus different earlier clocks i,j have EXACT orthogonality under Haar, regardless of the two positive lag lengths. At the same earlier clock,
    int K_*(b^i q_d x) K_*(b^i q_e x) dx
       = C2 gcd(q_d,q_e)^4/(q_d^2 q_e^2),
    C2=int K_*^2=(1-b^-4)/180=4369/786432.
Indeed solve h q_d=-l q_e using their gcd and sum the common primitive Fourier weights; both reduced q's are units mod b. The gcd identity gcd(b^d-1,b^e-1)=b^gcd(d,e)-1 follows by the Euclidean algorithm. C2 follows by the absolutely convergent sum over nonzero h not divisible by b, or integrating the piecewise-linear K_*. In particular the same-lag features have squared norm C2 and are orthogonal across earlier clocks. No assertion of independence of overlapping digit windows.

The following exact noise benchmarks now follow:
    E_Haar E_*(mu_B)=C/B,
    E_Haar L_B=C^2+C2(1-1/B).
Proof: off-diagonal point kernel means vanish, and E_Haar c_B(d)^2=C2(B-d)/B^2 for every d>=1. Sum. The total temporal mass is C, the absolute purity floor C^2, and the limiting reference purity is C^2+C2=6511/196608 (about 0.033117). This differs from the optimal grid vacuum floor QN-FLOOR and from the unfiltered Haar energy. For the fixed-point lock x_n=0, all v_i equal, so E_*=C and
    L_B=C^2(2 B^2+1)/(3 B).
It has linear purity growth rather than bounded expected purity. Thus selected L_B=o(B) allows a great deal more than exact white-noise behavior. Reference Markov estimates give probability of purity >B^alpha at most (C^2+C2)/B^alpha for alpha>0, but do not certify the literal seed. Even conditioning on any fixed initial base-b prefix ending before the shell preserves the reference law of the shifted origin. Any such prefix still permits both normal and nonnormal continuations; a local probability is not a source selection.

For the reference energy itself we also obtain a sharp variance asymptotic. The ordered off-diagonal part of E_*(mu_B) is 2/B^2 sum_(i<j) K_*(b^i q_(j-i) X). The above orthogonality gives
    Var_Haar(E_*(mu_B)) = 2 C2/B^2+O_b(B^-3).
For details, at fixed i the diagonal in d,e contributes B-i-1. The entire offdiagonal double sum is bounded independently of i,B: for e=d+s, gcd(d,e)<=min(d,s), so gcd(q_d,q_e)^4/(q_d^2 q_e^2) <= const_b b^(4 min(d,s)-4d-2s) <= const_b b^(-2 max(d,s)); sum over positive d,s. Sum i and multiply by 4 C2/B^4. The standard deviation is order 1/B, not the order 1/B^2 optimal atomic floor. The "noise" here is a precisely declared arithmetic Haar-origin reference and includes deterministic overlapping chronology.

There is a direct analytic-Abel extension. For q=1-1/B define
    P_q(theta)=(1-q^2)||sum_(n>=0) q^n V(x_n) exp(2 pi i n theta)||^2.
It integrates to C and its d-th coefficient is (1-q^2)q^d sum_(n>=0)q^(2n)K_*(x_(n+d)-x_n). On the selected raw tape P_q(0)=(2B-1) E_*(nu_B) exactly (SS-02). On the completed Haar reference the earlier-clock orthogonality gives
    E_Haar int P_q^2=C^2+2 C2 q^2/(1+q^2),
    E_Haar E_*(nu_B)=C/(2B-1).
This follows by summing the variances of the lag coefficients: C2 q^(2d)(1-q^2)/(1+q^2). All exchanges are justified by geometric convergence. The actual selected Abel purity o(B) on dyadic B is likewise equivalent to normality. For a proof, under normality fixed lag coefficients tend to zero by Abel summation on the completed orbit and summable raw tail, so P_q dtheta->C Haar. The normalized vector (1-q)sum q^n V(x_n)e(n theta) has derivative bounded by 2 pi sqrt C B and norm <=sqrt C. Since P_q=(2B-1) times its squared norm, the same moving-center arc argument proves the uniform normalized amplitude tends to zero, hence purity o(B). Conversely Cauchy-Schwarz on a radius O(1/B) arc together with the derivative bound shows the normalized amplitude at zero vanishes if purity=o(B); SS-03/04 then give normality. This is the positive Hermitian temporal spectrum of the #770 analytic observer, not its bilinear analytic continuation.

## QN-08 — Actual arithmetic transport, and the remaining selected bound

This is an arithmetic route, not proof that pi is typical. Define P_B,L_B using the genuine raw rational shell. Replacing every phase x_i by y_i with mean circular error delta gives |c_B(d)-c'_B(d)|<=2(1+1/b)delta for all d; each coefficient modulus <=C. Consequently
    |L_B-L'_B|/B <= 8 C(1+1/b) delta.
This transports the selected criterion through the actual CRT source with no high-frequency approximation requirement. The raw-to-completed late-shell error is uniformly O(B^-2), hence purity difference itself O(B^-1). For the literal no-global-floor terminal word v_B of #765 VT-05, N=2B+1, its suffixes track {R_(B+i+1)} in mean O(log B/B) (including the small CRT lift). The ordinary shell differs by one clock replacement. Thus the normalized purity of this exact integer word differs from the actual shell value by O(log B/B). All coefficients can be formed as rational pair kernels on p_i={b^i v_B/b^B}; p_(i+d)-p_i=(b^d-1)p_i modulo one EXACTLY. There is no evaluation of pi, global CRT lift floor, or remote innovation tape in this version of the selected target. The modulus is b^B and v_B retains the actual original primary contributions and recent binary suffix from VT-05. Finite implementation below tests the direct terminal floor word on a slightly longer prefix and inherits the no-floor proof, rather than falsely reporting a new all-primary replay.

In addition, the small- and large-lag parts can be disposed of unconditionally. |c_B(d)|<=C(1-d/B). Hence for any eps in (0,1/2), d<eps B contributes O(C^2 eps B) to the square sum and d>(1-eps)B contributes O(C^2 eps^3 B). It suffices to control only the middle lag band, for every fixed eps:
    B^-1 sum_(eps B<=d<=(1-eps)B) |B^-1 sum_(n=B)^(2B-1-d)
                      K_*({R_(n+d)-R_n})|^2 ->0.              (QN-SELECT)
This is a fourth-order selected power problem. Equivalently prove the weaker-looking local low-clock-frequency mass criterion QN-06(v) directly. Neither is known on the authentic zero seed. The exact source identity inside the lag is
    R_(n+d)-R_n=(b^d-1)R_n+sum_(j=1)^d b^(d-j)g(n+j).
The large unwrapped correction is NOT discarded at growing d: use the completed tail or the literal terminal word as above to transport with a paid error. For fixed d the correction is O_d(B^-2). Do not substitute the Haar earlier-clock orthogonality for a selected sum over n. This is exactly the outstanding obstruction. Under a changed seed yielding a completed fixed point the same forcing/analytic horizon holds but the selected purity grows linearly. So a proof must retain the distinguished zero seed or an equivalent authentic selection argument.

If QN-SELECT is paid, QN-INVERSE and CV-03's stationary-ladder bound give normality on dyadic shells, positive prefix domination gives every scale, #770 SS-03/04 gives the selected analytic scalar estimate, #768 CV-04 gives D_B(v_B)->0 and the #764 sieve gives M_B(eps)=omega(B^(1/4)) on every longer-than-critical delay bank. For quantitative work, QN-INVERSE converts L_B=O(B^(1-delta)) to E_*(mu_B)=O(B^-delta/2), with the paid raw-to-completion error. This is a concrete sufficient rate with slack relative to the reference. It is not a claim of a new arithmetic rate for pi.

## QN-09 — Validation, provenance, and distinct work packages

Run python probe.py. Actual local execution on the isolated stdlib script: 12,854 grid histograms exhaustively minimized, 8,298 distinct signed histogram differences, 242 direct pair-kernel checks, 50,016 finite noisy-history equivalences, 4,095 hidden fiber elements with 12 valuation minima at depth 3, 81 independent exact piecewise-polynomial orthogonality integrals for b=2,4,16, 16 authentic tail/first-escape comparisons (n=16,64,256,1024; M=0,1,4,8), and seven literal zero-seeded shell/locked/terminal comparisons B=16,32,64,128,256,512,1024. All tested identities use exact integer/Fraction arithmetic. The raw rational source is reconstructed by common odd denominator and literal recurrence. Round phases down to the 2^48 grid; with delta_K=2(1+1/b)/2^48, E interval radius <=delta_K and purity interval radius <=4 C delta_K(B-1), because each coefficient modulus is <=C. The receipt's interval endpoints are outward-rounded integers in units 10^-12. Decimal displays (including lock and terminal statistics) are diagnostics. The changed integral-at-2 rational seed is chosen near minus the exact finite endpoint; its certified E_*>0.15 and L_B/B>0.01 on all seven tested shells. No pi digit oracle; no fit or extrapolation. The first attempted container invocation was rejected before execution because streaming mode was unavailable; reran as an ordinary isolated command and passed. No full repository checkout, root suite, provenance replay, Lean, third-party referee or independent agent run. No modification to historical source.

Classical background on the periodic L2 discrepancy normalization: A note on the periodic L2-discrepancy of Korobov's p-sets (https://link.springer.com/article/10.1007/s00013-020-01460-5). The grid optimum and clock calculations above have self-contained proofs; no priority claim. Ledger: QN-01/02 exact finite paper results; QN-03/04 exact model-specific resolution results; QN-05 proved from inherited positive tail; QN-06/07 exact analytic equivalence/reference deductions; QN-08 proved transports and conditional proof route. QN-SELECT, the selected #770 boundary, #768 discrepancy, #764 count, TARGET PS, R0/R1, pi normality and RH OPEN.

Fan-out (prepared assignments, NOT dispatched independent agents):
- SPECTRUM: attack QN-SELECT on the literal middle-lag band, or QN-06(v) at the DC aperture. Seek source-dependent cancellation in the actual signed c_B(d), then sum squares. Retain endpoints, actual seed, and both time variables; bound correlations rather than generic row means.
- PRIMARIA: work directly on the VT-05 v_B suffix pair (b^d-1)p_i. Use the exact ternary port and sign from #767, but keep the same complementary primary word for both time starts. Investigate whether a source-specific bound on the fourth-order mixed product eliminates a positive-density family of resonant lags. The frozen-prime clock identifier CV-05 rules out unrestricted independence. A complete-cycle average is not enough.
- ANALYTICA: relate the real radial holomorphic A of SS-05 to the Hermitian P_q, and seek a proved analytic integrability estimate below O(B). The fixed total temporal mass C is automatic and does not imply this. The Haar reference purity calculation suggests what to test, not what to assume.
- RESOLUTION: develop the declared observer metric with QN-GAP/QN-FLOOR and solenoid valuation quanta; distinguish geometric cutoff, sample mass, prior, and actual measurement. Seek sharper effective history bounds on other source maps; use identity and locked controls to reject a universal proportionality law.
- CRUCIBLE: independently audit the grid variance normalization, valuation orientation, earliest escape and strict threshold, temporal weak-to-uniform argument, reference same-earlier-clock gcd integral, and terminal transport. Run independent held-out non-dyadic shells, different seeds and varying b, preserve receipts. Do not promote finite observations to asymptotic theorems.
