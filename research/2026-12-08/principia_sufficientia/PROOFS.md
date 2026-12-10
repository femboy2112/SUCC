# PRINCIPIA SUFFICIENTIA — proposition-relative completion and the selected analytic boundary

Research-only child of #768 at 39e5a17aa13c943d0f03e0e8dff5b29d3efba8d0. Parent chain #765/#764/#763/#761/#758; #766 at d32a9c22f8e81d7ada284b404fa03ee9060b0cf0 and #767 at 82174cf3f150e8eaec836903f58e944588ba87c1 are read-only siblings. Main historical source and canonical frontier untouched. This packet answers the author's proposal that subjective observers need not reach full carrier Yoneda to determine an analytic property, and that causal degrees of freedom may survive partial observation. The strongest faithful mathematical reading is proposition-relative sufficiency, NOT an inference from lack of refutation to actual realization.

## SS-01 — Compact proposition-relative completion

Let C be a compact metric space of lawful histories (not changing instantaneous world states), and let C_n be nested nonempty closed subsets recording the same realized source history's compatible observations through stage n. Let P:C->Y be continuous into a metric space. Put C_inf=intersection C_n. Compactness gives C_inf nonempty, P(C_inf)=intersection P(C_n), and
    lim_n diam P(C_n)=diam P(C_inf).
Proof: any y in all images admits a nested nonempty closed fiber C_n intersect P^-1(y); for the diameter choose maximizing pairs and take a convergent subsequence in C x C. Their limits belong to every C_n, and continuity passes the distance to the limit. If P is constant on C_inf, each tolerance has a finite stage at which all compatible histories agree to that tolerance, although C_inf may be infinite.

Uniform version: let O_j:C->Y_j be continuous paid probes into metric spaces. If agreement on all O_j implies agreement on P, then for every eps>0 some finite probe bank and positive tolerance delta suffice to ensure d(P(x),P(y))<eps whenever all its readouts differ by <delta. Indeed the compact set of pairs with P-distance >=eps is covered by open sets where some probe distance exceeds a positive threshold. Take a finite subcover and the minimum threshold. Equivalently P descends continuously to the image of the full observation map, without requiring that map to be injective. This is a classical compact quotient/sufficiency statement; not a full Yoneda theorem, an effective termination guarantee, or an assertion about all mathematical truths. Effective witnesses require effective compactness and moduli or another certified finite covering method. Existence of a stage is not automatically a program that finds the stage.

Hostile controls: dropping closedness permits C_n=(0,1/n) with empty intersection. Dropping continuity permits a discontinuous indicator even on nested closed intervals collapsing to one point. In particular every base-16 digit cylinder admits both a normal continuation and an eventually periodic one. The normality indicator is discontinuous at every seed. One must pass to the compact space of limiting statistical laws and its continuous Green observable, not merely shrink real seed intervals. The existence of arbitrarily deep lawful finite nodes in a finitely branching tree gives a path by Konig's lemma, but the absence of a proof of impossibility does not establish those nodes; a path need not be computable, selected, or reachable under a finite budget. This is the precise distinction between epistemic possibility, model compatibility, and causal realization. Compare docs/CONTEXTUAL_ZERO_BACKBONE.md and #765 VF-05.

## SS-02 — Source, Green field, and one analytic scalar

Keep the original four signed lanes and zero seed:
    b=16, alpha=pi/16, beta=15 alpha,
    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),
    R_0=0, R_n=bR_(n-1)+g(n), g(n)=15r(n).
By the authenticated BBP tail identity R_n=b^n beta-15T_n, T_0=alpha, 0<T_n<=1/[(8n+1)(8n+2)] for n>=1. Use x_n={R_n}, y_n={b^n beta}. With K(t)=B_2({t})={t}^2-{t}+1/6, let Psi(mu-m) be the real Green amplitude as in OP-05, E(mu)=||Psi(mu-m)||^2. Its universal capacity is 1/6, K is periodic 1-Lipschitz, and 2 W1(mu,m)^2<=E(mu). For any probability measures mu,nu, |E(mu)-E(nu)|<=2 W1(mu,nu), by coupling both arguments of K. Use K_*(t)=K(t)-b^-2 K(bt). Its nonnegative Fourier weights are exactly those of K on h not divisible by b and zero elsewhere. Let E_*(mu)=E(mu)-b^-2 E((T_b)_*mu), where T_b multiplies circle phase by b.

