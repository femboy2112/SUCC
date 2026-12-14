# PRINCIPIA NEXUUM — source-weighted relational history states and Haar packet rigidity

2026-12-13 America/New_York. Author cue: view the entire system as a superposition of connections/entanglements, with Haar wave packets at each causal/recursive level. Steelman: construct one coherent source-clock-relation state, not independent Bell bonds, then derive a multiresolution energy law that distinguishes exact arithmetic returns from information migrating out of the observer's clock or place resolution.

## Passport

Additive continuation of MODULATIONIS/RADICIS on draft #924, parent 145f196a0aa654b4f4ac9320e6125482dda0f1fb. Main 4f36fefefd779962d8dd1f76a36e103bd8972408 and AGENTS.md read. Read-only direct donors: RADICIS RD-03/04, RD-07/08; ROTATIONIS #923 6ce059eb7e1479e4d499a50deb40914e6f9a2bfe RO-07–18 (state-return spectrum, period filters, inverse bank and odd FM); QUADRATURAE #915 4eae236deb98104bce3db74c5c4ce7d9bb6c45c7 ARITHMETIC_HORIZONS.md AH-01/06, COMPRESSION_RAILS.md (coherent retained tags versus dephasing and collisions). Classical precedent for clock-tagged histories: Feynman–Kitaev history states, e.g. Cubitt, Perez-Garcia, Wolf, Undecidability of the Spectral Gap, Forum of Mathematics Pi, section 4 (https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/undecidability-of-the-spectral-gap/2AC093E3F5BA047D15EC1D6A67D6B2B5); inspected description. Weighted conditional expectations and Haar/martingale differences, Hilbert projections and Schmidt decomposition are classical. All arithmetic formulas and limits below are directly proved; no priority assertion, physical quantum preparation, quantum speedup, ER=EPR, Collatz, BBP normality or RH proof. No main, donor, archival or canonical ledger edits.

Notation: n>=1 has original full-support weight w_n=8/[pi²(2n-1)²]. A(y)=(3y+1)/2^a(y), a(y)=v2(3y+1), on positive odd integers. y_0(n)=oddpart(n), y_(j+1)=A(y_j), j>=0. g_j=(1-rho)rho^j for 0<rho<1. Source-clock probability is mu(n,j)=w_n g_j. Root 1 is absorbing in this odd clock; the shortened clock has two states. E is the set of genuine nonrepeating positive seeds, W_E=sum_(n in E) w_n; B_C is the basin of a genuine primitive odd cycle C, p_C its odd period, W_C its weight. These partition the true source. No positive nontrivial cycle or nonrepeating path is asserted to exist.

## NX-01 — one relational state with all source/clock marks [PROVED LOCAL]

In the tensor product of countable orthonormal source, clock and arithmetic-label spaces define

    |Xi_rho> = sum_(n,j) sqrt(w_n g_j) |n>|j>|e_(n,j)>,
    |e_(n,j)> = |y_j(n), A(y_j(n))>.

The normalized ket exists by orthogonality of source-clock tags and sum mu=1. It is a declared pure mathematical state. Arithmetic A itself is not a unitary on bare labels; keeping n,j and if needed the actual chronological journal makes the encoding isometric on those tags. There is no assertion of physical preparation. Dephasing the tags gives a separable mixed model with identical classical occupation and collision probabilities, so those measurements alone do not certify physical coherence.

More generally choose d>=0 and the marked future relation e^(d)=(y_j,...,y_(j+d)) with valuation marks on edges if desired. Each is a deterministic injective encoding of y_j, since the first label is retained. Thus the map |y> -> |e^(d)(y)> is an isometry and preserves all inner products of full-label relation kets. Different future lengths are compatible under label deletion (a classical report, not a bare linear unitary). For a chosen normalized nonnegative scale law kappa_d one can also form the direct-sum scale ket sum_d sqrt(kappa_d)|d>|Xi_rho^(d)>. This retains joint provenance; do not multiply marginal pairwise entanglement scores or assume independent edge states at shared vertices. Retaining the entire PAST on the arithmetic side is a different cut and can leave entanglement even after capture. The theorems below use the endpoint/future-edge side and retain past in source-clock/journal marks.

