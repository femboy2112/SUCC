# PRINCIPIA RECURRENTIAE CAUSALIS
## Native distant-interference flow, CRT forcing and the aperture-weighted differential law

Research child of IMMUNITATIS #1077 at f8c374aaa91b5d4605429e61c57f617501700fad. Original LC/QC/NC/VI/EX source chain intact; read-only sibling IC #1073, PC #1076, ER #1053, CP #1056, RE #1072. The target is actual BBP normality via the literal-source recurrence gate, not a model of physical thermodynamics or a theorem about arbitrary observer-controlled paths.

**Hole contract.** The previous work established sparse comparison hot apertures, actual delayed novelty exhaustion, and an equivalence between the remaining repeat-hit gate and base-16 normality (IM-01–06). We want to understand the differential equation implicit in the required beta-weighted far-pair estimate. The strongest faithful result is a **causal, hybrid energy balance**: a data-derived signed forcing competes with local relaxation, sample dilution, aperture contraction and explicit chart-jump work. We derive the exact one-step balance, settle its finite-count and short-memory terms, prove all-clock comparison-forcing cancellation on the authentic local shared-support lattice, localize the remaining selected forcing to one still-unresolved CRT packet without dropping the complementary history, and identify a quantitative sufficient native far-interference bound. The last selected forcing is OPEN. The differential equation is an identity, not a closed autonomous equation or evidence of normality.

### RC-01 — A forward-time energy identity for the actual structural memory

Freeze an integer shell [X,2X), N=X, fixed primitive nonzero integer h (16 does not divide h), M, resolution Q=16^L and threshold v as in IM. Use U_n, H_n, k_n, theta_n, m_n (unwrapped cofactor winding) from actual NC and QC/Talisman. Target a_n=floor(Q {h U_n}) is exactly floor(Q h (k_n+theta_n)/H_n) mod Q; no completed future-phase input. W_n is the already settled memory of IM-05, optionally a fixed past finite feature with K states. Every W_n is chosen from strictly previous observation data; current target not in the mark. All fixed-scale marks and target cells are kept. Do not confuse Q phase cells with the literal Q rail.

At each chronological arrival let m be the number of **previous** observations with this mark, c(a) their target counts, p=c/m when m>0, and p=u_Q (uniform vector) when m=0. Let d=p-u_Q and y=e_(a_n)-u_Q. Define the unnormalized collision energy after t observed starts

    A_t = Q sum_w m_w ||p_w-u_Q||²,
    D_t = A_t/t  (t>0), A_0=0.

At the shell endpoint D_N is exactly IM-10/PC-05's total conditional spectral debt (not individually the signed far term). In particular A_t>=0 and 0<=D_t<=Q-1. At the next observation its local empirical row moves by

    p' = p + (e_(a_n)-p)/(m+1).

This is the exact arrival susceptibility on the *empirical predictive* row, not a softmax tilt or a new measurement of the analytic carrier. The old row proportions and appended unit label are both retained. The immediate energy balance is

    A_(t+1)-A_t = 2 Q <d,y> - Q||d||² + Q/(m+1)||e_(a_n)-p||².    (RC-1)

Proof: expand (m+1)||d+(y-d)/(m+1)||²-m||d||². When m=0 the formula still holds by p=u; arrival creates Q-1 units of debt before any data have been learned. Define signed interference I_n=2Q d(a_n), nonnegative local relaxation P_rel,n=Q||d||², count term J_n=Q||e_(a_n)-p||²/(m+1)>=0. Then exact A increment I_n-P_rel,n+J_n. P_rel,n is specific to the currently visited old mark, **not** D_t; replacing it by global D without an additional mark-sampling theorem is invalid. I_n is signed, no absolute values or independent phase assumptions. J_n<=2Q/(m+1) by simplex geometry. Because each mark's m cycles through 0,...,m_w-1 once, sum J_n<=2Q J H_N (J occupied marks, H_N=sum_(k<=N)1/k, here harmonic number not conductor).

Now choose integer R>=1 and split previous centered row into d_far+d_near, using denominator **m** in both, so

    d_far(a) = (1/m) sum_(i<n, n-i>R, W_i=W_n)(1[a_i=a]-1/Q);
    d_near=d-d_far

