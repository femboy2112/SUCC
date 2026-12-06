# ACTIO — entropy-capacity amplification and the forbidden half-plane

Parent #702, exact e860b161744da810822ab0e791c71e50cea63044. Retain its PI-01/03/06 objects and BC-02 prime-birth construction, inherited SQ-07 fixed-return equivalence and SQ-08 tail. This improves PI-02/03's sufficient sublogarithmic count criterion to a subpolynomial one; it does not derive any new selected-source asymptotic count bound. Entropy/collision ingredients are classical and inherited SUCC themes (SQ-03, UD-01, CD-01–03); in particular CD-03 already gave a fixed-depth ordered-limit entropy certificate. New contribution: explicit simultaneous moving-mesh finite inequality, its power-law obstruction, and the positive-real singularity of the normalized energy series. No global priority claim.

## AC-05 — Action-by-action information deficit

For an ordered finite radix-word law P_m on b^m outcomes let W=(A_1,...,A_m), S_m=H(W), D_m=m log b-S_m. Then exactly

    D_m = sum_(j=1)^m [log b-H(A_j|A_<j)]
        = sum_(j=1)^m D_KL(P_(A_j)||u_b)
          + sum_(j=1)^m I(A_j;A_<j).

All terms in both decompositions are nonnegative. This distinguishes marginal action bias from predictive correlation across transfer events; neither alone detects all nonuniform word laws. A biased independent Bernoulli law has zero predictive mutual information and a positive marginal deficit; the stationary random-phase alternating binary sequence has fair one-symbol marginals and positive correlation deficit. A uniform independent action law has both zero. The sampled probability law in arithmetic is the uniform distribution of chronological starting indices in one deterministic source, not a physical noise process. Relative entropy is a concentration/prediction budget, not physical potential energy.

## AC-06 — Actual return source, deterministic moving scale

Fix d=16,p=4,a=0 as canonical, p=1 as calibration (proof works at any fixed d,p,a). Put b=16^p. For B->infinity sample the actual progression I_B={B<=n<2B: n=a mod p}, size N, and use

    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),
    U_0=0, U_n=16 U_(n-1)+r(n),
    D_n=U_(n+d)-U_n, V_n={D_n},
    R_n={(16^d-1)16^n pi/16}, R_(n+p)=b R_n mod 1.

The inherited SQ-08 signed positive tail H_n gives R_n={D_n-H_n}, 0<H_n<=delta_B=16d/[(8B+1)(8B+2)(8B+3)]. In particular circular pair distances change by <=delta_B (the tail differences lie in [-delta_B,delta_B]).

Keep BC-02's actual prime-birth block partition, lengths L_j, Lmax=max L_j and H=H_B=largest power of 2 <= N/Lmax. By BC-02 H->infinity and H<=N. Define C_cross as the number of ordered pairs in distinct blocks at strict circular raw distance <1/H. Let A_B=H C_cross/N^2 as in PI-03. The within-block pairs are at most sum L_j^2<=N Lmax, so for the all-pair count C_all,

    H C_all/N^2 <= 1+A_B.                                 (AC-6)

This holds with all diagonal pairs included. The scale H depends on the forcing genealogy and the clock, not fitted phase data.

## AC-07 — Finite collision-to-predictive capacity

Let m=ceil(log_b(2H)) so 2H<=b^m<2bH. Let P_m be the actual empirical law of the first m base-b digits of R_n (half-open cylinders), n uniform in I_B. All needed future digits belong to the actual orbit; never wrap a finite file. For sufficiently large B, H delta_B<1/2. If two R_n belong to the same m-cell, their separation is <b^-m<=1/(2H), and their raw return pair is strictly within 1/H. Hence

    sum_w P_m(w)^2 <= C_all/N^2 <= (1+A_B)/H.

The elementary entropy inequality H(P_m)>=-log sum P_m^2 follows from Jensen applied to log p(W). Thus the block deficit satisfies

    0<=D_m<=log[(b^m/H)(1+A_B)] <= log[2b(1+A_B)].         (AC-7)

