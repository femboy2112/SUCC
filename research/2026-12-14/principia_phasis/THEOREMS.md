# PRINCIPIA PHASIS — FUCC's marked phase route and the finite prime-interference bank

2026-12-14. Continuation of CHEBYSHEVI at f664ca2de9f183c5679af1941931eeb80aeabce3. The user asks to attack the first-prime pair term through weighted Chebyshev doubling and Yoneda, and clarifies that the primary Haar object is a wave packet: a lossless binary representation of parent and distinction, motivated by the cogito axiom. FP-01 is an auxiliary invariant phase-measure lemma, not a substitution for the wave-packet requirement. This is additive mathematics; no independent proof of RH or physical claim. Read CH-04–08 and PA-01–06; original conductor one, prime powers, half-density and Gamma/poles retained.

## FP-01 — auxiliary conditional Haar-measure lemma (not the packet axiom) (CLASSICAL + PROVED LOCAL)

Epistemic modesty (the occurrence of thought does not itself establish the external world model) motivates refusing to silently identify inaccessible possibilities. It does not logically impose equal probabilities, a compact phase group, or a Hilbert space. Make the extra structure explicit: let the phase reference be the circle G={z:|z|=1}, with a probability mu and doubling d(z)=z². Disintegrate mu on the two possible preimages z,-z of w=d(z); write their conditional probabilities q(w),1-q(w). For a bounded complex test f define the two unscaled observable branch amplitudes

    E_b f(w)=E_mu[conj(z)^b f(z) | d(z)=w], b=0,1.

The phase convention is fixed. For a branch pair a=f(z), c=f(-z),

    |E_0 f|²+|E_1 f|² = 2(q²|a|²+(1-q)²|c|²).

The incoming conditional squared norm is q|a|²+(1-q)|c|². Equality for EVERY f forces q=1/2 almost everywhere (test one branch at a time; 2q²=q and 2(1-q)²=1-q); conversely equal weights give Parseval pointwise. This is an operational no-unmarked-gain/no-unmarked-loss axiom for the stated two readouts, not a deduction from doubt alone. For uneven prior weights, a genuine unitary two-output transform acts on sqrt(q)a,sqrt(1-q)c using a normalized Hadamard matrix; naive conditional amplitudes need not conserve norm. A one-atom input would duplicate the squared norm across the two naive outputs.

If in addition d_*mu=mu, fair conditional branches imply uniqueness: mu's Fourier coefficients satisfy c_(2k+1)=0, c_(2k)=c_k and c_0=1. Repeatedly divide any nonzero Fourier index by two until odd, obtaining c_k=0. Density of trigonometric polynomials in continuous functions identifies mu as normalized Haar on the circle. These two stated assumptions force Haar. Translation-invariant probability on a compact group is a different standard sufficient axiom; no finite normalized Haar law is available for all translations on the noncompact log line.

On Haar, E_b extends to L², and

    ||f||²=||E_0 f||²+||E_1 f||².
    hat(E_b f)(k)=hat f(2k+b).

Its adjoint S_b f(z)=z^b f(z²) is an isometry; S_0,S_1 have orthogonal ranges spanning L² (even/odd Laurent modes). Thus all Fourier histories can be routed through one coherent binary transform without inventing energy. This is a concrete SUCC/FUCC reference architecture. It is not evidence that the actual signed arithmetic functional Q is PSD. A Hilbert/GNS representation of a positive reference is automatic; the completed arithmetic form may still be indefinite. A field that reproduces finitely many Fourier probes need not reproduce every one: densities 1+alpha cos(K theta), 0<alpha<=1, agree exactly with Haar at frequencies |k|<K and disagree at ±K. This is an explicit possibility model of hidden distinctions, not a metaphysical assertion.

## FP-02 — literal signed phase route and binary address transport (PROVED LOCAL)

Use the genuine first-prime scalar target of CH-06. A new smooth test pin g will be fixed in FP-03; let phi(x)=integral g(y)g(y+x)dy be its even autocorrelation supported [-2R,2R] with R=1/8. B=integral exp(x/2)phi(x)dx and

    R_1(a)=B exp(a/2)-sum_p log(p)/sqrt(p) phi(log p-a).

