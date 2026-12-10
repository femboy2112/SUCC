# VI-01–05 — support, translated frames and accessible entanglement

## Provenance and interpretation

Parent #791 at 9e8c3d0567a378160b764d3e802c0a0b5b989860, especially APX-01–04. Ancestor #790 at 838f3ce1dccb4233ec5d6ad54e18f6a2ae5854cb, NU-01/02 and NU-09 (source saturation inherited from PF-05), #783 HO-05/08. Read-only sibling #789 at 84c5bd79bc81ef5b4c898f68fc05f92c8a1d867b (reactive compass and actual primary aperture); #788 (causal interface). Keep three distinctions: global entanglement, operational accessibility of coherence, and classical distinguishability of coarse arithmetic observations. These need not have the same thresholds.

External conceptual context: Maldacena and Susskind, Cool horizons for entangled black holes, https://arxiv.org/abs/1306.0533 (ER=EPR is a conjectural quantum-gravity correspondence, not an arithmetic theorem). Borwein and Borwein, Some Remarkable Properties of Sinc and Related Integrals, Ramanujan Journal 5 (2001), 73–89, https://www.carmamaths.org/resources/db90/pdfs/db90-119.00.pdf . We use elementary Fourier convolution, finite group algebras and entropy; do not claim a deduction of ER=EPR or priority for those classical tools.

## VI-01. Borwein plateau as an exact support aperture (paper proof)

Let sinc x=sin(x)/x, and a_i>0 for i=1,...,m. For independent declared reference X_i uniform on [-a_i,a_i], Fourier inversion of the product of the box transforms gives

    (1/pi) integral_R sinc(x) prod_i sinc(a_i x) dx
      = Pr(|sum_i X_i|<=1).

The formula also holds for m=0 with the usual improper integral. For m>=1, integrability of the product and continuity of the convolution at 0 justify inversion. The sum has support [-R,R], R=sum a_i, and positive measure in every nonempty open interval of its interior. Hence the integral equals pi exactly iff R<=1. For a_i=1/(2i+1), R first exceeds one at m=7. At first spill, if d=R-1>0 and d<=min_i 2a_i, translating the positive tail to the nonnegative deficits from all upper endpoints gives a simplex of volume d^m/m!. The missing fraction is exactly 2d^m/(m! prod_i (2a_i)); the negative tail is symmetric. No dynamics need change discontinuously to explain the exact plateau and tiny first defect.

Finite version: independently sum uniform integer shifts in [-r_i,r_i], r_i positive integers, with R=sum r_i; work on an unwrapped integer chart, not a cyclic chart permitting wrap. A window [-a,a], a>=0 integer, has escaped count zero iff a>=R. At first spill, d=R-a>0 with d<=min_i(2r_i+1), the exact count of escaped paths is

    2 binom(d-1+m,m)

by nonnegative integer deficits of sum <=d-1 (stars and bars), divided by prod_i(2r_i+1) for probability. With a coherent uniform superposition of orthogonal path labels and a reversible flag writing inside/outside into a qubit, the flag-carrier pure-state entanglement is h2(escape probability). It vanishes throughout the plateau and is positive after the first spill, since zero is an attainable sum and remains inside. This is genuine entanglement of the explicitly PREPARED coherent state, not of independent classical shifts merely because they have a probability law. If a classical mixture replaces the coherent input, flag correlation alone is not an entanglement witness. Actual BBP shifts are not assumed independent box variables.

## VI-02. Native relative-frame precision threshold (paper proof)

Use b=16, R_0=0, R_n=b R_(n-1)+g(n), g(n)=60/(8n-7)-30/(8n-4)-15/(8n-3)-15/(8n-2). At N=2B+1 write R_N=A/q reduced, odd q. For p in {3,5}, a=v_p(q)>0, Q_p=p^a, c=[A(q/Q_p)^-1]_(Q_p) a unit. The actual terminal-depth clock phase uses

    x_t=[c b^-t]_(p^a).

For integer d>0 and 1<=k<=a, the reduction x_t mod p^k satisfies

    x_(t+d) = x_t mod p^k  iff  k<=1+v_p(d).

