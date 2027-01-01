# PRINCIPIA INDISTINGUIBILITATIS CAUSALIS
## Operational independence, source-relative information and growing observer resolution

Stacked research continuation of [PRINCIPIA REFINEMENTIS NEWTONIANAE](../principia_refinementis_newtonianae/README.md), #1143, pinned head 158df19df5a36edbd393bf886c65168819cf2bc4. Leah asks whether true independence and chaotic dependence can be distinguished from inside the carrier, and whether increasing observer resolution rigidifies that equivalence. Her categorical starting point treats the integer encoding as the arithmetic information source, not simply its real height.

**Verdict:** exact source-ensemble independence of binary rank pairs, exact separation of source and chronological ports when observed jointly, exponential finite-source separation, and a new pointwise temporal tail-debt dichotomy for divergent trajectories. Escape also entails an asymptotic irrational logarithmic phase with uniform one-point observations but rigid two-point dependence. No Collatz, pi-normality, RH, or computational-hardness proof.

## 1. Categorical object and observer closure

Following Ascensio AG-1 and AO-1–4, fix initial stratum (L0,sigma), where L0>=1 and sigma is 1 or 5. A canonical positive head is

    h0 = 2^L0 * (sigma+6q) - 1, q in N_0.

An object records original source, initial stratum, chronological horizon and actual marked occurrence. Arrows are contiguous histories of lawful discharge cospans and changes of readout; no identifying occurrences merely because outputs coincide. A change of resolution is a forgetting map. Let W_n(q) be the complete chronological word of n marks (r,a,c,sigma_next), compiled by NR03–04. Let Z_d(q)=q mod d with d=2^b*3^c, b,c>=0. The exponent c of the source port is unrelated to a particular next-phase mark c_i. Each report maps to earlier reports by truncation or reduction. Their joint readout is the product map (Z_d,W_n), whose image is the CRT incidence below.

A readout is a quotient of the source by its kernel pair. Every observable constant on its fibers factors uniquely through the readout: the operational quotient, not equality of mechanisms. Refining n or d refines the kernel; their joint refinement intersects the two equivalences. A law is a declared probability measure pushed through the readout. Two laws are indistinguishable for all observable events exactly when those pushforwards agree. For a restricted test menu, equality holds only on that menu. TV below means sup over all measurable events of the given report, not a bound for a polynomial-time class.

Complete the initial quotient to X=Z_2 x Z_3 with normalized product Haar measure mu; natural q embeds diagonally. This is a reference ensemble, not the time law of a selected integer. Every finite admitted word cuts a nonempty clopen CRT cylinder (thus infinitely many positive lifts). The subset where refinement has an undefined infinite valuation is null: at each stage the exceptional infinite valuation lies in nested congruences with masses tending to zero, and a countable union over stages remains null. Work on the domain of all admitted finite prefixes, with normalized law unchanged. No virtual infinite valuation is assigned to a positive source.

By the authentic marked compiler, for word w at depth n,

    u0 = U_w+M_w*k,  M_w=2^(V_w+1)*3^H_w,
    q = v_w+m_w*k,   v_w=(U_w-sigma)/6,
    m_w=M_w/6=2^V_w*3^(H_w-1),
    V_w=sum_j(r_j+a_j)>=2n.

Here 0<=v_w<m_w; H starts at 1. The exact carry equation is P_w*u_n=Q_w*u0+C_w, with P,Q,C as in RE. Every child refines its parent by the exact Newton inverse and, only on a record, the ternary Hensel shell. Marks determine the affine cocycle but not the actual source value. In particular the native recurrence is C_(i+1)=3^L_i*C_i+P_i*(2^r_i-1). Expand each length L_i into L_i-1 zero forcing slots and this final pulse; chronological Gamma of order 1 and rho=3 reconstructs the cocycle, with inverse order -1 recovering each pulse. Gamma's chronological tape reconstructs C at each rail endpoint, and its inverse recovers the tape; Talisman decodes signed ports P,Q,C,V,S from the same word. The implementation compiles via Newton and checks these native routines. Appending these deterministic derived ports to W_n gives an equivalent readout: the marked word is recovered by forgetting the appended coordinates, while appending is a function of the word. Thus the kernel pairs and every separation value above/below are unchanged. This is the operational Yoneda factor criterion AO-1, not new independently sampled evidence. No source-known port, carry-known report, or independent external sample is silently identified with an anonymous parity report.