For integer m>=2, consider a=m+s, 0<=s<=1. Fix a nonnegative smooth real cutoff kappa(y)<=1 equal to 1 on [-2R,1+2R] and supported [-2R-1,2+2R]. For example convolve indicator of [-2R-1/2,1+2R+1/2] with a smooth nonnegative normalized bump supported [-1/2,1/2]. Define finite marked measures in the centered coordinate y=x-m:

    dmu_m^+(y)=kappa(y) exp((m+y)/2)dy,
    mu_m^- = sum_p kappa(log p-m) log(p)/sqrt(p) delta_(log p-m),
    nu_m=mu_m^+-mu_m^-,
    F_m(t)=integral exp(-ity)dnu_m(y).

The sum runs over actual first primes in the cutoff window. The higher prime powers and smaller pole/Gamma remainder are already bounded in CH-06; they are not deleted as an input to the completed form. Then

    R_1(m+s)=integral phi(s-y)dnu_m(y).

This equality uses that kappa=1 on the full support required by the translated probe. Put M_m=mu_m^+(R)+mu_m^-(R). Chebyshev theta bound CH-06 implies M_m<=C exp(m/2); the positive continuous portion gives M_m>=c exp(m/2). On H_m=L²(mu_m^+) direct sum L²(mu_m^-) with |v_m>=1 direct sum 1, declare J=I direct sum (-I), Y=mult by y, U_t=exp(-itY). Then

    F_m(t)=<v_m|J U_t|v_m>, ||v_m||²=M_m, |F_m(t)|<=M_m.

Here is the exact FUCC phase route: these two amplitudes come from the same marked shell, but the second is signed by J. A positive representation of v and unitary clock never implies that the difference has small norm. Discarding J or its normalization changes the question. Since the two measures are mutually singular, M_m is also their signed total variation; unsigned budget is exponential in m even if the convolved return is small.

Place y on the circle of PERIOD P=8 (its support interval length 3+4R=3.5<P/2); set z=exp(2pi i y/P), omega_l=2pi l/P, and F_(m,l)=F_m(omega_l). No prime node aliases another because the entire marked window fits in a period. On finite signed/complex measures on this circle define

    B_b nu=d_*(conj(z)^b nu), b=0,1.
    hat(B_b nu)(k)=hat nu(2k+b).
    ||B_b nu||_TV<=||nu||_TV.

This holds without Haar absolute continuity: test with characters and use pushforward and unit-modulus multiplication. Reading all finite integer phase indices via binary factors requires BOTH branches (the odd branch carries the additional phase mark); doubling frequencies alone misses information. For a nonnegative frequency, read least-significant bit b first using the identity, iterating to zero. Negative modes conjugate the real initial signed source. These are exact phase address maps, not orthogonal energy identities for an arbitrary signed atomic measure. On a Haar density they reduce to FP-01. They recover genuine Chebyshev duplication Re exp(-2ity)=2 cos²(ty)-1 and the complementary sine product on each address. Source moved to another frame: restrictions of convolved signals on a shared evaluation region agree whenever both cutoffs equal one throughout the needed support, with phases transported by the changed origin. The entire periodic cutoff signals of different shells are not literally identical/restrictions; retain the integer m, cutoff and marked source. This is consistent with PA-03's exact original pinbed restrictions.

## FP-03 — faster, doubled smooth pin with no strip blind spots (PROVED LOCAL)

Improve the CH-04 convolution by doubling the number of subslots at each layer while shrinking its total width. With R=1/8, lambda=1, let

    r_j= R/[2^j j(j+1)], n_j=2^j, j>=1.
    sum_j n_j r_j=R.

Let eta be the law/density of the sum of independent uniforms on [-r_j,r_j] with n_j copies in layer j; convergence absolute by the total support bound. Its Fourier-Laplace transform is

    h_eta(z)=prod_(j>=1) sinc(r_j z)^(2^j).
    h_g(z)=h_eta(z-i lambda), g(x)=exp(lambda x) eta(x).

On compact z-sets sum n_j r_j² finite, so uniform product convergence and the only zeros of h_eta are the real sinc-factor zeros. Every factor not at a zero is nonzero and the total deviation tail is summable, so no extra zeros appear. For |Im z|<=D, |sinc(r_j z)|<=exp(D r_j) by the uniform integral; also <=exp(D r_j)/(r_j |z|). For real |t|>=8/R, choose largest J>=1 with r_J |t|>=2. Then

    |h_g(t)| <= exp(lambda R) 2^(-2^J).
    2^J > R|t|/[4(J+1)(J+2)],
    J <= log_2(1+R|t|).