with both zero at m=0. Both have total mass zero, l1<=2, and far count is not separately renormalized. I_n=I_n^far+I_n^near. Since at most R strictly earlier clocks in the near window, |I_n^near|<=2QR/max(1,m) (zero at m=0). Therefore sum |I_n^near|<=2QR J H_N. This is an actual deterministic bound on the **online** predictor debt, not the symmetric final-count weights of IM-10; both compute the same total A_N via different summations, and each must retain its own normalization. This pays the temporal near scale without assuming independent birth information. For M~(log_16 X)^(2/3), L=M+O(1) or M+O(log M), J<=K(|B_v|+1)=X^o(1) by IM-08, K=X^o(1), R=floor(sqrt X), both count/near bills divided by X vanish, even before multiplying by beta<=1. The exact negative relaxation term is preserved; it may compensate some positive selected distant injection.

### RC-02 — The differential equation: dilution + aperture contraction + relaxation + forcing

For this fixed chart, define A(s) affine between successive integer prefix masses A_t, t>=1; on s in (t,t+1), A'(s)=I_n-P_rel,n+J_n for the next observed clock n (discrete source, a legitimate interpolation, not analytic-time dynamics). Let tau=log s, D(tau)=A(s)/s. Then almost everywhere exactly

    dD/dtau = -D + I(tau) - P_rel(tau) + J(tau).                  (RC-2)

The -D term is the dilution of accumulated collisions by a growing observation volume. This is the differential equation hiding in the PC/IM collision ledger. The local interference is a predictable old row paired with the new observation, rather than an autonomous function of D.

For a positive locally absolutely continuous aperture multiplier beta(tau), define Y=beta D and kappa=-d log(beta)/d tau. Then

    dY/dtau = -(1+kappa)Y + beta (I-P_rel+J).                    (RC-3)

This is the aperture-weighted energy equation. Its integrating factor, or exact balance between two times with fixed chart, yields

    Y(tau1) = e^(-(tau1-tau0)) (beta1/beta0) Y(tau0)
              + beta1 integral_(tau0)^(tau1) e^(-(tau1-u)) (I-P_rel+J)(u) du.

Proof multiply RC-2 by exp(tau), integrate, then multiply by beta1; do not approximate source arrivals by independent noise. At discrete clocks with n>0 previous starts, a possibly changed scalar aperture obeys the exact product law on the same chart:

    Y_(n+1) = (beta_(n+1)/beta_n) n/(n+1) Y_n
             + beta_(n+1)/(n+1) (I_n-P_rel,n+J_n).              (RC-4)

If beta hits zero, use unscaled A and the product, not division by beta. Actual within-shell beta=|B_v|/Q is constant (possibly zero); do NOT assert it has a smooth instantaneous derivative. Across resolutions the energy and marks themselves change; RC-06 bills this separately. The smooth law is exact for an explicitly chosen smooth weighting of a fixed-chart flow or between jumps. Prefix log s is distinct from log X labeling successive restarted shells; no continuity of restarted shell energies assumed.

**Scaling intuition.** From EX-04/IM-04, a=Theta(1/M) for the fleet, beta_X<=min(1,4 exp(-v/(16a))). At fixed v and M=max(2,floor((log_16 X)^(2/3))), for a suitable fixed c_v>0 we may choose a smooth upper envelope b(tau)=4 exp(-c_v tau^(2/3)) at tau=log X large (constants absorb floor and base). This is an upper comparison envelope, not the real stepwise aperture and not an asserted asymptotic equality. Its contraction rate kappa=(2c_v/3) tau^(-1/3); accumulated contraction diverges even though the instantaneous rate decreases. If D_X=O(exp(lambda (log X)^(2/3))) with lambda<c_v, then beta_X D_X->0. At equality, prefactors matter; if lambda>c_v, the sufficient envelope does not settle actual beta. At a moving v~M^-1/2 the envelope is of type exp(-c tau^(1/3)); sufficient debt polynomial in M is then safely below pressure. These are sufficient growth laws, NOT bounds proved for the selected source. Far_R is signed so a logarithmic equation for Far_R itself is not valid; the nonnegative total D is the correct energy. On the IM schedule weighted D and weighted Far differ by vanishing diagonal/near terms. No "critical exponent" for pi proved.

### RC-03 — All-clock Talisman comparison forcing cancels, including nonbirth clocks

