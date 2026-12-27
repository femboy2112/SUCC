# PRINCIPIA LIMITIS CAUSALIS
## Uncut chronological Gamma, primitive resonances, quantized Borwein–zeta vacuum capture and causal normalization

**Research-only continuation of #1108**, remote 651438874de5af551cd3b7093b4218c50f4515c7; local c12080093e17af549736bc6f6fd574696bda72f7; identical tree 1cbd936ac3d44418c212da8d33eb1c5eb1bbd1fa. This packet also records the previously uncommitted Borwein, chronological zeta, and lambda-calculus correspondence. No inherited source rewritten. See SOURCE_BLOBS.

**Steelman:** an observer above the actual chronological reductions should resolve vacuum, finite nontrivial recurrence, and escape; the arithmetic residue is quantized, so a sufficiently sharp analytic estimate forces finite capture. **Crucible:** retain all carry, distinguish observed beta microsteps from completed arithmetic operations, finite window from an actual infinite orbit, cyclic pole from loss of localized mass, signed residue from smoothed phase. **Verdict:** exact spectral trichotomy, a quantitative sufficient root test, a finite period guard and an exact heat-trace discriminator. Neither the required selected energy inequality nor global well-founded recursion is established.

Notation: T is the positive odd accelerated Collatz map, T(y)=(3y+1)/2^a with a=v2(3y+1); no root cut in the dynamics of LC-01..04 (T(1)=1), explicit root cut in the normalization evaluator. n counts accelerated turns, V=sum a counts binary removals, n+V is ordinary first-hit runtime where applicable. Beta microstep counts depend on interpreter. q in (0,1) is observer discount; alpha>0 is chronological Gamma shape; s is the independent complex spectral-zeta variable. R=2^V/3^n is inverse real slope. No BBP clock identity or causal-physical claim.

## LC-01 — Uncut Gamma observer and the primitive spectral trichotomy [PROVED LOCAL]

For any deterministic map T on a countable state space, and an initial point x, let e_j=e_(T^j x) in the orthonormal state basis. Define

    w_(alpha,q)(j)=(1-q)^alpha (alpha)_j q^j / j! ;
    A_(alpha,q,theta)(x)=sum_(j>=0) w_(alpha,q)(j) exp(-i j theta) e_j.

This is exactly GC-02's normalized age kernel. It is an absolutely convergent vector in l1, hence l2, for fixed 0<q<1 and alpha>0. The pushforward of T is a contraction on l1 (not necessarily a bounded operator on l2 for an infinite inverse-degree graph); the orbit-vector expression does not require l2 boundedness of the global transfer. At theta=0 the vector is positive, total l1 mass 1. No random model of the selected Collatz word.

If any state repeats, determinism gives a unique first transient length tau and primitive period p>=1, with all transient and cycle states distinct. Otherwise the trajectory has pairwise distinct states and leaves every finite subset permanently. For an actual lasso let c_r=T^(tau+r)x, r=0..p-1, omega_k=2 pi k/p, psi_k=(1/p)sum_r exp(-i omega_k r)e_(c_r). For n>=tau,

    e_n=sum_k exp(i omega_k(n-tau)) psi_k.

The omitted initial finite terms vanish in norm as q rises to 1 at fixed alpha. Each forward Fourier mode is hit by the native GC response

    sum_j w(j) exp(i j(omega_k-theta))
       = ((1-q)/(1-q exp(i(omega_k-theta))))^alpha.

This follows from the binomial series with its branch continued from q=0. The multiplier tends to 1 at exact resonance, zero elsewhere. Hence the twisted limit in l2 is exp(-i omega_k tau)psi_k at theta=omega_k modulo 2pi and zero off all such frequencies. Untwisted mass tends to the uniform cycle vector. The phase tau is retained, not a new independent choice. Primitive cycle period p produces all p-th roots of unity as modes, with their divisor-order harmonics; a scalar observable may annihilate some modes. For ordinary Collatz the known root cycle has period 3; the accelerated odd root is a fixed point. Sampling raw beta microsteps or retaining all accumulating history as the state is not this observation map.