Indeed the next layer fails the threshold. Hence for constants C,c>0 depending only on the pin,

    |h_g(t)| <= C exp[-c |t|/log²(e+|t|)].

The same estimate with constants depending on D holds in each bounded imaginary strip. Inversion gives a nonnegative smooth compactly supported density eta just as in CH-04 (all polynomially weighted transforms integrable). The zeros of h_g lie on Im z=lambda, its reflected conjugate on Im z=-lambda. The product f(z)=conj(h_g(conj z)) h_g(z) has no zero on |Im z|<=1/2. The CH-05/06/07 exact exponential-growth and source-shell/mean-square theorems apply to this pin by the SAME proof; R=1/8 is a choice for the phase compiler, not a claim of positive initial support (the same construction permits smaller R). On the real line hat phi(t)=|h_g(t)|².

The exact dyadic block relation is

    H_(j+1)(z) = H_j(j z/[2(j+2)])²,
    H_j(z)=sinc(r_j z)^(2^j).

This is a repeated-squaring spectral compiler for the test pin, not an alteration of prime weights or a proof of source positivity. It gives much faster Fourier decay than the original single geometric sequence of sinc factors. The individual genuine prime-power Chebyshev contraction CH-02 remains separate and unchanged.

## FP-04 — exact finite-period FUCC pinbed and almost-linear frequency cutoff (PROVED LOCAL)

Periodize phi with period P: phi_P(u)=sum_{k in Z} phi(u+kP). For s in [0,1] and y in cutoff support, |s-y|<=2+2R; P-(2+2R)>2R. Hence no translated copy contributes there except k=0. Define the entire periodic smoothed phase return V_m(s)=integral phi_P(s-y)dnu_m(y). Then

    V_m(s) = (1/P) sum_(l in Z) hat phi(omega_l) F_(m,l) exp(i omega_l s),
    V_m(s)=R_1(m+s) on [0,1].

These series converge absolutely, by FP-03 and |F|<=M_m. The source input is a finite prime window and continuous comparison with the required half-density; no zeta zero positions input. Thus by Parseval the full-period phase pair ledger is

    integral_0^P |V_m(s)|² ds = (1/P) sum_l |hat phi(omega_l)|² |F_(m,l)|².

For a finite cutoff |l|<=L, let V_(m,L) be its partial sum. Writing d(l)=l/log²(e+l), the decay in FP-03 implies |hat phi(omega_l)|<=C exp(-c d(|l|)) (absorb P and fixed constants). For sufficiently large L, d is increasing and sum exp(-c d(l)/2) finite, yielding

    ||V_m - V_(m,L)||_infty <= C exp(m/2) exp[-c d(L)/2].

Choose a fixed sufficiently large K and along the cofinal shell path take

    L_m=ceil(K (m+1) log²(e+m+1)).

Here d(L_m)/m tends to K as m->infty, so for K large enough the uniform tail is <=C exp(-m); finite early cases can be accommodated in C. Thus O(m log² m) Fourier pin readings suffice per shell at an exponentially small absolute tail, independently of RH. This is a frequency reduction from CH-05's dense dyadic spatial mesh, not a claim that enumerating primes to exp(m) is cheap or that low-mode cancellation has been proved. One may enlarge L_m to the next dyadic-friendly power of two to index both binary branches exactly, with unchanged order and bound.

These are genuine finite coherent pinbeds: keeping additional modes preserves the old Fourier entries; energy on a parent group is the sum of both parity groups after smoothing (FP-01). Periodic smoothed V_m is a Haar L² function, whereas raw nu_m has atoms and is not a Haar L² density. The order of smoothing, marking, restriction and averaging matters. Applying Haar/GNS positivity to V_m's ordinary Fourier energy cannot infer small signed Weil energy. A finite energy criterion is next.

## FP-05 — a source-only finite Fourier criterion equivalent to RH (PROVED LOCAL; low-mode bound OPEN)

Set

    E_m=(1/P) sum_(|l|<=L_m) |hat phi(omega_l)|² |F_(m,l)|²,
    A_m=max_(|l|<=L_m) |F_(m,l)|.

