# PRINCIPIA ACUUM — the Yoneda arithmetic pinbed for completed spectral memory

2026-12-14. Continuation of NUMMI/MEMORIAE at 1e565b70a15b13210e2d04998887092248390334. User cue: the fellowship advances coherently toward the infinite place, with prime energy deficits retained as a Yoneda pinbed for RH. Domain: genuine conductor-one completed zeta, not physical energy or a quantum measurement assertion. No independent RH or Collatz proof.

## PA-01 — recover the prime bank from marked Euler deficits (PROVED LOCAL)

For sigma>1, NM-03 gives the source attenuation

    D_sigma(t) = log zeta(sigma) - log |zeta(sigma+it)|
               = sum_{n>=2} Lambda(n)/(n^sigma log n) (1-cos(t log n)).
    -partial_sigma D_sigma(t) = sum_{n>=2} Lambda(n)n^(-sigma)(1-cos(t log n)).

Here Lambda(p^k)=log p and zero otherwise. Absolute local uniform convergence in sigma>1 justifies differentiation and integration; this is the real part of a genuine Euler source, not an independent characteristic function on the strip.

For integer m>=2, let b_m=lim_{T->infty}(1/T) integral_0^T [-partial_sigma D_sigma(t)] cos(t log m) dt. Orthogonality in the limit of distinct real frequencies, including the constant term, and dominated summation prove

    b_m = -Lambda(m)/(2 m^sigma).

This is a frequency-resolved readout of the actual prime bank, not a finite-time exact frequency measurement. Positive source weight at a composite that is not a prime power fails this test. Transport from the real exterior sigma to half-density reweights each frequency by m^(sigma-1/2), giving the completed prime weight w_m=Lambda(m)/sqrt(m). The transport must carry the Gamma/pole correction too; no continued positive Euler law or claim of physical energy.

## PA-02 — exact exterior-to-pinbed transport (PROVED LOCAL; classical explicit formula recovered)

Set Xi(z)=xi(1/2+z) and M(z)=Xi'(z)/Xi(z). Fix tau>1/2, sigma=tau+1/2. In this exterior,

    F_tau(t)=Re M(tau+it)
       = C_sigma(t) - sum_{n>=2} Lambda(n)n^(-sigma) cos(t log n),
    C_sigma(t)=Re[1/s+1/(s-1) - log(pi)/2 + psi(s/2)/2],
    s=sigma+it, psi=Gamma'/Gamma.

Both poles and the conductor-one normalization are present. C_sigma and F_tau=O_sigma(log(2+|t|)) by the standard digamma estimate; the prime series is absolutely convergent.

Use Fourier transform hat f(x)=integral_R f(t)exp(-itx) dt, inverse with 1/(2pi). For any Schwartz f with hat f smooth compact support, define g_tau by inverse transform of exp(tau|x|) hat f(x). Then g_tau is O((1+|t|)^(-2)): its compactly supported Fourier integrand is continuous, piecewise smooth, and has at most a first derivative jump at zero, so two integrations by parts on both half-lines give the bound (including the jump term). In particular g_tau is integrable against F_tau.

Define a source-only complex-linear functional

    B_tau(f) = (1/pi) integral_R F_tau(t) g_tau(t) dt
             = B_inf,tau(f) - (1/(2pi)) sum_{n>=2} w_n
                 [hat f(log n)+hat f(-log n)],
    B_inf,tau(f)=(1/pi) integral C_sigma(t) g_tau(t) dt.

The sum is FINITE for each f, even though the exterior amplitude used the infinite Euler bank. This follows from absolute convergence and the Fourier values hat g_tau(±log n); their factor n^tau turns n^(-sigma) into n^(-1/2). The limit is not an unmarked rescaling: the source address, half-density and completion are explicit.

**Independence of exterior anchor and the spectral identity.** Use the classical even Hadamard product from ND-01: Xi(z)=Xi(0) product_{w, Im w>0}(1-z²/w²), zeros counted with multiplicity. The paired log derivative converges locally normally off the zeros by the standard zero count. For centered w=delta+i gamma, the full set has |delta|<1/2 and symmetry (delta,gamma)->(-delta,gamma). Consequently

    F_tau(t)=sum_w (tau-delta)/[(tau-delta)²+(t-gamma)²]
            = pi sum_w P_(tau-delta)(t-gamma),

