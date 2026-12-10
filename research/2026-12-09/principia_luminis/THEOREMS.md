# PRINCIPIA LUMINIS — arithmetic light, radii and virtual-field thermality

2026-12-09. Additive child of #794 QUADRATURAE at 4ea0f71f6f8c7939451d12047fff9a2fd0c5259c; read-only #778 RV-07/09 (5f02a4eb), #783 HO-01–04 (cb46296c), #784 EX-05–07 (003f3898), #789 TR-04–06 (84c5bd79), #790 NU-01–04 (838f3ce1), #793 VI-02 (5a60e01c). All original recurrence, seed and canonical files unchanged. No claim of a physical speed, astrophysical black hole, physical ER=EPR, source-derived quantum vacuum or proof of pi normality. The author asks for the SUCC version of c, a radius near arithmetic fixed points/singularities, and blackbody/Hawking radiation coupled to the virtual field. We distinguish actual source identities, declared operational geometry and a conditional quantum field completion.

## LU-01. Exact radix-local propagation speed and adelic resolution balance (paper proof)

For base b integer >=2, the homogeneous circle map T_b:x->bx mod1 removes one leading base-b digit in the canonical terminating expansion (no trailing all-(b-1) representation). After n successors, the first k output digits depend exactly on input positions n+1,...,n+k. Agreement through k+n input digits suffices; the pair 0,b^(-k-n) shows k+n-1 does not. In a nearest-neighbor digit-address architecture (or a two-sided history graph supplied by the invertible shift), the corresponding causal dependence propagates at one digit per tick. With time n in unit-successor ticks and resolution coordinate X=k log b, the sharp one-way speed is c_b=log b nats/tick. For b=16 it is four binary bits/tick. If one DECLARES a symmetric local architecture in which left/right adjacent addresses are the extremal links, its continuum cone is |dX|<=c_b dn, whose Minkowski quadratic form is c_b^2 dn^2-dX^2; this is a cone normalization, not a derivation of exact continuous Lorentz symmetry of the discrete graph. A one-sided shift alone has no reverse link. Arbitrary arithmetic algorithms, exact rational operations, nonlocal source forcing and other encodings need not respect that graph. Do not call c_b a bound on all information processing.

For two unwrapped affine histories U_(n+1)=b U_n+r_(n+1) with the same forcing, delta_n=b^n delta_0. For nonzero rational delta_0, the normalized absolute values give
    log(|delta_(n+1)|_infty/|delta_n|_infty)=log b,
    log(|delta_(n+1)|_p/|delta_n|_p)=-v_p(b) log p.
Sum over all places gives exactly zero (rational product formula). Thus real log-separation rate equals the sum of prime-local log-resolution gains, without losing their individual addresses. At b=16, all compensation is at p=2. This is a precise transport identity, not physical stress-energy conservation and not an equivalence between Hamming prefix length and every absolute-value distance. Mod-one seams and different forcing must be treated separately. Odd conductor births are not governed by this homogeneous difference law.

For actual source R_n=15U_n, alpha_n=R_n/b^n, beta=15pi/16, use LU-05 below: beta-alpha_n=15 b^-n T_n ~15 b^-n/(64 n^2). Hence
    -log(beta-alpha_n)=n log16+2 log n+log(64/15)+o(1).
The selected source has the SAME limiting logarithmic endpoint-convergence rate log16 per successor, in a different observation than homogeneous digit shift. This is a convergence rate, not a separate proof of global locality. Finite slope can exceed the limiting rate due to polynomial correction.

NU-03 instead gives log K_n=(6+log16+o(1))n, with exact binary contribution n log16 and sparse odd conductor deposits. Their local increments are not bounded by log16. Capacity activation != signal transmission != selected-state entropy. In native Oily time tau=log N, N=8n, X=n log16 has dX/dtau=n log16; there is no constant identification with successor time. RV-09's boost N->lambda N,v->v/lambda preserves Nv but its positive source measure transforms only asymptotically. For HO-01 metric complete the square:
    ds^2=C(dy+B/C d tau)^2-(Delta/C)d tau^2.
The orthonormal local coframe gives speed one, while dy/dtau has drift -B/C and half-width sqrt(Delta)/C. An intertwiner between this coframe and radix-local X,n has not been proved. A common scale can be declared, not inferred. These distinctions prevent conflating a dimensionless logarithm with a physical SI constant.

## LU-02. Fixed-point aperture vs actual horizon (paper proof)

