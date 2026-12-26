# PRINCIPIA SOLENOIDIS ADELICI
## Adaptive literal-prime admission, recursive top-digit fingerprints, and genuine denominator saturation

Research only, 2026-12-26. Exact parent PR #1092, 66a231f46d0f00625164d006b99d3ba48e3afad5. This is additive: the original BBP source, old claims, Gamma and P/Q Talisman are unchanged. No normality, RH, Collatz termination or physical claim.

**Steelman.** Can the six primes (5,7,11,13,17,19) and subsequently 23 be realized in a common 2/3/real carrier, with the next prime admitted exactly as demanded by chronological arithmetic? The correct response is a typed finite torsion isomorphism and a cofinal birth tower, not a topological identification of Q2 and Q3. The strongest new source-specific result here is a top-primary numerator fingerprint, from which actual reduced-denominator saturation follows. The full complementary history still matters, and an infinitely growing bank does not itself dissipate it.

Native source: b=16, U_0=0, U_n=b U_(n-1)+r_n, r_n=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), G_n=b^n π/16=U_n+T_n with T_n the actual analytic tail. See pinned duck_bbp.py, AA (#1091), CT (#1088), RA (#1092), GA and RNU (#1061), RE (#1072).

## SA-01. Endogenous admission and minimal historical carrier [PROVED LOCAL]

For any positive odd address q, its first occurrence dividing a literal denominator is

    τ(q)=(q+7)/8 if q=1 mod8;
         (q+3)/8 if q=5 mod8;
         (2q+2)/8 if q=3,7 mod8.

Indeed the first permitted multiple is q for the first two classes, and 2q for the other two. The permitted denominator classes are 1,4,5,6 mod8. These expressions also hold for q=1,3. For prime powers q=p^k, p odd, the first event is unique: for q>5 the four offsets differ by at most 5; q=3,5 are checked directly at n=1. The coefficient is a p-unit and the depth is exactly k at this event (the multiplier is 1 or 2). The earlier U has depth at most k-1. Hence v_p(U_τ(q))=-k; no earlier history can cancel its first occurrence. The source has odd reduced denominator (the two even-lane fractions combine with their factor of 2 cancelled).

Define M_N=lcm(2n-1,4n-1,8n-7,8n-3:1≤n≤N), M_0=1. Every den(U_n) divides M_N through N. The first-birth theorem at every admitted odd prime power proves the reverse divisibility:

    M_N=lcm(den(U_n):0≤n≤N).

This is the minimal historical conductor, not yet the instantaneous denominator. D_N=M_N/3^v3(M_N) is its prime-to-6 part. Births ≥5 begin by tick: 1:5; 2:7,13; 3:11,17; 4:29; 5:19,37; 6:23,41; 7:53; 8:31,61. The six-prime bank already needs a complement at tick 4. A numerical-prime-prefix admission rule is not native chronology.

## SA-02. Torsion, clock and spectral transport [PROVED LOCAL; classical group facts]

Use S=(Q2×Q3×R)/ΔZ[1/6]. For pairwise coprime q_p=p^k prime to 6 and D=∏q_p, map residues a_p mod q_p to diagonal class of s=Σa_p/q_p. Its numerator k=Ds mod D is decoded by a_p=k(D/q_p)^(-1) mod q_p. For injectivity a diagonal s is zero iff s lies in Z[1/6], hence iff s is integral for this denominator. Surjectivity onto S[D]: if D[x]=0 choose a representative x with Dx diagonal t∈Z[1/6]; x is diagonal t/D, and reduction of t mod D makes sense because 6 is a unit there. This is an isomorphism C_D ≅ S[D], with normalized counting Haar unitary transport, not an isometry of different p-adic metrics. Keep signed s, integer windings, omitted primes and all source marks. For full-depth extraction the remaining rational has no denominator at those extracted primes; if all p≥5 extracted, it belongs to Z[1/6]. Its disappearance in the quotient does NOT erase its role in the actual real circle phase or P/Q chronology.

The dual of S is Z[1/6], with character χ_h(x)=exp(2πi(hx_R-{hx_2}_2-{hx_3}_3)). On diagonal k/D its turn is h_num k h_den^(-1)/D modulo 1. This follows by subtracting the two local fractional parts, leaving rational denominator dividing D and reducing at D. Restriction to S[D] has kernel D Z[1/6]. Every p^k (p≥5) occurs eventually, so union S[D_N] equals the torsion subgroup (any torsion has prime-to-6 order because ×2 and ×3 are automorphisms); its annihilator is intersection of D_N Z[1/6]={0}. Thus the nested union is dense in S by compact abelian duality. This is a colimit/dense completion, not a finite-to-infinite statistical proof.

On normalized counting probability, A_p averages the p-coordinate; on characters, D_P=∏(I-A_p) keeps exactly the modes nontrivial at every primary coordinate. Pullback by the CRT map is unitary and transports D_P, its mixed energy, and multiplication by 16, which preserves each torsion group. Given the full marked *path* observation and original chronological age kernel, coordinate transport commutes with Gamma path summation by linearity; it is not an autonomous memoryless flow on the stripped torsion coordinate. No product law for selected samples follows from unitary transport.

For harmonics |h|≤H and radix exponents 0≤j≤J, distinct integer frequency values in [-H16^J,H16^J] restrict distinctly if 2H16^J<D. At H=1, first-depth banks yield D=1616615,37182145,1078282205,33426748355 and J=4,6,7,8 for six primes, +23, +29, +31 respectively. These are alias-free frequency windows, not guarantees of uncontrolled future forcing or dissipation.

Eisenstein norm-one clock T_p has |T_p|=p-(-3/p), by the split algebra F_p×F_p or the nonsplit norm from F_(p²). Both groups cyclic; at twin pairs 5/7,11/13,17/19 orders 6,12,18. Common period 36. At 23 the norm group order is 24, giving lcm 72; Φ_72=X^24-X^12+1, mod2=(X^6+X^3+1)^4 and mod3=(X^4+1)^6. At 29/31 norm orders 30 and lcm 360, so common cyclotomy cannot be assumed 2/3-smooth. In contrast radix orders ord_p(16)=1,3,5,3,2,9,11,7,5 for the nine primes. No identification of these two distinct kinds of clocks.

## SA-03. Recursive transported top-primary fingerprint [PROVED LOCAL]

Let q=p^k≥5 be the maximal admitted power of an odd prime through N, n_0=τ(q), and mark m_0,i_0 by m_0 q+i_0=8n_0. For every literal lane w_i/(8n-i) at maximal q-depth write 8n-i=mq; p∤m by maximality. Keep signed w=(4,-2,-1,-1), i=(7,4,3,2). Then in F_p

    16^(n_0-N) q U_N = S_q(N) mod p,
    S_q(N)=Σ_(mq+i=8n,1≤n≤N) (w_i/m) χ_2(p)^(k(m_0-m))
                       2^((m_0+i_0-m-i)/2).

Here χ_2(p)=(2/p), and the rational right side has p-unit denominator. Proof: multiply the full recurrence by q and normalize its clock. Lower p-depth terms vanish modulo p. A remaining term contributes (w_i/m)16^(n_0-n). Split the exponent 4(n_0-n)=(m_0-m)(q-1)/2+(m_0+i_0-m-i)/2. Euler's criterion gives 2^((q-1)/2)=χ_2(p)^k mod p (sum 1+p+...+p^(k-1) has parity k). The residual exponent is integral as all lane addresses have m q+i ≡0 mod8. This proves the identity. It applies at higher prime depth, not just p>sqrt(8N).

Group the terms by m=8j+d in increasing m, retaining cutoff (mq+i)/8≤N. For q≥5 chronology is nondecreasing in m (tie possible at q=5, both included). On each block the shared factor is 16^-j. The four exact tables of (d, coefficient of 1/(8j+d)) are:

| q mod 8 | table |
|---|---|
| 1 | (1,4),(4,-2),(5,-1),(6,-1) |
| 5 | (1,-1),(4,1/2),(5,1/4),(6,1/4) |
| 3 or 7 | (2,-1),(3,-1/2),(4,-1/2),(7,1/8) |

These follow by the four residue substitutions in the formula, independently executable in sheet_prefix. The first table is the original BBP series at the scaled ancestral clock; full j blocks agree with 16^(-(j-1))U_j for j completed blocks. The second is the negative quarter of the first. The third/fourth have real series integral

    integral_0^1 (-x-x²/2-x³/2+x^6/8)/(1-x^8/16) dx
      = integral_0^1 [x/(x²-2)-x/(x²-2x+2)] dx = -π/4.

The partial fractions are a direct identity over Q(x); the integral equals the endpoints of (log|x²-2|-log((x-1)²+1))/2-arctan(x-1). Thus the associated ordinary real sums are π,-π/4,-π/4,-π/4 for classes 1,3,5,7. These are real convergent series identities, NOT a claim of a p-adic value of π or that a fixed q remains maximal while N→∞.

The first table has all nonempty prefixes positive: each positive term strictly dominates the subsequent three negative terms in its block. The second has all prefixes negative. The last table has all prefixes negative: the last positive term is smaller than even the first negative magnitude of its block. Ties do not alter the prefix assertion. Therefore S_q(N) is nonzero as a rational whenever q is born, but can vanish modulo p. The top digit may genuinely cancel and the probe records such cases.

## SA-04. Actual denominator saturation [PROVED LOCAL, classical PNT/PNT-AP]

Let d_N=den(U_N). For all sufficiently large N,

    0 ≤ log(M_N/d_N) = O(N/log N),
    log d_N = (6+o(1))N.

Proof. Let K=floor(log N/4). For every admitted p>8N/K, q=p is its maximal power once N is sufficiently large (p²>8N); all multipliers m<K. By SA-03 S_p(N) is nonzero rational. Its numerator has magnitude bounded by C 2^(K+4) lcm(1,...,K), since the sheet prefix is uniformly bounded absolutely, the coefficient denominators in powers of 2 are at most 2^(K+4), and each multiplier divides the lcm. With ψ(K)~K (classical PNT), this is O(exp((2+log2)K)) for large K, hence o(N/log N) and strictly smaller than p. The numerator cannot vanish mod p, so p divides d_N.

The possible missing first powers are thus confined to p≤8N/K, total log O(N/log N) by θ(x)=O(x). All higher powers contribute at most Σ_(a≥2) θ((8N)^(1/a))=O(sqrt N) (a=2 main, a≥3 O(N^(1/3)log N)); the 3-part may also be dropped with O(log N) cost. This proves the deficit. AA-05's envelope support and PNT-AP give log M_N=(6+o(1))N; equivalently θ(8N;4,1)+θ(4N;4,3)+o(N). Classical PNT-AP: NIST DLMF §27.11, https://dlmf.nist.gov/27.11. Therefore the actual denominator has that sharp leading rate. No uniform distribution of the numerator follows from this result. In particular the raw grid is exponentially larger than a length-N sample.

This proof is specific to the zero-origin signed four-pole arithmetic (the positivity/negative prefix table is load-bearing). Other sources need new tables. Removing a first lane changes its top fingerprint. A bounded-denominator rational frame can preserve this leading log growth, so conductor saturation is not seed selection or normality by itself.

## SA-05. Top-digit shadow capacity and exact word decision [PROVED LOCAL]

If U'_N∈M_N^(-1)Z has the same top primary reports p^k U'_N mod p as U_N for every p^k||M_N (use direct 3 report even when q=3), then their difference Δ lies exactly in E_N^(-1)Z, E_N=M_N/rad(M_N): this is the simultaneous condition v_p(Δ)≥1-k, and is also sufficient. log E_N=O(sqrt N) by the same prime-power sum. Thus circular shadow choices fall from M_N to E_N. Given the same analytic tail and same-force suffix, if the two completed phases at the cut have a common base-16 word of length L with 16^L>E_N, their circular displacement is <16^-L (same word cell), hence zero since a nonzero circular E_N-grid displacement has distance at least 1/E_N. Absolute integer windings still need to be retained or checked against the origin. This exact word decision concerns fully top-audited, same-tail same-force alternatives; it does not claim selected word frequencies, or rule out changing forces.

## SA-06. Two schedules, migration firewall [PROVED LOCAL / OPEN selected estimate]

Exact native carrier admits all required prime powers by SA-01. For statistical comparison use CT-02/03's fixed finite prime bank with legal restricted epoch/clock reports, fixed precision K. For any chosen increasing finite banks, fixed-stage increasingly fine resolutions and tolerance ε_j→0, select an increasing threshold B_j so the fixed-stage asymptotic error is ≤ε_j for all B≥B_j, also enforcing CT's report restrictions at that stage. Then j(B)=max{j:B_j≤B}→∞ and error→0. This is existential diagonal selection; no effective rate or freely adaptive selected receiver is asserted. AA-04 gives sharper quantitative precision at a fixed five-port bank, not a theorem uniform in its cardinality.

A B-sample law on K^r product cells has TV distance (convention sup events) from uniform ≥max(0,1-B/K^r) by testing its support. Thus joint TV cannot keep pace with indiscriminately admitting all born primes. Weak fixed-character limits differ from full empirical TV.

Coherence firewall: on an independent Haar circle reference product take X_1,X_2,..., V_j=-Σ_(i≤j)X_i mod1. At each finite stage every proper marginal is Haar, the full diagonal is constant, transitions V_(j+1)=V_j-X_(j+1) are compatible, and multiplication by 16 preserves the joining. Its finite K-bin exact analogue is obtained with uniform residues and the negative sum. It is not the literal source or a counterfeit preserving full source marks. It refutes any inference from expanding proper marginals alone.

For the actual selected phase Z=e(hG), define A_j=e(hΣ_(p∈P_j)x_p), W_j=Z/A_j, with all changes to phase lifts retained in V_j. Exact admission of q changes W_(j+1)=W_j/e(hx_q); the selected diagonal coefficient E[A_j W_j] is unchanged. With a nested report σ-field F_j making A_j measurable, E[W_j|F_j]=conj(A_j)E[Z|F_j]. Squared conditional norms are thus monotone in j, with sum of squared martingale differences bounded by E|Z|²=1. This is an exact interaction-migration ledger, not a proof that each admission must pay nonzero energy: the constant-diagonal countermodel has zero increments. The missing discriminating estimate must use authentic lower-depth and complementary history (including SA-03's fingerprint) to control the actual signed coefficient or RA-03's sublog full mixed energy. Actual Gamma exhaustion and π normality remain OPEN.

## Verdict and next discriminator

SURVIVES: exact finite state transport, cofinal admission, source-resolved recursive top digit, sharp actual-denominator rate, and smaller all-top shadow aperture. PRODUCTIVE FAILURE: topological density, full-bank expansion, and absolute frame constraints alone do not prove empirical mixing. Next: compare the full carried angular response across actual births and nonbirths, accounting for the transformed receiver and incomplete Gamma age. A verdict-changing estimate must exclude the projectively consistent full-diagonal control and same-force late restarts while retaining the original zero anchor. No open-problem claim.