where P_a(t)=a/(pi(a²+t²)), hat P_a=exp(-a|x|). All summands are nonnegative for tau>1/2; the sum converges for fixed t and Tonelli against |g_tau| gives absolute integrability of the interchange. Fourier inversion gives

    B_tau(f)=sum_w (1/(2pi)) integral exp(delta|x|) hat f(x) exp(i gamma x) dx.

For the symmetry pair delta and -delta at the same gamma, the combined multiplier is 2 cosh(delta x), exactly the sum of evaluation multipliers exp(±delta x). The delta=0 case also agrees. Thus

    B_tau(f)=B(f)=sum_w f(gamma-i delta).

This sum converges absolutely by compact Fourier support, rapid decay along bounded imaginary strips, and the classical zero count. The proof uses symbolic spectral positions to identify an independently source-computed functional, NOT actual zero positions as inputs. The functional is independent of tau. The prime term in the source formula is already independent of tau; consequently the full archimedean/pole functional on this domain is independent of tau as well.

This recovers the Guinand-Weil functional by deconvolving the actual exterior optical response; cf. Bombieri, Remarks on Weil's quadratic functional I (2000), Sections 2–3, https://www.bdim.eu/item?fmt=pdf&id=RLIN_2000_9_11_3_183_0 . CI-07 already gave a scalar Dirichlet-port identity with poles suppressed; the present proof retains both poles and identifies the polarized bank via NM-03's deficit records. It does not infer positivity of B from exterior passivity: inverse Poisson transport is not a positive operation on arbitrary positive exterior signals.

## PA-03 — polarized finite prime deficit pinbed and its exact cutoff cancellation (PROVED LOCAL)

