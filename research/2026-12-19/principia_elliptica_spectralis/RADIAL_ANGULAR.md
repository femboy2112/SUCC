# PRINCIPIA ELLIPTICA SPECTRALIS III — native radial–angular rigidity

2026-12-19 · additive donor on PR #976, parent fc7d169b44699622322016c003dfef0fd7e019fe. Main XXXI 58fc90ef; Main XXXII #975 bd8057da, observed open and unmodified. Do not merge automatically. Continuation of [SIGNED_SHEAR.md](SIGNED_SHEAR.md) and [ELLIPTIC_SOLENOID.md](ELLIPTIC_SOLENOID.md). No core, archive, global ledger, registry, or integration changes.

**Verdict.** The author's conjecture that a radial resize is informationally load-bearing survives an exact and sharp global cone inequality, all-time detection of the entire inherited endpoint-matched counterfeit family, an endpoint-anchored multiplicative history identity, and a two-parameter critical-resolution limit. An independent arithmetic cut gives genuine quantitative *full-period character-averaged* cancellation on the selected BBP orbit, with an exact M=1 negative control that cancels even better by that measure but resonates at every fixed character. A log-sized lag ladder reduces the selected fixed-frequency target to a finite-frequency family within the native O(N²) aperture. That ladder is **OPEN**. The paper does not establish fixed-frequency Weyl decay, pi normality, RH, Collatz, or a canonical CUCC action.

## 0. Live source map and crucible

No synthetic arithmetic was inserted. Preserve the literal zero seed, plus sign, selected sum and Gaussian solenoid in Round II. Inherited references: BBP natural carrier and internal matrix walk at the pinned parent; #309 original atom compiler; [SHARP_CONDUCTOR_GROWTH.md](../../2026-10-30/arithmetic_barrier/SHARP_CONDUCTOR_GROWTH.md) CG-01 for denominator growth and its prime-packet argument. The fresh-prime step below is a simple one-pole specialization of inherited prime survival, and finite-period orthogonality is classical; we do not assert novelty of either. The source-specific cone and critical radial profile are new derivations in this packet, not historical priority claims.

Steelman: angular direction alone loses a scalar; the correction must be a coupled ratio, not a second unrelated clock. Rival A: direction, endpoint shear and Gram are enough; rival B: a source-weighted metric retained under transport is needed. Prediction: A admits all inherited rational angle counterfeits; B must discriminate each by joint ratios, with a signed defect and a declared resolution law. Cheap falsifier: a decreasing endpoint-normalized likelihood ratio whose two induced signed ratio shifts have the wrong sign or violate the cone. Profound target: an actual selected phasor bound, not merely source authentication or Haar ensemble mixing. For the latter, the complete fixed-frequency control M=1 is the hostile null.

Orthogonal cuts: (i) likelihood-ratio tilt and sharp cone — changes observable and invariant from pointwise angle to adjacent *joint* moment transport; (ii) prime denominator marks and full-period dual averaging — replaces analytic amplitude and single-point phase estimation by exact denominator localization and dual orthogonality; (iii) lag ladder — replaces instantaneous source alignment by selected temporal autocorrelation. None presupposes the missing fixed-h bound. The first is the principal reframe; the latter two delimit what actually cancels and what must still be shown. The source-identity and arithmetic routes share the original forcing, not independent truth witnesses.

## 1. RAD-01 — the sharp radial–angular covariance cone

Retain notation A=2−x², B=x²−2x+2, H=1/(AB), g=1−x²+x³/2, S=(1−x)H, D=gH (D is contrast, not the original atom label). For x∈[0,1] define a=S/D=(1−x)/g, y=x⁸. For n≥0,

    s_n=∫ x^(8n) S dx,   d_n=∫ x^(8n) D dx,
    A_n=s_n/d_n,        Q_n=d_(n+1)/d_n,
    dμ_n=x^(8n)D(x)dx/d_n.