For escape, all e_j orthogonal:

    ||A_(alpha,q,theta)||_2^2=sum_j w(j)^2<=max_j w(j).

Uniform max_j w(j) tends to zero: by Fourier inversion each coefficient is bounded by the integral average of |(1-q)/(1-q exp(i omega))|^alpha. The integrand is <=1 and tends to zero almost everywhere. Dominated convergence proves the limit for every fixed alpha>0. At shape 1 the norm squared is exactly (1-q)/(1+q). The untwisted l1 mass stays 1; this is escape of localized spectral weight, not disappearance of the state or root absorption. Zero twisted signal may also be off-resonance, so use theta=0 to distinguish escape from recurrence on this complete state basis. Noncompact observables can fake arbitrary periodic signals along an injective orbit, and a global operator may have additional continuous spectrum; no general claim that all its spectral poles are cycle poles. In this precise orbit observation, the l2 limit energy is 1/p on a lasso, 0 on escape. Since the only positive odd fixed point solves (2^a-3)x=1 and is x=1,a=2, limit energy 1 is equivalent to root capture. All-integer root capture is still open.

## LC-02 — Exact finite-discount collision law, lag returns and runtime [PROVED LOCAL]

For alpha=1, put E_q=||A_(1,q,0)||_2^2 and b_q=(1-q)/(1+q). Escape gives E_q=b_q. On a lasso with first-repeat marks (tau,p), point masses are

    (1-q)q^j for 0<=j<tau;
    (1-q)q^(tau+r)/(1-q^p) for 0<=r<p.

Squaring and summing the disjoint masses gives the exact law

    E_q=b_q[1+2 q^(2 tau+p)/(1-q^p)].

Thus a strict excess over b_q certifies repetition, not necessarily root. E_q is strictly decreasing in tau and p separately at fixed q. For p=1 the excess is (1-b_q)q^(2 tau). The vacuum readout is

    V_q(x)=<e_1,A_(1,q,0)(x)>=q^tau if root occurs, else 0,
    tau=log(V_q)/log(q) when V_q>0.

The exponent is the exact first accelerated root time. At other shapes the root readout is the corresponding negative-binomial tail, not a monomial. Ordinary first-hit runtime is n+V, not n, from PP; sample the ordinary map or lift by the actual binary weight journal to obtain its separate generating function. The localized lag-return statistic

    L_(q,k)=(1-q)sum_(j>=0) q^j 1[T^(j+k)x=T^j x], k>=1,
            =q^tau if p divides k and a lasso exists, otherwise 0.

A return before tau contradicts minimality, and the periodic suffix repeats at precisely multiples of p. The entire lag spectrum characterizes tau and p whenever repetition occurs, while mass at root distinguishes the fixed point. Compare LC-03's finite cycle guard, not an external stopping oracle.

Gamma finite-window arithmetic: for positive integral alpha, rational q, states x_0..x_(N-1), evaluate weights from actual GC.coefficients, keep p_z=sum observed weights for z and unassigned tail t=1-sum p_z. Then

    sum_z p_z^2 <= E_(alpha,q) <= sum_z p_z^2+2t max_z p_z+t^2;
    p_1 <= V_(alpha,q) <= p_1+t.

The lower bound uses nonnegative coefficients, upper follows by putting at most t extra mass in any maximum observed cell, sum of tail squares <=t^2. Bounds hold for all unknown continuations (not claiming every abstract extremizer is a lawful continuation). No infinity replaced with a finite spectral measurement. If the observed prefix is pairwise distinct, the lower bound at shape 1 is a strict partial sum below b_q: a positive-collision certificate from this naive finite-window lower bound necessarily requires actual repetition or additional arithmetic information. On p-cycles, the exact normalized age-residue vector at shape 1 is (1-q)q^r/(1-q^p), r=0..p-1; at integer shape alpha its cyclic alpha-fold convolution agrees with the GC normalized kernel (generating functions modulo z^p-1). The finite window kernel and synthetic p-cycles are checked independently by rational tail bounds; synthetic cycles are not claims of actual Collatz orbits. A fake residue-only equality x_i≡x_j mod81 can turn an escape into apparent recurrence; keep signed differences and bounds as LC-06.