By FP-04 and integration over [0,1], if E_m<=exp(o(m)) (meaning log(1+E_m)/m->0) then the cumulative physical-log-coordinate error integral of CH-07 is subexponential: each block integral <=2 E_m+O(exp(-2m)), finite early patches harmless, sum over m<T preserves subexponential growth. CH-07 supplies the analytic lift to RH. A_m<=exp(o(m)) suffices since the sum of the squared filter weights is finite independently of m. Both use only original first-prime windows. No postselection on signs or phase division.

**Converse, explicitly source matched.** Under RH, for all real t, the true windowed phase bank obeys a uniform polynomial in |t| bound independent of m. To see this use the PA-02 Fourier test whose inverse-transform kernel is kappa(x-m) exp(-it(x-m)) (smooth compact). For m sufficiently large it is supported on the positive log line. Its strip-entire spectral test is exp(im v) h_kappa(v-t) as in PA-02. The completed zero sum equals the full prime half-density response plus Gamma and pole terms. The leading pole is exactly integral kappa(y) exp((m+y)/2) exp(-ity)dy; the other pole and the archimedean tail are O(exp(-m/2)) uniformly t, by compact support and the same gamma-kernel identity as CH-03/06. The prime-square and higher-power remainder is O(1) uniformly in t by the absolute bounds of CH-06, now on the fixed kappa window. Thus F_m(t) equals that complete zero sum up to O(1). If all centered zeros are on the imaginary axis,

    |sum_gamma m_gamma exp(im gamma) h_kappa(gamma-t)|
      <= sum_gamma m_gamma |h_kappa(gamma-t)| = O((1+|t|)log(2+|t|)).

A loose polynomial follows directly by splitting unit intervals and using the classical total count O(T log(2+T)), plus arbitrarily many integrations by parts for h_kappa; a sharper local count is unnecessary. All bounded early m can be absorbed. The exact spectral proof again uses no numeric zero positions. Consequently RH implies A_m polynomial in m (as L_m=O(m log² m)) and E_m uniformly bounded since the filter weights decay faster than polynomial. Therefore

    RH iff log(1+E_m)/m ->0 iff log(1+A_m)/m ->0.

This is an exact finite Fourier-memory reduction of the original CH-07 target. The equivalence is not a proof of the low-mode bound or an independent RH proof; the paid part is a concrete zero-free, near-linear-mode cutoff, no estimate of arbitrary Gram signs needed, and full analytic lift of the signed source. Its first-source estimate is a family of smoothed prime counting phase sums at only O(m log² m) prescribed log frequencies, not an all-frequency bound. The remaining prime-pair cancellation is precisely this low band.

With normalized F_(m,l)/M_m, the required filtered phase energy is <=exp(-m+o(m)), since M_m is comparable to exp(m/2). Norm conservation or small fixed relative defect is not sufficient: the comparison is to an exponentially large absolute source/return budget. This is the operational quarter.

## FP-06 — what Haar whitening really pays, and what it cannot pay (PROVED LOCAL)

Expand each |F_(m,l)|² as cosine/complex prime pair energy, continuous-main energy and twice signed cross term. The diagonal first-prime self contribution in the full periodized filtered phase energy is

    (1/P) sum_l |hat phi(omega_l)|² D_m, 
    D_m=sum_p [kappa(log p-m) log(p)/sqrt(p)]²=O(1+m).

The estimate uses theta(exp(m+2+2R))<=C exp(m), one factor log(p)/p<=C(1+m)exp(-m), and kappa<=1. Thus this diagonal is already polynomial. All cross phases, including main sources, remain; controlling only diagonal or prime-prime positivity would not prove the signed criterion.

For fixed m the frequency-index Cesaro mean is

    lim_(N->infty) 1/(2N+1) sum_(|l|<=N) |F_(m,l)|² = D_m.

Proof: each pair of distinct prime addresses has nontrivial phase ratio (no alias in this period); its normalized Dirichlet sum tends to zero. The continuous comparison density is integrable (indeed L²) on the circle, so its average squared coefficients tend to zero by Parseval, and Cauchy-Schwarz controls the cross. This is literal Haar phase orthogonality for fixed finite arithmetic shell. It is not uniform in m.