For local affine map f_a(x)=a+b(x-a) with fixed point a, displacement d transforms to b^n d. In a real unwrapped chart before a wrap, an observer with tolerance eps>0 cannot separate d from zero at tick n when |d|<=eps b^-n, and can when |d|>eps b^-n. For any d!=0 this horizon is crossed in finite time under indefinite expansion; it is a finite-access radius, not a permanent causal trap. On the circle there are additional alias and wrapping effects. The map's real fixed points are j/(b-1) mod1; the branch-local affine model is the actual same-branch displacement dynamics. At prime p dividing b, every p-adic ball centered at a is invariant and shrinks; for p not dividing b each is invariant with distance preserved. Therefore the bare fixed point supplies NO distinguished nonzero Schwarzschild radius: all radii work in the contracting/isometric case, and arbitrary small real nonzero displacements eventually escape a fixed local window. This refutes the universal fixed-point-implies-black-hole claim without rejecting an added geometric horizon. A rational prime is a place via its valuation, not automatically a point in one metric manifold. Zero is the source boundary, not another place of Q.

For fixed rank r=m+2>=2, HO-01 yields
    A=r(r-1), y_s=sqrt A, y_H=r-1/2, kappa=2r-1,
    F=2(y-y_H), B=1-(r-1)/y, C=(r-1)/y^2,
    Delta=B^2+FC=1-A/y^2.
Then y_H^2-y_s^2=1/4; Delta_H=1/kappa^2 and B_H=1/kappa, so y_H is regular, not a curvature singularity. HO-02 proves the relative causal horizon for the specified fixed-rank exterior observer. HO-03 supplies the finite-source late-time outgoing null separatrix, differing from the instantaneous static-limit contour; #784 grade-active geometry changes the causal result (old fixed-rank Killing horizon is a timelike static-limit surface there). Do not transport the horizon blindly to an active-grade chart.

In the regular chart x(y)=int_(y_H)^y sqrt(1-A/s^2) ds,
    x_H-x_s=1/2-sqrt A arctan(1/(2 sqrt A)) >0
             ~ 1/(24 A).
Proof: primitive sqrt(y^2-A)-sqrt A arccos(sqrt A/y); at y_H its first term is 1/2. This is coordinate separation, NOT proper spatial distance across the trapped strip. The shrinking gap is geometric, not an arithmetic elementary length. The radial metric is -F(x)dV^2+2dV dx, F'(0)=2kappa.

TR-04/05's separately matter-supported spherical lift has the actual areal radius rho_H, fixed by regular Einstein-matter matching, with
    rho_H^2=1/[8r(r-1)(2r-1)]=1/[2kappa(kappa^2-1)],
    area_H=2pi/[kappa(kappa^2-1)],
    Scal_radial(H)*rho_H^2=2.
The last uses HO-01 radial two-dimensional scalar, NOT four-dimensional scalar curvature. This supplies a Schwarzschild-LIKE areal radius within that explicitly chosen spherical model, not 2GM/c^2, an ADM mass or a universal law. TR-06 has a negative asymptotic stationary matter-energy obstruction when Lambda>=0 and exterior is not asymptotically Schwarzschild. Do not assign mass by analogy or infer an area entropy law from the object partition.

## LU-03. Null peeling, Euclidean temperature, conditional virtual-field radiation (paper proof)

On stationary exterior, t=V-int dx/F, metric -F dt^2+dx^2/F. Let r_* = int dx/F and outgoing u=t-r_*=V-2r_*. Since F=2kappa x+O(x^2), r_*=(1/(2kappa))log x+O(1) near x=0. Thus at fixed V, U=-a exp(-kappa u) is proportional to -x times a smooth nonzero factor; it is a regular outgoing horizon coordinate. Outgoing dx/dV=F/2=kappa x+O(x^2). For exact native nonstationary HO-03 separatrix, derivative of outgoing G in y evaluated on it is kappa+O(exp(-tau)); linearized separation evolves by exp(kappa(tau-tau0)) times a bounded positive multiplier. This is late-time peeling of infinitesimal variations, not exact thermality for the finite nonstationary metric. An extremal zero F=O(x^j), j>=2, has kappa=0, no exponential simple-zero peeling; a singular point with no regular horizon does not acquire a temperature from this argument.

