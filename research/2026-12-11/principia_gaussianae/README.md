# PRINCIPIA GAUSSIANAE — marked Gaussian vacuum, Laguerre rail asymptotics and analytic pole rigidity

2026-12-11 (Eastern). Author cue: Gaussian => pi; vacuum–SUCC–fellowship coupling transfers conserved observational momentum/information onto analytic rails, whose probability support produces the arithmetic realization in both past and future. Steelman: construct exact marked Gaussian-to-BBP maps, a finite-energy measurement isometry and a two-sided conditional field, then find genuinely source-specific analytic spectral constraints. The physical identification of mathematical vacuum, actual energy, and arithmetic causality is NOT assumed. No retrocausal influence, physical vacuum extraction, normality proof or universal theorem from conservation alone.

Stacked additive child of IMPULSUS VACUI #895 at dd56262346d875c7d8fe264d1d08c8163d6d3085, inheriting SORTITIONIS #893 f6cc4a2ed7eede857131338a15d3e6c5e1655678 and Main XXVIII 129234ac. No parent/core/ledger changes or sibling merge. Concurrent read-only donors: VACUI GENERATIONIS #894 at 33a2c9f (README and PR description; VG-04/09 Gaussian replica witness and layout extremum), VACUI COMPRESSI #896 at 2c7f835 (README; VC-01–07, Wallis, squeezing, center firewall, Gaussian-window test), CONNECTIVITATIS #886 e7ad3c34 TRANSPORT (selected Hall gates), SOCIETATIS #888 and INSTRUCTIONIS #892 metadata. These are not independently recertified. This packet is complementary: a radial oscillator spectral transform of the literal five-channel BBP effects, not Gaussian perturbation of pi's center, and not a CLT for replicated noise. Original BBP identity: Bailey, Borwein, Plouffe, Math. Comp. 66 (1997), 903–913, DOI 10.1090/S0025-5718-97-00856-9; NASA TM https://ntrs.nasa.gov/citations/19970009337. Classical rational-affine normality preservation (Wall) also stated as Theorem 1.3 of Airey et al., DOI 10.1017/jsl.2021.77. Proofs below supplied where relevant; no academic priority claim.

## GA-01. Exact marked Gaussian-to-BBP transport (PROVED LOCAL)

In oscillator units on R², H=(-Delta+|x|²)/2, normalized ground state psi_0=pi^(-1/2) exp(-|x|²/2), H psi_0=psi_0. T=|x|² is a multiplication observable, NOT the Hamiltonian; u=e^(-T). Radial Born law is e^-t dt on t>=0; u has uniform law on [0,1]. This also follows by taking a ratio of unnormalized Gaussian radial integrals (angular normalization cancels); the numerical digits of pi are not an input to the ratio. We import Gaussian measure and the arithmetic form, not an ontological origin of the constant. The unitary onto the radial subspace is Wg=psi_0 g(e^-T), from L²([0,1],du). In particular it transports the exact marked event of IV-01, including each interval, without replacing the source.

There is also a different, smooth marked effect implementation (same marked probabilities, not samplewise identical to the intervals). Write c=(4,4,4,2,1), m=8k+j, w_(k,j)=c_j/16^(k+1), f(u)=4-2u³-u⁴-u⁵=(1-u)C(u), D=1-u^8/16. Define effects

    E_(k,j)(t)=w_(k,j) e^(-mt)(1-e^-t),
    Q(t)=sum_(k,j) E_(k,j)(t)= f(u)/(16-u^8),
    E_rej=1-Q.

Here sum w=1, 0<=Q<=1/4 (f<=4D since 2u³>=u^8/4 on [0,1]). Positive effects define a countable POVM with reject. Each expectation is exact:

    <0|E_(k,j)|0>=w_(k,j)/[(m+1)(m+2)],
    <0|Q|0>=pi/16.

This is a literal per-mark identity with V-01, not just equality of integrated constants. Expand denominator by geometric series (uniformly convergent). The accepted posterior of T for a mark has density (m+1)(m+2) e^(-(m+1)t)(1-e^-t); equivalently U~Beta(m+1,2), and T is the sum of independent exponential variables of rates m+1 and m+2, by convolution. Thus both radial position and arithmetic clock are explicit source-conditioned variables.

