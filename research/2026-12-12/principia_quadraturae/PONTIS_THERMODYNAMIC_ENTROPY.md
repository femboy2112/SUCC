# PRINCIPIA ENTROPIAE PONTIS — Hawking-normalized Haar flux and the quantum entropy of the causal horizon

Research continuation, 2026-12-13. Author cue: information stripped from an observer through heat and propagating causal geometry should have a Bekenstein–Hawking entropy and Hawking-temperature normalization. Steelman: retain the original two-sided PONTIS geometry, its HHI quantum reference and its actual source-weighted Haar data. Derive the thermal clock conversion, control the horizon restriction of the regulated stress (rather than infer it from a bulk distributional limit), compute the genuine source-normalized flux, and find an algebraic entropy ledger that survives the continuum limit without identifying entropy with a norm or postulating an area law for arithmetic.

Parent 3b4f46b6ec397f6d5c09fba27a4d72a361c1be7d, open draft PR #915; main observed 4f36fefefd779962d8dd1f76a36e103bd8972408. AGENTS.md read. Additive only.

## Passport and scope

Read directly [PONTIS PO-07–09](https://github.com/femboy2112/SUCC/blob/db5249fd288a168bb1b843eca8dbf4d42427b33c/research/2026-12-09/principia_pontis/NATIVE_BRIDGE.md), blob 0d35ab0bca3c26e6451655be0c94f81efb71279b (native Einstein–scalar–Maxwell two-sided metric, area, surface gravity, globally hyperbolic extension and pure quasifree Hadamard HHI state for a separate massive KG field); PONTIS_HAAR_QUANTUM_SEAM.md PH-01–08, blob 9816ea8b7466d6680d7f36ea1354e68e5d7df91a (actual proper-volume clock chart, local Haar momentum, coherent HHI displacement, fixed-background relative stress estimate, cofinal null-stream limit, and separate classical throat constraints); PONTIS_QUANTUM_PHASE_NOISE.md PC-01–08, blob 3756137340e3ca74a1b1b0343738206453fa301d (finite quantum phase code, equal-mean/different-noise obstruction, Haar covariance operator norm and classical jitter bound). BACKREACTION_BRIDGE.md BR-08, blob 71063a14905197abb4ef240a1663ee699a968fa8 (conditional modular/area normalization); HAAR_COVARIANT_MATTER.md HM-01/05, NORMALIZATION_DEBT_HORIZON.md ND-01/02. Live donor PR #924 checked at 75666b5b387e74ad40cff807497a024f7afaae4b: [CALORIS RELATIONALIS CRL-01–04](https://github.com/femboy2112/SUCC/blob/75666b5b387e74ad40cff807497a024f7afaae4b/research/2026-12-13/principia_modulationis/caloris_relationalis/README.md), blob c08ac8bd7d9e4b31981e06fceb6181fb0d6d72fc, and its inherited NEXUUM NX-01–05. Use their actual weighted positive histories, not an independent sample of sources. No donor merged.

Classical inputs and precedents checked:
- R. M. Wald, Black hole entropy is the Noether charge, Phys. Rev. D 48 R3427 (1993), DOI 10.1103/PhysRevD.48.R3427. Einstein–Hilbert action gives the area term. Local Killing-horizon entropy and a global asymptotic mass first law are distinct.
- A. C. Wall, A proof of the generalized second law for rapidly changing fields and arbitrary horizon slices, https://arxiv.org/abs/1105.3445 (2012; corrected version and assumptions). Its horizon-algebra/determinism assumptions are not inferred merely from the existence of PONTIS's HHI state. T. Faulkner and A. J. Speranza, Gravitational algebras and the generalized second law, https://arxiv.org/abs/2405.00847, abstract inspected: geometric modular flow and semiclassical limits in gravitational algebras.
- Properties of dynamical black hole entropy, JHEP 10 (2024) 029, DOI 10.1007/JHEP10(2024)029, abstract: the first-order improved horizon entropy (1-v partial_v) S_BH. The exact linearized identity used here is derived independently below. No novelty claim for this gravitational identity.
- H. Casini, S. Grillo, D. Pontello, Relative entropy for coherent states from Araki formula, Phys. Rev. D 99 125020 (2019), https://arxiv.org/abs/1903.00109; R. Bostelmann et al., Relative Entropy of Coherent States on General CCR Algebras, Commun. Math. Phys. (2022), DOI 10.1007/s00220-021-04249-x, equations (2.26)–(2.28) for local Weyl modular calculation. The local-unitary PONTIS KMS calculation is given below, including the momentum smearing and clock normalization. P. Dorau and A. Much, From Quantum Relative Entropy to the Semiclassical Einstein Equations, Phys. Rev. Lett. 136 091602 (2026), DOI 10.1103/lmq8-nsty, abstract and relevant discussion inspected: coherent-state relative entropy and horizon flux in the local horizon framework. No use of their local approximation as an unproved exact global PONTIS identification.
- M. J. Radzikowski, Micro-local approach to the Hadamard condition, Commun. Math. Phys. 179 (1996), DOI 10.1007/BF02100096. Standard four-dimensional Hadamard form and its restriction to a spacelike Cauchy surface; also the local expansion in Existence and Uniqueness of Solutions of the Semiclassical Einstein Equation in Cosmological Models, DOI 10.1007/s00023-021-01067-8. The compact radial estimate is proved from the local singularity below rather than assuming a global pseudodifferential spectrum.
- Araki relative entropy (positivity, joint convexity, lower semicontinuity, monotonicity), finite-ensemble Donald identity, standard bosonic Gibbs maximum entropy and singular-value product inequality. See M. J. Donald, On the relative entropy, Commun. Math. Phys. 105 (1986), DOI 10.1007/BF01212339; standard Ohya–Petz quantum entropy text. A finite-ensemble to continuous Gaussian extension is explicitly justified below. No density matrix of a sharp continuum exterior is assumed.

Natural units c_light=hbar=k_B=1; G_N>0, kappa_G=8 pi G_N; kappa_H denotes surface gravity, not kappa_G. The inherited geometric parameter beta differs from inverse temperature beta_H. The dimensionless parameter c of a moving clock limit is not light speed. Work on the fixed original PONTIS background for QFT and relative stress, with a common renormalization prescription; classical linearized focusing is conditional on the appropriate total conserved Einstein source and generator/initial/boundary data. No actual nonzero escape mass, independent arithmetic conjecture proof, physical Hawking emission experiment, ER=EPR proof, or self-consistent absolute semiclassical PONTIS solution claimed.

## EP-01 — native thermodynamics and invariance under the Killing clock (PROVED LOCAL)

In the notation of PO-07 let d>=2, C=d(d-1), h=d-1/2, D(Y)=Y²-C, and beta>0 satisfying the inherited positivity condition. In the static exterior
    F=2(Y-h), dx/dY=sqrt(D)/Y, R²=beta Y.
The native bifurcation sphere has R_H²=beta h, A_H=4 pi beta h, surface gravity kappa_H=2h in the declared static time normalization. The Einstein–Hilbert Wald entropy is
    S_BH=A_H/(4 G_N)=pi beta h/G_N .
The inherited HHI state is KMS on the right exterior for its future Killing flow at inverse temperature beta_H=2 pi/kappa_H=pi/h. Thus
    T_H=h/pi .
This is the temperature of the chosen Killing clock; PONTIS does not have an assumed asymptotically flat unit-lapse normalization. Do not integrate T_H dS_BH over changing grade or constitutive parameters to infer an ADM mass. In particular changing d or beta changes the inherited constitutive functions, not necessarily a family of stationary solutions of one fixed theory with prescribed charges.

At a stationary point of lapse N=sqrt(F), Tolman gives T_loc=T_H/N. Since F(ell)=kappa_H² ell²+O(ell^4), T_loc~1/(2 pi |ell|) for the accelerated static observers near the bifurcation sphere. This is not a divergent local stress in the Hadamard state or the temperature of a freely falling observer. On the common T=0 slice of the regular coordinates (U=T-X,V=T+X),
    g=A(X²-T²)(-dT²+dX²)+R(X²-T²)² dOmega²,
    N=|K|=kappa_H |X| sqrt(A(X²)).
The signed Killing generator K is future-directed on the right and past-directed on the left. Use K_R=K and K_L=-K for the two positive local thermal charges, not their signed difference.

For any stress increment and its right horizon flux,
    Q_R=integral_(H_R) delta T_ab K_R^a k^b dV dA_H
       =kappa_H integral_(H_R) V delta T_VV dV dA_H ,
where k=partial_V is affine on U=0, dA_H is background sphere area measure. Therefore the dimensionless thermal flux is
    H_R=beta_H Q_R=2 pi integral V delta T_VV dV dA_H .
This is invariant under rescaling the Killing field by any fixed positive constant (both kappa_H and Q scale), and under constant affine rescaling V->a V of generators with the tensor transformation. The affine origin is the bifurcation sphere, which fixes the weight V. With physical units restored the entropy in nats is Q_R/(k_B T_H), and the ordinary entropy is k_B times that value. This is the correct observer-clock normalization, not a declaration that all lost information is heat.

## EP-02 — proper-volume Haar energy versus Hawking-weighted modular energy (PROVED LOCAL)

Retain PH-01/02's original fixed symmetric collar |X|<b, volume V_b, spatial probability coordinate
    s(X)=V_b^-1 int_(-b)^X 4 pi R(z²)² sqrt(A(z²)) dz.
Actual source n has weight w_n=8/[pi²(2n-1)²]; clock j has g_j=(1-rho)rho^j; y_j and e_(n,j) are the original positive odd Collatz histories. Use the actual cofinal divisibility interval chart, its conditional averaging P_L, F_rho=directsum sqrt(w_n)|e_(n,j(s))>, and D_L=||F_rho-P_L F_rho||². Do not conflate the following positive Hilbert variance with ND's signed logarithmic normalization debt D_m.

For zero field value and proper momentum Pi=alpha V_b^-1/2 (F_rho-P_LF_rho), the total normal slice energy is E_normal=alpha² D_L/2. The two positive Killing energies are
    E_K,R=1/2 int_(X>0) N ||Pi||² dV_Sigma,  E_K,L=1/2 int_(X<0) N ||Pi||² dV_Sigma.
Consequently the initial thermal energy reading on each half is
    M_R=beta_H E_K,R=int_(X>0) [||Pi||²/(2 T_loc)] dV_Sigma .
This is an actual Tolman-weighted normal energy. It is not yet the part that actually crosses a horizon. In particular 0<=M_R<=beta_H max_(collar) N E_normal,R. At fixed proper-volume chart the Hawking weight is not constant: the ordinary Haar orthogonality for unweighted L²(ds) need not survive multiplication by N. Counterexample on [0,1]: h1=+1 on first half,-1 on second; h2=+1 on first quarter,-1 on second, zero elsewhere. Integral h1 h2=0 but integral s h1 h2=-1/16. An orthogonal energy ledger and a weighted one cannot silently be equated.

A separate lawful thermal chart is available if desired: choose one fixed half-collar (or both halves using |K|), Z_K=int N dV_Sigma, and use normalized measure N dV/Z_K to arrange the SAME labelled clock intervals of masses g_j. Then Pi_K=alpha/sqrt(Z_K)(F-P_L F) has E_K=alpha² D_L/2, and orthogonal Haar differences give the exact Hawking-normalized packet energies beta_H alpha²(D_L-D_M)/2 for nested L|M. Its total proper normal energy remains bounded by 2 alpha² V_collar/Z_K since ||F-P_LF||<=2. The density vanishes at the bifurcation sphere but is positive on the interior; the chart is still an almost-everywhere probability chart. Smoothing/cutting away a vanishing-volume seam converges in proper and Killing energy. This is a DIFFERENT chosen spatial calibration, not an assertion that the original proper-volume chart simultaneously diagonalizes both measures or that arithmetic fixes the physical ruler. EP-03 onward keep the ORIGINAL PH chart.

## EP-03 — the actual horizon trace, beyond the bulk weak limit (PROVED LOCAL)

The earlier PH-05 distributional bulk stress limit does not itself justify restricting that limit to a null hypersurface. Here derive the trace directly. For every finite smooth radial massive KG regulator on the fixed native metric set psi=R u. The equation and initial data are
    4 partial_U partial_V psi + V_eff psi=0,
    psi(0,X)=0, psi_T(0,X)=q(X)=R(X²) sqrt(A(X²)) Pi(X),
    V_eff=A mu²-(R_TT-R_XX)/R .
Fix a finite future right horizon segment U=0, 0<=V<=v_max with v_max>=b, chosen on the native domain. Its backwards radial causal triangles to T=0 lie in a compact regular portion of the right exterior and its horizon. All background coefficients there are bounded, R,A bounded away from zero. On the diagonal T=0, U=-V, partial_V psi=q(V)/2. Integrating the actual equation in U gives
    partial_V psi(0,V)=q(V)/2 -(1/4) int_(-V)^0 V_eff(U,V) psi(U,V) dU .
Along U=0 R is constant R_H, so partial_V u=partial_V psi/R_H. This formula is the desired continuous trace estimate: for two momenta the difference of the integral terms is bounded in L²(0,v_max) by const times their L² initial difference. For example the d'Alembert interval integral and bounded-potential Gronwall estimate give sup ||psi-psi'||<=const ||q-q'||_2 on the compact triangles. Thus smooth finite component approximants with L² error o(1) preserve the integrated horizon quadratic flux, including at the bifurcation endpoint. No general trace theorem for arbitrary L¹ stress is used.

Now use PH-05/NX-05's exact cofinal limit: rho_i->1, L_i->infinity eventually divisible by every fixed positive integer, (-log rho_i)L_i->c in [0,infinity]. Set f(c)=2/(1+exp(c)) (f(infinity)=0), and W_E the unknown original total weight of nonrepeating positive odd histories. The eventual periodic residual tends to zero in L², including its actual transient. For the nonrepeating sector the residual has zero mean on each coarse cell, its exact local mean square is W_E f_i with f_i=2 rho_i^L_i/(1+rho_i^L_i), and the maximum cell size tends to zero. It follows by subtracting a smooth multiplier at each cell endpoint, with the two partial-cell costs paid, that sup_(a,b)||int_a^b q_E||->0; for finite c this is O(eta_i) with eta_i=(1-rho_i)/(1-rho_i^L_i) as in PH-05. The d'Alembert formula and bounded-potential integral then give sup ||psi_E||->0. For c=infinity the entire energy tends to zero. Consequently the explicit horizon formula above yields, on every such segment,
    partial_V psi_i(0,V)=q_i(V)/2+o_L²(1).
The weak local square limit of the ACTUAL clock momentum is
    ||q_i(V)||² -> B(V)
weakly against continuous compact tests, where
    B(v)=alpha² W_E f(c) R(v²)² A(v²) 1_(|v|<b)/V_b .
This local square limit follows from exact cellwise mean square and uniform continuity of the fixed spatial weights; no independence between histories. Approximation errors in L² change the squared norms by o(1) in L¹. Thus the renormalized EXCESS horizon stress of the finite coherent/Gaussian displacements of PH-03 converges on this actual horizon as a weighted measure:
    delta<T_VV> -> B(V)/(4 R_H²) .
The opposite future horizon has the reflected formula with U. This proof is stronger than the previous spacetime distributional convergence for this particular flux functional. It controls fixed finite segments; it does not interchange an infinite time integral with a regulator limit or rule out later finite-regulator scattering tails. The same mean stress is obtained using independent finite Rademacher displacement signs instead of independent Gaussian amplitudes.

## EP-04 — exact native entropy flux coefficient and the two-stream split (PROVED LOCAL)

Define
    I_b=int_0^b v R(v²)² A(v²) dv,
    E_*=alpha² W_E f(c)/2 .
Here E_* is the limiting total normal-slice energy in the PH collar; W_E is not known to be positive. On the right future horizon, EP-01 and EP-03 give the thermal flux limit on any fixed segment containing [0,b]:
    H_* = 2 pi² alpha² W_E f(c) I_b / V_b
        = (4 pi² I_b/V_b) E_* .
Inserting the native coordinate change gives an explicit geometric constant without arbitrary phase choices. At T=0, for X>0,
    F=kappa_H² X² A, dx/dX=kappa_H X A.
Hence with Y_b the native Y value at X=b,
    I_b=(beta/kappa_H) int_h^(Y_b) sqrt(Y²-C) dY
       =(beta/(2 kappa_H)) [Y sqrt(Y²-C)-C log(Y+sqrt(Y²-C))]_h^(Y_b),
    V_b=8 pi beta int_h^(Y_b) sqrt(Y²-C)/sqrt(2(Y-h)) dY .
These are finite positive numbers for any fixed b>0 in the original chosen collar. The finite limiting initial modular energy on the right is
    M_* = lim beta_H E_K,R = 4 pi² alpha² W_E f(c) I_b/V_b = 2 H_* .
Thus exactly one half of the right initial Killing charge reaches the right future horizon in this leading zero-field/momentum-only two-stream limit. The other half belongs to the outgoing characteristic component of the limiting radial stress. Do not identify it with an energy measured at infinity or claim that a finite smooth massive wave on the full exterior has no reflection/scattering. EP-03 is a finite-affine-segment result, and in the limiting conserved null streams the other characteristic has its own trajectory. The same half law holds on the left; do not count the same bifurcation sphere twice as a microscopic entropy.

The geometrically normalized thin-collar limit has an especially simple form. Let ell_b be the proper radial width on one side. Then
    4 pi² I_b/V_b
        = pi/(2 kappa_H) * [int_0^ell_b R² sqrt(F) d ell]/[int_0^ell_b R² d ell]
        ~ pi ell_b/4 .
So for fixed total proper normal energy in the symmetric, balanced two-stream preparation, the per-horizon entropy flux is asymptotic to (pi ell_b/4) E_* when the fixed collar is subsequently taken thin. The factor of four is from both the symmetric collar and the equal ingoing/outgoing split; a localized wholly ingoing pulse has a different coefficient. This is a calibrated energy-to-entropy conversion, not a universal bound on arithmetic memory or a claim that a collapsing collar at fixed density preserves energy.

The dependence on observer scale is precisely the CALORIS loading f(c): for fixed chart/couplings, H_*(c) is proportional to W_E f(c). If positive, the difference at c and 2c reproduces the corresponding cofinal dyadic shell transfer. This comparison of prepared families is not physical time evolution or an entropy-production rate. With the cofinal divisibility condition it detects escape mass only; it deliberately resolves finite nontrivial periods, so vanishing of this flux alone would not prove Collatz.

## EP-05 — finite-cut Einstein entropy response, including the boundary expansion (PROVED LOCAL conditional on gravitational response)

The previous simple delta Q=T_H delta S_BH must carry its boundary conditions. On the stationary right horizon take the fixed affine parameter V and fixed generator identification, vanishing background expansion/shear. Suppose the appropriate first-order total Einstein null source is the calibrated increment t_VV (which may require background matter response, not merely a relative test-field tensor). Raychaudhuri gives
    delta theta'=-8 pi G_N t_VV .
Write a(V)=delta Area(V)/(4 G_N) at first order (one background cross-section area and generator measure). Then
    a''(V)=-2 pi int t_VV(V,Omega)dA_H .
This is a local equation for a linearized solution, not a construction of that solution from the unperturbed HHI state. Define the finite-cut improved entropy perturbation
    a_dyn(V)=a(V)-V a'(V).
Its exact first-order differential balance is
    a_dyn(V_2)-a_dyn(V_1)=2 pi int_(V_1)^V_2 V int t_VV dA_H dV .
The boundary terms V a'(V) are necessary for an arbitrary nonstationary cut. This reproduces the improved horizon entropy identity discussed in JHEP 10 (2024) 029. With V_1=0 at the bifurcation and terminal delta theta(V_2)=0, the ordinary area difference obeys the physical-process first law. Without terminal stationarity there is an extra V_2 a'(V_2) term. The initial constraint in PH-07 holds the initial sphere area fixed and varies its flaring; it is not a derivation of terminal area growth.

For the positive limiting pulse B(V)/(4R_H²), evaluate the source-side remaining first-order area-flux functional
    H_rem(v)=2 pi² int_v^b (V-v) B(V) dV   for 0<=v<=b.
It is nonnegative, decreasing and convex, with H_rem'(v)=-2 pi² int_v^b B(V)dV and H_rem''(v)=2 pi² B(v) in distributions on the interval. Thus in a physical-process solution with terminal expansion zero, the full remaining area budget determines the radial pulse through its second derivative. This is an exact conditional gravitational tomography of the stress, not the full complex phase history. PC-03/04 already supply states with identical mean tensor and different joint quantum noise, so no area-only observable can in general reconstruct all phases. The theorem is first-order in the additional stress, in a regime of small calibrated alpha² and controlled background response, not a large-debt nonlinear area law.

## EP-06 — actual HHI wedge modular energy of smooth localized momentum shifts (PROVED LOCAL)

For a pure quasifree Hadamard HHI reference on the global field, use the original fixed geometry. At each finite smooth PH regulator additionally multiply momenta by smooth cutoffs vanishing in a shrinking neighborhood of X=0, so their positive and negative half supports are compactly inside their own exteriors. This loses o(1) in the Hilbert–Schmidt L² momentum norm along the cofinal sequence, because the PH profiles are uniformly bounded and the collar has finite regular volume. The cutoff and finite smoothing can be chosen jointly with errors o(1); all EP-02/03/04 limits are unchanged. This is a declared regulator family, not an arbitrary relative-entropy continuity assertion for a sharp horizon split.

Let q be one of the resulting real proper-momentum data on the right with initial field value zero. Its Weyl displacement is U_q=exp(i phi_hat_Sigma(q)) where the field is smeared on the initial Cauchy slice with dV. Choose the CCR sign so U_q* pi_hat U_q=pi_hat+q. It belongs to the right wedge algebra (smooth compact Cauchy support inside wedge, time-slice property); all left displacements commute with this algebra. Define omega_q=omega_H(U_q* (.) U_q). The HHI right restriction is faithful KMS at beta_H for the future Killing flow alpha_t. The standard local-unitary modular entropy formula, derived from the relative modular cocycle or Weyl relations (cf. CCR coherent relative entropy eqs. (2.26)–(2.28)), is
    S_R(omega_q||omega_H)=-i beta_H (d/dt) omega_H(U_q* alpha_t(U_q)) at t=0 .
Here the derivative is of the expectation of the Weyl family, not an assertion that arbitrary Weyl operators have a norm-bounded derivation. Smooth compact Cauchy data have the necessary differentiable one-particle matrix elements for this calculation.

Check the factor explicitly. Put A_q=phi_hat_Sigma(q); its infinitesimal Killing derivative is int q N pi_hat dV since K=N n at T=0. Thus [A_q,delta A_q]=i int N q² dV. Using the Weyl relation with the differentiated test, or integrating the conjugation in s from 0 to 1, the centered reference gives
    omega_H(U_q* delta U_q)=i/2 int N q² dV.
The derivative of the Gaussian norm term vanishes at t=0. Therefore the exact finite-regulator result is
    S_R(omega_q||omega_H)=beta_H E_K,R(q) = (beta_H/2) int N q² dV.
The analogous left calculation uses -K and the same positive beta_H. This is a real algebraic relative entropy on the actual wedge, not a fictitious trace of a wedge density matrix. For a global displacement assembled from right and left momenta with these compact supports, restriction to the right is precisely the state just calculated: the other unitary lies in the commuting algebra. Coherent preparations are not asserted to change the global HHI singularity or to remain KMS.

For a finite bank of smooth component momenta q_a on the full collar, choose independent signs Z_a=±1 equiprobable, q_Z=sum Z_a q_a, and average the global displaced states. This is a finite mixture of pure coherent vectors in the original HHI Fock representation, with the same excess mean stress as the PH Gaussian mixture, because E Z_a=0 and E Z_a Z_b=delta_ab. Gaussian independent standard real Z_a may be used instead; the following identity holds for either. Denote the averaged state by omega_C. The prior labels here are the actual DECLARED displacement coefficients, not arbitrary mutually independent draws of the original arithmetic histories. Their ensemble Holevo information on the right exterior is
    chi_R=E_Z S_R(omega_Z||omega_C).
Donald identity for Araki relative entropy gives
    S_R(omega_C||omega_H)+chi_R
      = E_Z S_R(omega_Z||omega_H)
      = beta_H E_K,R(ensemble)=M_R.
For Gaussian labels in a fixed finite bank the integral version follows by finite conditional-barycenter partitions of the real coefficient space: use refining bounded bins and tails, their conditional states converge in predual norm for almost every Z by continuity of coherent vectors. Joint convexity bounds the partition sums above by the full integrals; lower semicontinuity and Fatou give the reverse limiting inequality. Apply the finite Donald identity to those barycenters, first with reference omega_H (finite total quadratic energy), and with reference omega_C; no infinite subtraction is needed. Thus the ledger is exact for finite Gaussian as well as finite sign banks. In particular 0<=chi_R<=M_R. It is a Bekenstein-type operational information bound for THIS ensemble and observation, not the entropy of all arithmetic labels or the entropy of an isolated black hole.

If a common exterior entropy difference is defined by the modular subtraction Delta S_out=M_R-S_R(omega_C||omega_H), it equals chi_R here. In a consistent type-I regulator this is the familiar entropy increase from mixing local unitary preparations; in the sharp continuum use the relative-entropy expression instead of separate divergent entropy traces. It is not automatically the generalized entropy of an evolving causal cut.

## EP-07 — a rank-uniform quantum whitening theorem and a finite residual relative entropy (PROVED LOCAL)

The entropy upper bound must control growing mode rank, not merely the local Weyl characteristic function. For the ACTUAL spherical PH momentum family one can pay that cost using the universal Hadamard singularity on the regular initial slice. Let J be a fixed compact radial collar containing all regulated supports, and H_rad=L²(J,dV_rad), dV_rad=4 pi R² d ell (or the equivalent regular X measure). Define B_H to be the linear one-particle displacement map for momentum-only data: the coherent amplitude associated with exp(i phi_hat_Sigma(q)) in the pure global HHI quasifree Fock representation. Its norm squared is the reference variance omega_H(phi_hat_Sigma(q)^2) in the usual coherent normalization. The real data commute at equal time, so the Gram is real symmetric; complexify the real domain for singular values.

Claim: B_H*B_H is a positive Hilbert–Schmidt operator on H_rad. Reason: restrict the Hadamard two-point function to the smooth spacelike Cauchy surface. The Hadamard wavefront set permits this restriction; distinct points on the Cauchy surface are not null-related, so the kernel is smooth off diagonal. In four dimensions the local equal-time singularity is bounded by const times 1/d_Sigma² plus a logarithm and smooth bounded terms (locally integrable in three spatial dimensions, no diagonal contact distribution for the field-field restriction). On the fixed compact radial collar R>0 and the regular metric is comparable to product coordinates. For radial tests integrate both angular arguments. The leading singularity is bounded, up to a fixed factor, by
    int_0^1 theta dtheta /[(ell-ell')²+theta²] .
It grows at most as C(1+|log|ell-ell'||). The logarithmic Hadamard term has no worse bound. Away from the diagonal the compact smooth kernel is bounded. The radial covariance kernel is therefore square integrable on J times J with the smooth positive volume weights. This proves the claim without evaluating HHI normal modes, temperature spectra at infinity, or a global elliptic operator. The statement is specific to the radial field smears and a fixed finite regular collar; it would not follow for arbitrary higher-dimensional localized modes or for smearing the conjugate momentum instead of the field.

It follows by the singular-value inequality for a Hilbert–Schmidt operator that s_j(B_H)<=C_H j^(-1/4). The fixed constant includes the local HHI kernel and geometry, not the growing arithmetic rank. Now let K_i be the actual finite component-to-radial-momentum map (columns q_a), with PH's alpha, chart and smooth/cutoff regulators. As in PC-07:
    ||K_i||_HS<=M uniformly,   ||K_i||_op=epsilon_i ->0
in the cofinal moving limit. Specifically the nonrepeating sector integral Gram before cell projection is W_E times the indicator of equal clock intervals, with largest eigenvalue W_E max_j g_j=W_E(1-rho); cell projection, fixed proper-volume scaling and contraction give the stated operator bound. Eventually periodic residual tends to zero in Hilbert–Schmidt norm. L²-accurate finite smooth approximants and the additional small seam cutoff preserve both properties. No assumed nonzero escape mass.

The finite oscillator covariance of coherent amplitudes is
    N_i=(B_H K_i)(B_H K_i)* .
This is the positive complex one-particle number covariance, NOT the spacetime stress-noise tensor N in PC. Its eigenvalues lambda_(i,j) are the mean mode occupations after a unitary diagonalization; for either the sign or Gaussian ensemble the centered amplitudes have this covariance. Since s_j(K_i)<=M/sqrt(j), the standard product singular-value estimate gives
    s_(2j-1)(B_H K_i)<=s_j(B_H) s_j(K_i)<=C_H M j^(-3/4).
Consequently there is a rank-independent constant C with
    lambda_(i,j)<=C j^(-3/2),  lambda_(i,j)<=||B_H||² epsilon_i².
For each fixed j the eigenvalues tend to zero. The scalar bosonic entropy function G(x)=(1+x)log(1+x)-x log x has G(0)=0, is increasing, and G(x)=O(x(1+|log x|)) near zero. The global mixture lives in the finite complex span of its coherent amplitudes tensored with the vacuum in its orthogonal Fock complement. The maximum entropy among single-mode states with given number expectation is the geometric thermal law (by Gibbs relative entropy); subadditivity or relative entropy to the product of those thermal states yields
    S_vN(global omega_C,i) <= sum_j G(lambda_(i,j)).
The summable dominating series sum_j G(C j^(-3/2)) and pointwise convergence imply
    S_vN(global omega_C,i)->0,  Tr N_i->0.
This global density operator is on the genuine pure HHI Fock representation, not a density operator on a continuum wedge. The bound holds without Gaussianity and without any assumption of independent arithmetic source trajectories. With vacuum overlap E exp(-||B_H q_Z||²)>=1-Tr N_i, the trace distance to the pure global HHI state is at most sqrt(Tr N_i), hence also tends to zero.

Each constituent global coherent state is pure. The global Holevo information of the declared displacement ensemble equals S_vN(global omega_C,i). Monotonicity of relative entropy under restriction, with the finite or integral ensemble identity as in EP-06, bounds 0<=chi_R,i<=S_vN(global omega_C,i)->0, and similarly for the left and any fixed subalgebra. This is a regulator-independent proof of loss of accessible *preparation-label* information in this family, not of vanishing entropy of the original shared-source relation ket. The exact source marks remain in the preparation journal.

Combine with EP-04 and the exact Donald balance to obtain the main thermal limit:
    lim S_R(omega_C,i||omega_H)=M_*=2 H_*,
    lim chi_R,i=0,
    lim S_vN(global omega_C,i)=0.
The same holds on the left in the symmetric cofinal limit. Thus, IF W_E f(c)>0, the actual global normal states become indistinguishable from the reference in trace norm, and their ensemble entropy tends to zero, yet their right-wedge relative entropy tends to a strictly positive finite Hawking-normalized Killing energy. This does not contradict lower semicontinuity of relative entropy (it need not be upper semicontinuous); the reference on the infinite wedge is not a finite-temperature density matrix bounded below. It is an exact model-specific quantum version of Oily separation with a persistent thermodynamic resource. The half factor concerns the finite-affine horizon flux and this initial balanced preparation. It is NOT a general assertion that the entropy of an exterior equals twice the black-hole area change.

Importantly this compact covariance proof bounds number and entropy, not the higher stress fluctuation term in PC-07. It cannot be used to drop that term. The ultrastatic high-frequency counterexample PC-08 remains valid even for states converging in trace norm. No new uniform bound for the actual HHI quantum stress variance, or self-consistent semiclassical solution, is inferred. A different nonradial code or the PC finite oscillator RESET changes the hypotheses (global constituent purity, reference and covariance).

## EP-08 — generalized entropy as the proposed total CUCC ledger (PROVED LOCAL conditional identity / OPEN physical implementation)

For a fixed actual reference geometry and a family of nested horizon/exterior algebras A_v decreasing with later cut v, suppose the reference modular energy difference is the remaining affine boost flux
    Delta K_v=2 pi int_(V>=v) (V-v) delta<T_VV> dV dA_H
with any other exterior or boundary charges explicitly included. Suppose a compatible linearized Einstein solution with future stationarity yields
    delta A(infinity)/(4G_N)-delta A(v)/(4G_N)=Delta K_v
in that SAME calibrated setup (or a finite endpoint version with its boundary term). Write the finite relative-entropy definition of exterior entropy difference as
    Delta S_out(v)=Delta K_v-S_(A_v)(omega||omega_H).
Then substitution gives
    Delta S_gen(v)=delta A(infinity)/(4G_N)-S_(A_v)(omega||omega_H),
and for v_2>=v_1,
    Delta S_gen(v_2)-Delta S_gen(v_1)
         = S_(A_v1)(omega||omega_H)-S_(A_v2)(omega||omega_H)>=0 .
This is the standard conditional GSL mechanism by monotonicity (Wall), derived at the level of finite differences. It requires the stated algebraic restriction and modular identity plus gravitational boundary matching, not merely a closed signed sheet, increasing hidden Haar norm, or a free local KMS state on the original metric. EP-06 establishes the initial WHOLE-wedge modular identity; EP-03 establishes the actual finite horizon flux. EP-04 shows why these are not automatically identical: the outgoing channel is nonzero in the chosen preparation. A real generalized entropy law on PONTIS must retain the relevant exterior channel/boundary charges rather than replace its full wedge modular energy by the horizon part. Also the absolute renormalized HHI stress on a self-consistently changed metric and the fluctuation bounds still need to be supplied. Do not infer an area-law microstate count or a proof of the GSL for arbitrary PONTIS cuts from this implication.

There is a further conditional link to signed normalization debt. If a physically calibrated reference recovery test P on a wedge has reference success at most exp(-2 D_m) and a normalized prepared state producing P with certainty, binary data processing gives S_R>=2 D_m (BR-08). If that prepared state also belongs to the above actual momentum-shift ensemble, EP-06 gives beta_H E_K,R>=2 D_m+chi_R. This shows where Hawking temperature would enter a resource bound. Such an event calibration for the original completed signed zeta sheets has NOT been constructed; the positive Collatz source W_E and signed zeta debt are separate objects. A normalized conditional phase code with bounded energy may lack the required event probability in the same faithful HHI reference. Do not use the inequality to prove RH or a gravitational mass law.

## EP-09 — execution receipts, verdict and next discriminator

Executed exact connector JS pontis_thermal_flux_probe.mjs: 144 finite geometric clock/source-aperture profiles (actual positive Collatz prefixes n<=16 and synthetic distinct-label controls); 4,608 actual odd transitions, 29,376 weighted residual comparisons, 1,482 conditional Haar cells, 741 distinct collision identities and 741 weighted Lipschitz bounds, 3,456 free characteristic cells and 3,456 linear focusing updates. The clock and source law are finite conditional normalizations; the flat unit-interval free-wave and linear focusing checks test the algebraic half-factor and moment law, NOT the native curved field dynamics. Exact weighted-orthogonality hostile control -1/16. All assertions passed. Script and receipt committed.

Executed local Python /mnt/data/pontis_thermodynamic/thermo_independent.py, Git blob cd0033d75eb747141b3d58ef04b49cf5bbaa71be matches committed readback. 10,620 exact Fraction cut identities using a separately constructed backward expansion/area recurrence; 15 native geometry numerical quadratures (grades 2,3,5, five collar widths each; thin-collar coefficient agreement approximately 0.9999992,0.9999985,0.9999971 at the smallest sampled widths); 39 finite commuting thermal ensemble entropy identities checked numerically; six synthetic compact diagonal covariance rank tests, with computed entropy upper sum falling from 1.90435 at rank16 to 0.22661 at rank16384. These last are numerical finite controls, not a calculation of the actual HHI entropy or an interval-certified geometric integral. Selected raw values and exact script identity in pontis_thermo_independent_receipt.json; complete local stdout hash 7184b830b5ec03b1a7b132175b3681c429a4cc88, reproducible by the committed script; the compact receipt is explicitly not byte-identical to full stdout. Same assistant authored both routes; no independent human referee. No external zero coordinates, numerical QFT simulation or actual positive escaping history claim.

Disclosed within stated model: EP-01 native Wald/Hawking quantities and invariant flux; EP-02 proper-volume/thermal chart distinction; EP-03 regulator-stable ACTUAL characteristic horizon trace; EP-04 exact native coefficient and half flux of balanced preparation, including thin-collar asymptotic; EP-05 improved entropy balance and boundary conditions for linearized gravity; EP-06 exact local HHI Weyl modular energy and Donald entropy partition; EP-07 compact radial covariance bound, vanishing ensemble entropy/trace distance and finite residual wedge relative entropy in the cofinal limit; EP-08 conditional GSL mechanism. Refuted: arbitrary Haar packets stay orthogonal in a different thermal measure; all initial wedge modular energy must cross the horizon; every finite-cut area balance has no expansion boundary term; vanishing state/label entropy forces vanishing relative energy or controls stress noise. Still open: independently calibrated matter-to-geometry source selection; complete horizon/exterior modular inclusion with outgoing channel and boundary charges; absolute HHI renormalized stress and self-consistent semiclassical metric; uniform genuine quantum noise bound from PC-07; full complex quantum information of the native arithmetic beyond covariance; actual selected source global estimates. No ER=EPR, RH, Collatz or BBP normality proof.

Next verdict-changing probe: derive the actual right-wedge modular balance into horizon plus outgoing channel with a native fixed-field scattering construction; verify the appropriate cut algebras and modular inclusion rather than assigning them by analogy. Then examine the conserved total response and its noise with an independently calibrated local ruler and the physical boundary conditions. The Haar limit already yields a sharp half-flux and entropy ledger, so a proposed full source-to-area map must pass those constraints. No full checkout, mandatory root provenance/unit/observer/ordinal/Lean tests run in this turn; hosted CI checked separately. No main, source, archive, canonical-ledger, workflow or donor edits, merges, tags or releases.
