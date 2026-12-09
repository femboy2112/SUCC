# PRINCIPIA DECOHERENTIAE — native hidden rails, spectral escape, and the selected BBP computation

Date 2026-12-09. Research draft; direct parent #821 at bf9ab2675a7b0e3288a117328b7de50430cb2634. Read-only donors #818 (8ff7af641e65c45b4503fa99e7cefb8444503dc2), #820 (3e936ce6e62020e7f18807d886cbf4ac4a0def4a), #822 (b176eb20da6843a4adcc360862988fed712c1a60). No main, original source, archive or canonical claim changes.

## Author's hypothesis and verdict boundary

The author proposes the observer–talisman geodesic crosses many arithmetically coupled rails, transferring information into hidden directions until accessible observations are maximally scrambled, although globally determined. Steelman: preserve literal computation and selected seed; specify what is traced out, which information is retained, the actual coupling, and an exact finite and limiting criterion for scrambling. Here the clock rails are nested binary observation increments, orthogonal in empirical Hilbert space. Prime phase factors are actual CRT factors but are NOT asserted statistically independent or physically orthogonal. The path state below is a declared finite coherent reference preparation of the deterministic computation, not an actual quantum device or a change of arithmetic probability law. No physical metric/geodesic or dynamics of an unknown virtual field derived here.

## DC-01 — Actual hidden clock and the prime phase vertex

Use b=16, g(n)=15[4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)], R_0=0, R_(n+1)=b R_n+g(n+1), D_n=lcm of reduced denominators of g through n. All denominators odd. Inherited #821 TL-01 and CV-01 (research/2026-12-08/virtualis_causal_solenoid/PROOFS.md). For R_n=a/D on any common odd denominator D, put q_p=p^v_p(D), c_p=[a (D/q_p)^(-1)] mod q_p. CRT gives e(hR_n)=prod_p e(h c_p/q_p). This is a reversible finite computational phase composition, not a product law for averages. Carry and root remain selected.

For t in Z_2, g extends through the exact regrouping
g(t)=15[4/(8t-7)-1/(8t-3)-(3t-1)/((2t-1)(4t-1))].
All denominators are odd units. Subtract at t,s: after factoring t-s, the first two divided differences are even; the final one is odd since its denominator polynomial is 1 mod 2 with even divided difference, and numerator has odd slope. Thus g is an isometry. The convergent 2-adic function
    F(t)=sum_(j>=0) b^j g(t-j)
is also an isometry: the j=0 difference has valuation v2(t-s), and the remaining differences have higher valuation. It induces bijections on each finite residue ring. Moreover R_n=F(n) mod 2^(4n) by truncation. These are inherited CV-01 facts, repeated to authenticate the new filtration.

On a dyadic shell B=2^m, n=B,...,2B-1, sample n uniformly (not the source seed). U=R_n mod B is uniform and injective; its low k bits C_k=U mod 2^k are exactly a relabeling of n mod 2^k, because F is an isometry. Thus C_0 trivial, C_m full clock, nested C_k. At each level the children have equal size B/2^k. The rail increment is the empirical conditional projection difference, not an additional physical random bit. Actual source determines U and vice versa within the shell.

## DC-02 — Orthogonal spectral escape: exact selected Green ledger

Let e(x)=exp(2 pi i x), h any nonzero integer, f_h(n)=e(hR_n). P_k=conditional expectation on C_k in L2 of the actual empirical clock. These orthogonal projections satisfy P_k P_l=P_min(k,l). Define
    E_h(k)=||P_k f_h||_2^2,
    lambda_h(0)=E_h(0)=|B^-1 sum_n e(hR_n)|^2,
    lambda_h(k)=E_h(k)-E_h(k-1)=||(P_k-P_(k-1)) f_h||^2, k>=1.
All lambda are nonnegative and sum to 1 (P_m=I and |f_h|=1). With child means A and Z in a parent, the within-parent increment is |A-Z|^2/4. This is an exact orthogonal decomposition of the selected unit phase, not a physical dissipation law. It has a root atom lambda_h(0) and one atom for each newly disclosed bit.

There is an all-mode, positive, EXACT rational version. Set w_h=3/(pi^2 h^2) for h!=0, sum w_h=1. Define the unit feature Phi(x)=(sqrt(w_h)e(hx))_h, and E_B(k)=||P_k Phi(R_n mod 1)||_2^2. Let J(mu)=sum_(h!=0)|muhat(h)|^2/(2pi^2 h^2) for probability mu on the circle (same formula for signed measures). With mu_c the actual conditional empirical phase law,
    E_B(k)=6 E_c J(mu_c).