For the smoother instrument of PI-02, E_B(H)=H/N^2 sum g_H(V_i-V_j), if H delta_B<=1/4 then a same-cell pair has g_H>=1/4. The parallel inequality is D_m<=log[8b E_B(H)]. The sharper b^m/H constants may be used if computed.

For any fixed k<=m put q=floor(m/k), r=m-qk. Let P_k be the initial k-word law at the same starts. Partition W into q disjoint k-words and r remaining digits. The j-th k-word law, j=0,...,q-1, is the law of the initial k-word over I_B shifted by jk positions (physical index +jkp). It differs in total variation by at most jk/N, since only endpoints change. For m/N<=1/2, set

    e_(B,k)=h_2(m/N)+(m/N) k log b

with h_2 the binary entropy in nats. Coupling the two finite laws with mismatch probability <=jk/N and conditioning on that mismatch gives |H(P_k^shift)-H(P_k)|<=e_(B,k): entropy of the mismatch indicator <=h_2(m/N), and uncertainty on the mismatch <=log b^k. Subadditivity of entropy yields

    S_m <= q[S_k+e_(B,k)] + r log b,
    D_m >= q[D_k-e_(B,k)].

Combined with AC-7 this proves the simultaneous finite moving-resolution bound

    D_k <= log[2b(1+A_B)]/floor(m/k) + e_(B,k).             (AC-8)

The same holds with log[8b E_B(H)] for the smooth instrument. Inherited UD-01 provides a related conditional observer statement with a charged joint header; AC-8 requires no extra context because the marginal target is the actual completed return words. A conditional prediction extension must pay the entire anticipatory header; the arithmetic source is not independent of an observer's time index.

Since H<=N and H->infinity, m=O(log N), m->infinity, e_(B,k)->0, and floor(m/k)/log H ->1/(k log b). Therefore the following WEAKER sufficient target supersedes the sufficient little-o-log target PI (not the exact fixed signed gate):

    log(1+A_B)/log H_B ->0, for ALL B->infinity.           (TARGET AC)

Equivalently, for every epsilon>0, eventually 1+A_B <= H_B^epsilon. This is A_B=H_B^{o(1)} in the harmless 1+A_B convention. It includes PI's sublog bound, and is much less restrictive as a growth hypothesis. Under TARGET AC, AC-8 forces D_k->0 for each fixed k, Pinsker gives the uniform word law, hence Haar convergence of R_n. Inherited SQ-07/UD-08 yields base-16 normality of pi and G_B=o(1). The same reasoning works with log E_B(H_B)=o(log H_B). Neither sufficient condition is claimed necessary; PI-07's sparse-edit normal countermodel has A_B at least order sqrt(H_B log_b H_B) along a subsequence, violating even TARGET AC. Changing the seed is not an admissible selected-source counterexample.

## AC-08 — Power-law price of a persistent fixed spectral defect

For every h!=0 and k with b^k>|h|, quantize R_n to its left k-cell endpoint. The Fourier phase approximation error is at most 2*pi*|h|/b^k. The uniform discrete k-cell law has zero h-mode; by Pinsker,

    |W_R(h)| <= 2*pi*|h|/b^k + sqrt(2 D_k).                (AC-9)

Suppose along an infinite shell subsequence |W_R(h)|>=epsilon>0 for one fixed h. Choose a fixed k with b^k>=4*pi*|h|/epsilon. Then D_k>=epsilon^2/8. Rearranging AC-8 gives the actual lower bound

    1+A_B >= (2b)^(-1) exp(q[D_k-e_(B,k)]),

and hence, along that subsequence,

    liminf log(1+A_B)/log H_B >= epsilon^2/(8 k log b)>0.  (AC-10)

The exponent depends on the fixed witness, is not uniform over h or epsilon, and is a necessary cost for a persistent bias, not a universal positive lower bound. It is stronger asymptotically than PI-03's logarithmic cost. Directly, any witness D_k>=eta>0 costs exponent at least eta/(k log b). The same derivation with the smooth energy applies using the adjusted constant. A single fixed block or mode witness suffices to force power-law concentration. No independence of repeated word blocks has been assumed.

## AC-09 — Actual positive-real singularity for an invariant cluster law