A quantitative elementary bound explains the problem with using it prematurely. Sort the prime nodes y_i. Since p<=exp(m+2+2R), log separation of distinct sorted indices is >= c exp(-m)|i-j|. All lie in an interval shorter than P/2, so |sin(pi(y_i-y_j)/P)|>=c' exp(-m)|i-j|. The normalized Dirichlet kernel bound and 2|u_i u_j|<=|u_i|²+|u_j|² give

    |atomic Cesaro energy - D_m| <= C exp(m) log(2+n_m) D_m/(2N+1)
                                 <= C exp(m)(1+m)²/(2N+1).

Here n_m is the number of primes in the fixed window and <=C exp(m). The continuous-source Cesaro mean square is <=C exp(m)/(2N+1) by Parseval, and the cross term bounded by twice the geometric mean of these respective positive energies. This generic estimate gives whitening at sufficiently large frequency ranges compared to exp(m) times polynomial factors, not at the near-linear L_m of FP-04. It does NOT show such huge averaging width is necessary for actual primes. It shows that the naive Haar separation argument cannot supply the low-frequency estimate in FP-05. Averaging phases over arbitrary frequencies while ignoring the filter is the wrong observable.

**Sharp finite hostile model, with the SAME normalization scale.** On N-th roots of unity (N a power of 2, N>=4), compare uniform masses 1/N against p_j=[1+alpha cos(2pi j/N)]/N, 0<alpha<=1. Both positive, total mass one, all transforms obey exact dyadic phase routes and live on the same arithmetic address set. Their difference coefficients vanish except l=±1 mod N, where magnitude alpha/2. Their average squared difference over a period of N Fourier indices is alpha²/(2N), tending to zero. Scale both by sqrt(N): absolute mass is sqrt(N), diagonal average is alpha²/2, but the fixed low-mode discrepancy is alpha sqrt(N)/2 (energy alpha² N/4). Therefore even perfect overall Haar averaging, individually positive preparations and exact Chebyshev/doubling transport fail to guarantee the relevant low-mode cancellation. This is a synthetic bank, not actual primes. A fake-six source can also satisfy all phase transports; PA-01/UZ-1's exact source address audit and NM-07's matched artificial-conductor b=2,6 remain compulsory. Generic positivity/phase symmetry cannot distinguish the actual source. Genuine primitive non-Euler comparison remains UNVERIFIED.

## FP-07 — finite-stage spectral compiler with no infinite write in each frame (PROVED LOCAL)

The amplified layer cardinalities in FP-03 need not be materialized. For J>=1 define the finite product of blocks h_(eta,J), and g_J=exp(lambda x) eta_J. On |t|<=2pi L_m/P, z=t-i lambda, for j>J and |r_j z|<=1, |sinc(r_j z)-1|<=C r_j² |z|². The weighted deviations satisfy

    sum_(j>J) n_j |sinc(r_j z)-1|
      <= C R² |z|² 2^(-J)/(J+1)^4.

For fixed m choose J large enough this is <=1/2. The omitted infinite product differs from 1 by at most C times the sum (via product expansion/exponential bound, counting multiplicities). The finite product has magnitude <=exp(lambda R), so the absolute h_g error is O((1+t²) 2^(-J)); the error in hat phi=|h_g|² has the same bound. Thus substituting finite h_(g,J) into the L_m partial Fourier readout has uniform error <=C exp(m/2)(1+L_m)^3 2^(-J). For J>=ceil(3m)+constant this decays exponentially (log 2>2/3), because L_m is near-linear times log² m. Early depths handled by constants. The repeated powers 2^j are computed by j squarings per block, so only O(J²) arithmetic multiplications per frequency suffice for the block powers, not 2^J separate factors. Actual bit precision, finite prime enumeration and certified integration of kappa are separate computational obligations; no fast-complexity or interval accuracy claim. The cutoff kappa can be fixed as a smooth compact density built from an independent normalized bump, without true zero input.

This pays the approximation aspect of "infinite memory": an exponentially accurate smoothed phase kernel on a finite marked bank is constructible from a linearly growing layer count and almost-linear number of spectral pins. It does not pay the original source signed cancellation.

## FP-08 — the primal distinction-preserving Haar packet (PROVED LOCAL; AXIOM EXPLICIT)

The user distinguishes Haar *wave packets* from Haar *measure*. The former is the primitive here: an observer that admits a binary distinction must have a representation of both the aggregate and its complement. Cogito motivates taking such admitted distinctions seriously even when their external interpretation is uncertain. Cogito alone does not deductively specify a binary refinement, scalar coefficients, a quadratic norm, or equal weights. State these as the exact model axioms, rather than derive a probability law from philosophy:

