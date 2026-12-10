# IX-01–03. A source-preserving stroboscopic quantum encoding on the inherited Einstein exterior

## Domain and provenance

Use exactly CJ-02/CJ-06 of #829. For fixed integer rank r>=2 let c=r(r-1), h=r-1/2, D=y^2-c, F=2(y-h), rho^2=beta y, dx/dy=sqrt(D)/y. The parent has a local Einstein–scalar–magnetic matter action with inverse-designed positive coefficients. No changes to that action or geometry here. Choose a free minimally coupled scalar probe of mass mu>=0, zero background value, and the fixed exterior Killing time t. Its positive-frequency spectral-amplitude Hilbert space is the direct sum over spherical harmonics (l,m) of L2(R,ds), where ds/dx=1/F. In each channel
    A_l=-d_s^2+W_l(s),
    W_l=F[mu^2+l(l+1)/rho^2]+rho_ss/rho,
    H_l=hbar sqrt(A_l).
The parent proves essential self-adjointness and nonnegativity of A_l, ker A_l=0, and spectrum [0,infinity). Our new spectral result is stronger than membership in essential spectrum: an isometric continuous-frequency channel with exact group intertwining. Classical context: Ishibashi–Wald, Class. Quantum Grav. 20 (2003) 3815, https://doi.org/10.1088/0264-9381/20/16/318 ; Cook/Kato two-Hilbert-space scattering method, Yafaev's lectures, https://nms.kcl.ac.uk/alexander.pushnitski/scattering/yafaev.pdf . We prove the needed channel directly and do not assume completeness of scattering for the full potential (which may grow to the right).

## IX-01. Left-horizon continuous channel and no point spectrum (paper proof)

From the actual parent geometry, F=4h x+O(x^2) near x=0 and s=log(x)/(4h)+O(1). The parent formula
    rho_ss/rho=(y-h)(y^3+h y^2-3cy+ch)/D^2
is smooth at y=h and vanishes there. Therefore for each fixed l,mu,
    W_l(s)=O_l,mu(exp(4h s)) as s->-infinity.
In particular W_l is integrable at the left end, even when it is unbounded on the right. The derivative identity is independently checked in constraint_oracle.py. On a sufficiently negative half-line one can bound W_l<=C_mu(1+l(l+1)) exp(4h s), with C independent of l; growing angular labels generally demand deeper horizon asymptotics at a fixed potential tolerance. This is not a localization theorem for the full code at t=0.

Let A_free=-d_s^2 on L2(R). Let H_- consist of states supported at negative momentum p in Fourier space. Choose a smooth real cutoff J(s) equal to one sufficiently far left, zero on a right half-line, 0<=J<=1. Then
    Omega_l = strong-lim_(T->+infinity) exp(iT A_l) J exp(-iT A_free)|_(H_-)
exists and is an isometry, and intertwines the two unitary groups. The parameter T in this proof is the auxiliary A-group parameter, not the physical Killing time. Proof: a dense class has Fourier transform smooth with compact support p in [-b,-a], b>a>0. For psi_T=exp(-iT A_free) psi, on s>=-a T the derivative of the Fourier phase sp-T p^2 is s-2Tp, bounded below by a T and by a constant times T+|s|. Repeated integration by parts in p, with all endpoint terms zero, gives |psi_T(s)|+|d_s psi_T(s)|<=C_N(T+|s|)^(-N). Terms differentiated from the inverse phase derivative carry T/(T+|s|)^2, so the same bound follows inductively. The L2 norm on that region is O(T^(1/2-N)), integrable for N>=2. On s<-a T, J'=J''=0 for large T and W_l<=C exp(-4ha T). Therefore
    ||(A_l J-J A_free) psi_T||
    =||-2J' psi_T'-J'' psi_T+W_l J psi_T||
is integrable in T. Smooth cutoff, bounded W_l J and the dense Schwartz packets justify the derivative on the operator domains; integrate it to obtain the limit. The uniform norm bound extends it to H_-. Also ||(1-J)psi_T||->0, giving isometry. Shifting T in the definition gives
    exp(-it A_l) Omega_l = Omega_l exp(-it A_free)