Retrieve original QC-01's literal P_n,Q_n, signed null, envelope denominators E_P,E_Q with g_n=gcd=lcm(3,2n-1), reduced shared divisor G_n^loc=gcd(den P,den Q)=g_n or g_n/3 (n=8 mod9). We use the **smaller actual reduced lattice** G=G_n^loc for n>=2, G>= (2n-1)/3, G|H_n. This G symbol is local gcd, not analytic completed G_n of QC. For fixed previous *actual* history, compare adding u/G to both instantaneous forces (u=0,...,G-1). Both original denominator supports are preserved (may reduce), null unchanged, theta unchanged because H_n u/G is integral; new unwrapped cofactor m_n shifts by H_n u/G, k by its reduction modulo H_n. All old prime and complementary carries remain. The recovered canonical null injection gamma_n is already in the literal tiny interval [0,1/g_n); only shift u=0 stays there. Thus this is an envelope comparison family, NOT hypothetical random source transitions. IC-03 established the algebra even on plateaux; using reduced G tightens support.

Because W_n, all prior counts and d_far are determined before seeing a_n, the **same** predictor applies over every comparison offset at the one current clock (no future targets included in the weights). The phase is x_n+h u/G mod1, x_n={h U_n} the actual origin, giving a translated uniform r-grid r=G/gcd(G,|h|) with exact multiplicities. For bin a=[a/Q,(a+1)/Q), the number of grid points is

    C_r(a;x) = ceil(r((a+1)/Q-x))-ceil(r(a/Q-x)),
    |C_r(a;x)/r - 1/Q| <=1/r.

This holds even at boundaries and when r<Q; the difference of integer ceilings counts all periodic representatives once. Since d_far has zero sum and l1<=2, the exact finite comparison mean

    mu_G = sum_a d_far(a) C_r(a;x_n)/r,
    |mu_G| <= 2/r.

Therefore actual I_n^far splits into 2Q mu_G + 2Q(d_far(a_n)-mu_G). The first is bona fide deterministic comparison drift, uniformly O_h(Q/X) on [X,2X); the second is the **selected** forcing not controlled by comparison typicality. The average 2Q mu_G term ->0 because Q=X^o(1), not just at prime births. This source-native all-clock lemma is why there is no missing nonbirth contribution in RC-05. It is not CP-15's normalized sparse-event correlation; here current raw quotient and complete past conditional counts are the tested observables.

### RC-04 — Complementary CRT packet localization and exact selected residual

Factor the actual reduced G into whole prime powers in ascending prime order. Let A_local=R_* be the shortest initial product of these whole factors with R_*²>=G; C_local=G/R_*, gcd=1 (if G=1, both 1). This is a deterministic public choice from G, not chosen from a selected response. In the CRT fibre freeze offset u mod C_local to its selected value zero, vary u=C_local j, 0<=j<R_*. Residues mod R_* are traversed once because C_local invertible. Actual common offset j/R_*; the old n-1 history and current predictor unchanged. If desired expose individual primary coordinates one by one, keeping each quotient and remainder; the endpoint split is enough for the net cancellation proved here.

To relate it to authentic historical cofactor, extend primes of R_* to their **full** power in H_n, write H_n=A C with gcd(A,C)=1, R_*|A, C a complementary product. The selected decomposition is

    r_A = k_n C^(-1) mod A,
    r_C = k_n A^(-1) mod C,
    k_n/H_n = r_A/A + r_C/C - w,
    w in Z.

(For modulus 1 use the unique zero residue.) Keep w, theta_n/H_n, original full winding, and exact local null forces. Under j/R_*, r_A transforms to (r_A+A j/R_*) mod A, r_C and theta_n remain identical, and full m_n grows by H_n j/R_*; any primary and cofactor winding is not discarded. Thus this is the literal complementary CRT history held fixed, not a claim that primary coordinates themselves are random.

Let mu_* be mean of the same d_far readout on the retained R_* grid conditional on the frozen complementary offset, effective r_*=R_*/gcd(R_*,|h|). Then

    |mu_*|<=2/r_*,
    |mu_* - mu_G|<=2/r_*+2/r <= O_h(1/sqrt X),
    I_n^far = 2Q mu_G + 2Q(mu_* - mu_G) + S_n,
    S_n=2Q(d_far(a_n)-mu_*).                                (RC-5)