1. A finite observable may be refined into two child observables, represented by coordinates a,b in a common calibrated complex two-dimensional space.
2. The old parent reading is the exchange-symmetric line; the exchange-antisymmetric line is the newly resolvable distinction. The labels can be exchanged without changing the quadratic norm.
3. No distinction is dropped: the two new coordinates jointly give an isometric representation of the old child pair.

For normalized child axes |0>,|1>, the only orthonormal eigenlines of exchange are

    |S>=(|0>+|1>)/sqrt(2),  |F>=(|0>-|1>)/sqrt(2).

Thus, up to independently chosen phase gauges, the map is uniquely the Haar block,

    s=(a+b)/sqrt(2), f=(a-b)/sqrt(2),
    |a|²+|b|²=|s|²+|f|²,
    a=(s+f)/sqrt(2), b=(s-f)/sqrt(2).

This is the declared primitive SUCC (parent/coarse), FUCC (difference/detail), CUCC (joint isometric pair) representation. It follows from the physical/mathematical model's binary refinement and norm assumptions; the epistemological cogito motivates these assumptions but is not claimed to prove an external-world ontology or a particular arithmetic norm. A multiplicity of possible distinctions calls for retaining both coordinates, not asserting both external interpretations are true. An unequal declared child weight p instead gives parent axis (sqrt(p),sqrt(1-p)) and complement (sqrt(1-p),-sqrt(p)); equal weighting is the condition for the canonical Haar block. Hence the packet is forced by the symmetric binary model, not by arbitrary imagined sources.

The block can be iterated on both branches, producing the full Haar packet (Walsh-Hadamard on a finite dyadic cell bank), or only on the coarse branch, producing the standard Haar multiresolution wavelet system. Both are explicit orthonormal coordinate changes. No Haar random measure is needed for this finite-dimensional proof. FP-01 is relevant only as an additional phase-reference representation. A malicious indistinguishability model is simple: given any finite coarse depth J, a normalized Haar detail supported within one depth-J cell is orthogonal to every depth-J cell constant. It is completely invisible to that restricted aperture but has unit energy, and is recoverable by the next refinement. This is a mathematical observational ambiguity, not a claim that a malicious field exists. Only cofinal refinement and preserved provenance determine the representation globally.

## FP-09 — exact arithmetic Haar packet pinbed, with paid finite-depth lift (PROVED LOCAL)

Use FP-04's genuinely source-derived periodic smoothed return V_m(s) on [0,P), equal to R_1(m+s) on the observation block. Keep the cutoff and origin mark m. Let I_(j,k)=[k P/2^j,(k+1)P/2^j), h_j=P/2^j, and define normalized Haar cell functions e_(j,k)=1_(I_(j,k))/sqrt(h_j). Let P_j be orthogonal projection in ordinary L²([0,P),ds) to the cell-constant subspace. Its nested refinements are a precise Yoneda bank for this representation, with P_j P_(j+1)=P_j. Define the actual source coefficients

    a_(m,j,k)=<e_(j,k),V_m>
             = integral A_(j,k)(y) dnu_m(y),
    A_(j,k)(y)=(1/sqrt(h_j)) integral_(I_(j,k)) phi_P(s-y) ds.

Fubini is valid by compact finite measure and bounded smoothing kernel. For the two child coefficients, the coarse and new relation are

    a_(m,j,k)=(a_(m,j+1,2k)+a_(m,j+1,2k+1))/sqrt(2),
    d_(m,j,k)=(a_(m,j+1,2k)-a_(m,j+1,2k+1))/sqrt(2).
    ||P_(j+1)V_m||²=||P_j V_m||²+sum_k |d_(m,j,k)|².

Equivalently d_(m,j,k)=<psi_(j,k),V_m>, psi=(1_left-1_right)/sqrt(h_j). This is the same original signed prime remainder, not an unrelated positive covariance. Raw atomic nu_m does NOT itself have a Haar L² density; smoothing and the marked continuous comparison precede this identity. For every packet coordinate its actual source is the difference between a continuous half-density response and genuine weighted prime contacts. FUCC carries the complementary signed information along the new basis. Its squared coefficient is not assumed small and is not thermodynamic work. A full wave-packet recursive transform of the depth-J cell coefficients preserves exactly the same total energy as the coarse/detail hierarchy.