Indeed x_(t+d)-x_t congruent to c b^(-t-d)(1-b^d) mod p^a, and LTE gives v_p(b^d-1)=1+v_p(d) because v_p(15)=1. This is a valuation of the difference up to the cap a; if the shift lies in the full period no precision inside the port can see it. At the first distinguishing k=2+v_p(d)<=a the ratio of characters e(x_(t+d)/p^k)/e(x_t/p^k) is a primitive p-th root, with its actual signed exponent. Here e(x)=exp(2pi i x). No artificial phase averaging is used. A product of such first-defect roots at two distinct primes cannot equal one unless both components are trivial, by coprime root orders. This is the exact classical screen-shift discriminator. It is not a quantum Bell test, nor an identification of low digits with full real fixed harmonics. A changed seed retaining the terminal primary bank has the same discriminator.

## VI-03. Exact native coherence threshold and operational bridge metric (paper proof)

Fix terminal N and ambient G_N=(1/K_N)Z/Z, K_n=b^n D_n, D_n=lcm_(j<=n) den(g(j)), D_0=1. Inherit NU-01/02: nested G_n and fixed ambient translations by delta_n=g(n)/b^n. On H=ell^2(G_N), choose allowed coherent translations T_d|x>=|x+d> for d in G_j at aperture j, and all diagonal multipliers. Their generated algebra A_j is exactly

    direct sum_(C coset of G_j in G_N) B(ell^2(C)).

Proof: generators have matrix elements only within a coset; conversely a diagonal rank-one projector times a translation gives each matrix unit inside a coset. This is a deliberately declared restriction of COHERENT transport, not necessarily a restriction of all diagonal classical readouts. The channel P_j that pinches off cross-coset entries is the trace-preserving conditional expectation onto this algebra.

In the prepared ambient space take a talisman qubit and distinct histories x and x+d. Consider
    |psi_±>=(|0>|x> ± |1>|x+d>)/sqrt(2).

Both global pure states have one ebit. Their restrictions to B(C^2) tensor A_j are identical to each other and to the incoherent mixture exactly when d notin G_j. Indeed the two branches lie in different cosets, so pinching removes their cross term. If d in G_j, the Hermitian unitary

    W_d=|1><0| tensor T_d + |0><1| tensor T_-d

is allowed and has expectation +1 or -1 respectively (zero in the incoherent mixture). In this case no nonzero coherence was created at j: it became accessible. The separate talisman marginal is identical in both states even at full aperture; this is not superluminal signaling. A common source translation of both histories commutes with the restriction up to permuting coset labels, preserving the criterion.

For a nonzero rational-circle displacement define tau(d)=min{j:d in G_j} on the prepared union. Cofinality ensures finiteness. With tau(0)=0, D_op(x,y)=tau(x-y) is a translation-invariant ultrametric (G_0={0}; tau(u+v)<=max(tau(u),tau(v)) by subgroup nesting). Its j-balls are cosets of G_j. In this precise model the coherence-access condition is D_op<=j. A more granular gate set can instead define an allowed sumset of displacements of at most L successive gates: a product of diagonal and translation gates has support only at that displacement, and a linear combination of such paths can access the bridge only if d is in the sumset. Conversely a path realizing d provides the required matrix unit. This gives a support/word-length threshold without assuming all G_j translations cost the same. The ultrametric is an operational distance, NOT a Lorentzian wormhole length or continuous spacetime. Entanglement alone does not select its geometry; the specified arithmetic operation algebra does.

Source-selected examples:
- At an odd conductor birth p^a | D_n but p^a not dividing D_(n-1), the p-primary coordinate of delta_n has exact order p^a. Indeed the reduced forcing denominator contains p^a and the local numerator is a unit (b is a p-unit). Its displacement in Q/Z first belongs to the native ladder at n. This supplies exact onset examples from actual source forcing, not random births.
- For two same-forcing histories with initial offset s=k/E0 as in APX-01, the offset in scaled coordinate R_n/b^n is s at every native step; tau(s) is the first j with E0/gcd(k,E0)|D_j, since s is odd order. Before that aperture their coherent relative phase is inaccessible by A_j. They do not both represent native activated states before this first membership. An entangled superposition of them may be prepared in the larger ambient space for the comparison experiment; the literal zero-seed evolution is not a superposition of alternative seeds.

## VI-04. Exact accessible entanglement of the old-charge comparison ensemble (paper proof)

Fix q,Q,E,E0,lambda and allowed seeds as APX-01. Let S=b^L, 0<=L<=B, I any half-open seed cylinder of length 1/S, and Omega the nonempty set of integer k with k/E0 in I and gcd(u+Ck,E)=1. M=|Omega|. Prepare the explicitly hypothetical pure reference state, with T register possessing M orthogonal labels,

    |Psi> = M^-1/2 sum_(k in Omega) |k>_T |alpha_N+k/E0>_C,

