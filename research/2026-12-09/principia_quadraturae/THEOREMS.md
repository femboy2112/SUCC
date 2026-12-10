# PRINCIPIA QUADRATURAE — oriented Borwein response, relativistic reception and a stable inverse

2026-12-09. Additive research only. Parent #793 VINCULI at 5a60e01c793c40a9b7b6d70f740dd6730157a290. Read-only donors #789 TRINITATIS at 84c5bd79bc81ef5b4c898f68fc05f92c8a1d867b, Main XXVII a050f794e65363fd52d619068240e853390bd98a: research/2026-11-12/prime_fixed_point_observer/BORWEIN_RATCHET.md and research/2026-11-17/causal_clock_scrambling/BORWEIN_QUANTITATIVE_KERNEL_BRIDGE.md (QKB). No source, imported theorem, canonical claim ledger or main change. No priority claim. All proofs below have the declared mathematical scope; no physical ER=EPR, RH, normality or superluminal transmission result.

Author's question: the Borwein plateau resembles a causal cosine; recenter the first contact at zero and find its sine dual. Delayed causal distinguishability evokes relativity of simultaneity. The strongest faithful interpretation requires both a support-preserving directional derivative and a declared Lorentz chart, not an untyped quarter-period translation. Classical context: Borwein & Borwein, Some Remarkable Properties of Sinc and Related Integrals, Ramanujan J. 5 (2001) 73–89; Majumdar & Trizac, When Random Walkers Help Solving Intriguing Integrals, Phys Rev Lett 123 020201, DOI https://doi.org/10.1103/PhysRevLett.123.020201 (finite propagation and boundary visibility).

## QU-01. Exact causal quadrature and full jet (paper proof)

Take m>=1 positive widths a_i, Y=sum independent Uniform[-a_i,a_i], A=sum a_i. Define D(t)=P(Y>A-t) and C=1-D, S=D'. This is a one-sided moving-boundary experiment, not a continuous interpolation of the number of sinc factors. Put w_i=2a_i. Then

    D(t)=1/(m! prod w_i) sum_(J subset [m]) (-1)^|J| (t-sum_(j in J)w_j)_+^m.   (Q1)

Proof: write nonnegative deficits a_i-X_i in [0,w_i]. Inclusion-exclusion subtracts the upper-face violations in the nonnegative simplex of total deficit <t. The simplex has volume t_+^m/m!, giving Q1. Thus D=0 for t<=0 and D=1 for t>=sum w_i. For 0<t<min w_i,

    D=t^m/(m! prod w_i), S=t^(m-1)/((m-1)! prod w_i), S/D=m/t.

Derivatives through order m-1 are continuous, and the m-th derivative jumps by 1/prod w_i at first contact (m=1: S itself jumps). In distributions,

    D^(m+1)=(prod w_i)^(-1) * convolution_i (delta_0-delta_(w_i)).

This detects a count of positive independent box widths in the stated model; it does not identify arbitrary physical degrees of freedom. Unknown response gain obscures prod w_i but not m when gain is fixed nonzero. Repeated knots may merge/cancel, and arbitrarily small leakage can be hidden by noise.

The inherited centered window gate is M_b(c)=(2b/pi) integral_0^infty sinc(bx) cos(cx) prod sinc(a_i x) dx. Its directional flux -M_b'(c) inserts x sin(cx) in place of cos(cx); for m>=2 the differentiated integral is absolutely convergent, for m=1 use distributions/one-sided derivatives and avoid claiming an everywhere ordinary derivative. If b>A, c=b-A+t, the other boundary is inactive in a sufficiently small neighborhood of t=0. Then M_b(c)=1-D(t), -M_b'(c)=S(t). For centered changing width bank the first spill is two-sided; defect is 2D, not D. For classical widths 1/3,...,1/15, t=982/45045, one-sided D=6879714958723010531/935615849440640907310521750000 and S=14011639427134441/5934483608078530404900000, giving ratio 321.0947... .

This is a frequency-weighted quadrature, not an amplitude-preserving Hilbert rotation. A nonzero positive compactly supported flux has nonzero Hilbert transform strictly to the left of its support (kernel 1/(x-y) has constant sign there), so pure rotation generally violates the desired silence. A causal derivative has an exact pre-contact zero. This does not imply an acausal detector: to anticipate, supply a separately paid margin or source-known validity schedule as TR-12.

## QU-02. Full boundary scan recovers width multiset; shallow scan cannot (paper proof)

