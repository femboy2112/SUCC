# PRINCIPIA INTERFACIEI — Haar-resolved stress, coherence curvature, and the regulated metric

2026-12-14. Additive continuation of PONTIS EX CUCC at 03eab82165429aa149eb3d12ab8429bf9fe0b6fc, Main XXX ancestor 4830c1e. User proposes phase-matched crossing and complementary causal deformation, then specifically requests fixed-marginal second-order cross-wing curvature compared with a Haar-layered Fermi–Dirac network. Keep separate: (i) exact induced linear curvature covariance quadratic in coherence lambda; (ii) geometric second order in added matter amplitude; (iii) nonlinear second order in stress on native prescribed characteristic data; (iv) uncomputed self-consistent native quantum metric. Units c=hbar=1, signature (-+++), kappa=8pi G. No actual wormhole transmission or physical geometry from static arithmetic alone.

Donors: [PX-01–11](../principia_pontis_ex_cucc/THEOREMS.md), [RE-01–04](../principia_unitatis_cucc/RELATIONAL_ER_EPR.md), [QI](../principia_unitatis_cucc/QUANTUM_NOISE_INFLUENCE.md), [FW-03–04](../principia_unitatis_cucc/GRAVITATIONAL_FLYWHEEL.md), [PD](../../2026-12-13/principia_pontis_dynamica/README.md), [PO-07](../../2026-12-09/principia_pontis/NATIVE_BRIDGE.md). No edits to donors. Classical shoulders: [Galley–Behunin–Hu oscillator-field model](https://arxiv.org/abs/1204.2569), [Hu–Verdaguer stochastic gravity](https://arxiv.org/abs/0802.0658), [DLMF 5.5 multiplication](https://dlmf.nist.gov/5.5), [thin-shell junction and balance equations](https://arxiv.org/pdf/gr-qc/9409045). No claim of historical priority.

## IF-01 — source constraints and Haar port ledger (PROVED LOCAL; identifiability boundary)

Fix a common phase reference and matched mode normalization at the *same local interface*; two rails are internal channels, not two spacelike observers being magically connected. For real fields use real aligned phases, or harmonic analytic amplitudes a,b in a common frequency/flux basis; rotate the second amplitude by the marked phase -phi. Set B=(a+exp(-i phi)b)/sqrt 2 and D=(a-exp(-i phi)b)/sqrt 2. Then

    |B|²=(|a|²+|b|²+2 Re(a conj(b) exp(i phi)))/2,
    |D|²=(|a|²+|b|²-2 Re(a conj(b) exp(i phi)))/2.

Total norm conserved. The energy statement needs the flux norm: for two real scalar characteristic fields the flux is sum (partial_v phi)^2, so with constant Haar rotation the derivative fields obey the same identity, exactly; packet analysis of derivative amplitudes in L²(dv) is orthogonal. On a varying background use the actual flux measure and normalize its child packets; naive unweighted field samples need not conserve physical energy. If a basis V(x) changes, D_mu=partial_mu+V*partial_mu V appears in the kinetic energy after rotating. Dropping that connection drops the backreaction of the interface frame. No instantaneous spectral projection onto an arbitrary frequency comb is presumed causal. A passive retarded realization is constructed below.

The flat internal basis alone cannot determine a stress tensor: orthogonal transformation of two identically coupled Klein–Gordon fields preserves their total stress at every point. For any real O, sum_i partial_mu(O phi)_i partial_nu(O phi)_i=sum_i partial_mu phi_i partial_nu phi_i. A mere Haar rewrite cannot make geometry phase selective. Distinct local couplings, their clocks, support and an action are needed. A density/port transcript cannot choose their metric coupling uniquely: multiplying a test action by a positive constant leaves its homogeneous field equations unchanged while scaling Hilbert stress. A curvature term xi R D² also leaves flat equations at R=0 unchanged but adds the improvement xi(g_mu nu box-nabla_mu nabla_nu+G_mu nu)D² to curved stress (usual nonminimal convention). Thus no uncalibrated route from information norm to unique physical T. We introduce a specific minimal calibrated action; its predictions are conditional on that realization, not a derivation of G from arithmetic.

## IF-02 — a covariant local selective rail action and stress tensor (PROVED LOCAL in declared model)

Let M be a Lorentzian manifold with smooth timelike two-sided interface Sigma, induced metric gamma_ab and embedding X^mu. Bulk real massless scalars B,D are symmetric/difference Haar child fields. Let q be a scalar on Sigma (the local virtual-field memory), with surface gradient. Declare constants Omega>0, g!=0, ell>g²/Omega², so the quadratic potential U=ell D²/2+g q D+Omega² q²/2 is positive definite. Use the continuous trace of D across Sigma. Action

    I = (1/(2 kappa)) integral_M sqrt(-g) R
        - (1/2) integral_M sqrt(-g) [ (nabla B)²+(nabla D)² ]
        - integral_Sigma sqrt(-gamma) [ (D_a q D^a q)/2 + U(D,q) ].

Gravitational boundaries use the usual compatible Einstein boundary prescription, or distributional thin-shell metric with continuous induced metric. This particular model has zero bare surface tension at B=D=q=0; no physical stable isolated material wall or nonperturbative embedding is claimed. The surface action is a genuine variation, not externally stipulated force. Varying metric and induced metric at fixed embedding gives

    T_bulk_mu nu = partial_mu B partial_nu B+partial_mu D partial_nu D
                   - g_mu nu[(nabla B)²+(nabla D)²]/2,
    S_ab = D_a q D_b q - gamma_ab[(D q)²/2+U],
    T_total^{mu nu}=T_bulk^{mu nu}+delta_Sigma e_a^mu e_b^nu S^{ab},

where delta_Sigma is normalized with the invariant surface measure. These are Hilbert stress tensors of the entire marked action. Equations: box B=0 smoothly; box D=0 off surface; continuous D, [n partial D]=ell D+gq in oriented minus-to-plus normal; (box_gamma-Omega²)q=gD. The jump equation follows by integrating the normal part of box D against the delta source. Varying X or diffeomorphism invariance supplies mechanical normal force balance, not supplied by elastic energy conservation alone. In distribution notation tangential balance D_a S^a_b=-[T_nb], normal balance [T_nn]=S^{ab} mean K_ab for the usual oriented extrinsic curvature. Use reflection-symmetric planar realization below: K average=0 at leading order and equal normal pressures, while the tangential equation follows explicitly from field equations. Single-sided illumination instead generally needs recoil/support; omitting it would violate conservation. This is an additional matter action, not the inherited PONTIS material functions or a unique output of arithmetic.

Energy matching on flat stationary plane x=0 with y,z translation invariance (all quantities per unit transverse area). Bulk energy density e=[dot B²+B_x²+dot D²+D_x²]/2, momentum T_tx=dot B B_x+dot D D_x (energy flux=-T_tx), E_Sigma=dot q²/2+U. Wave equations and surface oscillator qddot+Omega² q=-gD(0) give

    dE_Sigma/dt=(ell D+gq) dot D=[D_x] dot D.
    d/dt (integral e dx + E_Sigma)=only end flux.

All terms have declared units, couplings with the dimensions needed by the bulk and surface integrals. No sink called heat: for finitely supported pulses the port residue, wall energy and transmitted/reflected energy sum. Thermalization requires additional bath and coarse graining, not this conservative action.

## IF-03 — exact resonant interface, causal and phase-selective (PROVED LOCAL)

On flat plane for frequency omega=k>0, real fields represented by Re(d(x)e^(-i omega t)), take D=A exp(ikx)+R exp(-ikx) for x<0, D=T exp(ikx) for x>0. B is free across interface. For unit incoming D, continuity t=1+r, surface oscillator response (Omega²-omega²)q=-g t, jump [d_x]=2ik r. Set delta=Omega²-omega². Then

    t_D=2ik delta / [(2ik-ell)delta+g²],
    r_D=(ell delta-g²) / [(2ik-ell)delta+g²],
    q_D=-2ik g / [(2ik-ell)delta+g²].
    t_B=1, r_B=0.

For all real k>0, |t_D|²+|r_D|²=1 (same wave speed/flux normalization). At omega=Omega: t_D=0, r_D=-1, q_D=-2i Omega/g. The matched Haar channel crosses exactly while the complement reflects and excites the local virtual field. The oscillator retains reactive energy, but steady reflection is not permanent storage or irreversible heat. Retarded oscillator elimination gives q(t)=q_free(t)-(g/Omega) integral_0^t sin(Omega(t-s))D(s,0) ds, acting on actual time history; no future input. Free term is the marked initial quarter. Near resonance if |ell delta|<=g²/2, |t_D|²<=16 k² delta²/g^4. Generic finite-band packet cannot be perfectly rejected; perfect monochromatic cancellation does not imply a universal instantaneous causal filter. Galley–Behunin–Hu supplies related oscillator-field physics; this is an explicit stable, Haar-directed variant.

At late outputs rotate back to original child coordinates using H^*=H. For complex unit-normalized incoming vector, the transmitted map S=H diag(1,t_D) H and reflected R=H diag(0,r_D) H satisfy S* S+R* R=I at every real frequency, including the complementary phase. Translation/phase propagation between declared endpoints adds unitary factors, not gain. One must track oscillator initial/final state for finite-duration data. No crossing of PONTIS horizons from this local timelike interface.

## IF-04 — geometric response from the tensor, not energy guessed from entropy (PROVED LOCAL at amplitude²)

Choose the reflection-symmetric planar two-sided preparation in the auxiliary model. Both B and D are even in x at fixed t (can be continuous and have derivative jump). q is independent of y,z. All fields scaled by small amplitude epsilon. Zeroth-order Minkowski, since action has no vacuum surface stress; T_total=epsilon² T_2+O(epsilon^4) on this parity branch, and fix the interface x=0 using reflection. Matter coefficients and metric expansion assumed regular on a compact weak-field patch, no global finite energy on infinite plane. This is an explicit solution of the **order-epsilon² distributional Einstein coefficient equations**, not a proof of nonlinear all-time thin-shell existence. At order 2 the flat bulk/surface solutions are sufficient; corrected field equations first enter order 3; parity enforces zero net normal force at the plane. The conserved coefficients are

    T_2,tt=e+E_Sigma delta(x),   T_2,xx=e,  T_2,tx=dot B B_x+dot D D_x,
    T_2,yy=T_2,zz=(dot B²-B_x²+dot D²-D_x²)/2
                      +[dot q²/2-U] delta(x),

others zero. Surface pressure is not surface energy; they are independent predictions. The Ward identities partial_t T_tt=partial_x T_tx and partial_t T_tx=partial_x T_xx hold distributionally: first follows from the energy jump in IF-02, second from equal reflection-symmetric normal stresses. No externally held single-sided mirror is smuggled into the source.

Use plane-symmetric conformal orbital gauge

    ds²=e^(2 epsilon² A)(-dt²+dx²)+e^(2 epsilon² R)(dy²+dz²)+higher orders.

Here R is a screen deformation coefficient, not reflection amplitude or four-curvature. The actual linearized Einstein tensor follows by differentiating warped Ricci: with eta=diag(-1,1), box=-partial_t²+partial_x²,

    G_ab^(2)=-2 partial_a partial_b R+2 eta_ab box R,
    G_yy^(2)=G_zz^(2)=box A+box R,

all other vanish. Hence the full coefficient metric is determined up to homogeneous data and coordinate normalization by

    R_xx=-kappa T_tt/2, R_tx=-kappa T_tx/2, R_tt=-kappa T_xx/2,
    box A=kappa T_yy-box R.

The Ward identities are precisely integrability of the specified Hessian. Construct R on a simply connected patch by integrating the conserved derivatives (including distributions); explicit even construction: choose R(0,x) with R_xx(0,x)=-kappa T_tt(0,x)/2, choose R_t(0,x) with derivative -kappa T_tx(0,x)/2, then integrate R_tt=-kappa T_xx/2 in t. Constraint propagation is exact. The remaining wave equation for A has local distributional solution with chosen consistent initial data (1+1 retarded Green/D'Alembert). This is not a choice of all-zero metric data in presence of stress. Spatially infinite sources are interpreted locally/per unit area, not as finite ADM energy. h^(2) is genuine metric coefficient with no entropy-to-area conversion inserted.

In particular, on the interface

    [R_x]=-kappa E_Sigma/2,
    [A_x]=kappa (P_Sigma+E_Sigma/2),

where P_Sigma=dot q²/2-U. The first identity follows from R_xx; second from box A. These jumps are the linearized thin-shell conditions; e.g. with fixed unit coordinate screen area the fractional proper area is 2 epsilon² R. They are physical extrinsic-curvature jumps in this matched gauge (continuously identified physical screen), not a throat. At a resonant symmetric D incidence of amplitude d_in on EACH side, d(0)=0, q=-4i Omega d_in/g; E_Sigma=Omega²|q|²/2=8 Omega^4 |d_in|²/g² constant for real monochromatic q. Equal total input in the bright mode gives E_Sigma=0 instead. Thus the screen-derivative jump changes at fixed incident energy by

    Delta [R_x] = -4 kappa Omega^4 |d_in|²/g²

in order-epsilon² coefficient. The two-sided steady waves are exact local harmonic controls, not finite-energy pulses or global traversable geometry. For finite retarded records the surface stress formula and metric equations still hold on the reflection-symmetric phase branch. This is a nontrivial phase-selective stress/metric response obtained from the declared action; not second order in stress, which is order epsilon^4. The native nonlinear characteristic comparison below pays that distinct order.

## IF-05 — same-mean phase histories give a native second-order-in-stress curvature/focusing difference (PROVED LOCAL on prescribed characteristics)

Use FW-03's native spherical characteristic with x=log V, positive dimensionless measure M=kappa V T_VV dV/2, common future-normalized y=r/R_H, source mass m<1/3, and B=partial_x log y. It solves y=1-T_M y and

    -log y(-infty)= m+J(M)+O(m³),
    J(M)= (1/2) double integral exp(-|s-t|) dM(s)dM(t).

Exact bounds from FW-03 are m+J <= deficit <= m+(1-m)^(-2) J. The source T_VV is a square of a classical scalar gradient (sum of minimally coupled fields); use actual normalized characteristic amplitudes sqrt(T_VV) via FW's calibration, NOT a quantum operator restricted to a ray. Smooth nonoverlapping pulses below are legitimate characteristic preparations with the crossing segment solved as in FW-03, not an assertion that a timelike defect evolved on the native Cauchy slice generates this source. Local characteristic existence and full constraint consistency from donor apply in that scope.

Fix four disjoint identical smooth flux-density pulses with supports of radius delta<d/2 about x=0,d,2d,3d. Use a nonnegative smooth pulse density nu=(smooth bump)² normalized mass 1, so each amplitude has smooth square root, calibration in V smooth. Let mass w per pulse and q=exp(-d). Two control qubits, prepared in paired state from PX-04 with offdiag C/2 (0<=C<=1), are each measured in local X basis. Thus each sign is fair, and joint probabilities P(s,t)=(1+C st)/4. These are also the local Haar output probabilities; no nonlocal gate or signaling assumed. On output of the first measurement route one dark-channel pulse to time 0 for sign +, 3d for sign -; on second route to d for + and 2d for -. All four arrival slots chosen in common causal future of the marked operations. The receiver is physically supplied two pulses by ordinary causal access, not transmission through existing PONTIS horizon. The bright complement can be carried by a separately ledgered rail; each slot has same prepared energy in the full two-rail input and Haar sign selects allocation. Every record has dark mass m=2w and identical ensemble mean Mbar=(w/2) sum four pulses. Each wing has the same marginal readout for all C. The source can be produced by calibrated local controlled preparations on fixed schedule; record energy costs, no spontaneous pulse creation.

Let K_nu=(integral exp(s)dnu(s))(integral exp(-s)dnu(s))>0. Self terms J are common. Matched outcomes ++ gives cells 0,d and -- gives 3d,2d, separation d; opposite outcomes give separation 2d. Thus the exact second-order-in-stress contrast in the **mean log-radius deficit** at fixed marginals is

    E[J(M_C)]-E[J(M_0)] = (C w²/2) K_nu (q-q²) >0 for C>0.

Derivation: cross integral for separated translates =w² K_nu exp(-distance), matched probability (1+C)/2. This is a new held-out coherence-history experiment, not a generic invocation of FW noise. In the sharp shell limit nu=delta_0, y(-infty)=1-2w+w²(1-exp(-distance)) exactly (two-shell triangular Volterra); hence the contrast of log deficits has strict positive sign for all 0<w<1/6 and C>0. Smooth exact second-order coefficient has bound on higher terms via FW: J<=m²/2 and 0<=error<=((1-m)^(-2)-1)m²/2. Therefore at any fixed C>0, d>0, nu, for sufficiently small w the contrast survives; explicit sufficient C w² K_nu(q-q²)/2 > ((1-2w)^(-2)-1) (2w)²/2. This is order w², i.e. amplitude^4. Another layout (groups 0,d and 2d,3d) gives negative coefficient for positive C by convexity of exp(-distance), so no universal sign of coherence backreaction. Same total and pointwise mean source, different time correlations. Classical shared random bits can reproduce these particular fixed settings, so it is a prepared-record gravitational probe, not a quantum entanglement witness or direct quantum Einstein–Langevin solution.

## IF-06 — genuine Fermi–Dirac occupation network from PX-06, same marginal dial (PROVED LOCAL)

Let finite set I of genuine (prime p, exponent bit j) modes, energy g_i=2^j log p; beta>1. Gibbs local occupation r_i=(1+exp(beta g_i))^-1 is exactly Fermi–Dirac with zero chemical potential. The binary Hilbert factors can be represented as CAR fermionic Fock occupations in a declared common order on both wings. Work only with local parity-even number-conserving observables (no physical fermion identification of the native scalar). Fix local Jordan–Wigner conventions by the same occupation basis and Schmidt pairing; no cross-wing odd operators used. The joint density is product of PX-11's paired bits: with b in {0,1}^I, A_lambda,b b'=product_i A_i(b_i,b'_i), with A_i=[[1-r_i,lambda sqrt(xi_i)],[lambda sqrt(xi_i),r_i]], xi_i=r_i(1-r_i). The full density is rho_lambda=sum A_b b' |b,b><b',b'|. Both marginals are product Gibbs, independent of lambda. At lambda=0 a separable, classically matched occupation mixture. At lambda=1 finite projected pure TFD. This is an exact finite gas on the arithmetic source. Fixed finite-dimensional embedding, no assertion that PONTIS's real scalar field is a literal fermion gas.

Use number-preserving one-body operator dGamma(M)=sum_ij M_ij c_i^dagger c_j, M Hermitian. Work with measured cross-wing O_L=dGamma(M), O_R=dGamma(N)^T, transpose in the same marked occupation basis (equals dGamma(N^T) for standard real CAR matrix units). The means are sum r_i M_ii, sum r_i N_ii. Exact connected covariance for all lambda is

    C_lambda(M,N) = sum_i xi_i M_ii N_ii
             +lambda² sum_(i!=j) sqrt(xi_i xi_j) M_ij conj(N_ij).

The sum is real for Hermitian M,N. Proof: diagonal occupations are iid under p_b, giving xi_i and no lambda dependence. Mixed diagonal/offdiag terms vanish since paired density requires the same pair of different configurations on both sides. A nonzero offdiagonal one-body matrix element connects configurations by moving one fermion i<-j, with initial occupations 01 and final 10. The two changed bits contribute lambda² sqrt(xi_i xi_j), every spectator diagonal contributes p_b and sums to 1. The CAR sign is real +/-1 and squared by the conjugate matched operator. Both ordered directions included. This derives the covariance directly from occupation matrix elements, not an unjustified Wick rule for the dephased mixed state. Odd or particle-nonconserving probes have different selection rules; arbitrary full code matrix entries can have other powers lambda^HammingDistance. This is why the requested second order is natural **for a number-conserving exchange probe**, not for every coherence observable.

Thus exact lambda-linear coefficient vanishes and

    (d²/dlambda²) C_lambda(M,N)|_0
       = 2 sum_(i!=j) sqrt(xi_i xi_j) M_ij conj(N_ij).

Individual n_i correlations remain xi_i independent of lambda. For X_ij=c_i^dagger c_j+c_j^dagger c_i, covariance 2 lambda² sqrt(xi_i xi_j), so the second derivative is 4 sqrt(xi_i xi_j); a conjugate Y exchange has same law. A direct probe on a single abstract logical qubit can show linear lambda; this is not a contradiction.

## IF-07 — Haar-layered gas: explicit second-order correlation redistribution (PROVED LOCAL)

Order finite mode labels by declared grouping (e.g. prime with doubling scale or same-scale primes), dyadic leaves N=2^m, each with unit one-particle vector |i>. Use normalized discrete Haar wave packets |h> and projectors M_h=|h><h|. These induce local Fermi occupation n_h=dGamma(M_h), not unweighted field energy. For matched/conjugate measurement on the other wing, IF-06 gives

    C_lambda(h,k)
       =(1-lambda²) sum_i xi_i |h_i|²|k_i|²
        +lambda² |sum_i sqrt(xi_i) conj(h_i) k_i|².

Derive by taking rank-one M,N and separating i=j in the squared sum. Hence each packet occupation covariance interpolates between ordinary diagonal occurrence and coherent phase-sensitive Gaussian-pure TFD kernel. This is a positive physical-code covariance in this probe family only, not a signed number-theoretic kernel. For a neighboring pair h±=(|i>±|j>)/sqrt2,

    C_lambda(+,+)=C_lambda(-,-)=(xi_i+xi_j+2lambda² sqrt(xi_i xi_j))/4,
    C_lambda(+,-)=C_lambda(-,+)=(xi_i+xi_j-2lambda² sqrt(xi_i xi_j))/4.

The two mixed terms change oppositely; the row sum is (xi_i+xi_j)/2. At equal weights, fully coherent lambda=1 kills cross-packet correlation, but unequal weights leave (sqrt(xi_i)-sqrt(xi_j))²/4. It is a matched-interface enhancement and complementary-phase suppression in a precisely defined covariance, not transport or heat. More generally any complete orthonormal packet basis U with sum_h M_h=I yields sum_k C_lambda(h,k)=sum_i xi_i |h_i|² independent of lambda. Thus reshuffling the cross-wing correlator cannot create total occupation fluctuation credit. All-mode total =sum xi_i. At each orthogonal Haar layer or full packet transform use a complete frame; don't double count nested parents and children.

Demand exact comparisons from literal arithmetic modes at beta=2: r_(p,j)=1/(1+p^(2*2^j)), sqrt(xi)=p^(2^j)/(1+p^(2*2^j)) rational. Dyadic Haar rank-one projector entries rational; test full finite Fock trace by independent CAR matrix elements against the formulas, including spectator signs, cross-layer h,k, phase inversion, product vs dephased. This is a substantive algebraic check despite shared theoretical source. The continuum/infinite gas requires fixed probe class: for finite support results exact, total sum xi_i<=sum r_i<infinity, so full finite-resolution total converges. Regulator-independent local *curvature* limit not paid.

## IF-08 — actual calibrated cross-wing curvature correlator: equality at order kappa² and lambda² (PROVED LOCAL using RE-01–02)

This resolves the user's narrower comparison without inventing second-order Einstein stress. Take d=2^|I| finite smooth one-quantum modes per wing in the existing native PONTIS code. Encode each local Fock occupation label b as a one-particle mode |b>_native. This is an isometric logical encoding, not an assertion that the native massive KG field is a fermionic medium. Select the same maximally correlated density A_lambda of IF-06 in the code of RE-01, leaving the common complement/preparation as in that theorem. Fix the d² calibrated smooth curvature probes on each wing and combine linearly to implement matrices dGamma(M),dGamma(N)^T as RE-02 guarantees. Fix these TESTS, normalization, time windows and apparatus for all lambda. The cost grows with d; no uniform resource bound or implicit arbitrary infinite detector. Let geometric smeared O_l,O_r be the induced linear metric observables from QI-01, with calibration factor kappa. RE-01 proves equality of local/global mean stress and retarded polarization for all lambda with these marginals, and the exact cross covariance contrast relative to lambda=0:

    [Cov_lambda(O_l,O_r)-Cov_0(O_l,O_r)]/kappa²
        =Tr[(rho_lambda-rho_0) dGamma(M) tensor dGamma(N)^T]
        =lambda² sum_(i!=j) sqrt(xi_i xi_j) M_ij conj(N_ij).

In particular Haar h,k:

    (1/kappa²) partial_lambda² Cov_lambda(O_h,O_k)|_0
        =2[ |sum_i sqrt(xi_i) conj(h_i) k_i|²
             -sum_i xi_i |h_i|² |k_i|² ].

This is exactly the Fermi–Dirac network coherence Hessian, not merely a proposed area-law fit. At two-mode Haar ± the curvature excess for ++ is +kappa² lambda² sqrt(xi_i xi_j)/2 and for +- is its negative. Their second derivatives are respectively +/-kappa² sqrt(xi_i xi_j). The baseline absolute curvature covariance includes common complement/HHI noise and calibration; only the contrast is identified. Trace and calibration proofs are independent of choosing lambda; agreement follows from the explicitly constructed observable transport. It does not independently validate the physical identification of mode energies g_i with PONTIS oscillator energies, and it is not an experimental check or a second-order nonlinear Einstein-Langevin calculation. It is second order in *coherence* and in linear induced metric fluctuations (one factor kappa per detector). Distinguishing more than the trusted code requires detector and state controls. This was not available from a mean area response.

Sharp remaining test: replace the logical isometry with physical cofinal CAR/Hadamard field construction or find calibrated local stress exchange operators on physical modes that satisfy the same transported algebra, fixed resources and actual energy/length clock. Then compute native second-order gravitational Hessian with matter/contact terms and finite smearing; contracting the measured coherence Hessian does not remove this debt. No use of unsmeared quantum stress along a ray. Stochastic gravity's noise kernel is not literally added to the mean T; the causal polarization and higher influence terms require their own derivation.

## IF-09 — Gamma analogue as exact split–recohere law, with its boundary (CLASSICAL + PROVED LOCAL)

For sigma>0 let X be Gamma distributed shape sigma, scale 1, L=log X. Its positive normalized return a_sigma(t)=E exp(it L)=Gamma(sigma+it)/Gamma(sigma). Legendre duplication gives the precise two-path identity

    a_sigma(t)=exp(it log 2) a_(sigma/2)(t/2) a_((sigma+1)/2)(t/2).

This is equality in law of L with log 2 +(L_1+L_2)/2 for independent log-Gamma children at the indicated shapes. Different child transforms, one shared coherent spectral output; shift phase retained. Repeated duplication (Gauss multiplication) gives for B=2^m,

    a_sigma(t)=exp(it log B) product_(k=0)^(B-1) a_((sigma+k)/B)(t/B).

Variance adds as B^-2 sum psi_1((sigma+k)/B); the coherent log-shift is deterministic. This gives a precise meaning to the user's Gamma analogy about split, separate operations and recoherence at correlated endpoints. The scalar characteristic return is generally strictly contractive for t!=0 because a continuous nondegenerate distribution cannot be concentrated at a constant phase. The full multiplication clock unitary retains the complementary spectral components. It does NOT imply that Gamma is a physical lossless wormhole scattering matrix or derive stress; IF-02 specifies a different physical action. Numerically verify independently using high-precision gamma and finite derivative controls (not interval proof).

## IF-10 — infinite exchange bank: positive compact response, distinct trace threshold (PROVED LOCAL)

The coherence Hessian of IF-06 has a natural form on the real Hilbert space of self-adjoint Hilbert–Schmidt one-particle matrices, inner product Tr MN. Remove the diagonal part (zero coherence Hessian). In the trace-orthonormal exchange basis X_ij/sqrt2, Y_ij/sqrt2, i<j, the positive coefficient operator L (defined by C_lambda-C_0=lambda² <M,LN> at the conjugate matched wing) has eigenvalue sqrt(xi_i xi_j) on each of the two directions. Orthogonal Hilbert–Schmidt basis changes preserve its spectral invariants. No assertion of positivity in an untransported phase orientation. In the cofinal prime-bit gas with beta>1,

    ||L||_HS² = sum_(i!=j) xi_i xi_j
              = (sum_i xi_i)²-sum_i xi_i² < infinity,
    Tr L = sum_(i!=j) sqrt(xi_i xi_j)
         = (sum_i sqrt(xi_i))²-sum_i xi_i   (extended positive trace).

Thus L is compact Hilbert–Schmidt for every normalizable Gibbs state beta>1, yet its trace is finite iff beta>2. Proof: sqrt(xi_(p,j))=p^(-beta 2^j/2)/(1+p^(-beta 2^j)). For j>=1 the sum converges already for beta>1, using geometric upper envelopes as PX-06. For j=0 it is comparable to sum_p p^(-beta/2), finite iff beta/2>1 (divergence at 1 from Euler log zeta/simple pole and monotone convergence, below 1 by comparison). The occupation covariance trace in any complete packet basis, sum_h C_lambda(h,h), is bounded by sum_i xi_i because all packet occupancy cross entries nonnegative and their grand sum =sum_i xi_i. The exchange-bank trace instead counts two independent normalized exchange directions per pair; it is not the sum of mutually exclusive occupation outputs.

At beta=2 there is therefore a genuinely different infinite-memory threshold: normalized state and every fixed finite-probe curvature contrast are well defined, collective finite-resolution exchange operator has finite Hilbert–Schmidt norm, but the unweighted trace over all exchange detectors diverges. Does not prove a divergence of renormalized physical stress or spacetime curvature: RE-02 detector realizations are finite and have unpriced apparatus conditioning. This is a precise additional observer-resource gate for a proposed local continuum identification. Norm and trace results use the arithmetic source, no zeros. A detector budget, smearing-induced weights or compact observation maps can lower the observed trace; prescribing those without derivation would not establish continuum geometry.