Exact infinite digit computation is valid independently of sampling: evaluate the first K rational matrix elements (sum over j), with alpha tail <=16^-K/[(8K+1)(8K+2)], then multiply by 16^n to certify a radix digit/prefix once the interval misses the boundary. Irrationality of pi guarantees termination at each fixed aperture, with no uniform speed asserted. Independent repeated POVM preparations yield Bernoulli(pi/16); SLLN yields eventual correct estimates of each fixed digit, simultaneously for countably many depths, not zero-error certification from a finite random record. Normality of samples is not normality of the computed number.

## GA-02. Literal Gaussian excitation rails and a stretched-exponential fingerprint (PROVED LOCAL)

Let L_s(t)=sum_(i=0..s)(-1)^i binom(s,i)t^i/i!, s>=0. In L²(e^-t dt) the L_s form the classical orthonormal Laguerre basis (orthogonality from Rodrigues/integration by parts; density of polynomials e.g. analytic uniqueness of the Laplace transform). They map to radial oscillator eigenstates of energy 1+2s; indeed ground-state transform of H-1 is -2[t d²/dt²+(1-t)d/dt] on radial smooth functions. Integrating the finite sum gives

    g_s(m)=<s|exp(-mT)|0> = m^s/(m+1)^(s+1), m>=0,
    a_s=<s|Q|0>=sum_(k,j) w_(k,j)[g_s(m)-g_s(m+1)].

Convention 0^0=1 for s=0. Each marked coefficient is rational. Absolute convergence follows from sum w=1, |g_s(m)|<=1. This is the amplitude of applying the effect operator Q to the vacuum; not the outcome-conditioned sqrt(Q) excitation spectrum or a measured energy flux.

Theorem: a_s<0 for sufficiently large s, and

    lim_(s->infinity) log|a_s|/sqrt(s) = -2sqrt(c),
    c=log(16)/8=log(2)/2.

Upper: w_(k,j)=c_j exp(cj)/16 * exp(-cm). For m>0, g_s(m)<=exp(-s/(m+1))/(m+1), using log(1+1/m)>=1/(m+1); g_s(0)=0 for s>0. For m<=s, c m+s/(m+1)>=2sqrt(cs)-c, with the same estimate for g_s(m+1) up to another fixed constant. Sum O(s+1) terms; m>s tail O(exp(-cs)). Therefore |a_s|<=O((s+1) exp(-2sqrt(cs))).

Lower/sign: as a function of real m>0, g_s has log derivative (s-m)/(m(m+1)), so all differences with m+1<=s are negative (m=0 also), and any positive terms are confined to the exponentially small weight tail m>=s. Choose j=0 and m=8k nearest to sqrt(s/c), with m>=8 for large s. Then

    g_s(m+1)/g_s(m)
      = [1+1/(m(m+2))]^s (m+1)/(m+2) -> exp(c)>1,
    log g_s(m)=-s/m-log(m+1)+O(s/m²)
              =-sqrt(cs)+o(sqrt(s)).
    log w_(k,0)=-sqrt(cs)+O(1).

The chosen negative term has magnitude exp(-2sqrt(cs)+o(sqrt(s))). All other early terms have same sign; opposite tail is negligible. This proves both the sign and the limit.

The coefficient is a source-specific spectral fingerprint of the arithmetic-geometric balance: dominant clock m~sqrt(s/c). Compare a rational polynomial effect Q_P(u)=sum_(m=0..d) b_m u^m. Its s>=1 coefficients decay at least as fast as O((d/(d+1))^s) (constant polynomial gives zero). If Q_P differs from a nonzero rational multiple of Q by a polynomial, its coefficient ratio to a_s tends to that rational multiple. This provides a discriminator between genuine BBP and the polynomial rational shadows of GA-05, not a discriminator against every possible rival, and not a bound on selected Weyl cancellation.

## GA-03. Finite-energy marked instrument and accounting boundary (PROVED LOCAL)

Use the full marked effect family E_i from GA-01, with reject. The isometry

    V psi = sum_i sqrt(E_i(T)) psi tensor |i>

preserves norms and all input inner products, and the marks may be retained. This is a forward instrument, not lossless erasure of a measured pointer. For input psi_0, ground-state quadratic-form identity gives excitation energy

    <V0|(H-1)tensor I|V0>
      = 2 integral_0^infty t e^-t sum_i |d_t sqrt(E_i)|² dt.

