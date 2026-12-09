# CAVITATIS I — the causal Casimir field, exact cavity capacities and selected boundary data

Additive research child of #777 at 964433a65dcee621175f7da3bf1a24687606eb28; #775 VACUUM and #767 TC read-only donors. Main at a050f794e65363fd52d619068240e853390bd98a. Inherit VF-01/02 (#765), OP-05/07 (#763), SS-06 (#770), DU-01 (#774), RP/AP (#776), MC/MP (#777). No frozen source, historical claims or main changes.

The author's hypothesis is that vacuum noise is a causal prior, and successive constraints form a causal waveguide which redistributes that noise coherently. The rigorous interpretation here is a declared reference and an orthogonal return record. A probability law, a covariance, a Green norm, a regularized spectral sum and physical energy are DIFFERENT objects. Haar is the unique translation-invariant circle probability, but translation invariance alone does not specify a covariance. Choosing the inverse rotor specifies one. None is a prior asserting the literal BBP seed is typical. Real Casimir boundary forces do not assert conservation of a vacuum subsystem independently of the apparatus (Jaffe, Phys. Rev. D 72, 021301, https://doi.org/10.1103/PhysRevD.72.021301). The elementary counterexample C=I and a coordinate projection leaves retained covariances unchanged, so conservation alone cannot force redistribution into any particular surviving channel.

## CA-01. Boundary interpolation is an exact orthogonal decomposition of the Green field

Use the signed nonzero harmonic space of VF-01 with
    Phi_h(x)=exp(2 pi i h x)/(sqrt(2) pi |h|),
    <Phi(x),Phi(y)>=K(y-x)=B_2({y-x}),
    ||Phi(x)||^2=1/6, int_T Phi=0.
Use real amplitudes or their complexification as appropriate. Anchor g(x)=Phi(x)-Phi(0) for 0<=x<=1; g(0)=g(1)=0. Its covariance is
    <g(x),g(y)>=2(min(x,y)-xy).
Choose a finite partition P: 0=x_0<x_1<...<x_M=1. Put l_i=x_(i+1)-x_i, P_op=orthogonal projection onto span{g(x_i)}, Q_op=I-P_op. For x=x_i+u, 0<=u<=l_i, define L_P(x)=(1-u/l_i)g(x_i)+(u/l_i)g(x_(i+1)) and r_P(x)=g(x)-L_P(x). For each partition point y, the anchored covariance as a function of x is affine inside each cell. Thus r_P(x) is orthogonal to every g(y) in the pin span, so L_P=P_op g and r_P=Q_op g exactly.

The residual covariance is zero for x,y in distinct open cells; in the same cell it is the exact Dirichlet Green kernel
    <r_P(x_i+u),r_P(x_i+v)>=2(min(u,v)-uv/l_i).          (CA-KERNEL)
This follows by subtracting the affine endpoint interpolants from both arguments; across disjoint cells the covariance is affine, while in a common cell only the min kink remains. It is the inverse of -1/2 d^2/du^2 with zero Dirichlet endpoints. It is also the covariance of sqrt(2) times a Brownian bridge in that interval. No stochastic construction is needed for the Hilbert identities. If one does introduce a centered Gaussian with the displayed covariance, conditioning on the boundary differences leaves independent Gaussian bridges. For the unanchored zero-mean field the residual must be centered as below.

The same decomposition is the usual Dirichlet energy minimum principle: any real H^1 function with prescribed boundary values equals its piecewise affine interpolant plus a residual vanishing at the endpoints, orthogonal in the inner product (1/2)int f' g'. Thus a possible *declared* relaxation is to evolve only the residual by the Dirichlet heat semigroup; its L2 norm contracts at least exp(-pi^2 t/(2 l_max^2)), since the first cell eigenvalue is pi^2/(2 l_i^2). This is a model with boundary work or dissipation, not a universal law that arithmetic automatically minimizes that energy.

## CA-02. Exact reference variance transferred to the boundary

Write rbar=int r_P(x) dx. Since int Phi=0, Q_op Phi(x)=r_P(x)-rbar. Integrating (CA-KERNEL) yields
    int_cell ||r_P(x)||^2 dx=l_i^2/3,
    ||int_cell r_P(x) dx||^2=l_i^3/6.
Different cell subspaces are orthogonal. Therefore the exact centered residual reference trace is
    V(P)=int ||Q_op Phi(x)||^2 dx
        =sum_i(l_i^2/3-l_i^3/6).                        (CA-TRACE)