alpha_N=R_N/b^N mod1. The global entropy of entanglement is log M (natural logarithms unless bits stated). The selected state is still the literal zero seed, not this ensemble. In particular preparing T requires label capacity log M; it is not a free answer-dependent compass.

Apply the aperture pinching channel id_T tensor P_j from VI-03. Two carrier points share a coset iff E0 divides (k-k') D_j, or equivalently k=k' mod L_j, where

    G=gcd(E0,D_j), L_j=E0/G.

For each occupied residue r mod L_j let M_r be its count and p_r=M_r/M. The output is a block diagonal mixture of orthogonal maximally entangled pure states |Psi_r> of Schmidt rank M_r with weights p_r. The exact entanglement of formation is

    E_access(j) = sum_r p_r log M_r
                = log M - H(k mod L_j)
                = H(k | k mod L_j).                        (VI-ACCESS)

Proof: the displayed pure decomposition supplies the upper bound. Every pure state of any decomposition of the mixture lies in its support (positivity), hence is sum_r z_r|Psi_r> with sum |z_r|^2=1. Its Schmidt probabilities are |z_r|^2/M_r repeated M_r times because both talisman and carrier labels of distinct sectors are disjoint. Its entropy is H(|z_r|^2)+sum |z_r|^2 log M_r >=sum |z_r|^2 log M_r. Average any decomposition, using the fixed diagonal weights p_r. This supplies the lower bound without presuming a physical entanglement distillation mechanism. Measuring the local sector flag also realizes the average pure entanglement in this model. This state-dependent definition applies specifically to the reference preparation and pinching, not all possible notions of accessible entanglement.

Since the allowed integers lie in an interval of length E0/S and each residue class has spacing L_j, M_r<=ceil(G/S) exactly, even if there are forbidden residues. The number of occupied sectors <=L_j. Hence

    max(0, log M - log L_j) <= E_access(j) <= log ceil(G/S).  (VI-SANDWICH)

In particular G<=S implies E_access=0 exactly (not a small asymptotic). At j>=floor(lambda B), G=E0 and the full log M is recovered. Between these regimes the correlation becomes accessible as the allowed difference lattice fits inside the fixed prefix window. This is an arithmetic analogue of the Borwein support aperture, with a genuine entanglement measure of a declared coherent reference state.

## VI-05. Sharp extensive activation threshold (paper proof using inherited saturation)

Let L/B -> ell in (0,1], lambda fixed in (0,1], with 6lambda>ell log b so the comparison ensemble is exponentially large. Under NU-09, log E0=(6lambda+o(1))B. By the same saturation argument, for j=floor(mu B), mu>=0 fixed (j<=N),

    log gcd(E0,D_j) = (6 min(mu,lambda)+o(1))B.

For j<=floor(lambda B), gcd(E0,D_j)=gcd(E,D_j); removing the missing terminal denominator costs at most log(D_N/q)=o(B) and removing Q costs log Q=o(B). For later j it is E0. The zero-clock case is exact. Using NU-10 full inclusion-exclusion, M=rho E0/S+O(2^m), log(1/rho)=o(B), m=O(B/log B), uniformly over prefix positions. Therefore

    log M = (6lambda-ell log b+o(1))B.

Insert in VI-SANDWICH, using log ceil(x)<=log(1+x), to obtain

    lim_(B->infty) E_access(floor(mu B))/B
       = max(0, 6 min(mu,lambda) - ell log b).               (VI-RATE)

For ell=1 and lambda>log b/6, the critical access fraction is

    mu_c=log(16)/6=0.462098120373...

Strictly below this fraction, for sufficiently large B the exact zero plateau holds. Strictly above it (within activation) the accessible entanglement is extensive, not merely nonzero. The first j where G>S (eligibility for two points in a sector) has j/B->mu_c; at a finite shell this is an eligibility threshold, not automatically the first ACTUAL populated two-point sector. The entropy lower bound ensures the first actual nonzero access has the same first-order asymptotic threshold. Equality/subleading terms not resolved. For ell=1, the threshold is distinct from the full B-digit word coverage threshold lambda_c=2 log b/6 in APX-03. First coherent access to distinct histories and coverage of all future words are not the same resource.

These reference entanglement results are insensitive to which allowed seed is selected. This is a feature for calibration but a decisive limitation for pi normality. Any proposed physically source-coupled talisman must earn this coherent preparation and permitted operations, pay their cost, and discriminate the actual initial history. No physical horizon, area, gravitational metric or ER bridge is derived here.