## LC-03 — Arithmetic short-period guard and rigorous finite-discount capture threshold [PROVED LOCAL / FINITE COMPUTER CERTIFICATE]

Let a hypothetical primitive positive odd nontrivial cycle of length p have minimum m. All cycle entries are ternary units, m>=5. Using the exact DB affine ratio and rho_j=1+1/(3x_j), with full positive carry,

    2^V = 3^p product_j rho_j,
    3^p < 2^V <= (3m+1)^p/m^p.

Let P_min=2^bit_length(3^p), the smallest power of 2 strictly above 3^p. Thus m must satisfy

    P_min*m^p <= (3m+1)^p.

The ratio on the right after division by m^p is decreasing in m and tends to 3^p<P_min. Exact exponential search followed by bisection yields a finite maximum candidate integer M_p, checking the inequality at M_p (if positive) and its failure at M_p+1. This is an elementary bound for any chosen p, not a novel world-record cycle lower bound. It does not assume the existence of a cycle, independence, or cancellation of carry. DB-03's sharper distinct-occupation envelope can reduce the bound further; unnecessary for this finite scope.

For p<=4096, exact enumeration of M_p yields max M_p=1,505,448 at p=3631. Every odd ternary-unit seed 5<=m<=that maximum was replayed under literal T up to its first strict descent or return, capped at 4096. A cycle minimum of period <=4096 must return by that cap without strict descent. All 501,815 eligible minima have a strict descent, max required turns 141. No unresolved or returning seeds. This **self-contained finite computer certificate excludes nontrivial primitive accelerated periods 1 through 4096**. It is not a global estimate of nontrivial cycle minimum, not a claim of novel external record and not a proof of Collatz. The caps, exact checks and digest are transparent.

Therefore with p_*=4097, if the actual selected trajectory has

    E_q > b_q[1+2 q^p_* /(1-q^p_*)],

it cannot escape or be a nontrivial cycle, so must hit the root. The inequality uses a strict sign because equality is possible in the abstract p_*,tau=0 model. In the infinite-observation limit, it suffices that limsup E_q>1/4097. This spectral threshold reduces the desired proof to a concrete lower estimate on native collision energy. At fixed q it is NOT a necessary condition for root capture: root paths with sufficiently long transients fall below it. Indeed construct arbitrarily deep known root paths by inverse transport: for any positive odd unit y choose a>=3 with 2^a y≡1 mod3 but not mod9. Two of the three allowed parity classes mod6 satisfy this; x=(2^a y-1)/3 is a positive odd unit >y. Starting at 1 yields a strictly increasing inverse path of arbitrary length, exact first-hit accelerated time i at depth i. For fixed q, V_q=q^i ->0 and E_q->b_q even on these proved terminating seeds. A uniform margin over b_q at fixed q is REFUTED, not just unverified. Adaptive clocks or a selected finite bound are essential.

A finite-window spectral estimate exceeding the threshold is sound via LC-02. The tested bank of known finite root paths checks the formula, but a naive prefix-only collision estimate cannot certify unseen future collision as noted above. A novel proof would require a structural estimate beyond finite horizon, e.g. guaranteed localized mass or selected root-conductor capture. Neither the period guard nor the spectral identity supplies it.

## LC-04 — Signed convolution wrappers and recursive Borwein vacuum [PROVED LOCAL]

With R_j=2^V_j/3^j, R_0=1, the actual affine cascade gives

    R_n x_n = x_0 + sum_(j<n) R_j/3.

The raw widths R_j/3 are rational. If one uses a one-sided uniform aperture [0,R_j/3] for that positive carry, its characteristic function is exp(i R_j t/6)sinc(R_j t/6). The first raw layer with R_0=1 has first zero at 6pi. This is a spectral scale, not a claim that any rational width equals pi or that all layers share that scale.