The second term is the **net signed contribution of revealing the complementary coordinates** and is bounded without any independence of the selected phase or earlier history. No bound on individual intermediate revelation variations is claimed; they telescope exactly to mu_*−mu_G. Consequently for all deterministic shells the average early complementary term tends to zero even without beta, since Q=X^o(1). For some G (e.g. one prime power) the chosen retained block is all of G and the early term is zero; do not claim we always reduce to a single prime. Taking a whole-factor packet instead of a largest-prime-only cutoff avoids an unpaid smooth-number exceptional-set estimate. Further sharp supports or prime-specific estimates could split R_* on a proven regular subfamily, but cannot throw away the other clocks.

This is native **comparison/early-CRT cancellation** at every actual clock. S_n is the residual value at the unique source-selected offset, referenced to the retained-primary comparison mean. It can be positive or negative. To see why actual selected correlation need not follow, the ER-10 protected primary and its complement can each oscillate while their product stays locked by the microscopic anchor; CP-15 weak fixed-lag normalized-event cancellation does not touch the selected growing conditional quotient. Exact CRT of a cofactor phase likewise cannot be applied to a rounded bin character without an extra term: for ξ_n={Q h U_n},

    e(ell a_n/Q) = e(ell h U_n) e(-ell ξ_n/Q).

The fractional bin carry ξ_n is retained via the exact half-open cell floor; replacing the second factor by 1 for growing ell would erase cancellation. At u=0, the anchor and cofactor remain the true IC-01 selected transducer, not uniformized. We neither impose a new source law nor infer independence from prime denominators.

### RC-05 — Selected net-force theorem and its exact relation to normality

Combine RC-1, RC-5 for every clock. Let L_N=sum P_rel,n>=0 (relaxation), J_N=sum J_n, Near=sum I_n^near, C_N=sum 2Q mu_G and B_N=sum 2Q(mu_*−mu_G), S_N=sum S_n. Then

    A_N + L_N = S_N + J_N + Near + C_N + B_N.                 (RC-6)

Every term is on the literal chart; S_N uses actual selected target minus its retained-grid average. With the IM schedule, proved bounds are

    |J_N| <= 2Q J H_N,
    |Near| <= 2Q R J H_N,
    |C_N|/N <= O_h(Q/X),
    |B_N|/N <= O_h(Q/sqrt X).

Hence dividing by N=X, with Q,J=X^o(1), R=floor(sqrt X), gives the exact asymptotic signed flow gate

    beta_X D_N = (beta_X/N)(S_N - L_N) + o(1).               (RC-7)

All error bounds vanish unweighted as well. For every fixed v,h, the following are equivalent: weighted total conditional debt ->0, weighted final signed Far_R ->0 (by IM-10 near/diagonal bounds), and (beta_X/N)(S_N−L_N)->0. These are sufficient for vanishing repeat occupancy and, for all fixed thresholds and primitive h as X→∞, base-16 normality (IM-09/11). They are NOT known necessary for normality; IM's repeat occupancy may vanish while unrelated conditional spectral debt remains. More strongly an upper bound limsup (beta_X/N) S_N <=0 suffices (use nonnegative L_N); it is not necessary since injection can be balanced by relaxation. We have paid *every other* term of this causal balance. The remaining source-specific job is controlling the last selected CRT power input minus actual local relaxation, not proving S_N independently zero.

A sharper working target is a one-sided domination on every full integer shell:

    sum S_n <= sum P_rel,n + o(N/beta_X)

on shells where beta_X>0 (when beta_X=0 weighted gate trivial). S_n and P_rel,n contain actual cofactor quotient, true settled mark, all frozen complementary primary and anchor carries. This is a quantitative test of whether selected recurrence generates net energy faster than the aperture absorbs it. In continuous language RC-3 is now the flow

    Ydot = -(1+kappa)Y - beta P_rel + beta S + beta (Near+comparison+early+J)

where per-step S as in RC-5 and remaining terms integrated with their exact bounds; do not drop relaxation, negative interference, finite counts or any chart work. A proof of the selected inequality would be a new arithmetic theorem; it is not derived from the identity. At finite X beta can be substantial and the subpolynomial state cost huge; receipts are calibrations, not asymptotic tests.