The arithmetic reduction of Xi is diagonal with eigenvalues p_rho(y)=sum_(n,j:y_j=y) w_n g_j. For this specific pure state the linear entanglement entropy is
    E_rho=1-Tr(sigma_rho²)=1-sum_y p_rho(y)².
Let b_rho=p_rho(1)>=w_1>0. Since sum_(y!=1)p_y²<= (1-b)²,
    2 b_rho(1-b_rho)<= E_rho <=1-b_rho²<=2(1-b_rho).
By RD-03, b_rho increases to W_1. Thus Collatz iff E_rho->0, and for every rho, W_bad<= E_rho/(2w_1). The source-root anchor rules out a spurious pure state at another label. Endpoint disentanglement does not erase source-clock history. This is an equivalent closure target, not its proof.

## NX-02 — source-weighted Haar packets, complete variance and joint relation coefficients [PROVED LOCAL]

On any countable probability space with generating nested finite or countable partitions, take a binary cell C=C0 union C1 of masses p,q>0. Ignore null/empty children. The scalar normalized Haar difference in L²(mu) is
    h_C=sqrt(q/[p(p+q)]) 1_C0 - sqrt(p/[q(p+q)]) 1_C1.
It has norm one and zero integral; disjoint cells give orthogonality and an ancestor wavelet is constant on a descendant cell, so all such differences are orthogonal. For Hilbert-valued F of finite L² norm, denote conditional means m_i in children. Its coefficient is
    Delta_C=int h_C F dmu=sqrt(pq/(p+q)) (m_0-m_1).
Its squared norm is the exact increase in conditional mean power on splitting C, by expansion of the two squares. Multiway refinement can be decomposed into binary splits, or use the weighted mean-zero subspace; the total energy does not depend on the auxiliary split order. For a generating sequence, conditional expectation converges in L² by density of simple cylinder functions (on the countable source-clock product, approximate finitely many point masses and then their shrinking cells). Hence Parseval:
    int ||F||² dmu = ||int F dmu||² + sum_C ||Delta_C||².
For F=|e_(n,j)> this is 1=Tr(sigma²)+sum_C||Delta_C||². Thus total relational difference energy equals the linear entropy from NX-01, but the individual packets depend on the declared tree. Under the isometric map f->sum_(n,j) sqrt(mu(n,j)) f(n,j)|n,j>, the constant and Haar differences form an orthonormal basis of the source-clock Hilbert space; Xi expanded in that basis has coefficient kets m and Delta. The source-clock reduced Gram matrix in that basis has entries <Delta_D|Delta_C> (including the constant term); the off-diagonal correlations remain part of the joint state. Summing energies alone does not recover this Gram. This is a mathematically exact superposition of relations, not a sum of unrelated entanglement measures.

A natural source hierarchy is shortened parity words of n through depth d, exactly the residue cylinders modulo 2^d. To see injectivity of the word on residues, a word has affine endpoint 2^d y=3^s n+C, forcing one residue because 3^s odd. Every residue has a word; 2^d words and 2^d residues give bijection. The partitions generate the positive integer labels. The source masses are the actual w_n cylinder sums, NOT uniform binary Haar probabilities. Haar wavelets here are differences on weighted partitions; Haar probability measure on the circle or a p-adic group is a different object.

One may condition on the full source n first (orthogonal source direct sum), then refine the odd-event clock. Let m_n=sum_j g_j|e_(n,j)> and m=sum_n w_n m_n. The exact variance split is
    E_rho = sum_n w_n(1-||m_n||²) + [sum_n w_n||m_n||²-||m||²].
The second nonnegative term is between-source variance and itself admits the source Haar hierarchy. The first is within-source time variance, analyzed below. The decomposition is a bookkeeping choice, not an assertion that independent source and time observables suffice for the whole Gram.

## NX-03 — exact coherent clock projections and dyadic wavelet energy [PROVED LOCAL]

For positive integer L partition odd clock j by residue r modulo L. Set t=rho^L and
    p_r=(1-rho)rho^r/(1-rho^L), 0<=r<L,
    |c_(r,L)>=sqrt(1-t) sum_(k>=0) t^(k/2)|r+Lk>.
These vectors are orthonormal. Let P_L be the clock projection onto their span. Define the conditional mean relation vector
    m_(n,r,L)=(1-t) sum_(k>=0)t^k |e_(n,r+Lk)>.