Here A_n is an angular slope rather than an angle measured in radians, Q_n is a positive dimensionless radial moment ratio, E_n denotes μ_n expectation. All integrals in this paper have limits 0,1 unless otherwise stated. D is positive continuous, D(1)=1/2. The same theorem will hold for any positive continuous common weight instead of H, including the actual forcing measure (16−x^8)D, with its n shifted by one.

The original carrier supplies exactly A_n=E_n a, Q_n=E_n y. Under arithmetic time n→n+1 the Radon–Nikodym multiplier is y/Q_n. Thus

    ΔA_n = Cov_n(a,y)/Q_n,
    ΔQ_n = Var_n(y)/Q_n >0.                       (1)

This is an exact transport identity, not an estimate with an arbitrary norm. To sharpen SS-01, observe

    −a'(x) = [(1−x)^2+x²(3/2−x)]/g².
    d(x^(5/2) g)/dx = x^(3/2)(5/2−(9/2)x²+(11/4)x³)>0

on (0,1]: the bracket decreases there and at 1 is 3/4. Hence x^5 g² ≤1/4. The numerator of −a' is ≥x²/2, giving −a'≥2x⁷, strictly on (0,1). Consequently the function f(y)=a(y^(1/8))+y/4 is strictly decreasing on [0,1] (continuous at 0), and a(1)=0. The slope at y=1 is exactly −1/4. By the independent-pair covariance identity, Cov_n(f,y)<0 and

    A_n > (1−Q_n)/4,
    A_n−A_(n+1) > (Q_(n+1)−Q_n)/4 > 0.            (2)

In particular the sharp cone holds for every n, not just in asymptotics. The slope quotient −ΔA/ΔQ=−Cov(a,y)/Var(y) is strictly greater than 1/4. For each fixed smooth positive endpoint weight it tends to 1/4: expanding a=2(1−x)+O((1−x)²), y=1−8(1−x)+O((1−x)²) and using the endpoint moments from SS-02, covariance =−16 Var(1−x)+O(n^−3), variance =64 Var(1−x)+O(n^−3), Var(1−x)~1/(64n²). Thus no larger universal (or authentic all-time) constant is possible.

Coordinate warning: in a complex lift z=D+iS, z'/z=(log|z|)'+i(arg z)' and common multiplication by k(x)>0 changes only its real part by k'/k. Q_n tracks moments of the contrast intensity D, not Euclidean |z|. The two are exactly related via |z|=D sqrt(1+a²); equation (1) is source-weighted, not a claim that moments of the modulus are equal to d_n.

## 2. RAD-02 — every inherited angular counterfeit is directionally detected

Round II uses u=x−x²/2, v=x²/2, H_M=(1/4)∑_{j<M}∑_{k=0}^j u^k v^(j−k), rho_M=(M+2)/2^(M+1), k_M=H_M/[(1−rho_M)H]. In this paper M≥1. Set S_M=k_M S, D_M=k_M D. The two sources have the same a and the same endpoint normalization.

For fixed x, tau_M=1−H_M/H is the probability mass {K+L≥M} for independent geometric variables on {0,1,...} with P(K=k)=(1−u)u^k and P(L=l)=(1−v)v^l. Both u,v increase strictly on (0,1), and the geometric tail is increasing in either parameter (strict for positive u,v and M≥1). For example condition on L, then P(K≥M−L)=u^(M−L) when L<M, and 1 otherwise. Thus tau_M strictly increases on [0,1], reaching rho_M at 1. Therefore k_M=(1−tau_M)/(1−rho_M) is strictly decreasing, k_M(1)=1, k_M>1 for x<1. This is the previously missing radial orientation, not an imposed scalar.

Let A^M_n,Q^M_n be ratios using S_M,D_M. They are expectations of the unchanged a,y under μ_n tilted by k_M/E_n k_M. Exactly

    A^M_n−A_n = Cov_n(a,k_M)/E_n k_M >0,
    Q^M_n−Q_n = Cov_n(y,k_M)/E_n k_M <0.           (3)