### IDC01. Completed reference independence (PROVED LOCAL)

The word cell has mu-mass 1/m_w. Conditional on the cell, its quotient k is again product Haar: multiplication by m_w followed by translation is a homeomorphism from X onto the cell, and normalized Haar on the coset pulls back to Haar. For positive ranks r,a the Newton congruence cuts exactly one residue of k modulo 2^(r+a). Thus

    mu((r_next,a_next)=(r,a) | W_n=w) = 2^(-r-a).

The next binary pair is independent of the entire preceding complete marked word, under this ensemble. Iterating conditional probabilities proves the pair process is iid with independent geometric coordinates, each P(r=j)=2^-j for j>=1. Complete marks need not be iid: on a static child the next ternary phase and sign are forced by w,r,a; on a record child the conditional mass for g>=0 and either unit sign is 3^(-g-1), summing to one across g and signs. This follows from the single linear ternary congruence in NR04. Finite truncations are subprobabilities, never renormalized into a false law.

The entropy of the next pair is exactly 4 bits (2 bits each), conditional on the public full prefix. The carried data adds no conditional entropy on a static child and an extra conditional entropy (3/2)*log2(3) bits on a record, since the probability of each (g,sign) is 3^(-g-1) and E[g+1]=3/2. This is under mu, not a time-series assertion for one integer. Conditioning on the actual source yields a point mass.

## 2. Exact joint-history separation

Retain the same marginals: compare J=Law_mu(Z_d,W_n) versus K=Law_mu(Z_d) tensor Law_mu(W_n). Write g_w=gcd(d,m_w).

### IDC02. Native CRT pullback and optimal discriminator (PROVED LOCAL)

For a word w of positive mass, the conditional law of Z_d is uniform on residues z satisfying

    z = v_w mod g_w.

CRT permits exactly d/g_w residues and each intersection has relative mass g_w/d. The conditional law relative to independent uniform Z_d has likelihood ratio g_w on the compatible residues and 0 otherwise. Hence

    TV(Law(Z_d | W_n=w), Uniform_d) = 1 - 1/g_w,
    TV(J,K) = 1 - E_mu[1/g_W].

Proof: on compatible residues sum of positive probability differences is (d/g_w)(g_w/d-1/d), and on the complement actual probability is zero. Since both laws share the W marginal, TV averages the conditional result, including for countably many words. The optimal event is the explicit conformity test z==v_w mod g_w, always true under J and of probability E[1/g_W] under K. It is a finite decidable predicate of the report via Newton/CRT, no unproved complexity-class bound. Mutating a residue within the separating gcd violates the pullback.

Mutual information in bits is E[log2(g_W)], from the same likelihood ratio; conditional entropy of Z_d is log2(d)-E[log2(g_W)]. For binary d=2^b and n>=ceil(b/2), V_W>=2n gives exactly

    TV(J,K) = 1-2^(-b),   I(Z_(2^b);W_n)=b.

A b-bit input port is fully determined by a sufficiently long marked word, while each new rank pair remains reference-iid from the anonymous preceding word. No contradiction: different reports. If the port moves with depth, e.g. d=2^(2n), separation is exactly 1-4^-n, independently of initial rail length and ternary carry.