The source-retaining tail energy is exactly
    D_L(rho)=<Xi_rho| I_source tensor (I_clock-P_L) tensor I_arith |Xi_rho>
             =sum_n w_n [1-sum_(r<L)p_r ||m_(n,r,L)||²].
It is a probability of unequal FULL endpoint labels when one samples n by w, r by p_r, then two conditionally independent geometric times in that same residue. The equality follows by expanding the squared norm, not by assuming independent trajectories. These are two draws from the SAME selected history. D_1 is the within-source term of NX-02, not the global entropy E_rho.

If L divides M then P_L<=P_M: each c_(r,L) is the sum of c_(s,M) over s congruent r with coefficients sqrt(p_s^(M)/p_r^(L)), by comparing geometric amplitudes. Thus D_L-D_M>=0 is the energy in the newly resolved packet space. For dyadic refinement M=2L, c_(r,L)=[c_(r,2L)+sqrt(t)c_(r+L,2L)]/sqrt(1+t), and its orthonormal sibling is
    |d_(r,L)>=[sqrt(t)c_(r,2L)-c_(r+L,2L)]/sqrt(1+t).
This is the actual geometric-clock Haar split; a fair split is not exact at finite rho. For fixed rho, P_L tends strongly to I as L->infinity: for each fixed j and L>j, ||P_L|j>||²=1-rho^L ->1, then use density and uniform norm. Along nested L, D_L is precisely all unresolved future packet energy, by telescoping. The absolute clock horizon controls t, while the integer divisibility of L controls cycle resolution.

## NX-04 — exact collision formulas, period rigidity and a finite exception certificate [PROVED LOCAL]

On a nonrepeating actual history, all e_(n,j) are orthogonal. The collision purity in each residue is
    ||m_(n,r,L)||²=(1-t)² sum_(k>=0)t^(2k)=(1-t)/(1+t).
Its unresolved energy is therefore exactly 2t/(1+t), independently of the escaping seed or residue. The same formula holds on a synthetic distinct-label shift, a control not an actual escaping 3x+1 path.

On an eventually periodic history let tau be first odd cycle entry, p primitive odd period. In residue r the first periodic sample index is T=max(0,ceil((tau-r)/L)), and the sampled cycle has period d=p/gcd(p,L). Transient labels are distinct and disjoint from cycle; each recurring label repeats every d samples. Expanding collision sum over ordered indices gives
    ||m_(n,r,L)||²=(1-t)/(1+t) [1+2 t^(2T+d)/(1-t^d)].
Indeed diagonal contributions are (1-t)/(1+t). Off-diagonal equality requires earlier index k>=T and lag l d, l>=1. Sum 2(1-t)² sum_(k>=T)t^(2k) sum_(l>=1)t^(l d). The formula includes the root p=1 and tau=0, giving purity one. As rho->1 at fixed L, purity tends to 1/d, so by bounded convergence across residues and original source,
    D_L^*=lim_(rho->1)D_L(rho)=W_E+sum_C W_C (1-gcd(p_C,L)/p_C).
In particular D_1^*=W_E+sum_(C!=root) W_C (1-1/p_C). The unique positive odd fixed point is 1: (2^a-3)y=1 forces y=1,a=2. All other positive cycles have p>=2. Therefore Collatz iff D_1->0.

There is a finite gap: for a bad seed, either distinct labels (above) or p>=2, in which case at L=1 its purity is at most (1-rho)/(1+rho)*(1+rho²)/(1-rho²)=(1+rho²)/(1+rho)², since tau>=0 and rho^p<=rho². Thus
    W_bad <= (1+rho)² D_1(rho)/(2rho).
Separately, for every L, escape contributes exactly 2rho^L/(1+rho^L) times its source weight, other contributions nonnegative:
    W_E <= (1+rho^L) D_L(rho)/(2rho^L).
These are finite certificates, not vanishing estimates. For pure cycle controls this period formula differs from RO-08's temporal root comb but retains the same period. One can reconstruct primitive period mass from the limiting D_L values: put C_L=1-D_L^*, S_d=sum_(p:d|p) W_p/p with W_p=sum_(C:p_C=p)W_C. Since gcd(p,L)=sum_(d|p,d|L) phi(d), C_L=sum_(d|L) phi(d) S_d. Divisor Mobius inversion gives S_d; RO-11's absolutely convergent multiple inversion then gives W_p=p sum_(j>=1) mu(j) S_(pj). No period masses claimed computed.