For known exact D on R, m is its contact order. Multiply D^(m+1) by prod w_i (read the reciprocal leading atom at 0). The smallest positive atom is at the smallest width w, and its coefficient is minus that width's multiplicity: all multiple-width sums are strictly larger than w. Factor off (delta_0-delta_w) once for each occurrence, using the convolution inverse sum_(r>=0) delta_(rw) as a locally finite distribution on the nonnegative line. The remainder is the signed convolution for the smaller bank. Iteration recovers the entire unordered multiset, even when subset sums collide. The support is compact after exact removal. Ordering of commuting widths cannot be recovered; neither can the original carrier dynamics just from a fitted bank. This proves exact identifiability, not numerical stability of high derivatives.

Hostile local control: banks (1,4) and (2,2) have identical m and product, hence identical recentered D, S and all their jets throughout 0<t<2. Their later knots differ. First-contact data do NOT determine the latent widths. Finite scan, unknown chart, nonlinear response or noise require a separate identification analysis.

## QU-03. Actual special-relativistic Borwein detector (paper proof)

Use flat 1+1 Minkowski spacetime, c_light=1, metric -dt^2+dx^2. Two emissions E_L=(0,-L), E_R=(0,L), L>0, move toward the origin on future null rays. Their invariant separation is 4L^2>0. A Lorentz frame of rapidity eta assigns t'_R-t'_L=-2L sinh eta: simultaneity is not invariant. The observer through the origin with proper time s follows (s cosh eta,s sinh eta). Use the calibrated null phases q_+=t+x-L and q_-=t-x-L. The inward ray from the right has q_+=0, the left q_-=0; the future branches meet the observer at

    s_+=L exp(-eta), s_-=L exp(eta), s_+ s_-=L^2.
    q_+(s)=exp(eta)s-L, q_-(s)=exp(-eta)s-L.

Choose the same box bank D for both detector channels, so the readout D(q_pm) is exactly zero before its reception and equals the Q1 response after contact. Chain rule gives proper-time sine S_pm=exp(+/-eta) S(q_pm). Under a coordinate transform the contracted phase with its calibrated null covector is a scalar; if switching observer worldlines rather than passive coordinates, the rate is Doppler shifted. A raw time derivative is not an invariant scalar detector gain.

At eta=0 reception is simultaneous; different velocities reverse which emission is received first. But the reception events for one fixed observer lie on one timelike worldline and their order is invariant under passive coordinate transforms. A Newtonian delayed threshold alone does not prove relativity of simultaneity. A null-covector front realizes both in one model. This does not derive Lorentz geometry from arithmetic nor identify a local marginal surface with an event horizon.

More generally along a smooth worldline let q(s0)=0 and q(s)=alpha(s-s0)+o(s-s0), alpha>0. Q1 gives D(q(s))~alpha^m(s-s0)^m/(m!prod w_i). The order is invariant under smooth transverse reparameterizations with nonzero derivative. For a general non-null or nonlinear observation chart (not a timelike path crossing a fixed regular null hyperplane), at a higher-order crossing q~alpha(s-s0)^r (r odd, positive alpha), the observed order is mr; a tangency need not cross. Therefore contact order cannot be interpreted as DOF without controlling the observation chart. This is a falsifier of uncalibrated DOF inference. The retarded compass can use B=(C(q),ell S(q)) with ell a declared length in the q coordinate; if taking proper-time flux instead, calibrate ell to divide out dq/ds for the same needle. TR-10's reciprocal response can be applied only in its declared model; derivative-dependent couplings require rederiving stress. A compass alone with flat pre-contact readings cannot predict an arbitrary unseen boundary.

## QU-04. Exact periodic signed detector and uniformly stable inverse (paper proof)

Use circle R/Z; convolution with finite signed measure sigma, sigma(T)=0, and Fourier convention exp(-2pi i h x). Let F be the unique mean-zero distributional primitive of sigma; F is bounded a.e. and in L2 (finite measure). Write

    L(x)=c (||x||-delta)_+^2, c=162/289, delta=1/18,
    p=1-2delta=8/9, K=2cp=288/289.
    S=L' * sigma, T=convolution with normalized centered box of length p,
    R_a f(x)=f(x-a), a=1/2.

The weak derivative L' is 2c sign(x)(|x|-delta)_+ on the principal chart; it has jump -K at the seam a. Its distributional derivative is

    L''=K R_a (nu_p-delta_0),  nu_p=(1/p) 1_[-p/2,p/2] dx.