Since f(y) and k_M are both strictly decreasing in y, Cov_n(f,k_M)>0. Combining gives the global transverse cone

    A^M_n−A_n > (Q_n−Q^M_n)/4 >0.                  (4)

This holds at EVERY n≥0, M≥1 and for the actual weighted forcing counterpart. More generally (3)–(4) hold for every nonconstant positive decreasing continuous common resize, with inequalities reversed for increasing resize; constant scale is invisible to both ratios. A nonmonotone resize is not covered by this cone. One must not claim that one finite observation identifies an arbitrary positive weight.

For further finite calibration, at x=1 the geometric-tail derivative in the v direction is half the total derivative along u=v=p. The latter tail is (M+1)p^M−Mp^(M+1). Since u'(1)=0, v'(1)=1,

    k_M'(1)=−λ_M,     λ_M=M(M+1)/(2^(M+1)(1−rho_M)).

The endpoint covariance calculation (same bounded remainder as §1) gives, for FIXED M,

    n²(Q_n−Q^M_n) → λ_M/8,
    n²(A^M_n−A_n) → λ_M/32.                       (5)

These identities are separate from the growing-M limit below: fixed-depth estimates cannot be used uniformly at M comparable with n.

## 3. RAD-03 — endpoint anchor, exact historical product, and seed reconstruction

For any continuous positive D, d_n~D(1)/(8n). Since d_n=d_0 ∏_{j<n}Q_j,

    d_0 = lim_(n→∞) D(1)/(8n ∏_{j<n} Q_j).

Thus the complete radial history with an endpoint anchor (not a hidden seed) recovers the normalization. A_n and Q_n together recover all s_n,d_n. Uniqueness follows by pushing forward measures under the homeomorphism x→x⁸; equality of moments gives equality on polynomials, then continuous test functions by uniform polynomial approximation on [0,1], and hence equality of measures. With continuous densities they are pointwise equal. Equivalently, if the entire a(x) is supplied, radial moments alone plus endpoint scale suffice to determine S. This is injectivity, not a stability theorem or a proof of cancellation. Even a single *fully* authenticated pair (A_0,d_0) already contains the selected analytic seed.

For the inherited controls, d^M_n/d_n=E_n k_M→1; by (3) this ratio strictly decreases. For finite J the exact product is

    ∏_{j<J} Q_j/Q^M_j = (d^M_0/d_0)/(d^M_J/d_J).    (6)

Letting J→∞ gives d^M_0/d_0=∏_{j≥0}Q_j/Q^M_j. Every log summand is strictly positive; the log sum converges. For L_M=sup|k_M'| finite, the residual logarithm at J is ≤log(1+L_M E_J(1−x))≤8L_M/(8J+2), by D≥1/8 and D≤1. Thus for fixed M the finite signed product has an explicit tail bound, without absolute phase information. With alpha=s_0=pi/16, alpha_M=s^M_0,

    log(alpha_M/alpha)
      = log(A^M_0/A_0) + ∑_{j≥0}log(Q_j/Q^M_j)
      =: B_M >0.                                  (7)

This is the requested algebraic movement of the coupled history to the front, with an exact multiplicative scalar. The original recurrence gives

    U^M_n−U_n = 16^n alpha (exp(B_M)−1) − (s^M_n−s_n).   (8)

In particular the true spectral discrepancy is the phase exp(2πih times (8)), not B_M alone. An arbitrary common scale k≡c has no ratio signal and changes the seed; the endpoint anchor forbids c≠1. An unknown finite-window metric may match the ratios approximately and still have a large unwrapped error after multiplication by 16^n. Equation (7) is precisely the information described by the radial-history defect of SS-07, not a new source of absolute phase decay.

## 4. RAD-04 — the matched-resolution lamp (growing M and n)