Let V=C_c^infty(R), with h_g(t)=integral g(x) exp(itx) dx and h_g^#(z)=conj(h_g(conj z)). Define

    Q(g,h)=B(h_g^# h_h).

Our convention is conjugate-linear in the first argument. The product is entire and Schwartz on the real line, with smooth compactly supported Fourier transform. If both pins are supported in [-R,R] then that support is [-2R,2R]. Let T_a h(x)=h(x+a); Fourier correlation gives

    (1/(2pi)) hat(h_g^# h_h)(a)=<g,T_a h>_(L²).
    Q(g,h)=Q_inf(g,h)
      - sum_{n<=exp(2R)} w_n [<g,T_(log n) h>+<g,T_(-log n) h>].

The sum starts at n=2, and includes only prime-power addresses. The spectral identity implies Hermitian symmetry, owing to conjugation symmetry of gamma-i delta. Define the positive polarized prime deficit

    E_n(g,h)=<(I-T_(log n))g,(I-T_(log n))h>.

Exact adjoint multiplication yields

    Q_R(g,h)=Q_inf(g,h)
       - 2 sum_{2<=n<=exp(2R)} w_n <g,h>
       + sum_{2<=n<=exp(2R)} w_n E_n(g,h).

This generalizes the CI-07 signed rail decomposition to all smooth compact complex pins, with the entire archimedean/pole contribution and the original exterior deficit passport. It is NOT a new proof of Weil positivity.

**Cutoff compatibility theorem.** Let R' >= R. Every newly activated frequency a=log n > 2R has disjoint shifted support, so both cross terms vanish and E_n(g,h)=2<g,h>. Each new deficit cancels its OWN subtraction in the counterterm, entry by entry. Therefore

    Q_(R') restricted to V_R x V_R = Q_R.

No approximate phase cancellation, zero locations, or random model is used. At support-touching equality the overlap is zero in L². Counting only the positive deficits would change old pins as the bank grows; counting only the counterterm would also change them. This is a precise arithmetic counterpart of NUMMI's marked quarter. It also identifies the outstanding obstacle: Q_inf - 2 sum w_n I + sum w_n E_n must be positive AS A WHOLE. Its signed counterterm is not automatically paid by norm conservation or local phase coherence. Fake-six at address log 6 can still be detected by UZ-1's localization and PA-01's frequency tape, even though its cutoff restriction law holds too. The boundary law is not a proof of authentic multiplicativity.

## PA-04 — literal Yoneda and a countable pinbed (PROVED LOCAL; global positivity OPEN)

Let P be the small category of finite-dimensional complex subspaces U of V with inclusion morphisms. Define the contravariant presheaf Herm(U)=Hermitian sesquilinear forms on U, restrictions on morphisms, and its subpresheaf Pos(U) of positive semidefinite forms. Use the usual representable y(U)=Hom_P(-,U). Yoneda identifies Nat(y(U),Herm) with Herm(U); the matched evaluations Q|_U constitute a global compatible section of Herm, i.e. Nat(1,Herm). PA-03 gives that section from the finite prime support at every U and proves compatibility under support growth. It is NOT yet shown to land in Pos. Yoneda alone works for indefinite Hermitian forms, so cannot pay this positivity debt.

Choose a fixed nonzero nonnegative smooth bump eta with support [-1,1], integral one. Enumerate the countably many functions eta_e(x-r)=eta((x-r)/e)/e for rational r and positive rational e; enumerate independent generators, dropping a pin if already in previous span, or keep redundant pins and use the range test in PA-05. Let U_m be the first m spans. Their union is dense in V in the test-function topology: for any compactly supported smooth g, convolution with eta_e tends to g in all derivative sup norms on a common enlarged compact as e rational->0; approximate each convolution by rational-grid Riemann sums of these translates, approximating coefficients by complex rationals, with successive error control on first m derivatives. This chain is cofinal in its selected finite-span family, NOT literally cofinal in all finite subspaces of V. Density supplies the separate extension.

The functional Q is continuous on each fixed-support test space: repeated integration by parts bounds h_g uniformly on the zero strip by C_R(1+|Re z|)^(-k) times finitely many derivative seminorms; the zero count and PA-02 make Q continuous. Thus Q is PSD on V iff every finite Gram matrix

    K_m = [Q(g_i,g_j)]_(i,j<=m)

is PSD. On each restriction, prime contributions are finite and legitimately half-dense, with the exact Gamma/pole source as above. This countable universal pinbed was selected without zero input.

**RH equivalence.** In terms of Bombieri's Theorem 2 (Section 3, same primary source), the multiplicative test phi(e^x)=e^(-x/2) g(x) has Mellin transform h_g((rho-1/2)/i). Its conjugate reflected transform is h_g^# at the same point. The positivity condition in that theorem is exactly Q(g,g)>=0 on V. Therefore

    RH iff K_m is PSD for every m
       iff the global source section factors through Pos.

This is a concrete cofinal *test* reduction, not an independent proof of global positivity. Finite checks of K_m cannot establish the conclusion. A finite authenticated negative eigenvector, on the other hand, is a negative Weil witness. A diagonal-only bank is insufficient (PA-05).

If the section is positive, quotient V by the null space of Q (Cauchy-Schwarz for PSD forms makes it an actual kernel) and complete the directed isometric union of finite quotients. This constructs a Hilbert memory space with a declared inner product, without taking an inverse limit of incompatible normalized states. Its finite embeddings preserve all mutual pin inner products, not only the diagonal. It is an abstract representation of the compatible functional, not a claim an observer has infinite elapsed computation.

## PA-05 — incremental memory crystallization and a sharp hostile pin (PROVED LOCAL)

For a new pin, write K_(m+1) in blocks [K_m b; b* c]. The Schur complement criterion for PSD is

    K_m >= 0, b in ran K_m,
    Delta_m = c-b* K_m^dagger b >=0,

where dagger is the Moore-Penrose inverse. Proof: if b has nonzero projection to ker K_m, the quadratic form on a null vector and the new coordinate has an unbounded signed linear cross contribution under scaling, contradicting PSD. If b=K_m y, complete the square in (x,z) to obtain (x+yz)*K_m(x+yz)+Delta_m |z|², with y=K_m^dagger b. Conversely these conditions suffice. If the old memory is represented by vectors v_i, then c is the new squared norm, b its correlations, b* K_m^dagger b the squared length of its forced projection onto the span of old pins, and Delta_m the remaining innovation norm squared. A negative Delta or unpayable null-space correlation is a forbidden write in a positive Hilbert memory. The block test includes redundant pins and is not justified by positive individual c's. This is a specific candidate path for constructive source-side induction, still OPEN globally.

For a symbolic off-axis reflected pair of spectral points t=±i delta, delta>0, consider h_0(t)=1, h_1(t)=exp(i a t). On that finite pair only, the two-point Q has diagonal entries 2, and off-diagonal entries 2 cosh(a delta), so determinant is -4 sinh²(a delta)<0 for a!=0. For a delta=log 2, K=[[2,5/2],[5/2,2]], with eigenvalues 9/2,-1/2 and innovation -9/8. Both isolated pins look positive. The pair need not be an actual zero of zeta; these are synthetic spectral coordinates. Plane waves alone are not legal full Weil tests; to put this two-point model on the legal smooth compact domain multiply both h's by h_eta for an even nonnegative real smooth bump eta. Its values at ±i delta coincide and are real positive. Both entries scale by the same strictly positive factor and the negative determinant survives. Such an isolated two-point calculation cannot bound the contributions of all other actual zeros; Weil's theorem supplies the proper complete-source equivalence. NM-07 b=2,6 already refutes generic theta positivity/phase memory -> RH on a matched artificial conductor pair. Both artificial sources admit the same local cutoff compatibility with an added fake composite tape; genuine primitive non-Euler control remains UNVERIFIED.

## PA-06 — the pinbed reconstructs the MEMORIAE activation-slot bank, conditionally (PROVED CONDITIONAL)

When Q is PSD, PA-04 implies RH and PA-02 identifies the form with the usual positive spectral sum

    Q(g,h)=sum_gamma m_gamma conj(h_g(gamma)) h_h(gamma).

Here gamma ranges over distinct real ordinates and m_gamma is multiplicity. The translation action g(x)->g(x-a) multiplies h_g(t) by exp(iat); the paired products are unchanged even before RH. Under positivity it extends to a strongly continuous unitary action on the completed memory (strong continuity first on the dense compact tests from the seminorm bounds, then by isometry). Its conditional spectral feature realization lies in ell² of ordinates with their multiplicity weights. Repeated ordinates are not automatically independent feature vectors; multiplicity is a mass of the spectral measure. Do not count the dimension of the feature span as the count of zeros.

The distribution B already determines the weighted spectral measure under RH: smooth compact Fourier tests determine tempered distributions, and the known count bound supplies temperateness of the counting measure. A multiplicity-expanded positive-ordinate space can then be declared using these integer masses; let L take the corresponding ordinate gamma>0 on each copy. The genuine completed order and symmetry give no centered real zeros, and sum m_gamma/gamma²<infinity as in ND-01. On that space set

    P_A=A(A+L²)^(-1), 0<P_A<I, Tr P_A<infinity.
    G_A(z)=det(I+(z-1)P_A),
    A h_j = Tr(P_A^(j+1)).

Proof: the classical genus-zero product of X and absolutely convergent Fredholm product; each factor is 1-q+qz, q=A/(A+gamma²). This precisely gives the global independent Bernoulli slots of MM-09. It connects the prime pinbed and activation-count compiler by a common positive spectral memory. Symbolic spectral values occur only in this conditional identification; no nontrivial zero positions supply any of the bank construction. Conversely the MEMORIAE compiler implies RH and hence gives positivity of the source pinbed. Both sides are equivalent via RH. The open task is to establish the finite incremental Schur/range conditions from genuine prime deficits and the archimedean balance, or construct the independent-slot law from the actual theta count, without assuming either positivity. No Hilbert-Pólya operator simply postulated from exterior passivity.

## Next dependency cut

The fellowship's finite stage is the complete finite polarized Q matrix, with shape, source addresses and the signed normalization counterterm included. A legal stage move is an inclusion (or basis transport via congruence), not postselection followed by forgetting its probability. PA-03 pays restriction coherence exactly; PA-05 isolates the *remaining* conditioned innovation budget. The cheapest useful falsifiers for a proposed recursive compiler are a null-space correlation violation, negative Schur innovation, fake-six source, wrong half-density, missing Gamma/pole port or basis phase mutation. A cofinal construction with PSD innovations would suffice. It has not been supplied, and unrestricted existence of such a construction is equivalent to RH. A proof must actually bound the signed remainder, not merely rename Weil positivity as Yoneda.