Differentiate S, use F'=sigma and integrate with zero mean to get

    S=-K R_a(I-T)F.                                         (Q4)

For h!=0, the multiplier of T is sinc(pi p h). Since p=1-2delta and h is integer,

    |sin(pi p h)| <= 2pi delta |h|,
    |sinc(pi p h)| <= 2delta/p=1/8.

This gives the exact mean-zero L2 norm upper bound on T (not claimed optimal). Consequently

    F=-(1/K) sum_(j>=0) T^j R_a S.
    F_N=-(1/K) sum_(j=0)^N T^j R_a S=(I-T^(N+1))F,
    ||F_N-F||_2 <= 8^(-N-1)||F||_2.

With noise e in the signed L2 sweep, the full inverse has Lipschitz constant <=8/(7K)=289/252. Uniform noise need not preserve exact precontact silence. This inversion is spatial, requiring the full swept response (or paid samples); it is NOT a strictly retarded decoder from a one-point time series. The seam jump is essential to the h^-1 high-frequency gain. Removing the seam delta in L'' changes the theorem.

For H=-1/2 d^2/dx^2 on the circle with constants removed, the quadratic form J=<sigma,H^-1 sigma>=2||F||_2^2 is finite. Hence

    (252/289)^2 J/2 <= ||S||_2^2 <= (324/289)^2 J/2.          (Q5)

These explicit constants improve the qualitative comparability claim. Direct exact decoder: if sigma has atom w at x, the jump of S at x+a is -Kw; the T-smoothed term is continuous. Thus the full noiseless signed sweep exposes every atom at its shifted seam, including net weights at duplicates. A finite-resolution device cannot promise this exact atomic readout; nearby opposite atoms may be indistinguishable. Neither Q4 nor Q5 proves source cancellation. The original even full sweep is already injective by QKB; the new gain is stable H^-1-scale inversion and orientation.

## QU-05. Rational signed autocorrelation and literal BBP certificate (paper proof)

Let B_j denote periodic Bernoulli polynomials (B2=x^2-x+1/6, B3=x^3-3x^2/2+x/2, B4=x^4-2x^3+x^2-1/30 on [0,1)). For signed atomic cloud sum w_i delta_(x_i) with its mass removed against Haar, let J be as above. B2 has nonzero Fourier coefficients 1/(2pi^2 h^2). Thus J=sum_(i,j) w_i w_j B2(x_i-x_j). T is self-adjoint and commutes with translations. Q4 gives

    E_s=||S||_2^2=sum_(i,j) w_i w_j A(x_i-x_j),
    A=K^2/2 * (I-2T+T^2)B2,
    TB2(x)=[B3(x+p/2)-B3(x-p/2)]/(3p),
    T^2B2(x)=[B4(x+p)-2B4(x)+B4(x-p)]/(12p^2).

All B_j are periodic; integrating the continuous periodic primitives proves these identities, including wrap. A is the autocorrelation of L', real even, mean zero; A(0)=int (L')^2=K^2 p/12 and |A(x)|<=A(0) by Cauchy-Schwarz. This is a finite rational formula for rational inputs, independent of numerical Fourier quadrature. The derivative restores precisely the inverse-Hamiltonian exponent rather than the original QKB h^-4 energy.

Keep original unscaled four lanes r_n=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), U0=0, U_n=16U_(n-1)+r_n. For q_k=frac(U_(2B)/16^k), k=1..B, sigma_B=B^-1 sum delta_(q_k)-Haar, compute E_s by the rational kernel. The source-tail relation inherited from QKB is U_(2B)+T_(2B)=16^(2B) pi/16, 0<T_(2B)<r_(2B+1)/15=O(B^-2). Use y_k=frac(16^(2B-k) pi/16), sigma_true similarly. Difference of mean-zero primitives of two atoms at circular distance d has squared L2 norm d(1-d) (indicator of the oriented short arc minus its mean, with sign). Thus triangle inequality, d_k<=16^-k T_(2B), and sum_(k>=1)4^-k=1/3 give

    ||F_true-F_B||_2 <= sqrt(T_(2B))/(3B)=O(B^-2),
    |sqrt(E_true)-sqrt(E_s)| <= (324/289) sqrt(T_(2B))/(3B).

This pays the seam-discontinuity transport without incorrectly assuming L' Lipschitz. For any fixed h!=0,

    |W_B(h)| <= (2pi |h|)(289/252) sqrt(E_s),