Bipolar root-centered wrapping: set k_0=x_0-1 and for i>=1

    k_i= R_(i-1)(4-2^a_i)/3;
    G=sum_(i:k_i>0) k_i; N=sum_(i:k_i<0) (-k_i).
    G-N = R_n(x_n-1).

This follows by subtracting R_(i+1) from R_(i+1)x_(i+1). The a=1 branch adds positive layer, a=2 no signed kick, a>=3 negative layer. At the odd root thereafter all a=2, so G,N remain fixed in this reference frame (R grows). Positive widths b_i=k_i>0 include the seed displacement. Negative widths c_i=-k_i>0 retained as separate lanes; in an alternative aggregate aperture use their sum N. The selected arithmetic is exact, the independent uniform box variables below are a deliberately constructed **continuous aperture**, not a probabilistic law on Collatz. Their convolution f has support [-G,G] and gives positive mass to every open interior interval. At each positive layer convolve with the uniform density on [-b_i,b_i] (recursive nested real integration); negative layer extends the containment window [-N,N].

    B_n=(2N/pi) integral_0^infty sinc(N t) prod_i sinc(b_i t) dt
       = measure_f([-N,N]).

For N>0 and at least one positive width, this follows from Fourier inversion of convolution by an additional normalized uniform box, evaluated at zero; the product is absolutely integrable (>=2 sinc factors). Set B_n=0 when N=0<G; root starting at 1 gives empty widths, degenerate point mass and B_n=1. Since 0<=N<=G on every legal history, B_n=1 iff N=G iff x_n=1. Near the support boundary where delta=G-N>=0, the exact truncated-power law, m=#positive layers, is

    1-B_n = (2/(m! prod_i 2b_i))
              sum_(J subset of {1..m}) (-1)^|J| (delta-2 sum_(i in J)b_i)_+^m.

This follows by translating each uniform variable to a vertex of the box, computing simplex volume and removing violated upper faces by inclusion-exclusion; symmetric two tails. In particular if 0<=delta<=2 min b_i, only the empty subset contributes, giving an arbitrarily small high-order spectral defect even for nonzero delta. Exact tests use small dimension; no floating cancellation as an arithmetic certificate. The polynomial spline relation is the continuous counterpart to CTn's carry-preserving finite aperture. The all-1 word from PP with x=2^(r+1)-1 gives N=0 and unbounded output after r turns; no monotone collapse simply from greater wrapping depth. Growth may add convolution support while contraction expands the aperture, and a smooth limiting defect can approach zero without a finite zero unless a quantized bound is proved.

## LC-05 — The chronological zeta, Mellin Gamma and quantized heat-trace separator [PROVED LOCAL]