Let n,M→∞ with M/n→c∈(0,∞). Set z=8n(1−x) and b=c/4. Under μ_n, z converges to Exp(1), with density bounded by 8 times a bounded constant times e^(−z): the density is x^(8n)D(x)/(8n d_n) and 8n d_n→D(1)>0. Also n a(x)→z/4, n(1−x^8)→z, dominated by z/4 and z respectively (g≥1/2 and Bernoulli inequality). This licenses the following joint, weighted limit, not just a pointwise one.

At x=1−z/(8n), the omitted mass relative to its endpoint value can be written

    tau_M(x)/rho_M =
      4(1−u)(1−v) E[(2u)^(J−K)(2v)^K],

where under the endpoint conditional tail J≥M, P(J=j)∝(j+1)2^−j and K is uniform on {0,...,J}. Here J−M is tight uniformly in M (its tail is bounded by a constant times (l+1)2^−l). Hence J/M→1 in probability and K/J converges to the uniform law on [0,1] by elementary Riemann sums. For fixed z, 2u=1−(1−x)², 2v=(1−z/(8n))², so (2u)^(J−K)→1 and (2v)^K has limiting mean ∫_0^1 exp(−bzt)dt. All factors are bounded by one inside the expectation, and the prefactor tends to one. Thus

    F_c(z) := lim tau_M(x)/rho_M
            = ∫_0^1 exp(−bzt)dt,    0≤F_c≤1.

Since (k_M−1)/rho_M=(1−tau_M/rho_M)/(1−rho_M), dominated convergence with the bounds above applied to the covariance formulas (3) gives

    (n/rho_M)(Q_n−Q^M_n) → C(c),
    (n/rho_M)(A^M_n−A_n) → C(c)/4,                (9)

where, for Z~Exp(1),

    C(c)=Cov(Z,1−F_c(Z))
        =∫_0^1 [1/(1+bt)−1/(1+bt)^2]dt
        =[log(1+b)+1/(1+b)−1]/b >0.

The calculation used E Z=1 and the two elementary Laplace integrals. The exact law for both source ratios has the same response function and a sharp ratio 1/4. In particular at the critical source compiler scale M=4n+log₂ n+O(1), C(4)=log 2−1/2. The instantaneous discrimination signal in the radial ratio is of order rho_M/n, exponentially small in n; it is not on the order of the unwrapped seed displacement 16^n rho_M. On a subsequence M−4n−log₂ n→d, (9) and SS-07 give

    n·16^n (Q_n−Q^M_n) → 2^(1−d)(log2−1/2).

The source history, not simply the scale of one local angle, is essential. Exact interval probes at M=4n, n=4,8,16,32 are holdouts for (9), not the basis of the limit or a finite demonstration at the asymptotic critical schedule. General c>0 is proved above; no uniform c→0 or c→∞ assertion.

## 5. RAD-05 — absolute quantitative cancellation on the actual selected orbit, with an explicit averaging boundary

This is a dependency cut, NOT a consequence of (2)–(9). It supplies a real spectral statement and a decisive reason it cannot finish the fixed-character problem. Use the authenticated orbit

    U_n = ∑_{j=1}^n 16^(n−j) [4/(8j−7)−2/(8j−4)−1/(8j−3)−1/(8j−2)]
    W_N(h) = (1/N)∑_{n=1}^N e(hU_n),  e(t)=exp(2πit).

On the solenoid this is exactly the sum-character family h(1−i) from ES-10. For n large choose the largest prime p_n≡1 mod4 below 8n, with p_n>4n. Set p=p_n. Since 2p>8n, among all literal source denominators through n only one can be divisible by p: if p≡1 mod8 it is 8j−7=p; if p≡5 mod8 it is 8j−3=p. The term's coefficient 4 or −1 times 16^(n−j) is a unit modulo p. Hence v_p(U_n)=−1. If 8m<p, every term of U_m is p-integral, so U_n−U_m is not an integer (indeed has v_p=−1). No independence assumptions about primes, no estimates of proximity of rational fractions to integers, and no fitted digit counts.