Using periodic B_2(x)=x^2-x+1/6,
    E_B(k)= (2^k/B^2) sum_(n,n': C_k(n)=C_k(n')) 6 B_2({R_n-R_n'}).
In particular E_B(0)=6J(mu_B), E_B(m)=1. The probability law Lambda_B on {0,...,m} has Lambda_B(0)=E_B(0) and Lambda_B(k)=E_B(k)-E_B(k-1). The increment at k equals the average over parent cells of (6/4) J(mu_A-mu_Z). This follows directly by Hilbert orthogonality, with no Fourier cutoff. All terms are rational on raw source states. The information capacity floor is
    (2^k/B)^2 <= E_B(k) <=1.
Proof: any N-point empirical law has 6J>=N^-2. Sort points, extend x_(i+N)=x_i+1, apply convexity of B_2 to the N cyclic differences x_(i+r)-x_i (mean r/N), then sum r=0,...,N-1. The equally spaced configuration attains equality. Each C_k cell has N=B/2^k points. This floor is a sampling constraint, not an intrinsic nonnormality effect.

## DC-03 — Quantitative escape criterion and actual raw/completed transfer

Let beta=sum_(j>=1)b^-j g(j)=15pi/16 by BBP, y_n={b^n beta}, and T_n=b^n beta-R_n. From the original positive Laplace numerator Q=2(1-e^-3x)+(1-e^-4x)+(1-e^-5x)<=15x we have 0<g(j)<=225/(8j-7)^2. Hence 0<T_n<=15/(8n+1)^2. The Green feature obeys
    ||Phi(x)-Phi(y)||^2=12 d(1-d)<=12d,
where d is circle distance. Consequently the raw/completed feature L2 norm difference is at most epsilon_B=sqrt(180)/(8B+1). Every conditional projection contracts; in particular |sqrt(E_B^raw(k))-sqrt(E_B^completed(k))|<=epsilon_B and |sqrt(6J(mu_B^raw))-sqrt(6J(mu_B^completed))|<=epsilon_B.

For q=2^k and positive integer L, write A(n)=L^-1 sum_(j=0)^(L-1) Phi(y_(n+jq)). We allow finite future values in this paper estimate, not a causal oracle assumption; these values are from the same recurrence. Inside each class mod q, replacing a mean by the shifted mean changes it in norm at most 2 j q/B, by endpoint removal/addition (bound remains valid if shift exceeds the cell length). Thus
    ||P_k Phi(y_n)|| <= q(L-1)/B + ||A||_2.
Here q(L-1)/B is the averaged endpoint cost and conditional Jensen was used. Since y_(n+jq)=b^(jq)y_n mod1, the squared norm of A is G_(q,L)(y_n), where
    G_(q,L)(x)=6/L^2 sum_(i,j=0)^(L-1) B_2({(b^(iq)-b^(jq))x}).
Haar mean is 1/L (only i=j survives). For any circle law mu, Fourier Cauchy-Schwarz yields |integral G d(mu-m)|<=sqrt(J(mu)/2)||G'||_2, first for smooth Fourier approximants and then for the continuous piecewise smooth G using H1 convergence and uniform convergence. Indeed J has weights (2pi^2 h^2)^-1 and Parseval gives ||G'||^2=4pi^2 sum h^2|Ghat|^2. For each nonzero integer l, ||(6B_2({lx}))'||_2=2sqrt(3)|l|. Triangle inequality therefore gives ||G'||_2<=2sqrt(3)b^(q(L-1)). The following explicit finite estimate holds:
    sqrt(E_B^raw(k))
    <= epsilon_B + q(L-1)/B
       + sqrt(1/L + sqrt(6) b^(q(L-1)) sqrt(J(mu_B^completed))).
It is harmless if the bound exceeds 1. It can be expressed entirely via the actual raw root J using the preceding transfer. It is an upper bound on conditional energy GIVEN small selected root energy, not an unconditional proof of small root energy.

Theorem: pi is normal in base 16 iff Lambda_B escapes every fixed finite depth as B tends to infinity through dyadic shells:
    for each fixed k, E_B^raw(k)=Lambda_B([0,k]) -> 0.
Necessity: normality is preserved in both directions by multiplication by 15/16 (integer multiplication or division, proof below); hence completed mu_B tends weakly to Haar. J tends to zero by summable Fourier weights. Fix q,L in the finite bound and let B grow, then L grow. Sufficiency: k=0 gives J->0, which is equivalent to weak convergence to Haar by Fourier density. Dyadic shell equidistribution implies prefix equidistribution: along any prefix of length N in [B,2B), do not simply omit the incomplete dyadic shell. Use compactness and positivity: the prefix law is dominated by (2B/N) times the full dyadic prefix law, which is Haar in the limit since complete dyadic shells cover it. Any prefix limit is invariant under x->b x by the endpoint identity. It is absolutely continuous with respect to Haar and hence Haar by Riemann–Lebesgue and invariance. This proves the needed converse for arbitrary prefixes. All implications also hold on all integer shells where an analogous complete residue sample is used, or directly for the dyadic sequence as stated.

Stronger moving-depth statement: let a_B=sqrt(J(mu_B^raw))+epsilon_B, assume a_B->0, and choose q_B=2^k_B=o(log(1/a_B)) (q_B<=B). Taking L_B=floor(log(1/a_B)/(2q_B log b)) eventually gives L_B->infinity, q_B L_B/B->0, b^(q_B(L_B-1)) a_B<=sqrt(a_B). Thus E_B(k_B)->0. Conversely any such vanishing conditional energy bounds the root from above. This controls the paid aperture in terms of the actual discrepancy; it does not guarantee escape at an arbitrary preassigned depth under normality, nor is a new unconditional estimate.

The same argument applied to individual features gives the harmonic version, or use the nonnegative weights w_h: escape of the joint law iff escape of every fixed h. One may restrict the root tests to h not divisible by b using the endpoint/radix stationary limit. This is a precise meaning of information escaping accessible causal rails: its empirical Hilbert energy moves beyond every fixed depth. It need not be dissipated at each vertex or distributed uniformly over the deep rails.

## DC-04 — Coherent phase-computation reference, exact reduced coherence

For each actual selected shell, define the normalized bipartite pure state
    |Psi_h> = B^(-1/2) sum_n |U(n)>_H tensor (|0>+e(hR_n)|1>)/sqrt(2).
This is a hypothetical finite reference preparation with the selected source evaluated at each named clock. Its hidden orthogonal labels are actual U, not independent random source seeds. It can be realized abstractly by controlled phase kickback from the exact CRT phase product DC-01. No claim that a physical BBP computation uses multiple slits, or that a single deterministic run has this entanglement. Tracing H gives the visible qubit
    rho_h=1/2 [[1,conj(W_h)],[W_h,1]], W_h=B^-1 sum_n e(hR_n).
The eigenvalues are (1+-|W_h|)/2, purity=(1+|W_h|^2)/2. After revealing a C_k cell, replace W_h by its conditional mean. Average excess purity is exactly E_h(k)/2. On complete clock disclosure each qubit is pure. For the conditional bipartite pure states in a cell, the mean entanglement entropy equals E_c h_2((1+|W_(h,c)|)/2). Its deficit from log 2 lies between E_h(k)/2 and (log 2) E_h(k), by the convergent nonnegative series log2-h_2((1+r)/2)=sum_(j>=1) r^(2j)/(2j(2j-1)) (continuous at r=1). Thus for every fixed nonzero h,k, maximal conditional qubit entropy in this reference is equivalent to the corresponding spectral escape; collectively this is equivalent to normality by DC-03. There is no independent randomization of rail phases. The diagonal path action is deterministic; the coherent reference is an explicitly constructed diagnostic. A channel that simply dephases this qubit by fiat can give I/2 for any source including a lock, hence is not an acceptable arithmetic proof.

For a classical digit word W=floor(b^L {R_n}) and M=b^L, another explicit state is B^-1/2 sum_n |U(n)>|W(n)>. Its visible reduced density matrix is diagonal unconditionally (even in a lock), with eigenvalues the actual word probabilities. Its entropy is H(W). Actual hidden register determines W. The exact budget in nats is
    L log b = D(Law(W)||Unif_M) + sum_(j=1)^m I(W; C_j | C_(j-1)).
For an accessible prefix C_k the remaining hidden release is exactly H(W|C_k), since H(W|C_m)=0. Every increment is between 0 and log 2; H(W|C_k)<=min(L log b,(m-k)log2). This proves a sharp alphabet/capacity obstruction to unconditional claims of maximal entropy at growing resolution: 4L hidden bits are necessary for a fully uniform L-digit word in every cell. For fixed L,k, normality gives H(W|C_k)->L log b: DC-03 implies the conditional phase laws converge to Haar (q fixed and each weight 1/q); bin boundaries are Haar-null. Conversely the k=0 statement for all L gives normality. The entropy that remains hidden is a bookkeeping/information quantity, not physical energy or a lower bound on computational difficulty. The mutual information identity does not justify replacing hidden states by independent priors.

## DC-05 — Full adelic rail law, not merely real marginal

On the exact additive carrier of #821,
    S=(R x Zhat)/diag Z,   iota(r)=[r,(r at 2,0 at odd places)].
Use the full profinite clock t=n in Zhat, not just a binary observation. Set completed s_n=[b^n beta,0], raw a_n=iota(R_n). Then
    a_n-s_n=[-T_n,(R_n at 2,0 at odd places)].
The 2-adic congruence in DC-01 and T_n->0 imply that the joint raw empirical law is asymptotically the pushforward of the completed joint law by the continuous shear
    (s,t) -> (s+[0,(F(t_2) at 2,0 odd)],t).
The shear is a homeomorphism and preserves product Haar (translation in each fiber). This statement uses the full compact quotient topology; it does not equate the real-small source to zero in every prime place. The relation is exact with the finite tail and truncated binary correction retained.

Theorem: base-16 normality of pi is equivalent to joint empirical Haar convergence of (s_n,n) in S x Zhat, and equivalently of (a_n,n), on dyadic shells and on prefixes. Proof: coordinate p_d(s_n)={b^n beta/d} for any d>=1. If beta is normal then beta/d is normal: every subsequential limiting orbit law for beta/d is T_b-invariant and its pushforward by d is Haar; the image of a Lebesgue-null set under multiplication by d is null (compact circle, Lipschitz map, outer measure), so the original law is absolutely continuous. Invariance plus Riemann–Lebesgue forces all nonzero Fourier coefficients zero. Forward multiplication trivially preserves Haar. The same argument establishes equivalence for pi and beta=15pi/16. For each fixed clock residue modulo q (any q), take joint subsequential conditional limits; conditional p_d law invariant under T_b^q by the endpoint identity, mixture is Haar, so each is absolutely continuous and hence Haar. Clock weights tend to 1/q. It follows for every rational character of S and every finite clock residue that the product Haar law holds, hence for every continuous joint test by character density (all finite character collections live on a common p_d and a common residue level). The converse is projection p_1, with tail error tending to zero. The shear transports both directions. This extends CV-02's dyadic lift/clock analysis to the full rational adelic solenoid and profinite clock using TL-02. It is an equivalence, not a proof of the selected distribution.

## DC-06 — Crucible and the actual missing cancellation

The same source and a changed initial real boundary -beta give completed real orbit zero; raw comparison is -T_n. With the clock label U left unchanged, the same reference preparation is possible and the output qubit retains nearly full coherence for each fixed h. Word readout of the raw lock tends to the all-(b-1) word (where positive tail shrinks), so label orthogonality and deterministic CRT composition do not imply output maximal mixing. This is a changed-seed comparison, not a counterexample to the actual pi orbit. One may also construct an exactly uniform finite synthetic digit word determined solely by the highest 4L bits of U. Its entropy is fully hidden through all earlier bits, and released only in those last 4L rails. Thus even maximal output entropy does NOT demand each rail maximally scramble. The testable hypothesis is escape from fixed accessible depth, not independent scrambling at every vertex.

The Green root atom is precisely the signed observable that #818 and #822 still need to control. DC-03 gives a quantitative transfer FROM root decay to deeper escape; it cannot be inverted to infer root decay from the mere orthogonal decomposition, its terminal unit norm, growing hidden capacity, or carrier completeness. A genuinely new sufficient arithmetic step would be a source-specific bound on the raw conditional mean on ANY one growing level:
    (1/2^k) sum_c |mean_(C_k=c) e(h R_n)|^2 -> 0
for every fixed h, or the all-mode analogue E_B(k)->0, at a paid k. Its proof must exploit the authenticated complementary signed current within each class, not the unit norm of individual phases, path-state labels, or positive geometry. A weaker still sufficient target is E_B(0)->0 directly. The existing primary bounds are not such bounds for the full selected phase. A local conditional phase mixing estimate using one rail and actual others would suffice only if conditioning does not already identify the clock; capacity and saturation must be tested. No unsupported independence assumption.

Claim ledger: DC-01 (inherited source isometry, CRT algebra) DISCLOSED within arithmetic scope; DC-02 orthogonal and rational Green ledgers, DC-03 finite inequality and conditional equivalence, DC-04 finite reference identities, DC-05 full joint equivalence DISCLOSED by paper proofs with specified assumptions. Universal implications "label orthogonality implies normality", "normality needs scrambling at every rail", "cofinal observation implies statistical cancellation" REFUTED by controls/previous packets. Source-specific all-shell bound, physical geodesic/field law and physical quantum implementation OPEN/UNVERIFIED. No RH or normality proof.

Validation: standalone exact rational BigInt probe, original four poles independently regrouped, actual clocks through 256, exact all-mode Bernoulli pair kernels and split identities, entropy-release checked using integer products rather than logarithms, CRT phase arguments, finite completed surrogate shear and transport, finite same-forcing lock words, late-only uniform-word controls. Energy values in receipt are truncated decimal diagnostics only; exact inequalities checked by integers. No full repository suite, provenance gate, Lean replay, external referee, or hosted CI verdict claimed; draft pending gates. Finite checks do not establish asymptotic statements. See receipt.json.