The boundary channel carries exactly 1/6-V(P). This is Pythagorean variance conservation in the declared enlarged observation field: the map Phi->(P_op Phi,Q_op Phi) is isometric, and summing the two channels reconstructs Phi. It does NOT say a conditional field alone preserves the original trace. The anchored, uncentered bridges have trace sum l_i^2/3, which must not be confused with CA-TRACE.

For M equally spaced intervals,
    V_M=1/(3M)-1/(6M^2).
If a new plate splits an existing cell of length l into a and b (a+b=l), the positive amount transferred from unresolved reference variance to the added pin span is EXACTLY
    V(P)-V(P')=ab(4-3l)/6.
This follows by expanding the two polynomial traces, or by the rank-one projection onto the previous residual at the new pin. Nested refinements give a telescoping ledger of positive transfers, tending to 1/6 when mesh->0. With just the two pins at 0 and l, V=(1-l+l^2)/6. Very close boundaries suppress the LOCAL anchored bridge trace as l^2/3, but do not suppress the entire exterior field. This distinction is essential.

The exact pointwise residual norm is
    ||Q_op Phi(x_i+u)||^2=2u(l_i-u)(1/l_i-1)+sum_j l_j^3/6.
Indeed int_cell CA-KERNEL(u,v)dv=u(l_i-u); subtract twice its pairing with rbar and add ||rbar||^2. This is a continuous periodic function with Lipschitz constant at most 2, uniformly over every partition, including highly irregular ones.

## CA-03. The zeta(-1) seam is an actual regularized cavity mode sum

On one interval the Dirichlet eigenvalues of H=-1/2 d^2/du^2 are lambda_n=(pi n/l)^2/2, n>=1. Declare frequencies omega_n=sqrt(2 lambda_n)=pi n/l. Two different observations of this SAME operator give
    Tr H^-1=l^2/3,
    (1/2)sum_n omega_n exp(-t omega_n)
       = l/(2 pi t^2) - pi/(24 l) + O(t^2/l^3).
The first follows from zeta(2); the second is exactly DU-01's grouped heat clock, scaled by pi/(2l) and with argument pi t/l. Its finite part is (pi/(2l))zeta(-1). For a fixed partition of total length one, the leading divergence is identical to that of the single interval. Thus the difference of the two regulated spectral sums has limit
    -pi/24 (sum_i 1/l_i - 1).                           (CA-FP)
A further split changes it by -pi/24(1/a+1/b-1/l). This is the literal one-dimensional Dirichlet-mode Casimir-shaped finite part, with a declared scalar frequency normalization; no electromagnetic field, external material, or physical work model is identified. It is not CA-TRACE. The inverse-operator trace shrinks as l^2 and the regularized mode energy scales as -1/l. The sign and dimension of each instrument matter. The expansion takes t->0 at fixed positive lengths; no uniformity as lengths shrink with t has been asserted. This connects the previous Bernoulli clock to a constrained spectral field without identifying different observables.

## CA-04. Exact deterministic boundary deposition and sharp local residual control

Let sigma be a finite complex measure of total mass zero on the circle. Define its boundary deposition D_P sigma by transferring each x=x_i+u to the two endpoints with the barycentric coefficients 1-u/l_i,u/l_i, keeping the signed complex weights. Then
    P_op Psi(sigma)=Psi(D_P sigma),
    Q_op Psi(sigma)=int r_P(x) d sigma(x),
    J(sigma)=J(D_P sigma)+J(sigma-D_P sigma).          (CA-RETURN)
The first statement follows by integration of L_P and total mass zero; the other two by orthogonality. Each cell's residual is supported in its orthogonal bridge subspace. In particular, writing m_i=|sigma|((x_i,x_(i+1))),
    J(sigma-D_P sigma)<=sum_i (l_i/2)m_i^2.
Proof: ||r_P(x)||^2=2u(1-u/l_i)<=l_i/2 and distinct cell contributions are orthogonal; boundary atoms have r=0. If sigma=f mu with mu a probability and int f dmu=0, Cauchy-Schwarz gives the stronger
    J(sigma-D_P sigma)<= (1/2) max_i(l_i mu(I_i^open)) int |f|^2 dmu.   (CA-LOCAL)
The statements cover deterministic observed measures; no Gaussian assumption on those data.

For mu of Green energy E=J(mu-Haar), every circle interval I of length l has
    mu(I)<=l+3 E^(1/3).
Indeed a Lipschitz majorant equal to one on I, tapering linearly to zero over distance delta outside, has Haar integral <=l+2delta and Dirichlet energy <=1/delta. The Green-Sobolev dual bound, by Fourier Cauchy-Schwarz, gives mu(I)<=l+2delta+sqrt(E/delta). Choose delta=E^(1/3), with the E=0 case Haar; overlap of taper strips only reduces the bounds (or use the trivial bound when l+2delta>=1). This is a fixed-width, not a Hamming-digit transport.

## CA-05. A waveguide on the actual complementary BBP phase

Use literal U_0=0, U_n=16U_(n-1)+r(n) with the original four lanes, R_n=15U_n, N=2B+1. TC-01 gives the actual terminal ternary chirp X_t=[c16^-t]_(3^e)/3^e, Q0=3^e asymp B, and actual complement word w^(3). Let F_h(t)=exp(2 pi i h w^(3)/16^t), A_h(t)=exp(2 pi i h X_t); W_B(h)=mean A_h F_h+O_h(log B/B). Let Lambda be any authenticated clock partition for which D=sum_lambda p_lambda E(mu_lambda) is paid by DA-03, MC-STOP, or the new output plate CB-03 in COLLATZ.md; mu_lambda=law(X_t|lambda). All probabilities are uniform sampling of this fixed source chronology. Put f_h=F_h-E(F_h|Lambda), so each cell has conditional mean zero and conditional mean-square <=1. Let sigma_lambda be its weighted signed circle law E(f_h delta_(X_t)|lambda). Its total mass is zero. Write tau_lambda=D_P sigma_lambda, using uniform M-cell spatial plate P. No floor of the complement is changed.

The paid projection error is <=pi |h| sqrt(D), by the DA full Green character identity. The local bridge bound CA-LOCAL plus the interval bound and Jensen gives the genuinely selected, all-spatial-mode error
    sum_lambda p_lambda J(sigma_lambda-tau_lambda)
        <= 1/(2M^2)+3 D^(1/3)/(2M).                   (CA-WAVEGUIDE)
This bound is uniform over the actual unit complementary phase and all admissible cell partitions. It is stronger than the general O(1/M) spatial tail when M D^(1/3) is small. The source's ternary mixing pays the extra power of M. It does not control the retained boundary deposits.

For the real reference fluctuation itself, define
    V_selected=sum_lambda p_lambda int ||Q_op(Phi-E_(mu_lambda)Phi)||^2 dmu_lambda.
The pointwise residual norm in CA-02 is 2-Lipschitz, and 2 W1(mu,m)^2<=E(mu) from OP-06. Thus
    |V_selected-V_M| <= sqrt(2D)+D.                    (CA-REFERENCE)
The second term is the removed conditional residual mean-square, <=D. If M->infinity and M D^(1/3)->0, both V_selected/V_M->1 and the squared bridge error in CA-WAVEGUIDE is O(M^-2). This is an actual source-calibrated constrained ternary vacuum result, with explicit resolution order, not a claim that its complementary phases are independent.

In particular, with barycentric hat functions ell_j, the actual remaining matrix element obeys
    W_B(h)=sum_j exp(2 pi i h j/M) b_j
          +O_h(sqrt(D)+ M^-2+log B/B),
    b_j=E_t[f_h(t) ell_j(X_t)].
Linear interpolation of e(hx) has uniform error <=(2 pi h)^2/(8M^2); this follows from the scalar interpolation Green formula, also for complex functions, and E|f_h|<=1. The boundary data b_j are selected complex weighted amplitudes, sum to zero, and retain all their signs. For example proving J(sum_j b_j delta_(j/M))->0 for each fixed h is sufficient for W_B(h)->0 by Fourier Cauchy-Schwarz; more weakly only the indicated signed sum need vanish. This is the next source-specific boundary-flux problem. We have paid the spatial field interior without increasing the conditional clock aperture to the singleton regime. We have NOT paid the actual boundary-flux estimate or normality. A matched lock F_h approximately conjugate A_h (TC-03/IF-04) still produces a nonzero boundary amplitude even though its reference chirp and all these tail bounds are unchanged. An observer cannot claim the surviving energy must flow into statistically harmless modes solely by conservation.

Status: CA-01–04 exact paper deductions using VF-01 and classical Hilbert/Dirichlet/Fourier identities; CA-05 selected quantitative transport under existing authenticated D bound; selected retained boundary amplitudes OPEN. No quantum-mechanical, physical-Casimir, normality or RH proof. The exact finite probe verifies covariance/orthogonality, integral traces and signed deposition with rational witnesses from the actual complement. Complex selected pairings are reported separately as floating diagnostics. See VALIDATION.md.