Define two genuine holomorphic scalars on |z|<1:
    G(z)=sum_(i,j>=0) z^(i+j) K(x_i-x_j),
    A(z)=sum_(i,j>=0) z^(i+j) K_*(x_i-x_j).
All Taylor coefficients are rational because all R_i are exact rationals from the original forcing. Both series converge absolutely on compact subdisks, with coefficients O(n+1). They depend on the literal zero seed; there is no substituted numerator or averaging over seeds.

For integer B>=2 set q_B=1-1/B, and nu_B=(1-q_B) sum_(n>=0) q_B^n delta_(x_n). More generally use nu_q for real 0<q<1. The exact positive boundary observables are
    (1-q)^2 G(q)=E(nu_q),
    (1-q)^2 A(q)=E_*(nu_q)>=0.
Positivity is on the real radius, not an assertion of holomorphic positivity or of a physical Born rule. Off the radius these are complex bilinear Green pairings, not squared complex norms.

This gives an analytic place defined on source observables, not on all structural histories. Compactness of probability laws, continuity of the summable Green weights, and Fourier uniqueness imply that E->0 iff weak convergence to Haar. Uniform energy in omitted |h|>H is <=1/(pi^2 H) relative to Haar and <=4/(pi^2 H) for signed probability differences. For the Hardy germ sum_(h>=1) hat(sigma)(h) z^h/h, local uniform convergence to zero implies all fixed coefficients vanish by Cauchy; the uniform tail then implies Green norm convergence. By Montel and uniqueness, convergence to zero on any fixed interior set with an interior accumulation point also suffices for these uniformly locally bounded germs. These facts do not require resolving each arithmetic place or identifying the carrier, but must be shown for the actual selected source.

## SS-03 — Positive analytic domination: dyadic observation suffices

This is the central new transfer theorem. Let q_j=1-1/B_j for an increasing unbounded sequence of integer scales B_j>=2 with bounded successive ratios. The following are equivalent:
    (i) pi is normal in base16;
    (ii) E(nu_(q_j))->0;
    (iii) E_*(nu_(q_j))->0.
In particular a SINGLE scalar at each dyadic B=2^j suffices. No Tauberian inversion of signed chronological averages and no full-carrier reconstruction are needed.

Here is an explicit finite transfer, valid on arbitrary arithmetic-progression windows of the completed source. Let nu_B^c be the same Abel law on y_n, and mu=(1/N) sum_(n in W) delta_(y_n), W={a+mk:0<=k<N}, nonnegative a, m>=1. Set
    L=max W, Kdom=B/(N q_B^L).
Every time weight of the window is dominated by Kdom times its Abel weight, hence mu<=Kdom nu_B^c as positive measures, even if positions collide. Fix integer R>=1 and put
    C_(m,R)= R^-2 sum_(i,j=0)^(R-1) |b^(mi)-b^(mj)| <= b^(m(R-1)).
Define the bounded positive function
    f_R(x)=||R^-1 sum_(j=0)^(R-1) Psi(delta_(b^(mj)x)-m_Haar)||^2.
Its Haar mean is 1/(6R), since the cross terms integrate K((b^(mi)-b^(mj))x) to zero when i!=j; its Lipschitz constant is at most C_(m,R), by the explicit pair kernel. Thus
    int f_R d nu_B^c <= 1/(6R)+C_(m,R) sqrt(E(nu_B^c)/2).