This follows by integration by parts for smooth compact radial perturbations and closure of the oscillator form; the displayed integrable derivatives justify cutoff approximation. For each positive mark and t>0,

    E_i'/E_i= -m+1/(e^t-1),
    integral t e^-t E_i (E_i'/E_i)^2 dt
       <= 2 w_i [m²/(m+1)² +1/(m+2)] <=3 w_i.

For the second term use 1-e^-t >= t e^-t, hence t(1-e^-t)/(e^t-1)^2 <= e^-t. By weighted Cauchy-Schwarz, Q'^2<=Q sum_i E_i'^2/E_i, and Q<=1/4 implies the reject contribution Q'^2/(1-Q)<= (1/3) sum_i E_i'^2/E_i. Sum positive effects with sum w=1. Therefore the total excitation energy is at most

    (1/2)*(4/3)*3=2

in oscillator units. This exact bound covers the coherent full mark output, not a sharp position indicator or an infinitely precise digit meter. It is compatible with IV-02 sharp-probe divergence because these are different instruments. Pointer Hamiltonian here is declared degenerate (zero). A unitary extension, if driven, must pay for excitation; if system and apparatus are initially in ground states with nonnegative Hamiltonians and the evolution conserves total energy, no positive-energy oscillator excitation can be produced. Proof: the state remains in the total ground spectral subspace. The model provides no free physical vacuum energy and no native conserved energy law for arithmetic.

There is a complementary geometry result: the SAME sharp event W 1_A in the Gaussian representation has a different optimal resolution-energy exponent from IV-03's uniform rotor. The radial Dirichlet weight in u coordinates is w(u)=2(-log u)u², so energy is integral w |g'|². For pointer target (1-f_A,f_A), squared L² error eta, the optimal Gaussian excitation energy is Theta(1/eta), rather than Theta(log²(1/eta)/eta). Proof: use the disjoint intervals I_(k,m) of IV-01 with start m b_k, b_k=16^(-k-1). Convolve each indicator in u with normalized nonnegative K_sigma from IV-03, radius sigma_k=epsilon b_k, epsilon<1/100. Within a shell the gaps are >=b_k/2; across adjacent shells they are >=b_k/32 measured using the larger shell scale, so expanded supports remain disjoint and inside (0,1). The sum p of the blurred indicators is in [0,1] and has integral alpha exactly (individual integrals preserved, no unknown alpha inserted). Each mark is affected only within endpoint neighborhoods of total length <=4 sigma_k. Thus ||p-f_A||_1<=60 epsilon sum b_k=O(epsilon), and the squared L² error of (sqrt(1-p),sqrt(p)) is <=2||p-f_A||_1. The local Fisher estimate of IV-03 gives derivative-square sum <=10/(4 sigma_k²) a.e. on these neighborhoods (at 0 and 1 use weak derivative via positive regularization or the local Hellinger chain rule). On each neighborhood w(u)<=C(k+1)b_k². Integrate and sum 15 marks per shell to get O(sum_(k>=0)(k+1)b_k/epsilon)=O(1/epsilon). On compact subsets away from 0, the pieces are ordinary H¹; global form membership follows by the finite weighted energy and truncation at u->0 (a cutoff in radial t with vanishing Gaussian cost), and also near u=1 where p vanishes locally. For the lower bound choose one fixed isolated interior endpoint, small compact neighborhood where w>=c0>0. Its sharp two-component target has local translation squared difference 2t for small t>0. Triangle inequality on a smaller interval gives t ||g'||_(local) >= sqrt(2t)-2sqrt(eta); choose t=8eta. This yields derivative energy Omega(1/eta), independent of other endpoints. Exact-alpha upper witnesses prove same optimal order with probability preservation. Thus probability-unitary transport is not kinetic-energy-unitary transport. One cannot infer a unique native inertia law from arithmetic probability alone.

## GA-04. Two-sided conditional analytic field (PROVED LOCAL)

Use a declared stationary reversible OU process Z_t in R² with invariant Gaussian |psi_0|² dx and generator L=(1/2)Delta-x dot grad. Past and future are conditionally independent given Z_0 by the two-sided Markov construction. Mark a detector at time 0 with probability Q(|Z_0|²) using independent auxiliary uniform randomness. Its acceptance A has probability alpha. With the selfadjoint Markov semigroup P_t=exp(tL), the conditional marginal density of Z_(±t) relative to the stationary Gaussian is P_t Q / alpha, by reversibility and conditioning. For bounded past/future observables a,b at times -s,t,

    E[a(Z_-s)b(Z_t)|A]=<P_s a,Q P_t b>_Gaussian/alpha.

This is a precise two-sided support change by conditioning on the probe form. It does not signal to the past or modify previous events. In the radial sector P_t L_s=e^-2st L_s (here s is mode index; use tau for elapsed time). Thus the density deformation has exact coefficients e^(-2n tau) a_n/alpha for n>=1, and

    ||P_tau Q/alpha-1||_2 <= exp(-2tau)||Q-alpha||_2/alpha.

The Laguerre rail propagates a source-marked likelihood in both time directions of a reversible conditional ensemble. This is an explicitly chosen Gaussian semigroup, not native arithmetic causal dynamics or a propagating physical field. The relaxation holds for rational shadows too. Relative source phase is not recovered by forgetting the conditioning record.

## GA-05. Analytic rational shadows arbitrarily close inside the BBP pole circle (PROVED LOCAL)

V-05 constructed a rational completion matching all polynomial endpoint asymptotics using a nonanalytic multiplier. Strengthen the finite-order variant to entire polynomial multipliers: fix integers M>=1, J>=0, and real radius 1<=R<sqrt(2). There exist rational polynomials F_N such that

    D divides F_N in Q[u],
    integral_0^1 u^e F_N du=1/(e+1) (0<=e<M),
    F_N(1)=1, F_N^(j)(1)=0 (1<=j<=J),
    sup_(|u|<=R)|F_N(u)-1| ->0.

For large N, F_N>0 on [0,1], and modified effect Q_F=f F_N/(16D) in [0,1] (choose uniform error <1); modified signed forces and positive q channels are exactly rational. With M>=8L, every original signed and positive lane for k<L is unchanged. All endpoint jet constraints give r'_k-r_k=O(k^(-J-3)), because f=(1-u)C and F_N-1 divisible by (1-u)^(J+1). Yet completion

    beta_N=integral_0^1 f F_N/D du

is exactly rational, hence nonnormal. It approaches pi as N->infinity.

Proof: start F_N^0=1-(u^8/16)^N=D G_N^0. Let H_N=(u^8/16)^N. Correct jets by adding D P_N with P_N the degree-J Taylor polynomial at 1 of H_N/D; rational, and coefficients in (u-1)^j are O_J(N^J 16^-N). Now residuals of the M moment constraints are O_M,J(N^J16^-N) since the uniform error on [0,1] has that bound. Correct them by adding D(1-u)^(J+1) sum_(i<M) b_i u^i. The rational moment matrix A_(e,i)=integral u^(e+i) D(1-u)^(J+1) is positive definite (positive weighted Gram of linearly independent polynomials) and independent of N. Solve rationally for b_i; they satisfy same O(N^J16^-N). Thus on disk |u|<=R the error is bounded by (R^8/16)^N + C_(M,J,R) N^J16^-N. This proves every constraint and rationality (polynomial integral). No approximation of pi digits needed to construct the shadows. The radius sqrt(2) is sharp for this particular divisibility class in uniform disk norm: at every root z of D, F_N(z)=0, so |F_N(z)-1|=1. All roots satisfy |z|=sqrt(2).

These entire polynomial shadows have exponentially decaying Gaussian Laguerre coefficients, by GA-02, despite arbitrarily accurate finite real/complex-interior probes. Uniform real and finite-disk convergence does not control the infinite excitation exponent. Their increasing degrees are essential; no claim of equality with the four original fractions. The same finite-energy marked construction can use effects reweighted by F_N, with a suitably positive reject; for each fixed N derivatives are polynomial and integrable. Not necessarily the same exact 2-unit bound.

## GA-06. Analytic rigidity and rational pole-equivalence (PROVED LOCAL)

(A) Suppose F is real analytic on an open interval containing [0,1], and r'_k=integral u^(8k)f F. If r'_k-r_k is smaller than every fixed inverse power of k, then F=1 identically on [0,1]. Otherwise let d be the first finite order of the nonzero Taylor jet of F-1 at 1, with leading coefficient A in (1-u)^d. Since C(1)=15, f(F-1)=15A(1-u)^(d+1)+O((1-u)^(d+2)). The beta integrals integral u^(8k)(1-u)^l=l!/[(8k+1)...(8k+l+1)] give leading 15A(d+1)! (8k)^(-d-2), nonzero. Bound remainder by the next beta term using Taylor near 1 and exponential tail away from 1. Contradiction. If no such finite order, analytic identity theorem gives F=1. Thus V-05's flat support modification cannot satisfy this analytic hypothesis; finite jets however can be defeated by GA-05. This is exact source rigidity, not normality.

(B) For rational polynomial multipliers with exact pole marks

    F(u)=c+D(u)P(u), c rational, P rational polynomial,

the completion beta=c pi + q with q=integral fP rational. If c=0 it is rational; if c!=0 it is base-b normal iff pi is base-b normal, for every fixed integer b>=2 by Wall's rational-affine theorem. Direct proof of the needed property: integer multiplication preserves Weyl cancellation. For division by a positive integer q, any weak subsequential orbit measure mu is invariant under multiplication by b, and its q-pushforward is Haar when qx is normal. Thus mu(E)<=q Haar(E) for Borel E (image measure under the q-fold map at most q Haar(E), using the finite injective branch partition). An absolutely continuous b-invariant probability equals Haar, since its Fourier coefficients are unchanged along h b^k and tend to zero by Riemann-Lebesgue. Rational addition: b^n times the rational shift is eventually periodic modulo one; the subsequence in each residue class modulo the period has Haar limit for a normal orbit, by invariance under multiplication by b^period and domination by period times Haar from the full empirical averages. Translate these subsequences and recombine. Negative multiplication uses reflection. Apply inverse rational affine map for the converse.

For polynomial F this class is exactly the condition that F takes one common rational value c at all eight roots of D (simple roots, divide F-c). The Gaussian effect is Q_F=c Q+(fP/16), so its Laguerre coefficients have ratio to a_s tending to c (when c=0 they are exponentially decaying). In this explicit class, the actual BBP nonpolynomial spectral rail is preserved precisely up to a rational multiple and a finite-degree correction. This is a useful analytic transfer of a normality statement IF proved for any c!=0 representative; neither the rate nor the pole condition proves that statement. Other remainder classes are not classified.

## Claim ledger and next probe

GA-01: PROVED LOCAL (Gaussian radial measure, literal marked effects, exact digit interval algorithm).
GA-02: PROVED LOCAL (Laguerre matrix elements and signed stretched exponential limit).
GA-03: PROVED LOCAL (coherent marked finite excitation bound, Gaussian versus rotor sharp resolution law).
GA-04: PROVED LOCAL (reversible conditional field, no signaling).
GA-05: PROVED LOCAL (analytic polynomial rational shadows with exact finite marks and jets, sharp disk barrier).
GA-06: PROVED LOCAL (analytic uniqueness and pole-equivalent rational affine class; Wall property classical).
GA-R1: REFUTED (finite analytic accuracy or Gaussian relaxation plus positivity/conservation implies normality, GA-05).
GA-R2: REFUTED (probability-preserving representation fixes kinetic inertia, GA-03 vs IV-03).
GA-C1: OPEN (actual selected BBP Weyl/determinant cancellation; no proof).
GA-C2: UNVERIFIED (physical native vacuum, energy/causality identification).

Next discriminating experiment/theorem: use exact complex pole marks rather than only Gaussian smoothing; find signed estimates under the selected chronological orbit for a nonzero pole-equivalent representative. Every finite polynomial cancellation of all eight poles is an explicit nonnormal control; analytic uniqueness does not establish selected phase independence. The high-excitation fingerprint is not a Weyl coefficient; no unproved interchange of excitation limit with arithmetic clock average is allowed. Keep provenance and raw signed measurements distinct from Gaussian energy and conditioning. An alternative representative must retain its exact c≠0 pole pin before a normality theorem transfers. No assumption that randomness, complete digit calculation, and conservation imply normality.

Validation: see probe.py and VALIDATION.md. Exact rational replay of finite claims, not proof by finite testing. No native full checkout, provenance suite, Lean or hosted CI certification. Draft stacked branch per AGENTS.md.