For a b-invariant probability law mu on the circle, let p_m(w) be its m-cylinder probabilities, Q_0=1 and

    Q_m=b^m sum_w p_m(w)^2,  1<=Q_m<=b^m,
    Z_mu(s)=sum_(m>=0) Q_m b^(-m s).

Define sigma_mu=limsup_(m->infty) log Q_m/(m log b), between 0 and 1. The root test gives absolute convergence for Re s>sigma_mu. Equivalently sigma_mu=1-liminf H_2(P_m)/(m log b), where H_2=-log sum p_m^2. This is a collision-entropy dimension deficit, not an assertion about pointwise or Hausdorff dimension.

For Haar, Q_m=1 and Z_mu(s)=1/(1-b^(-s)); sigma_mu=0. If mu is not Haar there is a fixed k with D_k(mu)>0 (radix cylinders determine the law). Stationarity and subadditivity give D_m>=floor(m/k)D_k, and Q_m>=exp(D_m). Therefore

    sigma_mu >= D_k(mu)/(k log b)>0.

Moreover Z_mu has a singularity at the POSITIVE REAL point s=sigma_mu, not merely a failure of absolute convergence. Write F(z)=sum Q_m z^m with radius R=b^(-sigma_mu)>0. All coefficients are nonnegative. If F had a holomorphic continuation regular at R, take real r<R sufficiently close to R inside the continuation disk. The Taylor series around r would converge at some t>R. Its derivatives at r are the nonnegative power-series derivatives; Tonelli's theorem for the nonnegative Taylor terms and binomial expansion would give sum Q_m t^m finite, contradicting the radius. This is the classical Pringsheim positivity argument. Since z=b^(-s) is locally invertible at the real point s=sigma_mu, the singularity transfers to Z_mu.

Consequently, for invariant mu,

    mu is Haar <=> sigma_mu=0
                <=> Z_mu extends holomorphically to all Re s>0.

The forbidden half-plane now contains a necessarily positive real singularity whenever a limiting observer is non-Haar. The boundary singularities of Haar at Re s=0 are allowed. Unlike PI-05's single-ray poles, this is a whole-hierarchy capacity function; no claim that its off-neutral singularity is a pole or that it is a Riemann-zeta zero. It is a diagnostic of the invariant cluster law, not a constructed source-first analytic function with proven continuation. All actual shell cluster laws must pass; one favorable subsequence does not select the source. TARGET AC is a finite uniform route to exclude their positive abscissae, still OPEN.

## AC-10 — Return to the actual carry arithmetic

Do not introduce a new proof target detached from the prior branch. By PI-06, at every n in a noninitial prime-birth block, the one-sided near-pair counts c_n^+, c_n^- are exact least representatives recovered from the oriented tent masses at the block's fresh prime. C_cross=2 sum_n(c_n^++c_n^-), with real branch membership and complementary carry data retained.

The relaxed arithmetic task is now, for every epsilon>0 and all sufficiently large B,

    2 sum_n(c_n^++c_n^-) <= N^2 H^(-1+epsilon).

This implies TARGET AC (absorb the additive one or a fixed multiplicative constant by using a smaller epsilon). An even stronger sufficient route is the pointwise bound c_n^++c_n^-=O((N/H) H^epsilon) for each epsilon, but an aggregate estimate is enough. Another usable sufficient route is to partition arrivals into good and exceptional sets, with good counts <=(N/H)H^(epsilon/2) and exceptional cardinality <= N H^(-1+epsilon/2), since every count is <=N; the total meets the epsilon bound for large H. This is an exception budget, not a proof that the actual exception set is that small.

All the unpaid source selection is here. Exact primary residues, seed-blind gauge algebra, and finite prime mesh do not bound these least representatives in the real carry chart. BC-09's horizon-dependent rational shadows retain actual prime-primary parts and long initial carries while near-locking the real return; the non-authentic cancel seed also violates TARGET AC (A_B~H). A uniform theorem that silently includes those shadows is false. The exact authenticated zero is the needed firewall, not a numerical inference from the residue. Next search for a source-specific real-lift bound with subpower slack, preserve BC-08 weighted flux and complementary quotient, and test candidates on fresh, nonaligned shells and hostile controls before asymptotic promotion. No claim of a root-CI/Lean proof or actual RH connection.