Euclidean t=-i t_E, take x=kappa R^2/2 near horizon. Metric leading form dR^2+kappa^2 R^2 dt_E^2, so a regular Euclidean origin requires period beta_H=2pi/kappa. In clock units hbar=k_B=1, candidate equilibrium temperature is T_H=kappa/(2pi). No physical units fixed; rescale time and temperature inversely, e.g. local stationary proper clock sqrt(F) dt has T_loc=T_H/sqrt(F). For tau=log(8n) a per-successor description is nonstationary; a time-local rate scales by 1/n, not a universal Gibbs temperature in n. In the spherical lift rho_H~(2kappa^3)^-1/2, so T_H~(2^(-1/3)/(2pi)) rho_H^(-2/3) at large rank, not Schwarzschild inverse radius. This is a discriminator of the geometry family. The rank is not dynamical mass; no evaporation equation derived.

Now DECLARE a virtual-field completion, distinct from the actual profinite reference/hidden lift of NU-02/05: a free massless chiral scalar with outgoing vacuum defined in U=-a exp(-kappa u), a>0 (affine-frequency regular-horizon vacuum in the declared 1+1 model). Use derivative field to avoid zero-mode IR issues. Vacuum two-point distribution on affine line is -1/(4pi)(U-U'-i0)^-2. Pull it back as a derivative in u:
    G^+(u,u')=-(1/(4pi)) U'(u)U'(u')/(U(u)-U(u')-i0)^2
              =-kappa^2/[16pi sinh^2(kappa(u-u'-i0)/2)].
For the equality, factor the difference of exponentials and account for monotone U (positive derivative); i0 denotes the inherited boundary value. This is stationary in u and analytic in the KMS strip with inverse temperature beta_H: analytic continuation by -i beta_H exchanges the Wightman boundary values. Hence detailed balance for frequency omega>0 and the standard bosonic occupation
    N_omega=(exp(2pi omega/kappa)-1)^-1.
This is genuine thermality in the explicitly prepared field, not in arbitrary arithmetic digits. Subtract the u-vacuum two-point function and take coincidence using sinh z=z+z^3/6+...:
    <T_uu>_ren=kappa^2/(48pi).
Equivalently integrate omega/(2pi) N_omega d omega on positive frequencies; substitute z=2pi omega/kappa, expand 1/(e^z-1)=sum_(j>=1)e^-jz and integrate z e^-jz, giving zeta(2)=pi^2/6. This is a one-channel 1+1 blackbody energy flux (no greybody factor), NOT 3+1 Stefan-Boltzmann luminosity, nor energy measured in physical joules.

The geometric peeling alone does not pick the state: a u-frequency vacuum has zero normal-ordered u flux but fails affine-horizon regularity; a two-direction equilibrium state can have no NET flux; an outgoing regular sector with incoming vacuum gives a Hawking-like outward flux in this idealization. If the detector couples linearly to a stationary Hermitian field with a real time-translation invariant filter, its power gains multiply both +/- frequencies equally, preserving detailed balance where nonzero. QU-04's circle sweep is not automatically a Killing-time filter; an explicit coordinate transport is required. A self-consistent backreaction would need the renormalized stress in the field equations plus a conserved energy and boundary/initial conditions. The source-selected virtual field, coupling strength, state, stress, and backreaction remain OPEN; no thermality proof of literal BBP.

Classical reference: Carlitz & Willey, Lifetime of a black hole, Phys Rev D 36, 2336 (1987), https://doi.org/10.1103/PhysRevD.36.2336 (moving-mirror analogue and correlations). The affine-vacuum and point-splitting derivations above are explicit rather than appealing to a physical analogy.

## LU-04. The causal sine experiences the horizon redshift (paper proof)

QU-01 first-contact D(q)=q^m/(m! prod w_i) for 0<q<min w_i, S=D'. Transport the regular positive boundary distance q=a exp(-kappa u) into the observer's retarded chart at fixed V (exact exponential choice; for literal smooth x-coordinate the formula is leading asymptotic). Then
    D(q(u))=a^m exp(-m kappa u)/(m! prod w_i),
    -dD/du=m kappa D,
    S(q(u))=a^(m-1) exp(-(m-1) kappa u)/((m-1)! prod w_i).
The raw spatial flux and time derivative are different: the Jacobian is essential. If shallow deficit q is drawn from the declared box ensemble and escape delay is u=kappa^-1 log(a/q), the survival tail is exactly proportional to exp(-m kappa u) for large u in this chart. This creates an m-dependent classical exponential decay rate, NOT a Planck spectrum, not the geometric KMS temperature kappa/(2pi). A direct test of source thermality must compare full positive/negative frequency detailed balance, not fit one exponential. Non-transverse chart changes can also multiply contact order as QU-03. This is a bridge from Borwein to horizon response with falsification controls: different m at same geometry change the classical leakage law but not the declared affine-vacuum temperature.

## LU-05. Literal BBP already contains a gapped Bose-weighted spectral kernel (paper proof)

Let r_n=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), U0=0, U_n=16U_(n-1)+r_n. Define completed-tail T_n=sum_(j>=1)16^-j r_(n+j), so U_n+T_n=16^n pi/16. For n>=0,
    P(t)=4-2t^3-t^4-t^5
        =(1-t)(4+4t+4t^2+2t^3+t^4)>=0 on [0,1],
    r_l=int_0^1 t^(8l-8) P(t) dt,
    T_n=int_0^1 t^(8n) P(t)/(16-t^8) dt.
Each lane comes directly from its reciprocal integral. Tonelli with the combined positive polynomial, or absolute geometric domination, justifies summation. Put v=-log t:
    T_n=int_0^infty e^(-(8n-7)v) P(e^-v)/(exp(8v+log16)-1) dv. (LU-B)
This is an EXACT literal source identity: a geometric sum yields a Bose denominator with native radix gap log16, even before choosing a virtual-field Hamiltonian. At fixed n>=1 the spectral prefactor is positive; n=0 also integrable by the denominator at infinity. In energy units E=8v the factor is the formal Bose occupation at beta=1 and chemical potential mu=-log16, equivalently gap E0=log16 in the energy. No canonical quantum energy or actual bosonic modes are provided by this identity. The affine-vacuum Hawking factor is GAPLESS in omega and depends on rank through kappa; LU-B has finite denominator at v=0, fixed gap and no rank. Thus identifying these two factors by a zero-preserving linear frequency rescaling is REFUTED: LU-B occupation tends to 1/15, while Hawking occupation diverges. One could postulate gapped modes, frequency transport and density-of-states coupling; that requires an independently derived map. Do not claim a chemical potential physically exists. P(e^-v)~15v, so the full literal spectral density vanishes linearly at zero (different from occupation itself). The same forcing preserves LU-B under changed seed, so this entire positive kernel alone cannot certify selected source cancellation.

Expand the four lanes: sum coefficients=0, weighted shift sum=15, hence n^2 r_n->15/64. Positivity and a uniform bound l^2 r_l<=C for l>=1 imply dominated convergence over j:
    n^2 T_n -> (15/64) sum_(j>=1)16^-j =1/64.
This proves the endpoint-rate claim LU-01 and supplies a source-level comparison with the thermal analogy. Retain signed primary/complementary phase rather than replacing it with this positive spectral kernel. Next compare actual signed detector spectrum to same-envelope aliases under the proposed thermal state: any hypothesis that sees only LU-B is blind to seed selection.

## LU-06. Native arithmetic aperture has a distinct exact reference Gibbs law (paper proof)

Take uniform lag d mod p^K (p odd prime), V=min(v_p(d),K), with d=0 censored at K. Counts for j<K are (p-1)p^(K-j-1), and P(V=K)=p^-K. Hence as K->infinity the Haar lag valuation is geometric, P(V=j)=(1-1/p)p^-j, equivalent to a Gibbs law for levels E_j=j*epsilon at beta epsilon=log p, with normalizer 1/(1-1/p). By VI-02, k*=2+V is the first visible native phase depth, when the terminal depth suffices. At fixed valuation, normalized unit d/p^V mod p is uniform under this reference and QU-06's signed exponent is an invertible multiple. Reflection cancels its sine exactly in this ensemble. No such symmetry follows for the actual selected phase paired with its complementary winding. This yields a second arithmetic 'thermal' mechanism, reference Haar depth rather than field excitations. It is not LU-03 radiation and no unique energy epsilon is determined. If a claimed native temperature equals kappa/(2pi) only by choosing epsilon=kappa log p/(2pi), that is calibration not discovery. Use actual source-native depth cutoff, retain censored d=0/full-period events, and test weighted actual lag pairing against reference symmetry.

## Claim boundary and next probes

LU-01/02/04/05/06 are exact conditional or source identities as typed above. LU-03 is an exact mathematical QFT completion conditional on its declared state; the actual SUCC virtual-field identification is UNVERIFIED. Distinguish fixed-rank horizon, finite-source separatrix, active-grade causal chart and arithmetic accessibility. No unique physical c, G, hbar, physical mass, black-hole entropy, evaporation or gravity from the source is established. Strong next discriminator: derive the virtual-field spectral/state map from authentic signed source paths, not merely positive capacity or Laplace envelope; compare actual versus APX same-envelope zero-word control at matched clock/precision. A state derived only from shared positive forcing cannot distinguish them. To close BBP normality still need QU-05 actual distant signed cancellation on all integer shells. No merge/release.