For the shifted-window average law mu'=(1/R)sum_j (T_b^(mj))_*mu, Jensen in the Green Hilbert space and positive domination imply
    E(mu')<= Kdom [1/(6R)+C_(m,R) sqrt(E(nu_B^c)/2)].
The exact completed radix orbit shifts the progression by j positions, replacing at most min(j,N) out of N points; maximal two-point amplitude distance is 1/sqrt(2). Hence
    ||Psi(mu-mu')|| <= (R-1)/(2 sqrt(2) N).
Finally the raw-to-completed Abel coupling costs <=1/B in W1: the n=0 distance is <=1/2, and sum_(n>=1)15 T_n<=30/64 using sum n^-2<=2. Therefore |E(nu_B^c)-E(nu_B)|<=2/B. We obtain
    sqrt(E(mu)) <= sqrt(Kdom [1/(6R)+C_(m,R) sqrt((E(nu_B)+2/B)/2)])
                       +(R-1)/(2 sqrt(2) N).                  (SS-DOM)
This controls ALL spectral modes, not just a finite harmonic bank. The proof works for any initial phase with the same small real tail correction after appropriate completion; the selected analytic value is still unknown.

For a prefix of length N between B_j and B_(j+1), m=1 and Kdom is uniformly bounded, since q_B^B>=1/4 for B>=2. If (ii) holds, first take the limit with fixed R and then R->infinity. Every prefix energy tends to zero. Haar equidistribution of the completed 15-times orbit is equivalent to base16 normality of alpha: the forward direction is Haar pushforward by 15; conversely an invariant limit whose multiplication-by-15 pushforward is Haar is absolutely continuous (multiplication sends Lebesgue-null sets to null sets), and by invariance its nonzero Fourier coefficients equal those at b^j h, which vanish by Riemann-Lebesgue. The same argument underlies Haar ergodicity/extremality, as in the classical ergodic-measure theorem (M. Hochman, Ergodic Theory notes, section 3.4). The finite bound here is derived directly by positivity/Jensen rather than asserting a qualitative ergodic decomposition.

Conversely if normality holds, the completed prefix mean amplitudes tend to zero. Abel summation of bounded Hilbert-valued terms gives (1-q)sum q^n Psi(delta_(y_n)-m)->0: write the left side as (1-q)^2 sum q^n S_n where S_n is the partial sum through n, then use ||S_n||=o(n+1). Raw coupling pays o(1). This proves (i)<=> (ii); (iii) follows from SS-04.

More generally (SS-DOM) pays every fixed clock residue class on [B,2B) or a bounded translate, with Kdom bounded in B for fixed stride m. Thus no selected information is lost by taking one analytic mixture, provided the underlying chronological dynamics are retained. Without stationarity this inference is false: a Haar mixture can consist of point-mass conditioned laws. This is the operational reason the analytic place can be sufficient without full carrier Yoneda.

## SS-04 — Exact analytic radix seam on the selected source

Write H(z)=sum_(n>=0) z^n K(x_n-x_0). Define the forcing defect
    D(z)=sum_(i,j>=0) z^(i+j) [K(b(x_i-x_j))-K(x_(i+1)-x_(j+1))].
The literal recurrence proves the identity
    z^2 A(z)=(z^2-b^-2)G(z)+b^-2(2H(z)-K(0))-b^-2 z^2 D(z).   (SS-SEAM)
This follows from shifting both clock indices by one, restoring the two coordinate axes and subtracting their shared origin once. It is valid at z=0 as an analytic identity (no division by zero). There is an actual source-derived uniform coefficient bound: K is 1-Lipschitz, so the n-th coefficient of D has absolute value <= sum_(i=0)^n (|g(i+1)|+|g(n-i+1)|)<=2 sum |g|. The forcing is positive and summable: g(n)=15(b T_(n-1)-T_n), with T_0<1/4 and sum_(n>=1) T_n<=2/64; therefore sum |g|<68. Hence H and D are O((1-|z|)^-1) throughout the disk. This shows that the genuine higher radix ladder contributes no independent double-pole-scale boundary obstruction. In particular along real q->1,
    (1-q)^2 A(q)=(1-b^-2)(1-q)^2 G(q)+O(1-q).
This proves (ii)<=> (iii) in SS-03. Alternatively in the raw law the shift of the Abel weights costs <=(1-q)/2 in W1 and the forcing costs <=68(1-q), so |E_*(nu_q)-(1-b^-2)E(nu_q)|<=137 b^-2(1-q).

Writing a_n=[z^n] A(z), G_n=[z^n] G(z), H_n=[z^n]H(z), D_n=[z^n]D(z) gives the exact anti-diagonal recurrence for n>=2:
    a_(n-2)=G_(n-2)-b^-2 G_n+b^-2(2H_n-D_(n-2)).
This is a selected rational identity, with the remainder uniformly bounded rather than averaged over unrelated prime phases. It does not establish a bound on G_n or a_n themselves.

## SS-05 — The analytic frontier, with an explicit boundary order

By SS-03/04, a single selected estimate is sufficient and necessary:
    B^-2 A(1-1/B) -> 0 on B=2^j.                           (SS-SELECT)
Equivalently G can replace A. This is a boundary-growth statement for one holomorphic function with rational Taylor coefficients from the literal source. No identification of its complete analytic continuation or all local arithmetic realizations is required.

A stronger sufficient analytic result would be meromorphic continuation to a neighborhood of z=1 with at most a simple pole. If such meromorphic continuation exists, the pole order is at most two by the real radial bound; the double-pole coefficient is real nonnegative, and vanishes iff pi normality. Meromorphic continuation itself is NOT established, nor necessary for normality. More generally normality is equivalent to G(z)=o(|1-z|^-2) in any fixed Stolz cone including the radius. Indeed, normality implies ||(1-z) sum psi_n z^n||->0 by the partial-sum identity and |1-z|/(1-|z|) bounded; G is its complex bilinear square before multiplying by (1-z)^2. Same for primitive projection A. The converse follows on the real radius. Mere zero on an arbitrary complex approach curve is not certified.

A separate sufficient summability route: for t=-log(1-q) put p(t)=E_*(nu_q). It is nonnegative and uniformly Lipschitz on t>0. In fact w_n=(1-q)q^n has derivative w_n[-1+n(1-q)/q], so sum |dw_n/dt|<=2 using the geometric mean q/(1-q). Since |K_*|<=K_*(0)<1/6 by its positive Fourier series, the derivative of p is bounded by 2/3. Hence
    int_0^1 (1-q) A(q) dq < infinity
implies p(t)->0: otherwise disjoint fixed-width positive spikes yield divergent integral. Consequently pi is normal under this condition. This is sufficient, NOT claimed necessary (arbitrarily slow convergence may obstruct summability).

A Dirichlet formulation uses the literal signed anti-diagonal coefficients:
    Z(s)=sum_(n>=0) a_n/(n+1)^s, Re(s)>2
        = 1/Gamma(s) int_0^1 (-log q)^(s-1) A(q) dq.
For real s>2 the integral is nonnegative despite signed coefficients. A bounded liminf as s decreases to 2 implies by Fatou that int (-log q) A(q) dq is finite, hence the preceding sufficient criterion. The moment integral follows by absolute convergence when Re(s)>2. Ordinary convergence of sum a_n/[(n+1)(n+2)] is another sufficient condition: the integral through q=r uses this series with weights r^(n+1)[1+(n+1)(1-r)], decreasing in n to zero and tending to one as r->1 for each n. Summation by parts makes it a regular summation method. These are not Riemann zeta or RH claims; this source-defined Dirichlet function has an open boundary estimate. A mere vanishing normalized log-scale average need not exclude sparse spikes. This is a distinct potential analytic attack, not proof of the missing cancellation.

## SS-06 — Exact finite-observer capacity floor

For an atomic probability mu=sum_i w_i delta_(x_i) on the circle, combine all coincident atoms first. Let F(t)=mu([0,t])-t, with periodic jumps and slope -1 off the atoms in the finite case, and mean Fbar. Let m_i be the midpoint of F immediately before and after the jump of size w_i at x_i (at the seam use the periodic left limit). Then
    E(mu)=sum_i w_i^3/6 + 2 sum_i w_i (m_i-Fbar)^2.             (SS-FLOOR)
Proof in the finite case: E=2 int (F-Fbar)^2 by OP-06. The periodic increment of (F-Fbar)^3/3 is zero. The continuous downward integrals exactly balance the upward jump integrals. Integrating the square across each jump interval gives w_i^3/12 + w_i(m_i-Fbar)^2. Double the result. For countably many atoms approximate by retaining finite weights and placing the omitted mass at a single point, then let its mass vanish; cumulative functions converge uniformly, and bounded jump contributions pass by tail mass. Combining repeated weights only increases the cubic floor.

Thus E>=sum w_i^3/6, sharp for arbitrary finite prescribed weights: arrange consecutive cyclic gaps of length (w_i+w_(i+1))/2, making all jump centers equal. In particular N equal distinct atoms have minimum energy 1/(6N^2), attained by a uniform grid. For the actual Abel law,
    E(nu_q)>=(1-q)^2/[6(1+q+q^2)], G(q)>=1/[6(1+q+q^2)].
The selected positive analytic state therefore cannot be exactly Haar at any finite Abel scale. This floor vanishes at the needed rate and does not block normality. The exact second term quantifies the extra error above the finite clock-sampling floor; its vanishing is the selected occupation question, not automatic from the number of sampled clocks. The primitive sector can vanish already on some discrete translation-invariant laws; do not impose this total floor on E_*.

## SS-07 — Sharpness of scale coverage (changed-seed countermodel)

The bounded multiplicative gap hypothesis in SS-03 is essential for a universal certificate. If an increasing sequence B_j has unbounded successive ratios, there exists a nonnormal completed base-b orbit for which the same Abel samples still tend to Haar. Start with any normal reference digit sequence. Select disjoint gaps [B_(j_k),B_(j_k+1)] with ratios tending to infinity, and integers M_k=floor(sqrt(B_(j_k) B_(j_k+1))) so large that M_k exceeds twice the total of earlier M_i. Replace digits at positions M_k+1..2M_k by zero, retaining all others. On these shells the phase laws tend to delta_0: for any fixed d, all but d positions start at least d zeros. Thus the altered orbit is not normal.

At a sampled B_j, every edited block is either wholly earlier than the preceding sample boundary or wholly later than the next one. The total Abel time weight of earlier edits is O(M_k/B_j) for the last earlier block, tending to zero by the gap ratios and geometric growth. Future edit weight is <=q_B^(M_l) for the first future block, tending to zero since M_l/B_j->infinity. Early finitely many edits have vanishing weights as well. A digit change at position k alters earlier phases at n<k by at most (b-1)b^(-(k-n)). Summing these costs against w_n yields at most a constant times the weighted edit mass for q_B>=1/2, by the geometric sum with ratio 1/(b q_B)<1. Thus the two Abel laws have vanishing W1 difference at every sampled scale; the reference Abel laws approach Haar, and so do the altered samples. This is a single changed real seed, obtainable by choosing R_0=y-beta for the altered digit number y while leaving the four-pole recurrence unchanged. It is not an alternate literal zero seed. It is a direct obstruction to inferring all-scale selected normality from sparse good subsequences (including complete-cycle-zero bands such as #767 TC-04, without coverage or further transport).

## SS-08 — Literal terminal primary word and transfer to the prior frontier

At N=B ceil(log_2 B) (or any N/B->infinity with log N=o(B)), construct the common odd denominator L_N of the first N rational g(n). For every p^e||L_N compute the actual local residue
    m_p=[sum_(n:p|den g(n)) b^(N-n) num g(n) L_N/den g(n)]_(p^e),
    c_p=[m_p (L_N/p^e)^-1]_(p^e).
With S=b^N and a=[R_N]_S at the binary place, define
    v_N=[a-sum_p c_p (p^e)^-1]_S .
All modular inverses are in the displayed modulus. The exact CRT argument of #765 VT-05 gives w_N=[floor R_N]_S=[v_N+ell]_S, 0<=ell<omega(L_N); no global floor is needed to compute v_N. Here the modulus is b^N rather than the previous b^B and all N initial forces appear; the same proof applies verbatim. The completed orbit at n<N is within circle distance min(1/2,(1+ell+15T_N)b^(n-N)) of p_n={b^n v_N/b^N}. Since the primary addresses are <=8N, the sum of these bounds is O(log(2+N)) by splitting the geometric series at the first scale where its bound is >=1/2. Each Abel clock weight is <=1/B, and the missing tail mass q_B^N tends to zero. The raw law differs from completed by <=1/B as above. Therefore the exact rational terminal-word Abel probability
    lambda_(B,N)=sum_(n<N) (1-q_B)q_B^n delta_(p_n)+q_B^N delta_0
satisfies W1(lambda_(B,N),nu_B)=O(log(2+N)/B+q_B^N).
The same order bounds the error in E and E_* by kernel Lipschitz. With the displayed N, error is O(log B/B). This is the source-authenticated analytic transport, not an uncontrolled replacement by a typical word. A proof of E_*(lambda_(B,N))->0 at dyadic B suffices for SS-SELECT.

Combining SS-DOM with (SS-SEAM) and the inherited #768 CV-03/04 group definitions pays the sixteen conditional discrepancies: each odd clock label is one residue class mod16; both backward depths are fixed, and each conditional cloud is a fixed-stride window with Kdom bounded for large B. Raw-to-completed distance O(B^-2), bounded endpoint changes, and translation Lipschitz imply D_B(v_B)->0 once the scalar analytic gate is paid. For arbitrary B between two dyadic scales use the preceding dyadic B' and a progression within at most 5B' clocks; Kdom stays bounded. For the moment orbit of #764 the completed y_(k+1) differs by O(B^-1/4) in angular distance, hence O(B^-1/8) in Green norm. Apply SS-DOM to this window. Then the inherited delayed sieve and triangle inequality give
    M_B(eps)>= L-C B^(1/4)/(sqrt(eps)-sqrt(E(mu_B^moment)))^2
if the denominator before squaring is positive. Thus SS-SELECT pays the original many-delay objective on every shell, including non-dyadic shells. All these are implications from a still-open analytic estimate.

## SS-09 — Reproducibility, calibration, and verdict

Run python probe.py in this directory. This exact-rational probe has 36 small kernel/weighted jump-floor fixtures (including equal grids and arbitrary optimal weights), 23 genuine anti-diagonal/source defect checks, and five dyadic Abel calibrations through B=256 (up to N=4096 raw clocks). Phases are computed modulo the actual odd common denominator and rounded down on the 2^48 grid. Each geometric weight is rounded down independently to multiples of 2^-48, with omitted mass transferred to zero. For the infinite Abel law the deterministic E enclosure radius is 2/2^48 + q_B^N + N/2^48; for E_* multiply by 1+1/b. The receipt stores outward-rounded integer bounds in units 10^-12. Each exact grid energy is checked by the weighted jump formula. Each source prefix is also compared to a single exact terminal integer word reconstructed via modular binary residue and odd fraction, independently checked against the direct unwrapped recurrence. For B=16,32 additionally compute all actual local primary sums independently (237 and 435 registers) and check the no-floor word, omitted lift and paid coupling. The finite tests use N=16B for small uniform enclosure radii, not the asymptotic schedule N=B ceil(log_2 B) used for the theorem; neither is evidence about future shells. Changed-seed rational lock chosen near minus the finite authenticated endpoint gives a certified E>0.15 at B=64, while the selected E<0.00075. This is a finite control, not an asymptotic changed-seed normality claim. No pi digits imported. No full checkout, root/provenance/Lean campaign, independent referee, or independent proof assistant. No existing source changed. Classical context: Hochman, Ergodic Theory notes section 3.4, https://math.huji.ac.il/~mhochman/courses/ergodic-theory-2017/notes.pdf ; periodic L2 discrepancy and Bernoulli kernel, Nuyens et al., Optimal Point Sets for Quasi-Monte Carlo Integration of Bivariate Periodic Functions, section 2.3, https://people.cs.kuleuven.be/~dirk.nuyens/mcqmc2014_proceedings_preprints/233.pdf . The specific derivations above are self-contained using the inherited authenticated tail and Green identities. No claim of literature priority.

Ledger: SS-01 compact sufficiency proved in stated domain. SS-02 exact analytic instrument and bounded-tail sufficiency. SS-03/04 paper-proved positive domination and genuine source seam, conditional on previously proved source identity and Green norm. SS-05 equivalent analytic gate and sufficient summability criteria; boundary behavior OPEN. SS-06 exact finite observer floor. SS-07 changed-source obstruction proved. SS-08 authenticated transport and conditional implications to #768/#764. SS-09 exact finite measurements observed only. Selected SS-SELECT, D_B(v_B), M_B, TARGET PS, R0/R1, normality and RH remain OPEN.

## Fan-out — next discriminating probes, not simulated independent agent runs

1. ANALYTICA (priority): attack the actual signed rational anti-diagonal coefficients a_n of A(z); prove the double-pole-scale radial bound on dyadic q_B, or prove the sufficient convergent weighted coefficient sum / bounded Dirichlet boundary Z(s) at s=2. Do not assume meromorphic continuation or positivity of individual coefficients. A source-specific estimate must distinguish the changed-seed lock.
2. CHRONOS: exploit SS-SEAM's bounded forcing remainder and exact rational pair chronology; seek an analytic identity controlling the remaining primitive double-pole term. The homogeneous expanding solution depends on the initial seed; a recurrence-only argument must fail the changed-seed lock. Test the exact two-variable pair sums before collapsing the antidiagonal.
3. PRIMARIA: attack the exact weighted terminal lambda_(B,N) from the actual local m_p and binary a, with paid omitted-lift and geometric tails. Use #767 TC-03 signed ternary overlap with positive Abel weights if useful; full-cycle cancellation on sparse bands is insufficient by SS-07. Retain complement and actual clock.
4. SUFFICIENTIA: formalize the compact target-factor theorem and finite robust probe selection, with explicit effective compactness hypotheses if claiming a computable policy. Distinguish observation equivalence, viable compatible paths and actual selection. Seek minimal sufficient projections rather than full carrier separation.
5. CRUCIBLE: independently review positivity and domination constants, complex bilinear vs norm distinction, weighted jump floor (including collisions and seam), dyadic coverage and sparse-gap counterexample. Reimplement the rational probe; hold out non-dyadic scales and other real seeds. Do not promote finite measurements to asymptotic claims. Transfer only proved selected estimates through SS-08.