Define the exact period P_N=lcm(den(U_1),...,den(U_N)). It divides lcm{1,...,8N}, and by elementary Chebyshev bound log lcm(1,...,x)=O(x). Even the trivial factorial bound suffices for existence. CG-01 implies the needed full period is at least exp(6N+o(N)), because den(U_N) divides it. Finite cyclic orthogonality gives the exact identity

    E_N := (1/P_N)∑_{h=0}^{P_N−1}|W_N(h)|²
         = # {(n,m)∈[1,N]^2: U_n−U_m ∈ Z}/N².     (10)

A fully finite constructive bound: if p_n>4n set b_n=# {1≤m<n: 8m≥p_n}; otherwise set b_n=n−1 (including absence of such a prime). Then E_N≤(N+2∑_{n≤N} b_n)/N². The pair count is exact even if no prime theorem is invoked.

For a quantitative asymptotic invoke Bennett, Martin, O'Bryant, Rechnitzer, *Explicit bounds for primes in arithmetic progressions*, Illinois J. Math. 62 (2018), 427–532, [Theorem 1.2, Table 1](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf). For q=4,a=1 it gives |θ(x;4,1)−x/2|<0.0004822 x/log x for x≥4,800,162,889. This is the only external quantitative input in this subsection. Take x=8n−1 and y=x−0.002 x/log x with y in this theorem's range. By monotonicity of x/log x for large x, θ(x;4,1)−θ(y;4,1)>[0.001−2(0.0004822)]x/log x>0. Thus p_n>y>4n for sufficiently large n and n−p_n/8=O(n/log n). Counting the remaining b_n and summing yields

    E_N = O(1/log N).                              (11)

In detail n≤sqrt(N) contributes O(N) to ∑ b_n; beyond sqrt(N), b_n=O(n/log N) and the sum is O(N²/log N). By Markov, the fraction of h in a full period for which |W_N(h)|>η is O(1/(η² log N)) for each η>0. For a prefix of H characters the mean square is ≤E_N+P_N/H by periodicity, so H≥P_N log N also suffices. The rate in (11) is an upper bound, not a fitted exponent. This is genuine time-and-frequency averaging of the selected arithmetic, at an enormous character aperture, NOT a bound for a fixed h, nor an estimate at the n² source-relative aperture. Provenance: this recombines the inherited literal four-pole prime mechanism with finite Fourier orthogonality; it is not a new proof of CG-01.

**Decisive negative control** (RAD-X1): M=1 has S_1=1−x, alpha_1=1/2, s^1_n=1/[(8n+1)(8n+2)]. For n≥1, U^1_n mod 1=−s^1_n mod 1; these points are pairwise distinct. Its full-period mean square is EXACTLY 1/N, stronger than (11). Yet for every fixed integer h, W^1_N(h)→1. So neither all-time collision freedom, finite-period energy, full averaging, nor the fact that distinct states stay distinct proves cancellation on the selected fixed-frequency rail. The radial cone distinguishes this counterfeit but (11) alone does not. Claiming otherwise would invert the order of limits.

## 6. RAD-06 — native logarithmic lag ladder and the exact remaining fixed-frequency inequality

Keep the actual source; let shell W_N^*(h)=(1/N)∑_{n=N}^{2N−1} e(hU_n), N≥1. For integer j≥1 the exact lag transport is

    U_(n+j)−16^j U_n=16^j s_n−s_(n+j)>0,

and s_n≤1/[(8n+1)(8n+2)]. Hence the normalized j-lag correlation of e(hU_n) on [N,2N) differs from W_N^*((16^j−1)h) by at most

    j/N + 2π |h| 16^j /[(8N+1)(8N+2)]               (12)

for j<N. Here the first term accounts for the omitted end points and the second is the actual source-tail phase error, not a random lag model. For integer 1≤J≤N, pad the length-N complex sequence by zero outside the shell. Cauchy–Schwarz on J-term moving sums gives the elementary van der Corput estimate

    |W_N^*(h)|² ≤ (1+(J−1)/N)
       [1/J+(2/J)∑_{j=1}^{J−1}(1−j/J)|C_j|],