For d=3^c the local conditional separation is 1-3^(-min(c,H_w-1)). On an event made purely of words with H=1, the source ternary digits are still uniform and independent of the word (if positive reference mass); newly disclosed source dependence is binary. Actual finite-source or affine-inequality conditioning may restrict the quotient k and destroy this reference independence. Distinguish the mark-only gate from the complete survivor inequality gate.

### IDC03. Cofinal source fiber, not cofinal descent (PROVED LOCAL)

For an admitted infinite marked branch the nested nonempty cylinders have inverse-limit intersection. V_n grows to infinity, so the Z_2 residues specify unique x2. H_n is nondecreasing; if bounded with final H*, the ternary residues specify exactly one coset mod 3^(H*-1); otherwise they specify a single x3. Thus on every branch of a fixed positive source the intersection is

    {q in Z_2} x (q+3^(H*-1) Z_3),

where H* is finite by NR11. At most one diagonal nonnegative integer belongs to this fiber, because Z -> Z_2 is injective. On a putative least-source no-descent history NR02 gives H*=1, leaving the entire residual Z_3 direction unconstrained. This is relative separation, not a faithful readout of all completed coordinates. Rooted sources also have this form. A growing modulus does not prove source height growth, nor does unique diagonal contact imply halting.

Transcripts of diagonal positive sources in one stratum are countable and have mu-pushforward measure zero: each infinite word has probability at most 4^-n for every n. Yet these transcripts meet every nonempty finite marked cylinder, since each admits infinitely many positive lifts. Thus in the finite-prefix topology they are dense and measure-null. Almost-everywhere reference behavior does not entail all-source arithmetic behavior.

## 3. Finite source populations: exact resolution debt

### IDC04. Uniform finite population vs Haar (PROVED LOCAL)

Fix K distinct nonnegative q in one initial stratum, uniformly sampled; call their word distribution p_n. Let c_n(w) count members in cell w, and h_n(w)=1/m_w be the full reference law, not truncated to observed words. Then

    TV(p_n,h_n) = 1 - sum_{w:c_n(w)>0} min(c_n(w)/K,1/m_w).
    TV(p_n,h_n) >= 1 - sum_{w:c_n(w)>0} 1/m_w
                 >= 1 - K/4^n.

Use zero as lower bound if last expression negative. The support event is a concrete separating probe, possibly requiring population enumeration. This is information-theoretic, not complexity-theoretic. Exact TV is nondecreasing with chronological refinement by pulling earlier events back to later words. For K<=2^b and n>=ceil((b+k)/2), TV>=1-2^-k. For K=1 the specific source gives TV=1-1/m_w; no termination assumption.

Full marked transcripts disclose at least 2n bits of reference surprisal, since -log2(mu(cell))=V+(H-1)log2(3). This is not Kolmogorov complexity or fresh entropy generated by an integer. A finite source law has entropy at most log2 K at every horizon, and complete marks of sufficiently long histories distinguish each member: if 2^(2n) exceeds the span of q values, no two distinct q can share a word. Source information reserve here means a specified cohort, not a monotone physical energy depending only on place value. For a fixed known literal source, the conditional law was already a point mass.

The implementation retains all marks and computes both exact TV and support mass; unseen Haar cells retain their full complement mass. Experiments use independent literal odd dynamics for counts and the parent direct CRT compiler for cells, compared against Newton. Root repetitions remain in the fixed horizon rather than being censored.

## 4. Pointwise temporal rigidity: hidden tail debt

The preceding claims concern source measures. Here is a different, fixed-source theorem. Use actual canonical rail history h_i with discharges y_i, positive ranks r_i,a_(i+1), signed clock S_n, A_n=sum a_(i+1), R_n=sum r_i. Put

    P_n=prod_{i<n}(y_i+1)/(y_i+2^(-r_i)),
    S_n=A_n+L0-L_n,
    (h_n+1)/(h0+1)=(3/2)^S_n * 2^(-R_n) * P_n.