### RC-06 — Refinement is work: the differential system is hybrid

A real observer changes resolution in steps and learns a new dictionary; treating the smooth multiplier beta as its entire state change would omit energy. On the SAME finite set of clocks and fixed old mark W, suppose Q'=b_0 Q, each old bin split into b_0 exact half-open children. Let conditional probabilities p'_w(a,k), p_w(a)=sum_k p'_w(a,k). Direct orthogonal decomposition yields

    D(Q',W)-D(Q,W)
      = Q' E_w sum_(a,k) (p'_w(a,k)-p_w(a)/b_0)^2 >=0.     (RC-8)

Raw labels obey a=floor(a'/b_0) exactly, including negative h via frac, never repack labels by an arbitrary permutation. This norm is the newly resolved conditional spectrum; no information created or destroyed in the source.

If the new settled memory mark W' is not a refinement of W, use joint mark Z=(W,W'). For given Q', ordinary conditional expectation projection yields

    D(Q',Z)-D(Q',W) = Q' E ||p_Z-p_W||² >=0,
    D(Q',Z)-D(Q',W') = Q' E ||p_Z-p_W'||² >=0.

Proof expand square, condition on the coarser mark; cross term vanishes since E[p_Z|W]=p_W. Thus exact signed chart work

    D_new - D_old = G_refine + G_add - G_remove,            (RC-9)
    Y_new-Y_old = (beta_new-beta_old) D_old
                  + beta_new (G_refine+G_add-G_remove).

All three nonnegative component debts are retained separately. This is a jump condition for the hybrid system; it need not be negative. A rechart can inject energy even if scalar aperture shrinks, so RC-3 alone cannot be integrated across arbitrary phase grids/marks. For merging or non-nested grids use a common refinement; for sliding samples first apply exact reverse of RC-1 to removed observations under fixed marks, then add new observations; if marks change on surviving records recompute joint mark work. Different reset shells are separate balances, not automatically a single continuous dynamical trajectory. The finite probe compares two actual nested phase charts with genuinely different causal memory marks on identical clock data.

### RC-07 — Direct all-clock repeat pressure (a weaker, selected-equivalent gate)

RC-05 controls the *entire* conditional collision energy; recurrence could vanish although cold conditional harmonics survive. There is a second, more economical observable: for already settled hot memory L_n subset B_v, let H_n^rep=1[a_n in L_n] (notation distinct from historical conductor). Use the same retained-primary R_* comparison, current past fixed. Its exact conditional capture probability is

    pi_n = sum_(a in L_n) C_(r_*)(a;x_n)/r_*,
    |pi_n-|L_n|/Q| <= |L_n|/r_*,
    pi_n <= beta_X + |B_v|/r_*.

Here r_*>=sqrt(G)/|h|=Omega_h(sqrt X); define a deterministic cap pbar_X=min(1,beta_X+|B_v|/min_n r_*) for the shell. Thus pbar_X=O(exp(-c_v M))+O_h(Q/sqrt X), and eventually pbar_X decays exponentially in M. This is **all-clock uniform comparison anti-recurrence**, not merely on first-prime births. The predictor L_n may be any causal, settled subset of B_v, including the IM memory; the result is conditional on each full preceding comparison history, with no independence assumption about L_n. Canonical raw phase is used in comparisons; no analytic completed-phase law for altered forces asserted.

The literal recurrence rate s_X=(1/N)sum H_n^rep obeys exact mean balance

    s_X = (1/N)sum pi_n + (1/N)sum (H_n^rep-pi_n).

Comparison drift ->0. Therefore the last *selected indicator* excess ->0 for every fixed v,h iff actual recurrence occupancy ->0, and jointly equivalent to base-16 normality via IM-09. This is a weaker selected-equivalent gate than the sufficient all-harmonic RC-05 net force. On fixed records its log-prefix equation is simply sdot=-s+pi+epsilon with epsilon=H_n^rep-pi_n, exact piecewise interpolation of accumulated hits. In this scalar channel no unrelated cold-cell collision energy must be annihilated.

Now declare a comparison law: at each clock choose uniform j in Z/R_*Z conditional on old comparison history and freeze complementary local offset zero. Keep all literal P/Q forces plus those common labeled offsets; null and canonical anchor preserved, and strictly prior memory follows the actual comparison path. R_* is deterministic from the current literal support, and target dependent marks are not permitted. Every step uses its shifted r_* grid even after earlier choices. The actual literal source is all j=0, not sampled according to this law. For reward rho>=1 fixed before shell, comparison capital

    K_0=1,
    K_(t+1)=K_t rho^(H_n^rep) / [1+pi_n(rho-1)]

is a nonnegative comparison martingale by the conditional two-outcome expectation; pi_n is computed in the current comparison context. This uses prior-settled raw labels, so no block-fitting or future-window oracle. For the literal path, this capital is an exact deterministic observable, and

    log K_N(selected) = (sum H_n^rep) log rho - sum log[1+pi_n(rho-1)].

For nonempty bank and pbar_X<1 choose rho=1/pbar_X (otherwise use 1; empty bank has zero hits). Every denominator <=2, >=1. Asymptotically c M<=log rho<=log Q=O(M) since beta_X>=1/Q if nonempty. Therefore with all-zero choices actual source,

    s_X -> 0   iff   log^+ K_N(selected)/(N M) -> 0.          (RC-10)

Proof: upper bound log^+ K_N<=N s_X log rho, lower log K_N>=N s_X log rho-N log 2, and constants in log rho/M bounded above/below. Across empty-bank shells both are zero. For all fixed h,v this is equivalent to normality. Nonzero persistent recurrence would force exp(Omega(N M)) *comparison-model* predictive capital, strengthening EX-06's mesh-paced scale by observing the raw-phase recurrence rather than whole birth-block energy. The argument does not assert that the literal finite path has a selected law of randomness, that normality makes every possible betting strategy unprofitable, or that the comparison martingale cannot grow on this deterministic path. This is a second explicit lamp: prove subcritical selected all-clock repeat capital by authentic arithmetic (not martingale convergence on the reference measure).

### RC-08 — Falsification, sister seams and exact remaining lamp

Constant-lock control: on an abstract source with a_n=0, one constant past mark, uniform local comparison grid of size G, after first arrival p=delta_0, D_t=Q-1, local P=Q-1, I=2(Q-1), J=0. A grows Q-1 each future clock and log-time Ddot=0, precisely balanced by dilution and selected forcing despite negligible grid mean as G grows. For illustrative aperture beta=Q^-1/2 decreasing with grid resolution, beta D~sqrt Q grows. The grid comparison theorem and differential equation survive this hostile example; source cancellation does not follow. It is not a second literal BBP history. A zero actual far residual at finite apertures is also not a proof of the limit.

ER-03/04/10: matched primary/cofactor anchor compensation blocks independent phase marginal inference. RC-04 keeps that compensation through actual integer CRT/winding and cell fraction. CP-11/15: actual nonbirth counterexamples and sparse-event normalized cancellation; RC-03 covers *all-clock comparison*, not selected sparse-to-absolute inference. IC-01/03/04/08 supplies the authentic current birth/plateau chart, local comparison and conditional spectral interpretation; RC-1 is a chronological acquisition identity with frozen before-target marks, RC-5 new complement split on each actual reduced lattice. PC-03/05 and IM-06 supply collision/recurrence gate; the new online far predictor uses arrival-count rather than final-count denominator and controls the same end energy exactly through RC-6. RE-04 transports both chart and mark, and RC-06 quantifies revaluation work when the marks really change rather than merely relabel.

**Verdict:** disclosed exact log-time differential/arrival law, comparison cancellation on true reduced shared lattice, uniform early complementary CRT cancellation, full near/count retirement plus explicit hybrid work, all-clock conditional comparison repeat bound and selected capital equivalence. Dark: signed **selected** terminal-packet net force equation (RC-7). New falsifying lamp: for frozen causal mark classes and fixed threshold and harmonic, use actual remaining primary packet (not uniform comparison) to estimate average S_n−P_rel,n or the smaller all-clock repeat-capital gate on growing disjoint holdout shells. Track signs and all retained anchor and bin-floor factors, and compare against the already-calibrated locked control. No proof that the actual accumulated residual is subcritical, no base-16 normality/RH/Collatz proof, no physical law. The insight is the balance law and a narrower, explicitly source-constrained current, not a final theorem of cancellation.