We can close the finite resolution cost quantitatively. Let q_m=V_(m,L_m), the trigonometric polynomial from FP-04 with ||V_m-q_m||_infty<=C exp(-m). For any differentiable q on an interval of length h, subtracting its mean gives ||q-P_j q||_2<=h ||q'||_2 (derive from q(s)-q(t)=integral_t^s q', Cauchy-Schwarz and averaging). For a trigonometric polynomial of maximum frequency 2pi L_m/P, Parseval gives ||q'||_2 <=(2pi L_m/P)||q||_2. Choose the least J_m with 2^J_m>=4pi max(1,L_m). Then

    ||q_m-P_(J_m)q_m||_2 <= (1/2)||q_m||_2,
    ||P_(J_m)q_m||_2 >= sqrt(3)/2 ||q_m||_2.

Consequently

    ||P_(J_m)V_m||_2 <= ||V_m||_2,
    ||V_m||_2 <= (2/sqrt(3)) ||P_(J_m)V_m||_2 + C' exp(-m).

The second bound follows by the two approximations V-q and P_J(V-q), with P_J contractive. Thus the true finite Haar memory energy

    H_m = |a_(m,0,0)|² + sum_(j<J_m) sum_k |d_(m,j,k)|²
        = ||P_(J_m)V_m||²

is a criterion equivalent to RH:

    RH iff log(1+H_m)/m -> 0.

Proof: if H_m subexponential, the norm inequality controls full periodic energy and hence the observed block residual; apply CH-07. Under RH the FP-05 converse gives bounded energy, hence H_m bounded. Equivalently it suffices to control every retained packet coefficient uniformly by exp(o(m)) because there are only 2^J_m=O(m log²(e+m)) coefficients, a subexponential number. Conversely the energy controls every individual coefficient. These are exact cofinal bounds; there is no extra unresolved aliasing tail. A Haar multiresolution step count J_m=O(log m) suffices for each shell. No actual zeta zero positions determine its resolution.

The word 'Haar' now has the literal requested wavelet/packet meaning: these finite wave-packet coordinates, with explicit inclusion/orthogonal projections and two-child relations, encode the arithmetic source and reference together. The wave-packet energy condition remains logically equivalent to RH, not proved by the coordinate change.

## FP-10 — complementary phase filters and the off-diagonal packet debt (PROVED LOCAL)

For one Fourier exponential exp(i omega s) on a cell [x,x+h), its coefficient in the normed cell and detail functions is

    coarse = exp(i omega x)(exp(i omega h)-1)/(i omega sqrt(h)),
    detail = -exp(i omega x)(exp(i omega h/2)-1)^2/(i omega sqrt(h)),

with removable omega=0 limits sqrt(h) and 0, respectively. The factorization exp(i omega h)-1=(exp(i omega h/2)-1)(exp(i omega h/2)+1) shows exactly how the coarse and detail phase rails relate under doubling. If the two child phase responses differ by exp(i theta), their normalized Haar filters are (1+exp(i theta))/sqrt(2) and (1-exp(i theta))/sqrt(2); their squared moduli sum to 2. The detail deficit satisfies |1-exp(2i theta)|²=4|1-exp(i theta)|²-|1-exp(i theta)|^4, identical to CH-02. Both branches together preserve the squared norm of any child pair; retaining only the parent loses the declared detail. This is arithmetic phase routing, not an external phase injection.

For any finite orthonormal packet bank U up to depth J_m, write each coefficient b_u as

    b_u = c_u - sum_p w_(m,p) u_p,
    c_u = integral <u,phi_P(.-y)> dmu_m^+(y),
    u_p = <u,phi_P(.-(log p-m))>,
    w_(m,p)=kappa(log p-m) log(p)/sqrt(p).

The complete packet energy is

    sum_u |b_u|² = sum_u |c_u|²
         - 2 Re sum_(u,p) conj(c_u) w_(m,p) u_p
         + sum_(u,p,q) w_(m,p) w_(m,q) conj(u_p) u_q.

For standard Haar or full wave packets this is an exact finite arithmetic ledger. By Bessel,

    sum_(u,p) w_(m,p)² |u_p|² <= ||phi_P||² sum_p w_(m,p)² = O(1+m),