with C_j the lag correlation divided by N. Substitution of (12) proves

    |W_N^*(h)|² ≤ 2/J
      + (4/J)∑_{j=1}^{J−1}|W_N^*((16^j−1)h)|
      + 2J/N + 8π|h|16^J/[(8N+1)(8N+2)].          (13)

For fixed h≠0 choose J=floor((2−ε)log_16 N), 0<ε<2, for sufficiently large N. Errors outside the ladder are O(1/log N + log N/N + |h|N^−ε). Every ladder frequency lies within the selected o(N²) source-transport aperture (SS-04), unlike full-period averaging. Therefore the following is a precise sufficient quantitative bridge:

    (1/J)∑_{j=1}^{J−1}|W_N^*((16^j−1)h)| →0        (LADDER)

for every fixed nonzero h. If verified with rate δ_N, then |W_N^*(h)|=O(sqrt(δ_N+1/log N+|h|N^−ε)). Dyadic decomposition then gives ordinary prefix cancellation: for any tolerance discard a fixed early prefix and sum the bounded shell errors with geometric weights (or partition [1,N] into backward halving shells with harmless rounding). A power/rate for full-prefix estimates would require recording uniform shell estimates and summing, not claiming a rate from the shell limit alone. Conversely persistently biased shell frequencies force positive mean modulus on this ladder by (13). **Round IV correction (LL-01):** ordinary normality does imply this explicit growing *averaged* LADDER by positive-definite short-to-long autocorrelation transfer, although it does not automatically give uniform bounds on the individual moving modes. See [LAG_LADDER.md](LAG_LADDER.md), §1. The original version of this sentence at f1c475bb omitted that transfer argument.

No estimate of the LADDER average by the radial cone or by (11) is known here. In fact M=1 has W_N^*(k)→1 uniformly for |k|=o(N²) by its explicit tails, even though it obeys a version of the global cone, the same limiting coupling slope, and the stronger full-period average. This falsifies any ladder argument based only on those invariants. The authenticated relative radial scalar (7) is not an absolute signed phase correlation. The remaining obligation is a genuinely source-sensitive anti-concentration estimate inside the native polynomial aperture, preserving the literal zero seed and actual phase. Do not silently substitute Haar or average across a huge frequency window.

## 7. Implementation, ledger and next falsification

[radial_probe.py](radial_probe.py) uses exact Fraction interval tail enclosure from literal independent source formulas, no pi digits or numerical phasors. It checks endpoint derivatives, cone signs, telescoping products, growing-M ratios, actual one-pole residues and collisions, exact lag transport, and a matched-angle M=1 resonant control. [RADIAL_RECEIPT.json](RADIAL_RECEIPT.json) contains reproducible outputs. They are finite corroboration, not universal proof. Source provenance and signed orbit prior results are separately rechecked. No new external novelty claim.

Dominance: for monotone resizes with the same endpoint, the coupled ratios strictly dominate direction-only tests: they recover the older shear and detect every member of the hostile family with a quantitative growing-resolution profile. The source reconstruction is exact but not uniformly stable on finite observers. For selected spectral cancellation overall, neither this dominance nor the separate arithmetic averaged bound dominates the M=1 hostile. The problem is now a probe/pathway gap at (LADDER), not a wall or a claim of impossibility of normality.

Next lamp: retain the authenticated source ratio product as a resolution-sensitive observable and derive a **signed bound within the lag ladder**, not merely a global high-frequency trace. Preregister authentic source, M=1, all fixed M, growing M≈4N+log₂ N, constant scale (excluded by endpoint anchor), and nonmonotone resize controls. Compare actual shell phases, not their local tails; require a proof uniform in the expanding j-window with h fixed, a quantified exception budget, and exact source provenance. Any proposed bound that survives the resonant controls unchanged is insufficient. For consolidation, ingest the local RAD ledger and validation as a separate donor; retain SS-00 sign correction and all prior receipts; no promotion of the OPEN target or deletion of the counterfeits.