for all real t. The isometric range is reducing, and the identity extends by spectral calculus to sqrt(A_l) and all bounded Borel functions. Fourier momentum p=-omega on H_- identifies the range with L2((0,infinity),domega), where H_l is multiplication by hbar omega. No claim of all-channel asymptotic completeness or constructive numerical scattering evaluation.

There are no point eigenvalues of A_l. Negative and zero are excluded by the positive form and CJ-06. For lambda=p0^2>0, solve u''+p0^2 u=W_l u. Put (u,u'/p0) into a frame rotating by the free constant skew matrix p0[[0,1],[-1,0]]. The transformed vector obeys a first-order system with integrable coefficient bounded by |W_l|/p0 on the left half-line. Its fundamental matrix and inverse converge there: Gronwall bounds both, and integrating their derivatives yields Cauchy limits, whose product is I. For a nonzero solution the limiting vector is therefore nonzero. Hence u(s)=a cos(p0 s)+b sin(p0 s)+o(1), with a,b possibly complex and not both zero. Its squared modulus has positive average per period; uniform small error far left makes its integral over infinitely many periods diverge. Thus no such eigenfunction is L2. Distributional eigenfunctions are classical by local ODE regularity. Every time-one exp(-i Delta H_l/hbar), Delta>0, also has no eigenvectors: the preimage of a fixed phase under omega->exp(-i Delta omega) is countable, and the spectral measure of each singleton is zero. The same holds for their countable direct sum on the one-particle space. We do not claim absence of singular continuous spectrum in the full operator.

## IX-02. An exact stroboscopic intertwiner, with a necessary vacuum line (paper proof)

Use TL-02 and CJ-07's additive rational solenoid S=(R x Zhat)/diag Z, Haar probability, H_ar=L2(S). Characters chi_q for q in Q form an orthonormal basis. Define T_a psi(X)=psi(X-a), U_b psi(X)=psi(b^-1 X), b=16. For the literal source r in Z_(2) (odd denominator), iota(r)=[r,(r at 2,0 odd)] is the unique additive lift of the unwrapped domain. With actual forcing g(n) and R_0=0, R_n=bR_(n-1)+g(n),
    U_n=T_(iota(g(n))) U_b.
These unitaries are exact native steps. Their homogeneous part maps chi_q to chi_(q/b).

Split H_ar=C chi_0 plus H_ar^0. Choose exactly one representative q0 from each nonzero multiplicative orbit q0 b^Z, e.g. the unique signed rational with 1<=|q0|<b. The orbit basis chi_(q0 b^k), k in Z, becomes e^(ik theta) in L2(circle,dtheta/2pi). Then U_b is multiplication by exp(-i theta). There are countably infinitely many such orbits. Assign one distinct angular index l>=0 (with m=0) to each orbit. This bijection is an explicit but noncanonical design; one can instead use disjoint bands in one channel at higher energy cost.

Fix a calibrated step duration Delta>0 and the same frequency band on every assigned angular channel,
    I=[2pi/Delta,4pi/Delta).
Map e^(ik theta) to sqrt(Delta/(2pi)) exp(ik Delta(omega-2pi/Delta)) in L2(I,domega), zero outside. This is a unitary map onto that band by the change theta=Delta omega-2pi, with orthogonality and completeness of circle Fourier modes. Follow it by the isometric horizon wave map Omega_l of IX-01. Combining the mutually orthogonal angular ranges gives an isometry J_1 from H_ar^0 to the one-particle probe Hilbert space H_1. Its range C_1 reduces H_1's Killing Hamiltonian H_wave, and
    exp(-i Delta H_wave/hbar) J_1 = J_1 U_b.
On C_1 the energy is in [2pi hbar/Delta,4pi hbar/Delta], despite the unbounded full wave spectrum. This uses an actual continuous spectral channel rather than equating a bounded logarithm to the full differential operator. It does not imply a finite local energy cost uniformly in angular label or a local observable representation.

No full isometric intertwiner of H_ar into this one-particle system can extend J_1 and implement U_b: the arithmetic constant vector chi_0 is a unit eigenvector at eigenvalue 1, whereas the one-particle time-step has no point spectrum by IX-01. To supply the reference line, use the symmetric Fock space F(H_1)=C Omega_vac + H_1 + ... with positive generator dGamma(H_wave). Define
    J chi_0=Omega_vac,   J|_(H_ar^0)=J_1.
Then J is an isometry onto the closed reducing code space C=C Omega_vac + C_1, and
    exp(-i Delta dGamma(H_wave)/hbar) J=J U_b.
This is a mathematical Fock quantization of the selected positive-frequency amplitude space. No Hadamard extension through the horizon, physical vacuum selection or gravitational stress of that vacuum is asserted.

For each actual source step define a unitary on H_1
    K_n=J_1 T_(iota(g(n)))|_(H_ar^0) J_1^* + (I-P_C1),
where the first summand is supported on C_1. It is unitary since translations preserve mean-zero, and its second quantization Gamma(K_n) fixes the Fock vacuum. Thus the complete field-code dynamics
    Uhat_n=Gamma(K_n) exp(-i Delta dGamma(H_wave)/hbar)
satisfies Uhat_n J=J U_n. The source kicks are explicit nonlocal abstract operators; no claim that a compact spacetime-supported local interaction or freely evolving fixed-background field realizes them. Arbitrary bounded logs of K_n or externally scheduled controls do not supply stress-energy. The work constraint is IX-05.

Represent the character multiplication operator on C by Mhat_q=J M_(chi_q) J^*. It obeys multiplication, adjoint and unit relations relative to P_C; in particular the character product can move between vacuum and one-particle, so the mean-zero subspace alone would not carry the full algebra. Then
    Uhat_n^* Mhat_q Uhat_n = chi_q(iota(g(n))) Mhat_(bq) on C,
    (Uhat_n ... Uhat_1)^* Mhat_q (Uhat_n ... Uhat_1)
         = chi_q(iota(R_n)) Mhat_(b^n q) on C.
This is a genuine intertwiner of the selected *discrete* Schrödinger–Heisenberg representation, not simply a matching of eigenvalues. The prescribed signed source and original zero seed are retained. Conventions: U acts on wavefunctions by precomposition with the inverse point map; hence the displayed Heisenberg phase is positive. A change of seed changes the state, not the kicks.

## IX-03. Selected boundary preparation with finite readout precision (paper proof)

The exact seed X=0 is the evaluation state on C(S), not a normalizable delta in L2(Haar), nor the constant wavefunction. This distinction is important: the vacuum line above represents chi_0, not the actual selected point. A precise limiting preparation is possible without assuming normality. Let d_j be a divisibility-cofinal nested conductor sequence, eps_j>0 with eps_j<1/2 and eps_j d_j->0. Put
    E_j={X: distance(p_(d_j)(X),0)<=eps_j},
    psi_j=1_(E_j)/sqrt(2 eps_j).
The circle port is surjective and pushes Haar to circle Haar, so these are unit vectors. For q=a/d with d|d_j, every point in E_j satisfies
    |chi_q(X)-1| <= 2pi |a| (d_j/d) eps_j.
For any finite time t the actual pulled-back character has q replaced by b^t q and the known affine source factor; the same bound with b^t pays for that amplification. For growing finite banks choose eps_j small enough, e.g. 2^(-j-2)/(d_j b^j) when |a|<=1 and t<=j, and divide additionally by the numerator bound when needed. Thus evaluations on every fixed finite set of labelled multitime observables converge to the true selected history; uniform approximation by character polynomials gives continuous scalar readouts. The observer does not sample a random alternate seed in place of the actual point. This is an approximation of the singular boundary state on its observable algebra.

J psi_j lies in the vacuum+band code. Its Killing energy is bounded above by 4pi hbar/Delta for all j; the vacuum weight is |<chi_0,psi_j>|^2=2 eps_j. Thus the energy is bounded below by (2pi hbar/Delta)(1-2 eps_j), not tending to zero. The state localization in the arithmetic carrier makes psi_j weakly tend to zero in L2 by absolute continuity of L2 integrals on sets of vanishing Haar measure; compact expectations vanish, regardless of whether pi is normal. This is a *birth-state* approximation, not the statistical shell-state vacuum of VA-01. The expectation of the identity remains one. Bounded Killing energy and vanishing compact signatures need not indicate vanishing physical local stress or selected equidistribution. The Fourier bands are chosen at nonzero frequencies and arbitrary states may lack the regularity needed for a local stress tensor. Hadamard or local implementation properties must be proved separately. The exact rational probe checks forward phases, finite rational mesh shift/orthogonality and paid finite readout bounds; no numeric scattering run is claimed.