P_n is the positive carry product, not affine denominator P_w. All equalities are authentic RF/RE transport; no mean-field simplification. Let lambda=log(2)/log(3/2)>1, A_n^(m)=sum min(a_(i+1),m), R_n^(m)=sum min(r_i,m), B_n=ceil(log_(3/2) P_n), computed by exact rational power comparisons.

### IDC05. Retrospective expansion-tail certificate (PROVED LOCAL)

If h_n>=h0 (only endpoint inequality required), then

    A_n + L0 + log_(3/2) P_n >= lambda R_n,
    A_n-A_n^(m) >= lambda R_n^(m)-A_n^(m)-L0-log_(3/2) P_n.

The first follows by taking logs of the exact transport and using L_n>=1 (dropping a stronger final-length term); the second uses R_n>=R_n^(m). For positive rational p/q<=lambda, certified by 3^p<=2^(p+q), an exact integer probe is

    q*(A_n-A_n^(m)) >= p*R_n^(m)-q*(A_n^(m)+L0+B_n).

For example p/q=17/10 is certified by integer comparison. The probe is conditional on endpoint non-descent; a descending history need not pay the bound. A pointwise finite expansion-tail budget, not a large-deviation assertion.

### IDC06. Escaping rank-law dichotomy (PROVED LOCAL, conditional on escape)

Suppose a selected positive canonical head history never repeats (not eventually periodic). Then h_n tends to infinity: finitely many heads lie below a threshold, and repeating a head forces eventual periodicity. Since y_i>=h_(i+1), y_i tends to infinity. Therefore

    0 <= log((y_i+1)/(y_i+2^(-r_i))) <= log(1+1/y_i) -> 0,
    log(P_n)/n -> 0,   B_n/n -> 0.

No equidistribution or independence is assumed. Eventually h_n>=h0. If both rank marginals of this one time series have the reference geometric frequencies, then at every fixed m the clipped empirical means converge to

    g_m = E[min(G,m)] = 2(1-2^-m), G~Geom(1/2) on {1,2,...}.

Sum finitely many tail frequencies to obtain this. IDC05 proves

    liminf_(n->infinity) (A_n-A_n^(m))/n >= (lambda-1)*g_m,
    lim_(m->infinity) liminf_(n->infinity) (A_n-A_n^(m))/n
        >= 2(lambda-1) = 1.419... .

The outer limit exists in the extended reals by monotonicity in m. The empirical expansion-rank distributions cannot be uniformly integrable; bounded-window agreement with the reference law must hide at least this positive mean in arbitrarily high ranks. Thus escape cannot have both reference marginal frequencies and reference first moments. If either marginal frequency fails, a fixed-rank event distinguishes the temporal statistics from the reference iid law. If frequencies agree, the growing/costed tail probe distinguishes; fixed bounded statistical tests alone need not.

An eventually periodic head orbit cannot have geometric marginal law (finite alphabet), including root. Thus a proof that every persistent nonroot history obeys reference frequencies and loses no expansion mean to escaping tails would exclude persistence. Neither premise has been proved for a selected integer. The load-bearing missing estimate is a source-native restriction on the large-a expansion debt or another pointwise obstruction ruling out survivors violating the reference law.

Quantifier order matters: liminf in n precedes m->infinity. For any finite sample the tail vanishes as m->infinity; not uniform. A generic iid reference sequence exists (almost surely under product measure by the strong law on countably many finite blocks). Altering a_n at n=2^k by adding 2^(2k) preserves every fixed finite block frequency, since o(n) block positions are touched, but the expansion mean escapes to infinity. This abstract hostile sequence is not an authentic Collatz history; it refutes bounded-window law implying uniform integrability. Source-native controls include the repeated expansion family h=4*(6*8^N-1)-1 from RE: N lawful expanding discharges, H=1; neither growing binary resolution nor finite depth gives a universal waiting cap.

## 5. A genuine irrational causal axis, with carry