for the rational shell, with the above energy-norm error for the completed shell. Thus E_s->0 as B->infinity through ALL positive integers iff pi is base-16 normal (Weyl criterion, dominated convergence using summable 1/h^2). Necessity follows from the difference of two prefix sums. For sufficiency, partition any prefix into consecutive shells by recursive integer halving: the shell [floor(N/2),2floor(N/2)) leaves at most one endpoint, and iteration incurs O(log N) discarded singleton terms. Once shell starts exceed a fixed B0, each shell's absolute fixed-mode sum is <=epsilon times its length. The bounded initial prefix plus O(log N) terms vanish after normalization, proving the full prefix Weyl condition. Checking only B powers of two without intermediate control is insufficient. A hostile all-zero cloud has J=1/6, E_s=A(0)>0; equal N-point grid has J=1/(6N^2), so E_s->0. This is a criterion, not a proof that the selected source satisfies it.

At lag cutoff R>=0 integer, the exact pair sum over |i-j|<=R has absolute value <=A(0)(2R+1)/B. Remaining distant contribution must retain its actual sign. A nonnormal fixed mode epsilon yields E_s >= (252/289)^2 epsilon^2/(2pi^2 h^2) asymptotically on witnessing shells (using both ±h in J; weaker constants are safe). A signed distant sum o(1) for actual source would close the gate. No such estimate follows from generic box response, positive energy, phase-blind conductor information, or entropy alone. Test the same-envelope APX zero-word controls under identical signed sweep. The inverse decoder has no source-specific cancellation power by itself.

## QU-06. Native arithmetic sine at the first accessible phase (paper proof)

In #793 VI-02 retain scaled R=15U, actual terminal reduced numerator/denominator A/q; p in {3,5}, a=v_p(q), Q=p^a, c=[A(q/Q)^(-1)]_Q a unit. Use the calibrated backwards primary clock x_t=[c 16^(-t)]_Q. For positive lag d, v=v_p(d), k=v+2<=a is the first detectable depth. The first relative phase exponent is

    u=[(x_(t+d)-x_t)/p^(k-1)]_p
      =[-c (15/p) (d/p^v)]_p.                              (Q6)

The quotient means difference reduced mod p^k, then division by p^(k-1). Proof: 16=1+15, binomial lifting gives (16^d-1)/p^(1+v) congruent to (15/p)(d/p^v) mod p; induct by raising a unit congruent to 1 mod p to p-th power, using p odd. Inverting 16^d changes the sign to first order and 16^(-t)=1 mod p. LTE establishes the first depth as VI-02. At lower depths the complex ratio is 1. At the first depth exp(2pi i u/p) is a primitive root; cos cannot distinguish opposite nonzero u, whereas sin distinguishes them and |sin|>=sin(pi/p)>0. The paired phase recovers the signed normalized lag unit mod p, conditional on the known port c, not arbitrary full lag or BBP digits. If depth exceeds the available aperture, report unobservable, not zero. Combining visible coprime odd-order root phases is injective across the component residues; the product is real only if all are trivial because their product order is odd. Minimum nonzero sine for total order M odd is sin(pi/M), so conditioning may degrade with growing M. No uncalibrated angular sums.

The native discrete character quadrature and the continuous flux quadrature are DIFFERENT instruments: the former is an amplitude-preserving phase pair with exact aperture, the latter frequency-weighted differential. Both diagnose first contact; no claimed canonical transform between them. Same-forcing alias retaining c has the same first-phase test, so it cannot discharge the selected-source residual. For a forward/backward clock or coordinate sign change, declare the orientation before comparing u.

## Verdict and next discriminating probe

QU-01–06: paper deductions under the stated hypotheses, classical ingredients combined with inherited source and observer interfaces. Exact finite replay in quadrature_probe.js is a check, not universal proof. Refuted: (i) arbitrary delayed distinguishability implies SR; (ii) Hilbert rotation preserves exact retarded silence; (iii) local first jet determines all hidden widths; (iv) uncalibrated proper-time contact exponent counts DOF; (v) generic native first phase implies selected π normality. OPEN: bound actual signed distant pair sum using retarded zero-seed arithmetic history; no implication from a positive field or all-mode decoder to normality. Next: implement A in the actual CRT grouped source pipeline, compare same-envelope zero-word controls and actual selected source at matched lag/precision, seek a signed cancellation bound on the far pairs preserving the complementary winding. Compare independent piecewise integration and Bernoulli pair formula; retain raw discrepancies, fixed-mode and mirrored controls, and tail errors. No hidden physical identification of the formal geometry.