## NX-05 — escape is energy transported to the causal horizon [PROVED LOCAL]

Dyadic shells alone need not resolve every finite period. For an odd p>1, gcd(p,2^m)=1 for all m, so after taking rho->1 the within-cycle residual stays 1-1/p. A factorial/cofinal clock L_m=m!, with binary refinements within each mixed-radix step, eventually resolves every finite period. It follows by bounded convergence that
    W_E=lim_(m->infinity) lim_(rho->1) D_(L_m)(rho),
whereas reversing the limits gives 0. This is the exact order-of-limits packet defect. It agrees with RD-04's height-resolvent missing mass, using a different readout of the same source.

More precisely, let L=L(rho) be any positive integer schedule eventually divisible by every fixed positive integer, and let (1-rho)L -> c in [0,infinity]. Then
    lim_(rho->1) D_(L(rho))(rho) = [2/(e^c+1)] W_E,
with coefficient 0 at c=infinity.
For an escaping source, rho^L -> e^-c (including endpoints) and NX-04 is exact. For an eventually periodic source of period p, p divides L eventually, hence its D_L<=D_p by nested projections and D_p->0. All are bounded by one, so dominated convergence over source proves the formula. Such schedules exist: for c=0 use the largest factorial <= (1-rho)^(-1/2) (tends to infinity); for finite c>0 take a suitable positive integer multiple of that factorial nearest c/(1-rho); rounding error in scaled clock goes to zero. This is an exact moving-scale profile conditional on W_E, not evidence it is positive. If the clock itself resolves time faster than the horizon (c=infinity), every path's residual vanishes, including escapes, so that limit cannot certify Collatz.

For dyadic split L->2L the per-escape shell energy is exactly
    2t/(1+t)-2t²/(1+t²)=2t(1-t)/[(1+t)(1+t²)].
At each fixed finite L this tends to zero as rho->1, yet D_1->1 on an escape. Its positive packet budget migrates to L of order (1-rho)^-1. This is a concrete arithmetic model of resolution-dependent whitening: local packet energies can vanish while the total tail remains. Do not infer physical thermodynamic entropy production or an actual escape. Compare a finite odd-period mutant: failure of a purely dyadic clock to absorb it is not evidence of aperiodicity. Factorial divisibility is a necessary control for this specific detector.

## NX-06 — a system of entangled place screens; exact mixed terms and a finite aperture [PROVED LOCAL]

At each arithmetic state one may retain binary and ternary residue reports and any real height report as a JOINT marked tuple, rather than separate marginals. For a deterministic report f(y), replace |e> by orthonormal |f(y)> in NX-03. Its D_L^f is probability of unequal report in the same two-draw experiment. If f is coarser than g (f is a function of g), then D_L^f<=D_L^g, with gap exactly Pr(g differs AND f equal). Full state is necessary for the escape theorem; compactified or residue labels can alias many distinct states.

For binary modulus B=2^u and ternary modulus T=3^v define events X=(binary differs), Y=(ternary differs). Their joint report is the residue mod M=BT, by CRT. Exactly
    D_L^(B,T)=Pr(X union Y)=D_L^B+D_L^T-Pr(X intersect Y).
The mixed overlap is not the product of marginal energies; the source and clock marks are shared. Joint differences, not separate "entanglement amplitudes", are operational here. At fixed rho and L, increasing u,v in nested divisibility schedules gives D_L^M ↑ D_L by monotone convergence of unequal-label events. Any fixed finite screen can miss a distinct-label shift entirely, e.g. y_j=1+M j has the same residue at all times; this is a synthetic control, not actual Collatz.

Quantitative finite aperture: both conditional times in NX-03 have marginal g_j (sample residue by p_r). For n<=H and j,k<J, y_j,y_k<=2^(J-1)H because A(y)<=2y and y_0<=n. For M>2^(J-1)H, distinct states cannot have equal residue. Therefore, uniformly in L,
    0<=D_L-D_L^M <= sum_(n>H) w_n + 2rho^J
                     <=4/[pi²(2H-1)]+2rho^J.