uniformly in the number of packet pins (FP-06). Thus individual-prime self-energy stays polynomial even at the certified packet resolution. The signed combined off-diagonal prime-pair term and the two continuous terms remain unpaid. The Haar transform cannot change that total, so individual positive wave-packet / reference states cannot prove the arithmetic bound. This is a more targeted next target: actual source contrast estimates for the smooth cell/child test functions A_(j,k), or directly their finite packet sum, without estimating EVERY arbitrary Weil Gram innovation. The Haar path has paid the representation and resolution problem, not the prime-distribution problem.

## FP-11 — a genuine arithmetic doubling gate that is too blind (PROVED LOCAL; obstruction audit)

The dyadic factorial/central-binomial gate is a natural source-side candidate. Define psi(x)=sum_(n<=x) Lambda(n) and b(x)=log floor(x)! -2 log floor(x/2)! for x>=1. Exact unique factorization and the identity floor(x/n)-2floor(x/(2n))=1 if floor(x/n) is odd and 0 otherwise yield

    b(x)=sum_(k<=x) (-1)^(k-1) psi(x/k).

Elementary Stirling bounds give b(x)=x log 2+O(log(2x)). The main-term alternating harmonic sum x sum_(k<=x)(-1)^(k-1)/k differs from x log 2 by O(1). Thus for E(t)=exp(-t/2)[psi(exp t)-exp t],

    sum_(k<=exp t) (-1)^(k-1) k^(-1/2) E(t-log k)
       = O((1+t)exp(-t/2)).

This is an actual exponentially small output of a dyadic arithmetic difference comb, independently of RH. HOWEVER it is not an upper bound on E. Its Mellin multiplier is eta(s)=(1-2^(1-s)) zeta(s). For Re s>1, direct absolute integration gives

    integral_1^infty b(x) x^(-s-1) dx
       = -eta(s) zeta'(s)/(s zeta(s))
       = -(1-2^(1-s)) zeta'(s)/s.

The multiplier cancels every zeta zero in the logarithmic derivative. Symbolically, a mode psi(x)-x proportional to x^rho at a hypothetical nontrivial zero with 0<Re rho<1 yields only O_rho(1) in the unnormalized comb, because sum_(k>=1)(-1)^(k-1)k^(-rho)=eta(rho)=0 and summation by parts gives a tail O_rho(x^(-Re rho)). Thus the apparently paid output can coexist with the very spectral mode we seek. This is not evidence of any actual nontrivial off-line zero. Dirichlet inversion of the alternating comb has coefficients sum_(2^j|n)2^j mu(n/2^j); at n=2^a, a>=1, it is 2^(a-1), so the inverse is not uniformly contractive. Treating the small output as small raw prime error discards the transfer function and its nullspace.

The useful distinction: a lossless local Haar packet retains BOTH parent and difference, whereas the factorial/divisor comb collapses many arithmetic addresses into a single aggregate. Its exact dyadic identity is not a substitute for lossless pinbed restriction. Any attempted carry/renewal proof must retain a complementary source readout that actually sees the missing modes; merely adding more rescalings of the same comb preserves the same multiplier zeros. This provides a concrete source-derived failure mode for a natural weighted doubling attack. Classical eta identity and Stirling, see DLMF 25.2 and 5.11. No claim that the full packet estimate already follows.

## Verdict and next lamp

The user's primal packet axiom is now explicit and central: under symmetric binary refinement and preservation of the admitted quadratic distinctions, the Haar parent/difference basis is forced up to phase. It is not inferred from cogito alone, nor replaced by invariant Haar measure. The source-specific Fourier and Haar packet banks are now linked by a proved, almost-linear finite resolution lift. The genuine unresolved RH-strength debt is the growth of the complete smoothed prime-discrepancy packet coefficients in FP-09/10 (equivalently the finite spectral criterion of FP-05). The dyadic factorial comb has an actual analytic nullspace (FP-11); merely knowing its tiny output cannot pay this debt. Need new prime-source cancellation estimates for the full retained packets, including off-diagonal prime contacts and the main-term counterweights, with no spectral-zero inputs. Matched artificial sources and false half-density controls, exact complementary phase transport, and a true primitive non-Euler control remain important; the last remains unverified. No independent RH or Collatz proof, no physical interpretation as measured.
