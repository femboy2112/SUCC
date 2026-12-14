# PRINCIPIA REDITUS PONTIS — complete native horizon return, the Hawking modular ledger, and a quantum uncertainty obstruction

Research continuation, 2026-12-13. Author requests work on the entire horizon-plus-outgoing-channel modular balance and the genuine quantum stress-noise term. Steelman: do not impose an outgoing bath at infinity or infer all-time scattering from a finite-affine-segment limit. Derive the actual radial massive Klein–Gordon operator on PONTIS, determine its open channels, prove the all-time future-horizon flux and close the existing whole-wedge modular identity. Separately attack the exact uncomputed quantum term of PC-07 using the SAME radial HHI reference and source-weighted Haar momentum family, not an unrelated ultraviolet example.

Parent 9028b242cb725f5c6e731e8425f3895d2fcff5da, open draft PR #915; main observed 4f36fefefd779962d8dd1f76a36e103bd8972408. AGENTS.md read. Additive only.

## Passport and scope

Directly read PONTIS_THERMODYNAMIC_ENTROPY.md, EP-03–08, blob 172c0c925bc5792c0d20b93fec375e628f0fe099: original Hawking-normalized finite-horizon trace, exact half of initial right-wedge modular energy in the cofinal momentum-only limit, physical-process entropy boundary term, exact coherent Donald ledger, compact radial HHI field covariance and entropy whitening, conditional generalized second law. Directly read PONTIS_QUANTUM_PHASE_NOISE.md PC-07/08, blob 3756137340e3ca74a1b1b0343738206453fa301d: exact variance ledger, operator-norm/HS estimate and classical jitter suppression; genuine HHI term unpaid. Directly read PONTIS_HAAR_QUANTUM_SEAM.md PH-01/02 and the inherited PH-03–05 identities, blob 9816ea8b7466d6680d7f36ea1354e68e5d7df91a. Original geometry as recovered in [PONTIS PO-07–09](https://github.com/femboy2112/SUCC/blob/db5249fd288a168bb1b843eca8dbf4d42427b33c/research/2026-12-09/principia_pontis/NATIVE_BRIDGE.md), blob 0d35ab0bca3c26e6451655be0c94f81efb71279b. These are inherited proofs, not a fresh independent audit of every parent theorem. Latest #924 CALORIS RELATIONALIS at 75666b5b387e74ad40cff807497a024f7afaae4b checked by PR metadata; use the actual same-source cofinal Haar law from the directly read PH/EP donors, not a surrogate trajectory or independent sampling. No donor merged.

Classical ingredients: G. Teschl, Mathematical Methods in Quantum Mechanics, 2nd ed., AMS Graduate Studies in Mathematics 157 (2014), Weyl–Titchmarsh and spectral theory; author book page https://radon.mat.univie.ac.at/~gerald/ftp/book-schroe/index.html consulted. Use the Friedrichs form, limit-point half-lines, Weyl resolvent, Stone formula, elementary Jost Volterra construction and Plancherel; the application to this one-ended confining potential is supplied below rather than assuming a two-open-channel scattering theorem. HHI covariance is the inherited Hadamard one. B. A. Juarez-Aubry et al., The Hadamard condition on a Cauchy surface and the renormalized stress-energy tensor, JCAP 10 (2024) 002, https://arxiv.org/abs/2406.01498 (abstract checked); B. L. Hu and E. Verdaguer, Stochastic Gravity: Theory and Applications, Living Rev. Relativity 7 (2004) 3, https://pmc.ncbi.nlm.nih.gov/articles/PMC5660882/ (abstract consulted). Use CCR uncertainty, Cauchy–Schwarz, Hilbert–Schmidt ideals and Killing-current conservation in the actual free field. No novelty claim for classical scattering or uncertainty theory. The source-specific native return and conditional quantum variance obstruction are the contribution here.

Natural units c_light=hbar=k_B=1, beta_H=2 pi/kappa_H, kappa_H the native surface gravity; kappa_G=8 pi G_N. Keep the positive mass mu of the inherited HHI field. This is a free matter calculation on the FIXED native geometry. Spherical coherent displacements only; no numerical HHI covariance, physical Hawking emission experiment, full nonlinear semiclassical solution, actual escape, off-critical zero, Collatz proof or ER=EPR theorem. The entropy below is the already authenticated algebraic right-wedge relative-entropy ledger, not an absolute horizon entanglement trace.

## RP-01 — the original native radial Hamiltonian has a confining outer end (PROVED LOCAL)

Native exterior coordinate Y>h, grade d>=2, C=d(d-1)=h²-1/4, h=d-1/2, D=Y²-C, R²=beta Y, F=2(Y-h), dx/dY=sqrt(D)/Y. Define the tortoise coordinate s by ds/dx=1/F. Thus
    dY/ds=F Y/sqrt(D).
The radial reduced field can be normalized as chi=sqrt(4 pi) R u for an actual spherically symmetric scalar u. For the spherical classical field, this absorbs the angular integral. The reduced wave equation is
    chi_tt-chi_ss+V(s) chi=0,
    V=F mu²+R_ss/R .
Direct differentiation gives
    R_s/R=(Y-h)/sqrt(D),
    V(Y)=2 mu²(Y-h)+(Y-h)²/D
                      +2 Y(Y-h)(hY-C)/D² .
This is the original massive scalar on the inherited geometry, not an inverse-designed potential. In particular hY-C>h²-C=1/4 and all terms are nonnegative. The left and right asymptotics follow by integrating ds/dY:
    Y-h ~ a_- exp(4h s) as s->-infinity,
    Y ~ a_+ exp(2s) as s->+infinity
for positive constants a_-,a_+ depending on the additive origin of s. Thus V=O(exp(4h s)) at the horizon and V=2 mu² Y+O(1)->+infinity at the outer end (R_ss/R->1). In particular the left potential has finite moments of every polynomial order on its half-line. The inherited mass assumption mu>0 is load-bearing. Setting mu=0 would instead give V->1 on the right, allowing a second asymptotic channel for frequency >1; no massless version of the return theorem claimed.

For smooth compact initial data (f,p) in s the actual positive right Killing energy is
    E_K = (1/2) int [|p|²+|f_s|²+V |f|²] ds .
Indeed the original energy integral is (1/2) int [chi_t²+(chi_s-(R_s/R)chi)²+F mu² chi²] ds; integration by parts gives the stated expression with no boundary term for compact support. Its closure is the nonnegative Friedrichs energy form of H=-d²/ds²+V on L²(R,ds). This is right K, not the global signed Killing charge. At the EP-06 seam-cut finite regulators f=0 and p(s)=sqrt(4 pi) kappa_H X R sqrt(A) Pi(X) on X>0 with X=exp(kappa_H s) in the fixed Kruskal normalization. Compact support strictly inside the right half-collar gives compact s support; the regulator choice is exactly EP-06.

## RP-02 — one open spectral channel, unit reflection and no bound reservoir (PROVED LOCAL)

H is self-adjoint via its closed nonnegative form; the smooth real nonnegative potential is limit point at both ends. At the confining right end the separated half-line Dirichlet operator has compact resolvent: bounded form norm bounds the L² tail by (inf tail V)^-1, while the local H¹ bound gives Rellich compactness. Thus its Weyl logarithmic derivative is meromorphic in energy, and for each positive real frequency k the right recessive solution r(s,k) can be chosen real, nonzero, locally smoothly in k, with removable changes of normalization through poles (use a neighboring boundary-coordinate chart, e.g. Neumann). This is the usual half-line Weyl construction; it is NOT a second propagating solution.

On the left the outgoing Jost solution f_-(s,k)~exp(-i k s) as s->-infinity exists by the Volterra integral equation with the integrable left potential. For k in any compact subinterval of (0,infinity), its value and first derivative have errors O(exp(4h s)) in these asymptotics, uniformly in k. This follows by iteration/Volterra bounds on the tail and differentiation of the sine kernel, using the positive lower k bound. The upper complex-energy Jost solution is selected by decay at the left (take Im k>0). Its real boundary value agrees with f_- by the same Volterra construction. At real k>0, f_-,conj(f_-) are independent, with Wronskian W(f_-,conj f_-)=2 i k. Write
    r=a(k) f_-+conj(a(k)) conj(f_-).
The real nonzero r forces a(k)!=0. Hence the stationary reflection coefficient is a/conj(a), of modulus one. No finite-frequency flux can propagate asymptotically into the massive outer wall.

For clarity the spectral-measure normalization is explicit. The upper half-plane Green kernel is -f_-(s_<) r(s_>)/W(f_-,r). Its real-energy boundary value has
    Im G(s,t;k²+i0)=r(s,k)r(t,k)/(4 k |a(k)|²).
This follows directly by W(f_-,r)=2 i k conj(a) and real r. Right Weyl solutions have locally continuous real boundary normalizations from compact half-line resolvent, and the nonzero Wronskian eliminates positive-energy poles. Thus on every compact positive-energy band the Green kernels tested on compact smooth data have continuous boundary values; Stone's formula gives the absolutely continuous spectral resolution
    phi(k,s)=r(s,k)/(sqrt(2 pi)|a(k)|), k>0,
    spectral kernel in dk = phi(k,s) phi(k,t).
There is no hidden singular-continuous component on (0,infinity), since every compactly supported test has the locally absolutely continuous spectral measure just computed and such tests are dense. Nonnegativity excludes negative spectrum. At zero an eigenvector would have zero form energy, hence be zero. A possible measure concentrated at the single endpoint zero would be an eigenprojection, so no additional singular part. The spectral transform p_hat(k)=int phi(k,s)p(s) ds is consequently isometric on L² and diagonalizes H, with norm squared int_0^infinity |p_hat|² dk. The scalar spectral multiplicity is one; the range is all L²(dk) by the spectral resolution (equivalently its closed reducing range for multiplication has nonzero local spectral support at every positive k, as seen from nonzero r). No right-channel completeness theorem for asymptotically constant potentials has been silently applied. The argument needs only the stated half-line Weyl/resolvent theory and Volterra construction.

## RP-03 — all-time return theorem on the actual future horizon (PROVED LOCAL)

Restrict to the zero initial field value of PH/EP: chi(0,s)=0, chi_t(0,s)=p(s) real. First project p to a compact spectral band away from zero. Its solution is
    chi(t,s)=int_0^infinity phi(k,s) p_hat(k) sin(kt)/k dk.
Write a/|a|=exp(i theta(k)); then on the left
    phi(k,s)~[exp(i theta-iks)+exp(-i theta+iks)]/sqrt(2 pi).
Put u=t-s, v=t+s; the actual future horizon is U=-exp(-kappa_H u)=0 with V=exp(kappa_H v)>0 fixed. The derivative along v is (partial_t+partial_s)/2. In the spectral expression its outgoing-to-the-wall components cancel at leading order under this derivative; the left-traveling terms survive. The uniform Jost tail estimates on the band give the future characteristic derivative
    g(v)=1/(2 sqrt(2 pi)) int_0^infinity p_hat(k)
        [exp(i theta-ikv)+exp(-i theta+ikv)] dk .
For band data the convergence of partial_v chi at fixed finite v is uniform on compact v intervals (p_hat L¹ on the band and the Jost errors uniform). The real transform and Plancherel give the exact identity
    int_R |g(v)|² dv = (1/2) int_0^infinity |p_hat(k)|² dk
                      = (1/2)||p||² = E_K .
The two Fourier half-lines do not double count the one physical channel. The reflection phase is retained, not assumed constant.

To identify this spectral trace with the actual smooth horizon trace for general compact smooth p, use a regulator-independent characteristic energy bound. The reduced energy density e=(chi_t²+chi_s²+V chi²)/2 and current j=-chi_t chi_s obey partial_t e+partial_s j=0. Across the outgoing characteristic u=u_0, the loss of energy in s>t-u_0 for t>=0 is the nonnegative integral
    int_(v>=-u_0) [(partial_v chi)^2+V chi²/4] dv <= E_K .
The identity follows from j-e=-(chi_t+chi_s)²/2-V chi²/2 and dt=dv/2 along that boundary. On finite time intervals it follows by integrating the local continuity equation and finite-energy cutoffs; it extends to finite-energy solutions by smooth compact approximation, using nonnegativity. In particular the derivative trace on each such null line is contractive in the energy norm. Apply it to the difference between p and its band projections; its L² momentum norm tends to zero as bands exhaust (0,infinity). On any fixed compact v interval, first let u_0->infinity for band data, then remove the band. The smooth original solution on the native common extension has its actual regular horizon derivative there, since partial_v= kappa_H V partial_V at fixed U and U->0. The same contraction and Plancherel identify this actual derivative in L² on every compact v interval with the isometric spectral trace g. Hence its full L²(dv) norm equals E_K. This avoids a pointwise evaluation of a general distributional bulk stress limit and avoids assuming a priori decay on the confining side at infinite time.

Since chi=sqrt(4 pi) R u_field and R=R_H constant on the future horizon, the original right Killing flux is exactly
    Q_H(0,infinity)=kappa_H int_0^infinity V int_(S²) T_VV dA_H dV
                  = int_R |partial_v chi_H|² dv
                  = E_K .
Here the first zero denotes affine V=0 at the bifurcation, not v=0; v runs from -infinity to +infinity. The result holds for each finite smooth momentum-only bank component; sum the positive fluxes for the same sign or Gaussian coherent ensemble of PH/EP. The excess HHI mean stress equals the classical summed tensor in that ensemble. Therefore all its initial positive right Killing energy eventually crosses the right horizon, not merely one half. No absorption boundary at a finite outer wall is introduced. There is no persistent outgoing asymptotic energy reservoir in this massive radial model. The temporarily outgoing field must return. This is an all-time matter theorem on the fixed original exterior, not a claim of global future regularity of a backreacted metric. Identical conclusion on the reflected left with its own future Killing clock.

## RP-04 — closing the full Hawking modular ledger; noncommuting limits (PROVED LOCAL)

Use the EP-06 finite smooth seam-cut regulators of the actual cofinal source. Let i index (rho_i,L_i) with rho_i->1, L_i eventually divisible by every fixed integer, (-log rho_i)L_i->c<infinity. EP notation f(c)=2/(1+exp(c)), W_E original total source weight of nonrepeating positive odd histories (unknown), E_*=alpha² W_E f(c)/2. Let H_i(V) be the accumulated right Hawking-normalized EXCESS flux up to affine cut V:
    H_i(V)=2 pi int_0^V v int_(S²) Delta<T_vv> dA_H dv .
It is nonnegative, nondecreasing, and bounded by M_i=beta_H E_K,R,i. RP-03 gives equality H_i(infinity)=M_i for every finite regulator. Combined with EP-06's exact Donald identity, the entire whole-wedge balance is now
    S_R(omega_C,i||omega_H)+chi_R,i = M_i = H_i(infinity)
                               = H_i(V)+[M_i-H_i(V)] .
The remaining term is actual future horizon flux, not an independent asymptotic channel. No hidden heat bath or extra boundary modular charge is needed to close THIS whole-wedge coherent-displacement energy/relative-entropy ledger. This does not identify the modular Hamiltonian of every finite future-cut algebra.

EP-03/04 proved the finite-affine-segment limit H_i(V)->H_early(V), where
    B(V)=alpha² W_E f(c) R(V²)² A(V²) 1_(0<V<b)/V_b,
    H_early(V)=2 pi² int_0^V v B(v) dv,
    H_*=H_early(b)=(4 pi² I_b/V_b) E_*,
    M_i->2 H_*.
Here b,V_b,I_b and the original proper-volume chart are unchanged. Thus for every fixed V>=b,
    M_i-H_i(V)->H_* .
For c=infinity all limiting energy vanishes and the same conclusions hold with H_*=0. At finite c the order of limits is
    lim_i lim_(V->infinity) H_i(V)=2 H_*,
    lim_(V->infinity) lim_i H_i(V)=H_* .
If the unknown escape weight is positive these limits differ. The earlier EP half-flux was a finite-affine, high-refinement limit, not evidence for a permanent open outgoing channel. In the original massive theory at every finite regulator the remaining half eventually returns; the return time escapes every fixed affine aperture in the cofinal limit. No precise distribution of its return times or WKB time-delay asymptotic is claimed.

There is an exact compactified bookkeeping statement: let dH_i be the positive finite measures on [0,infinity) of affine weighted excess flux, and adjoin one observation endpoint infinity. The finite-segment weighted convergence EP-03 and total mass from RP-03 imply weak convergence on that compactification:
    dH_i -> 2 pi² V B(V) dV + H_* delta_infinity .
To prove this, subtract the test function's value at infinity and approximate the remaining continuous function vanishing there by compactly supported ones, with uniform total mass bound. This endpoint is an accounting of limits of ACTUAL finite future horizon flux, not a new arithmetic source, physical particle or finite-spacetime stress tensor at infinity. In particular on every finite cut beyond the direct packet the missing affine weighted energy remains H_* in the delayed causal return. In the cofinal limit EP-07 gives chi_R,i->0 and S_R->2H_*; both halves are present in this initial whole-wedge relative entropy even though one half is lost from any fixed finite affine observation. This proves an exact version of the user's Oily delayed-separation picture without presuming W_E>0.

## RP-05 — conditional area and generalized-entropy cut ledger with the delayed return (PROVED LOCAL, gravitational hypotheses unchanged)

In a first-order physical-process gravitational realization on a stationary horizon with the required total conserved null source, fixed affine/generator identification and future zero expansion, the remaining area-entropy response after cut v>0 is
    A_rem,i(v)=int_(V>=v) (1-v/V) dH_i(V) .
This is the integrated linearized Raychaudhuri identity of EP-05, assuming the calibrated excess source is indeed the total perturbative source. It is not a solution of the semiclassical boundary problem. The test max(0,1-v/V) extends continuously by 0 at V=0 and 1 at infinity. Thus RP-04 yields for each fixed v>0
    A_rem,i(v) -> H_* + 2 pi² int_v^b (V-v) B(V) dV
with the integral zero for v>=b. At v=0 the full remaining weighted flux equals M_i and tends to 2H_*; the same formula has that value. For v>b the limit of the local first-order remaining expansion (proportional to -A_rem,i'(v)) is zero: integrate 1/V on [v,infinity), with endpoint value zero, and use absence of finite prompt mass there. Thus local late-cut expansion can fade while the integral remaining area budget retains H_* at ever later affine cuts. No interchange of the nonlinear metric limit or uniform linearization over arbitrarily long times is authorized; this is a precise conditional linear source-side response.

The full affine return closes the WHOLE right-wedge modular/energy identity. It does not by itself prove that the family of future-cut horizon algebras has modular energy 2 pi int_(V>v)(V-v) T_VV, nor that all exterior boundary charges and the changing metric are treated consistently. EP-08's monotonic-relative-entropy generalized-second-law mechanism remains conditional on those separate identifications. The scattering proof supplies an energy-complete one-channel radiation map, a natural starting point for the cut-algebra problem; energy isometry alone does not construct a normal symplectic quantum isomorphism at all cuts or fix infrared/zero-mode treatment. No type-I full wedge factor or independent outgoing Hilbert factor has been invented.

## RP-06 — a fixed smooth stress test extracting the native conserved boost noise (PROVED LOCAL)

Attack the genuinely quantum term from PC-07, not just its classical preparation term. Work on the actual common regular native chart (T,X,Omega), where K=kappa_H(V partial_V-U partial_U) is smooth through the bifurcation. On the common T=0 slice write K=N_K n with signed lapse
    N_K(X)=kappa_H X sqrt(A(X²)).
It changes sign between wedges. Choose once a compact regular T-slab with small |T| and a compact spatial cutoff equal to 1 on the full causal support in that slab of ALL the regulated PH collar displacements. This is possible by finite propagation and their fixed enlarged compact initial support. Let eta(T) be real smooth supported inside this time slab with integral 1, chi_cut a smooth spatial cutoff as above, and N_T>0 the lapse for the regular T-slices. Fix the smooth symmetric compact contravariant stress test
    F_K^{ab}=eta(T) chi_cut K^{(a} n_T^{b)}/N_T .
This is a single test, independent of i or component number. It may straddle both sides and is a signed global Killing-charge test captured on the common compact slab, not an observable available to a single exterior observer without access. No sharp null surface stress variance or time-dependent shrinking test is used.

For any smooth spacelike-compact solution u of the declared zero-value initial displacement family, the polarized stress T_bil(u,v) is conserved for every other KG solution v. Contract with the Killing field to get a conserved bilinear current. Since its support in the slab is within that of u, all spatial flux boundary terms vanish beyond the chosen compact cutoff. The coarea factor N_T in F_K ensures that 2 B_FK(u,v) equals the conserved Cauchy charge 2 int_Sigma T_bil(u,v)(K,n)dV, since the time averaging is normalized. This proof works as an equality of continuous linear functionals on smooth solutions and, by the KG equation and Cauchy restriction, as the corresponding smeared linear quantum field identity. The Cauchy field and momentum observables with smooth compact smears are well-defined in the inherited Hadamard state; one may use the time-slice test representation to avoid treating an unsmeared field as an operator. With u=0 initially and Pi_u its proper momentum, the identity simplifies EXACTLY to
    L_FK(u)=pi_hat_Sigma(N_K Pi_u).
This removes the apparent high derivatives in the spacetime expression L_F of PC-07 for this one fixed test. The full smeared Wick stress T(F_K) has finite variance at each smooth finite regulator, and the PC-07 displacement/variance identity applies. For the signed charge test the limiting mean excess can vanish by left-right symmetry; that does not make its linear fluctuation term zero.

## RP-07 — the native HHI uncertainty theorem: finite mean energy can force divergent quantum stress noise (PROVED LOCAL conditional on nonzero source residual)

Let H_rad=L²(J,dV_rad) on the same fixed compact radial collar enlarged for the smooth cutoff, and let C_H be the HHI equal-time field-field covariance operator of EP-07. Its kernel is locally bounded by a constant times 1+|log|ell-ell'|| after angular integration of the four-dimensional Hadamard singularity. Thus C_H is positive Hilbert–Schmidt there, not an assumed finite number of quantum modes. Use the actual canonical CCR on Sigma,
    [phi_hat(f),pi_hat(g)]=i int f g dV_Sigma
for real compact smooth smears. Let Pi_(i,a) be the actual finite regulated Haar momentum columns as in PH/EP, and write f_(i,a)=N_K Pi_(i,a) with their sign retained. Denote the map from coefficient labels to these real functions by A_i. Multiplication by the fixed smooth bounded N_K preserves PC/EP's estimates:
    ||A_i||_HS<=M,  ||A_i||_op ->0 .
By EP's local weak square limit in the original proper-volume chart and L² regulator accuracy,
    J_i:=||A_i||_HS²=sum_a ||f_(i,a)||²
      -> J_* = alpha² W_E f(c)/V_b * int_(collar) N_K² dV_Sigma .
The integral is strictly positive for a nonempty fixed collar, despite N_K=0 at the bifurcation point. Therefore J_*>0 exactly if the calibrated residual W_E f(c)>0. No bad seed selected as a construction input.

Define the two sums of genuine reference variances
    X_i=sum_a omega_H(phi_hat(f_(i,a))²)
       =Tr(C_H A_i A_i*),
    P_i=sum_a omega_H(pi_hat(f_(i,a))²).
The reference is centered. The first sum has the exact Schatten upper bound
    0<=X_i <= ||C_H||_HS ||A_i A_i*||_HS
             <= ||C_H||_HS ||A_i||_op ||A_i||_HS ->0 .
The second is the actual PC-07 quantum term for the fixed smooth F_K, by RP-06. For every column Robertson uncertainty (or positivity of the norm of phi(f)+i lambda pi(f) applied to the reference vector) gives
    omega_H(phi_hat(f)²) omega_H(pi_hat(f)²) >= ||f||^4/4 .
Sum square roots and apply finite Cauchy–Schwarz:
    4 X_i P_i >= (sum_a ||f_(i,a)||²)^2 = J_i² .
When J_i>0, X_i>0 by the same CCR. Consequently
    P_i >= J_i²/(4 X_i)
        >= J_i^(3/2)/(4 ||C_H||_HS ||A_i||_op).
This lower bound is entirely source/reference based. It needs no positive-frequency mode sum of the HHI momentum covariance, no inserted UV noise, and no hypothetical zero positions. If W_E f(c)>0, then P_i->+infinity. The full PC-07 Gaussian excess variance satisfies
    Var_(omega_C,i)(T(F_K))-Var_(omega_H)(T(F_K))
       =P_i+2 Tr(G_(F_K,i)²) -> +infinity,
since the first term diverges and the second is nonnegative (and tends to zero by PC-07). The same lower bound survives centered finite independent Rademacher displacements: their classical quadratic jitter is a variance and hence nonnegative, and the linear term is unchanged by covariance matching. All fields at each finite regulator are smooth Hadamard coherent or mixed preparations, their individual stress variances finite; the divergence is a statement about their moving limit at ONE FIXED compact smooth stress test on the actual native spacetime.

In particular uniform boundedness of this variance along the specified cofinal finite-c limit would force W_E=0. This is an exact conditional necessary test of escape-only residual energy, not an arithmetic theorem that W_E=0. It deliberately resolves finite cycles; excluding escape would not alone establish Collatz. If W_E=0 or c=infinity, J_i may tend to zero and the displayed bound does not decide the noise; high-frequency but low-energy transients could still require separate estimates. No claim of necessity of divergence for every spacetime smear or every possible code. The quantum uncertainty argument is tied to fixed nonzero calibration alpha, the momentum-only reference family, and the compact radial field covariance. It does not assert divergence of a sharp horizon noise kernel or of a particular metric component after a constrained retarded Einstein response. A smoothing gravitational response might suppress this stress direction, and the absolute HHI stress, metric/state renormalization and boundary problem remain unpaid.

## RP-08 — interpretation, adversaries and next test

Two previously independent firewalls now interact in the native model. The complete mean thermal ledger closes by actual wave reflection: the finite-cut outgoing branch is a delayed reservoir, not an erased channel. The whitening theorem of EP-07 still yields small state trace distance and vanishing accessible preparation entropy, and its mean relative entropy can stay finite. But the very compact field covariance that permitted whitening forces divergent conjugate momentum uncertainty for a fixed native conserved-charge stress test if a nonzero residual energy persists. This is not the unrelated ultrastatic countermodel of PC-08; it applies to the actual PH/EP source-weighted radial HHI preparation. Its proof uses a signed total Killing generator (not two independent observers) and full source-labelled sums. Thus persistent mean heat, retained delayed area budget, and divergent quantum stress noise are DIFFERENT diagnostics. The correct theory cannot discard the classical outgoing channel or suppose that a quiet mean geometry certifies a quiet quantum geometry. A fixed nonzero noise source would have to be transported by the actual gravitational response before a conclusion about curvature fluctuations is warranted. No proof of physical information transfer from an isolated observer without a calibrated operation.

Hostile controls: massless potential changes the outer-end channel; finite real shooting has |reflection|=1 by reality, so that numerical value alone cannot prove the exact spectral phase or completeness; finite cut versus all-time integral is not interchangeable; a zero-mean signed charge can have growing variance; covariance compactness without a nonzero retained squared-momentum mass does not imply divergence. No normalized clock energy or state entropy is equated to black hole microscopic entropy. Earlier BR-07 sharp parity seam and PC-03/04 same-mean different-noise phase code remain load-bearing. No current result identifies the full noncommutative phase algebra with spacetime metric data. No RH proof or change to any arithmetic open problem.

The next verdict-changing probe is not to insert the divergent source directly into an uncontrolled semiclassical equation. First, derive the actual radiative quantum symplectic map and its cut modular operators (including the infrared normalization and original HHI KMS state); the one-channel energy resolution is now available. Second, construct a gauge- and constraint-controlled retarded Einstein/matter response on the native bridge and determine whether its physically accessible smear annihilates or retains the RP-07 fluctuation direction. A new physically calibrated preparation can seek to bound noise without losing the original source information, but must pass the exact mean-return and CCR bounds; arbitrarily rescaling alpha to zero changes the contract. The absolute reference stress and global semiclassical self-consistency remain open.

## RP-09 — executed validation and claim ledger

Actually executed local Python pontis_native_return_probe.py: SymPy seven exact identities (native potential, first radial derivative, both endpoint limits, coordinate speeds and local energy current); 18 numerical native shooting profiles (grades 2,3,5; mu=.3,1; k=.5,1,3), each at two outer-wall cutoffs; 72 exact Fraction canonical uncertainty identities. The shooting used the declared real WKB logarithmic-derivative condition at a finite wall, left matching at log(Y-h)=-25, common tortoise origin, numerical integration. All unit-modulus checks passed; phase changes between wall cutoffs as large as .005880978467508928 are retained. These are finite numerical diagnostics, NOT interval-certified continuum reflection amplitudes, and the real boundary condition already enforces equal incident/reflected moduli. The proof of complete return is RP-02/03, not numerical extrapolation. Executed Python blob 4e9e7f324eb63174158654e6086c0cf2f7544782 matched remote readback; full local stdout blob 5a75ff50daec81a1cf67a635cc92ebd980bec42c, selected compact committed receipt explicitly differs from full stdout. No numerical HHI covariance was evaluated.

Actually executed exact connector JS pontis_return_ledger_probe.mjs: 1,056 native rational potential positivity cases; 220 near-horizon and 220 outer growth bounds; 120 finite mixed-column canonical covariance profiles with 1,080 single-column CCR inequalities, 120 ensemble uncertainty and 120 Hilbert–Schmidt inequalities; 1,152 delayed positive-measure cut identities and 128 full-ledger controls. These are synthetic finite covariance and delay models, not measured PONTIS quantum noise or observed escaping Collatz histories. Exact rational assertions passed. Standalone function and receipt preserved. Both routes authored by the same model, not independent human referee. No new finite selected Collatz or zeta certification, no numerical nontrivial zero inputs. No physical ER=EPR proof.

Disclosed within scope: RP-01 actual massive confining radial operator; RP-02 one-channel spectral resolution; RP-03 full future-horizon return for the inherited momentum-only smooth data; RP-04 exact whole-wedge modular return and compactified delayed flux; RP-05 conditional linear area-cut response; RP-06 fixed smooth conserved Killing stress test; RP-07 native HHI uncertainty obstruction conditional on nonzero residual. Refuted: a permanent second outgoing channel for this massive spherical theory; substituting a finite-affine limit for the all-time Hawking energy ledger; compact radial field covariance and quantum-state whitening imply uniformly bounded stress fluctuations. Open: source escape mass, full cut-algebra modular flow, controlled metric response/noise, physical self-consistent semiclassical Einstein geometry, intrinsic source-to-matter selection, ER=EPR and all inherited global arithmetic problems.

No full checkout or mandatory root provenance/unit/observer/ordinal/Lean tests run this turn. Hosted CI checked separately. No main, archived, canonical-ledger, workflow, donor edits, merges, tags or releases.
