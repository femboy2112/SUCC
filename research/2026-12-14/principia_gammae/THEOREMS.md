# PRINCIPIA GAMMAE — native real Haar horizon, Gamma transform and null-energy ledger

2026-12-14. Additive continuation of [VACUI](../principia_vacui/THEOREMS.md) at fb1e2bff4306e7f04a310a72f3e2cda9c2852556, draft PR #929. Steelman Fable's six-step proposal: arithmetic interval memory embeds exactly; Gamma interchanges affine and dilation spectral bases; a wedge cup/cap has thermal defect; source stress exists on a null line; test traversability sign. Also record the user's Oily-Macaroni candidate in [OILY_MACARONI.md](OILY_MACARONI.md). Boundaries: free null-line model is not dynamical gravity; an exact real isometry is not an exact complex quantum state transport; thermal factors must distinguish Hilbert, CCR, CAR and type III algebra.

Classical shoulders: [DLMF Gamma recurrence/reflection/multiplication](https://dlmf.nist.gov/5.5), [special values](https://dlmf.nist.gov/5.4), [Stirling asymptotics](https://dlmf.nist.gov/5.11), [zeta Laurent expansion](https://dlmf.nist.gov/25.2); [Unruh modes, Appendix C](https://arxiv.org/abs/gr-qc/0208019); [modular operator for null plane algebras](https://doi.org/10.1007/s00220-022-04432-8); [Gao–Jafferis–Wall](https://arxiv.org/abs/1608.05687). No claim of historical priority; explicit derivations and discriminating failures below.

## GA-01 — exact interval wavefront embedding (PROVED LOCAL)

Take n>=1, I e_n=1_[n-1,n) in L²(R,dx), with positive half-line support. I a complex linear isometry. Define real translation T(a)f(x)=f(x-a), D(r)f(x)=r^-1/2 f(x/r). Let W_(p,r)e_n=e_(p(n-1)+r+1), 0<=r<p, same as VA-01. For B_p=(sum W_r)/sqrt p,

    T(1)I=I S, D(p)I=I B_p.

Indeed D(p) of the unit cell is its p integer child cells with equal normalized amplitudes. B_p*B_p=I, D(p) is unitary on the full real carrier, and its selected restriction is isometric. D(p)I H is the bright constant-amplitude subspace inside I H. Any orthonormal transverse p-1 vectors in the residue fiber give exact orthogonal dark details, which together with the bright range resolve I H. Dark amplitudes do not vanish; they are not necessarily dissipated or prevented from crossing a physical interface by this kinematic statement.

For fixed radix b define I_m e_n=b^(m/2)1_[(n-1)b^-m, n b^-m), m>=0. Then I_(m+1) B_b=I_m, T(b^-m) I_m=I_m S. Nested ranges, dense in L²(R_+) by simple functions and dyadic mesh. Their orthogonal differences are the packet details. Refine by all integer radices; compatibility through residue bijection r+p s as VA-01. Add real rational translations for full signed-line span. This realizes the SUCC -> CUCC change of affine observation resolution exactly. It assumes the real length Gram; not the original Gibbs phase clock.

## GA-02 — a stronger native transport obstruction (PROVED LOCAL; REFUTED exact complex positive-energy transport)

Let U(a) be any strongly continuous unitary real translation group, D(r) a unitary dilation obeying D(r)U(a)D(r)*=U(ra). Suppose a complex isometric embedding E of ell²(N) satisfies E S=U(1)E and E B_b=D(b)E for even ONE integer b>=2. Set eta=E e_1, R(t)=<eta,U(t)eta> (inner product linear in second argument).

    D(b)^k eta = b^(-k/2) sum_(j=0)^(b^k-1) U(j)eta.

U(j)eta are orthonormal for all integer j (shift common powers reduces negative indices). Therefore at any integer m,

    R(m/b^k)=<D(b)^k eta,U(m)D(b)^k eta>
            = (1-|m|/b^k)_+.

Continuity and density of b-adic rational shifts force R(t)=(1-|t|)_+ for EVERY real t. By uniqueness of Fourier transforms of finite measures, the translation spectral measure of eta is exactly

    dmu(p) = (1/(2pi)) |(exp(ip)-1)/(ip)|² dp.

This is the unit-interval spectral law, symmetric and nonzero on both p>0 and p<0. Thus U cannot have a positive generator. Indeed its spectral measure at eta is forced, not just unspecified. No isometric complex embedding with these two exact intertwining relations into the positive-energy HSMI of VA-08, even if the old modular clock is discarded. This independently strengthens VA-03. Proof uses no arithmetic Gibbs state or topology beyond stated strong continuity; tests on just integer endpoints would miss the incompatibility.

Repair choices: retain both frequency signs (complex isometry, signed translation energy); relax exact intertwining; or keep the REAL arithmetic Haar geometry and let positive frequency determine a new complex structure, as GA-03. A naive positive-frequency projection of complex memory cannot be an isometry. This obstruction is not about numerical regulator size.

## GA-03 — real arithmetic Haar flags land in the exact vacuum half-line (PROVED LOCAL)

Fourier convention fhat(p)=(2pi)^-1/2 int exp(ipx) f(x) dx. On real-valued f in L²(R), define real-linear map

    A f(p) = sqrt(2) exp(-i pi/4) sqrt(p) fhat(p), p>0,

as an element of H_+=L²(R_+,dp/p). Reality fhat(-p)=conj(fhat(p)) and Parseval give ||Af||²=||f||², Re<Af,Ag>=int f g; A is onto H_+ *as a real Hilbert space*, by restoring the negative frequencies by conjugation. It is not complex-linear in the original arithmetic scalar i. On the real flag subspace it intertwines real translations U(a) and dilations D(r) of VA-08. Positive-frequency projection introduces an imaginary correlation/symplectic form. For real disjoint supported cells, Re inner-product=0 need not imply Im=0. Original complex orthogonality has genuinely changed. Explicit hostile control: for f=1_[0,1), g=1_[1,2),
    <Af,Ag>=(2i/pi) log 2.
Indeed its real part vanishes, and imaginary part is (1/pi) int_0^infinity [2sin p-sin(2p)]/p² dp = (2/pi) int_0^infinity [cos p-cos(2p)]/p dp = (2/pi) log 2 (integration by parts and Abel-regulated cosine difference). Thus the complex-linear extension assigning e_1->Af, e_2->Ag would send e_1+i e_2 to squared norm 2-4 log 2/pi, not 2. A merely real orthogonality certificate would conceal this failure.

Let K be the standard real subspace defined in VA-08 by J Delta^1/2 with J conjugation and Delta^it=D(exp(-2pi t)); strip coordinate z=log p. For a real interval flag of support [a,b), 0<=a<b<infinity, Af extends as sqrt(2) exp(-i pi/4) exp(z/2) fhat(exp z). On 0<=Im z<=pi, exp(z) is in upper half-plane; bounded numerator exp(i b exp z)-exp(i a exp z). For Re z->+infinity the function decays O(exp(-Re z/2)); for Re z->-infinity the numerator is O(exp(Re z)), giving O(exp(Re z/2)). Uniform L² strip boundary bounds. At upper boundary g(x+i pi)=conj(g(x)), because the half-density contributes i and the chosen phase exp(-i pi/4) exactly compensates it. Thus Af belongs to K. By density and closedness L_+=A(L²(R_+,R)) subset K.

In fact equality. Let L_-=A(L²(R_-,R)). The onto real isometry implies L_+ real-orthogonal complement is L_-. With symplectic complement L'={v:Im<v,w>=0 for all w in L}, L_+'=i L_-. Reflection of real f maps positive to negative support and J A f=i A(f reflected). Therefore J L_+=i L_-=L_+'. Standard subspace modular theorem K'=J K (classical, also follows from the Tomita polar data). Inclusions L_+ subset K imply K' subset L_+', while J L_+ subset J K=K'. Hence K'=L_+' and double symplectic complement yields

    K = A(L²(R_+,R)),
    K_a = U(a)K = A(L²([a,infinity),R)).

This is a precise *native real* integration with the previously built HSMI: real dyadic arithmetic flags are dense in its standard real half-line, and translation/refinement maps are exact. On the full real signed line the induced complex structure A^-1 i A is (up to Fourier sign convention) Hilbert-transform multiplication by i sgn(p), not the pointwise old i. Distinguish the negative-frequency partner (determined by reality) from independent dark residue registers (real details). The standard-space vacuum algebra is the CCR of the new symplectic form; this does not identify the original complex TFD density or its fermionic occupation algebra with this Fock vacuum. Added real measure and positive-energy choice explicit. This repairs GA-02 exactly at real geometric level, not at complete state level.

## GA-04 — Gamma is the signed Fourier–Mellin change-of-clock matrix (PROVED LOCAL / CLASSICAL ingredients)

Use the unitary Fourier transform above on L²(R,dx) and the half-line Mellin transform (M f)_tau(omega)=(2pi)^-1/2 int_0^infinity x^(-1/2-i omega) f(tau x) dx for signs tau=+,-. Mellin diagonalizes dilations: D(r) eigenfactor r^(-i omega) in this convention. Kernel itself is the Mellin character; Gamma appears upon composing translation-frequency Fourier transform with Mellin, not as the standalone Mellin kernel.

For nu=1/2+i omega, initial regulated integral for epsilon>0,

    int_0^infinity x^(nu-1) exp((i sigma tau p-epsilon)x) dx
      = Gamma(nu)(epsilon-i sigma tau p)^(-nu).

p>0, sigma,tau signs. Remove regulator in distribution sense (or use dense smooth compact Mellin packets followed by L² Fourier unitarity); boundary value yields matrix from input Mellin omega to output Mellin -omega:

    A(omega)=Gamma(1/2+i omega)/sqrt(2pi)
        [[exp(i pi nu/2), exp(-i pi nu/2)],
         [exp(-i pi nu/2), exp(i pi nu/2)]].

Each row norm 1, rows orthogonal: |Gamma(1/2+i omega)|²=pi/cosh(pi omega), and cross products exp(i pi nu/2) conj(exp(-i pi nu/2))=i. Hence A* A=I at each omega; frequency reversal accounted. Exact coherent split/recombine, including global Gamma phase (omitting phase breaks equality with Fourier transform even when power spectrum unchanged). Signed columns differ in relative phase by pi/2. For omega>0,

    |A_++|² = 1/(1+exp(2pi omega)), |A_+-|²=1-|A_++|².

The Hilbert weights have a Fermi-like logistic shape, not proof of actual fermionic thermal occupations. On scalar KG boost modes without L² half-density the Gamma factor is Gamma(i omega) (analytic continuation from Re nu>0), with |Gamma(i omega)|²=pi/(omega sinh(pi omega)). Analytic boundary factors have modulus ratio exp(-pi omega); canonical CCR Bogoliubov coefficients satisfy |alpha|²-|beta|²=1, so |beta|²=(exp(2pi omega)-1)^-1. For CAR normalization with plus sign, |beta|²=(exp(2pi omega)+1)^-1. Frequency omega>0, no zero-mode substitution, dimensionless boost parameter. These are conditional modes of the standard free horizon calculation, not new equality of MEMORIAE's log-n Gibbs with Rindler state. Modular KMS corresponds to dimensionless inverse temperature 2pi for boost generator (VA-08); physical temperature needs acceleration and units. Full signed matrix unitary not positive-frequency-only isometry, consistent with GA-02.

## GA-05 — p-port Gamma ledger and affine renormalization (PROVED LOCAL)

For N consecutive quotient blocks and radix p>=2, a_r=(r+1)/p, 0<=r<p,

    L_r(N)=sum_(n=1)^N log[p(n-1)+r+1]
          =N log p+log Gamma(N+a_r)-log Gamma(a_r).

Sum over r gives log Gamma(pN+1) exactly by enumeration or Gauss multiplication; equivalently prod Gamma(a_r)=(2pi)^((p-1)/2)/sqrt(p). The total successor ledger is log Gamma(N+1). For a fixed p-port unitary F, accumulated transformed log-energy block H_N=F diag(L_r) F*. Its off-diagonal entries are linear combinations of the port Gamma logs with all common scalar terms canceled. For binary Haar, 2 sum delta_n=L_0-L_1:

    exp(2 sum delta_n)=Gamma(N+1/2)/(sqrt(pi) Gamma(N+1))
                     = prod_(n=1)^N (2n-1)/(2n).

This ratio decays N^-1/2/sqrt(pi), not the conventional Wallis product tending pi/2 (related Wallis/central-binomial ratio). General port difference L_r-L_(p-1)=(a_r-1) log N-log Gamma(a_r)+O(1/N). Relative to the mean Lbar: centered log divergence (a_r-abar)log N and renormalized finite part -log Gamma(a_r)+mean_s log Gamma(a_s). Here abar=(p+1)/(2p). Thus the full traceless accumulated energy operator has explicitly known logarithmic counterterm and p-dependent finite Gamma matrix. Stirling log Gamma(N+1)=(N+1/2)log N-N+(1/2)log(2pi)+O(1/N). Its constant belongs to the full factorial ledger; the p-port finite parts contain it only through the multiplication normalization. These are sums of *coefficients* over blocks, not a normalized state's total physical heat. Transport residues unitarily before summing.

There is an exact derivative bridge to Oily-Macaroni: D(a)=lim sum_(k=0)^(N-1)[1/(k+a)-log(1+1/(k+a))] = log a-psi(a) (a>0); Gauss digamma relation gives sum_r psi(a_r)=p psi(1)-p log p. Hence

    sum_r D(a_r) = p gamma + log(p!)-p log p + p log p = p gamma + log(p!).

Proof sum log a_r = log(p!)-p log p. The normalized per-port tangent sum = gamma+(1/p)log(p!), not gamma alone, unless subtracting explicit factorial counterterm. This is an exact p-port tangent renormalization law tied to Gamma. It also shows why a radius/cutoff must be held fixed when comparing constants. In particular D(1/2)=gamma+log 2.

## GA-06 — the finite thermal snake and its exact loss flag (PROVED LOCAL)

At dimension d (finite regulator) let |cup>=sum_i sqrt(w_i)|i,i>, w_i>0, sum w_i=1, cap its adjoint in the declared basis. Then

    (cap_12 tensor I_3)(I_1 tensor cup_23)=rho=diag(w_i).

No transpose issue for real matched Schmidt basis; general matching needs conjugate dual. This is conditional postselection, not a deterministic channel. The bare cup/cap is not a rigid-category snake identity because Schmidt weights vary; inverse weighted cap unbounded as w_i->0, or needs non-unit physical success. Exact norm ledger for a selected output is rho* rho+ (I-rho²)=I, with complementary Kraus sqrt(I-rho²), plus tag retained. For a bosonic boost mode q=exp(-pi omega), normalized formal two-oscillator TFD w_n=(1-q²)q^(2n) (omega>0), snake=(1-q²)exp(-2pi omega Nhat). For a fermionic mode w=(1,q²)/(1+q²), same Gibbs filter normalization. This is an actual mode-regulated SUCC->joint test->FUCC map with thermal filter, but no assertion of a normal global tensor-product Schmidt cup for continuum type III wedge algebras. Standard algebraic modular pairing survives without a type-I density; deriving an operational detector channel with physical stress requires specific smearing and coupling, not this formal snake alone. Postselection/communication is essential, no signalling through an undisturbed entangled vacuum.

## GA-07 — native null current stress and modular first moment (PROVED LOCAL within declared free field)

Ordinary bosonic second quantization of H_+ in dp normalization (g/sqrt p). Let [a(p),a*(q)]=delta(p-q). Choose real Hermitian chiral current distribution

    j(u)= i/sqrt(2pi) int_0^infinity sqrt(p)[a*(p)e^(ipu)-a(p)e^(-ipu)] dp,
    T(u)= (1/2) :j(u)^2: .

Normal ordering relative to the Fock vacuum, not a metric variation in a dynamical manifold. This field carries [j(u),j(v)]=i delta'(u-v) (Fourier distribution). For real smooth compact support f on u>0, j(f)Omega corresponds to i p fhat(p) on dp/p, analytic upper-strip with boundary conjugacy, so its Weyl observables are in M(K). Bounds: integration by parts fhat(p)=O(|p|^-k) in upper half plane for arbitrary k, since support positive and smooth; low p O(p); chosen i compensates p sign at upper boundary. We do not need equality of current-smear algebra and all K for the following generator identities.

On finite-particle smooth compact momentum cores supported away p=0, distributional quadratic forms tested by approximating 1 and u by broad smooth cutoffs yield

    int_R T(u) du = int_0^infinity p a*(p)a(p) dp = P_F >= 0,
    int_R u T(u) du = dGamma[-i(p partial_p + 1/2)] = B_F.

The aa and a*a* terms are supported at p+q=0 for the complete-line integrals (or derivative delta there) and vanish on the core. The a*a term yields delta(p-q) or -i delta'(p-q); integration against sqrt(pq) yields both derivative and half-density coefficient. The operators on the right are the established self-adjoint generators; equalities on the core are form identities, not pointwise operators. Translation e^(ia P_F), dilation e^(i log(r) B_F). Thus for our modular sign convention

    -log Delta_F=2pi B_F = 2pi int u T(u) du.

This pays Fable's stress/first-moment proposal in the explicit free current realization; T is a 1+1 chiral null stress distribution, not a four-dimensional tensor from arithmetic or complete Einstein matter action. Translation energy positive from construction, boost energy signed. Metric stress normalization and Newton constant not inferred from a Haar norm.

## GA-08 — crossing sign obstruction and local negative-energy control (PROVED LOCAL / REFUTED naive complete-line opening)

For ANY unitary CUCC control V on this same free Fock space, from vacuum,

    Delta E_null = <V Omega,P_F V Omega> >= 0

whenever finite (otherwise nonnegative extended expectation). Hence no control, local or nonlocal, acting solely on this Hilbert space can create NEGATIVE COMPLETE-LINE averaged null energy from vacuum, since P_F Omega=0. If V=e^(i epsilon G) and expansion holds in the P_F^1/2 form norm, Delta E_null=epsilon²||P_F^1/2 G Omega||²+o(epsilon²), first derivative zero. This is a sign verdict without guessing a coupling or fitting an area. Concrete bilocal control: choose nonzero real f,g in C_c^infty with supports strictly positive and negative respectively. j(f) and j(g) commute in Weyl form by the local delta-prime commutator; the latter observable belongs to M(K)' because reflection sends the current one-particle vector to minus J of the positive partner. Set G=sin(j(f)) sin(j(g)), a bounded self-adjoint operator, V=e^(i epsilon G). This is an explicit coupling of the two commuting wings. With h_f=j(f)Omega and h_g=j(g)Omega in one-particle space, h_f,h_g real-linearly independent by real Fourier injectivity and disjoint supports. Write G Omega=-(1/4) sum_(s,t=+-1) st W(sf+tg)Omega, W(k)=exp(i j(k)). Coherent vectors have finite P form norm, and powers G^n expand in Weyl vectors of smears of size at most n times f,g, coefficient l1 norm <=1. P_F^1/2 form norm grows at most linearly in n, so the exponential series is valid in form norm. The second coefficient is explicitly
    (1/16) sum_(s,t,s',t'=+-1) st s't' <h_(sf+tg), P_1 h_(s'f+t'g)>
           exp[-||h_(sf+tg)||²/2-||h_(s'f+t'g)||²/2+<h_(sf+tg),h_(s'f+t'g)>].
It is strictly positive: the two jointly Gaussian commuting smear observables have nondegenerate real covariance, so sin(X)sin(Y) is not a constant vacuum random variable, G Omega has non-vacuum component, and kernel P_F is exactly vacuum. This proves positive quadratic response for the explicit bilocal control (not just nonnegativity). Nonnegative conclusion for arbitrary V does not depend on commutation, fine smearing or strength. Do not claim this implements a physical GJW boundary interaction. A different background, modified dynamics, incomplete null generator or changed gravitational boundary conditions void the premise.

Local negativity is not excluded: normalized real nonnegative compactly supported momentum f away p=0, |2_f>=(a*(f))²Omega/sqrt 2; state (Omega+epsilon|2_f>)/sqrt(1+epsilon²). Set chi(u)=<Omega,j(u)|1_f>>=-i/sqrt(2pi) int sqrt(p) f(p)e^(-ipu) dp. Then

    <T(u)>=[sqrt(2)epsilon Re(chi(u)^2)+2epsilon²|chi(u)|²]/(1+epsilon²).

At u=0 chi is nonzero imaginary, so for 0<epsilon<1/sqrt 2 local T(0)<0. But int chi²=0 (sum of strictly positive frequencies); int |chi|²=int p|f(p)|²; total 2epsilon² int p|f|²/(1+epsilon²)>0. This is a genuine counterexample to inferring global focusing sign from local negativity; not a prepared cross-wing control or traversable bridge. GJW uses coupled boundaries of an existing gravitational geometry and the corresponding horizon integral, not this fixed free null line. Native bridge metric, stress transport and choice of physical averaged null generator remain unpaid. Never substitute the whole-line positive P_F for the GJW background horizon integral.

## GA-09 — what remains (HYPOTHESIS / UNVERIFIED)

Real native integration (GA-01/03) and two independent rigorous obstructions (VA-03/GA-02) specify the route: retain arithmetic Haar flags and derive a *new* complex structure from vacuum symplectic orientation. Need a state/algebra-level map recovering original prime/Fermi Gibbs correlations on genuine finite observer probes; faithful complex isometry or unchanged pure-point modular clock is ruled out. Neither Gamma phase nor the formal thermal snake proves the missing map. Test a channel on arithmetic block histories against projected real flags, with explicit phase and cross-energy transport; compare actual current smear covariance and IF-08 curvature contrast using fixed normalization. Positive probe: real Gram match and strict HSMI; negative controls: imaginary Gram mismatch, dropped log-energy interference, discarded tags, and bilocal controls that cannot make whole-line P negative. Geometry requires covariant matter coupling and retarded gravitational response on a real dynamical background. No full ER=EPR, RH or Collatz claim.