This calibrates a growing cross-place aperture; at fixed M it supplies no uniform rho->1 limit. RD-07's negative-anchor ghost reinforces why finite place coherence cannot be substituted for the actual positive integer diagonal. The residue report, history clock and full arithmetic marks must be preserved together.

## NX-07 — original-source bank evaluation, controls and verdict

The conditional collision experiment gives an exact positive expression in the original source. Restrict n<=H and both j,k<J, retaining same residue mod L; sum
    w_n p_(j mod L) (1-rho^L)^2 rho^[L(floor(j/L)+floor(k/L))]
    times 1_(y_j(n)!=y_k(n)).
This is a lower approximation to D_L, upper error at most sum_(n>H)w_n+2rho^J by the same marginal union bound. Source normalization can be enclosed rationally as in RD-09; rho rational and half-cell raw weights are rational, and the pi²/8 normalization lies between the finite raw sum and that sum plus 1/[2(2H-1)]. A state-marked inverse affine bank supplies the two labels by the same n and odd-event indices, using RO-18/MD-04 parity compiler and odd endpoint gate. For n<=H, odd j<=J, shortened length <=floor(log_2 H)+2j; enumeration exponential. No selected forward arithmetic replay is necessary in this finite compiler evaluation, though direct replay is a separate oracle in the test. Alternatively relate the pair equality to RO-10's marked return moment, on odd clock. Do not replace shared-source events by independent source pairs, or call a finite prefix escape.

Executed both functions in the connector JavaScript runtime, exact reduced BigInt rationals in nexuum_probe.mjs and exact integer arithmetic in screen_probe.mjs. The committed standalone files contain the same executed function sources plus a Node JSON printer. First receipt: 14,820 exact periodic collision comparisons (10,608 from actual positive 3x+1 or 5x+1 controls), 855 exact Haar-refinement energy identities, 63 distinct-shift geometric tail checks, 84 odd-period dyadic controls, 87 finite nontrivial-cycle gate tests, eight source-clock decomposition checks on 180 finite normalized source-clock samples, 2,046 shortened parity-residue checks, 2,379 bank entries selecting 155 exact endpoint/clock labels, 3,348 same-source conditional pair comparisons and truncation inequalities. Synthetic periodic models include primitive odd periods and distinct transients; actual positive 3x+1 seeds 1..63 and 5x+1 seeds 1,3,13,33,83. Direct residue purity evaluation sums transient terms and exact geometric periodic weights, independently of the pair-lag formula; both are same-model authored. The finite normalized source calibration is not a global estimate. Second receipt: 267,840 integer-weighted screen pairs over finite 3x+1 and 5x+1 paths, 3,720 joint screen level checks, 4,444 finite height separation checks, 4,800 synthetic fixed-screen alias pairs, 4,950 rational dyadic shell identities. These are exact finite checks, not infinite empirical evidence.

Probe blobs bdcc926038a1dc5955f194e8eabb82645de84ff0 and 8afd161ac4fbe432795486a43b0c7f9b368262b9; receipts d7f674f3d773b97cc9c7540862a3a828056f0a7d and bef94404a0c737a8a3b0d4e307a1d7b651b7643f. Run node nexuum_probe.mjs and node screen_probe.mjs. No full local checkout, root provenance/unittest/observer/ordinal/Lean or hosted CI executed or certified in this packet. No independent human review; tests and derivations share the same authored source model. Draft only.

Ledger: NX-01–07 PROVED LOCAL within defined carriers/marks; finite counts OBSERVED; W_bad=0 and W_E=0 OPEN. Refuted generic inferences: separate marginals give the joint packet system; arbitrary dyadic clocks resolve all periodicities; small fixed-scale differences imply vanishing global tail; coarse place agreement implies equality of integer labels; purity of an arbitrarily chosen cut proves disappearance of stored history. Next lamp: a genuine source-derived uniform bound on the positive conditional-pair difference D_1, or a two-stage bound D_L along a cofinal schedule with (1-rho)L->0 plus nontrivial-cycle exclusion. In particular it must control the same n and both actual compiled words, not a product of marginal reference laws. Source-weighted wavelet norms and mixed report differences provide a well-defined optimization constraint; positivity alone cannot force saturation. For an actual bad seed all finite-gate deficits persist, so any claimed decay must exclude the actual arithmetic possibility rather than delete its marks. This is a new packet representation of the open selected-source estimate, not a proof of the conjecture.