### IDC07. Conditional irrational-phase equidistribution and lag rigidity (PROVED LOCAL)

Use the actual odd trajectory, not signed canonical-head cospans as forward moves. Write x_(j+1)=(3x_j+1)/2^k_j, k_j>=1 the actual full binary valuation. Put theta_j=log2(x_j) mod 1 and alpha=log2(3). Unique factorization makes alpha irrational. Exactly,

    theta_(j+1) = theta_j+alpha+epsilon_j mod 1,
    epsilon_j=log2(1+1/(3x_j)).

Not an irrational initial source or physical clock: the slope comes from multiplicative 2/3 basis change and epsilon_j is the retained logarithmic carry. A nonrepeating actual positive odd orbit escapes every finite set, so epsilon_j->0. For nonzero integer ell define z_j=exp(2*pi*i*ell*theta_j), omega=exp(2*pi*i*ell*alpha) !=1. Telescoping gives

    |(omega-1)*(1/n)*sum_{j<n} z_j|
       <= 2/n+(2*pi*|ell|/n)*sum_{j<n} epsilon_j -> 0.

Indeed z_(j+1)=omega*z_j*exp(2*pi*i*ell*epsilon_j); sum differences and use |exp(it)-1|<=|t|. By trigonometric approximation of continuous periodic observables, the empirical one-point phase distribution converges weakly to uniform circle measure (interval frequencies converge by upper/lower approximation). Conditional on escape, not a claim an escaping source exists.

Despite maximal one-point equidistribution, the successive pair measure concentrates on the rotation graph: the bounded continuous detector

    cos(2*pi*(theta_(j+1)-theta_j-alpha))

has empirical average tending to one, whereas its expectation for independent Haar phases is zero. Uniform marginal law and perfect asymptotic lag dependence coexist. No physical phase or pi-normality claim. At root x=1, k=2 and epsilon=log2(4/3)=2-alpha exactly cancel rotation modulo 1. Carry can also accumulate in a candidate cycle; irrationality alone does not exclude integer returns. Equidistribution is not a halting or nonhalting test at any finite window.

## 6. Finite verification

The receipt uses three disjoint strata, each of 1024 positive heads, retaining all actual intermediate heights. Newton word counts, exact occupied Haar mass and exact TV agree with separately implemented literal odd replay followed by the prior full-word CRT solver at every depth 0..8. This is independent arithmetic implementation for the transition counts, not independent research provenance for the CRT theorem. All 1024 words in each cohort are distinct by depth 5. Rounded TV at depth 8 is 0.99995439, 0.99997397 and 0.99997419 respectively; receipt fractions are exact. The uniform theoretical bound at this depth is 1-1024/4^8=63/64. Root, high ternary record, and the 24-step expanding repeat are port controls. The source residue mutation is rejected by the joint gcd predicate, and a modified carry is rejected by Gamma replay. A sparse-tail toy has nearly unchanged clipped statistics but divergent mean; it is explicitly not a Collatz sample.

## 7. Verdict and next dependency cut

* Source-relative operational equivalence is a kernel-pair statement, not metaphysical equality. Anonymous rank statistics can coincide exactly under an ensemble; source-native joint probes separate them.
* Growing observer resolution determines the original binary address, and may leave a ternary fiber forever. Newton and Gamma/Talisman do not manufacture independent evidence: all are compatible views of a declared source and marks.
* Conditional on escape, genuine irrational phase behavior and reference-like rank frequencies force hidden expansion-tail debt. A proof needs a source-native bound on that debt or a pointwise witness excluding surviving histories that violate bounded marginals. Density, finite experiments or a cofinal decoder alone cannot pay that debt.

Finite cohort tests, CRT incidence, mutation of source-port residue and Gamma carry, root and long expansion controls, and independent literal comparison are included. See [ledger](CLAIMS.md), [provenance](PROVENANCE.md), [receipt](receipt.json).