Classical Euler sine product (NIST DLMF 4.22.1, https://dlmf.nist.gov/4.22.E1) yields for |t|max b_i<pi

    log prod_i sinc(b_i t)
       = -sum_(k>=1) zeta(2k) t^(2k) M_(2k)/(k pi^(2k)),
       M_p=sum_i b_i^p.

Expand log(1-z) at the origin and interchange the absolutely convergent sums; finite number of widths. The first coefficient -M_2/6 is the original SUCC zeta(2)/pi² normalization, followed by -M_4/180, -M_6/2835. This is a functional identity, not an assertion that b_i are analytic zeta zeros.

The positive sinc zeros with multiplicity have spectral zeta pi^(-s) zeta(s) sum_i b_i^s (Re s>1). Define the signed zeta

    Xi_n(s) = pi^(-s) zeta(s) [sum_i b_i^s - sum_i c_i^s].

Alternatively replace negative widths by a single aperture N (when positive). Both choices have the same residue, not the same higher regular terms. By the classical simple zeta pole at 1,

    Res_(s=1) Xi_n(s)=(G-N)/pi = R_n(x_n-1)/pi.

Thus pole removal is equivalent to root capture. At root the regular limit (1/pi)[sum b_i log b_i - sum c_i log c_i] survives; with aggregate N, replace the second sum by N log N, and zero-width terms are omitted. This is history-sensitive but the multiset alone forgets order, so signed ordered source journal mandatory. No implication for RH. For analytic Gamma use Poisson trace K_b(t)=sum_(ell>=1) exp(-ell pi t/b)=1/(exp(pi t/b)-1). Termwise positive or absolutely convergent Mellin for Re s>1 gives

    integral_0^infty t^(s-1) [sum_i K_b_i(t)-sum_i K_c_i(t)] dt
       = Gamma(s) Xi_n(s).

The analytic Mellin variable s differs from chronological shape alpha.

**New quantitative bridge.** Use dimensionless epsilon=pi t and F(epsilon)=sum_i 1/(exp(epsilon/b_i)-1)-sum_i 1/(exp(epsilon/c_i)-1), with negative widths individual or aggregate. For z>0,

    1/z - 1/2 <= 1/(exp(z)-1) <= 1/z.

Upper bound e^z>=1+z. Lower follows (1/2)coth(z/2)>=1/z from tanh(u)<=u for u>0. Let m_+,m_- count nonzero widths in the corresponding lists. Hence

    -m_+ epsilon/2
      <= epsilon F(epsilon) - (G-N)
      <= m_- epsilon/2.

Take epsilon=2 R_n/(m_++m_-+1). Then

    | epsilon F(epsilon)/R_n - (x_n-1) | < 1.

For n>=1, or an initial seed other than 3 (positive odd), a nonroot has x_n-1>=4, while a root has zero. Thus the independently enclosed spectral value S=epsilon F(epsilon)/R_n separates the cases:

    S < 2  iff root,
    S > 2  iff nonroot,
    root implies S < 1, nonroot implies S > 3.

Initial x=3 has gap 2 and is deliberately excluded from this separation theorem until it takes the first step. This is a genuine finite-frequency discriminator, not a limit requiring infinite analytic resolution. The code computes the trace from width lists via exact rational Taylor enclosures for exp(z): for partial S_m and term t_(m+1), upper remainder t_(m+1)/(1-z/(m+2)) when z/(m+2)<1; monotone inversion encloses 1/(exp(z)-1). For large z use [0,1/z]. The small-z Taylor interval is outward-rounded to a rational grid of tolerance/4 after reaching width <=tolerance/2. Each box interval width <=1/64, so the scaled signed enclosure additional width <1/32 (epsilon/R=2/(m+1)). Decisions use only rational arithmetic and exact widths, never direct endpoint gap as sign input. The actual analytic estimate that forces S<2 on a future selected trajectory is still unknown. The pointwise theorem makes the necessary accuracy explicit: an estimate in an unscaled norm is not enough.

## LC-06 — Authentic computational Gamma, Talisman and native anchor bridge [PROVED LOCAL]

The ordered integer signed forces are

    f_0=x_0-1;
    f_i=3^i k_i = 2^V_(i-1)(4-2^a_i).
    [GC.T_1(3) f]_n=3^n(G-N)=2^V_n(x_n-1).

The inverse order -1 returns every f_i. At positive integral moment p, split signed lanes f_(i,+)=3^(ip) max(k_i,0)^p and f_(i,-)=3^(ip) max(-k_i,0)^p. Use actual GC.T_1(3^p) then divide row n by 3^(np) to recover each prefix moment. Arbitrary rational finite Gamma orders use GC.apply and inverse with signed complementary lanes intact. This is exact diagonal change of basis, not inventing a new BBP radix; p is moment degree. Analytic Mellin/chronological linear transport commute for finite histories when applied to the same marked stream; nonlinear products cannot be independently smoothed before multiplication (GC-04 common-history condition). Finite log expansion coefficients are rational because zeta(2k)/pi^(2k) is rational; no numerical zeta evaluation used in sign decisions.

On positive odd ternary units use authentic PP.anchor_bridge and DB aggregate (canonical 21-root and signed fold). DB normalized Z=(2^V/4^n)(x_n-1), so LC residue numerator G-N=(4/3)^n Z; DB's actual margin, clock boundary B=V+a_0-a_n and all anchor folds unchanged. TC is not invoked on domain-excluded seed multiples 3; raw LC extends there. For selected finite increments the integer residual 3^n(G-N) is read through authentic DB.masked_seam with same-source born 81 aperture, signed magnitude bound and sufficient binary precision. The actual four-lane BBP source row is not reconstructed from invented data. Aliases +/-81 give zero odd residue and nonzero signed CRT decode. Such alias controls also show why finite residue-only observation is not exact state collision. No claim phase data by itself produce the selected estimate.

## LC-07 — Lambda representation and finite causal normalization [PROVED LOCAL / TESTED MODEL]

Integer shape alpha is Church iteration of F_q=(I-qL)^(-1) on a finite history. With finite nilpotent L, general shape is the truncated polynomial (I-qL)^(-alpha), semigroup and inverse inherited from GC. It is not fractional beta reduction or an analytic continuation of syntax. In dimension 3, F_q: (a,b,c)->(a,b+qa,c+q(b+qa)). Pure untyped lambda implementation of Church naturals, addition, multiplication and triples, with de Bruijn indices, capture-avoiding substitution and leftmost normal-order reduction, computes shapes 0..3 at q=1,2,3 on initial (1,2,1); results match actual Gamma coefficients. q=3 results (1,2,1),(1,5,16),(1,8,40),(1,11,73); beta steps on this encoding 2,82,207,377. Counts not equal to arithmetic runtime. General signed rational channels can be represented by pairs of integer numerators/denominators; tests only natural triple. Omega -> Omega is the hostile normalization control.

The causal recurrence y_j=f_j+q y_(j-1) unfolds only earlier ranks, so the first-order dependency expansion terminates by multiset order on natural ranks; with total arithmetic and simply typed finite lambda compilation, strong normalization follows. This does not prove unrestricted beta strong normalization from causality. Classical Church-Rosser and simply typed strong normalization (Cornell CS6110 lecture 22, https://www.cs.cornell.edu/courses/cs6110/2023sp/lectures/lec22.pdf), normal-order normalization (Harvard CS152 lecture 7, https://groups.seas.harvard.edu/courses/cs152/2021sp/lectures/lec07-lambdacalc.pdf). In an untyped root-cut normal-order macro interpreter C=Y(lambda r. lambda x. IF(ISONE x,ONE,r(T x))), with total natural encodings of T and lazy conditional, C on a closed positive Church numeral has normal form ONE iff the root is reached. Each normal-order nonroot macro iteration computes one total T and unfolds again. Otherwise normal-order diverges and by standardization there is no beta-normal form. This is a weak-normalization equivalence, not implemented as an unbounded oracle and not a proof of strong normalization; root-uncut recursive evaluation may unfold forever even at 1. LC-01 observers operate on completed arithmetic steps, not beta microsteps or ever-growing marked syntax.

Proof-relevant normal form: a finite selected word compiles to the affine mark (P,H,C,labels), with updates (2^a P,3H,3C+P,labels++a), and exact evaluation (Hy+C)/P. Distinct histories sharing endpoint may normalize to different proof records, but their endpoint projections agree. PP's co-terminal certificate Join(x,z) supports the well-founded recursion type prod_(x>1) sum_(0<z<x, z odd) Join(x,z). If inhabited, strong induction proves all odd roots and hence all positive roots. PP's finite cylinders provide partial inhabitants only. General causal rank remains open.

## Frontier

LC-03: prove a native selected adaptive-discount lower bound strictly exceeding the cycle/escape threshold; no uniform fixed-q positive margin possible. LC-05: prove that some finite selected spectral trace falls below the quantized vacuum threshold 2, using authenticated Gamma compensation and retained Talisman carry. LC-07: construct a well-founded proof term covering all positive stabilizing PP addresses. These are equivalent or sufficient pathways with explicit obstructions; no universal convergence, cycle exclusion beyond the stated period cap, or proof of Collatz claimed. A genuine new estimate would be the next verdict-changing result.
