# TR-05–07. Momentum/reaction ledger, spherical mass and the native accretion obstruction

Use signature (-+++), same curvature convention as IN-01. c_light=1, kappa=8 pi G_N with G_N>0 in chosen units. The mathematical models here have no calibrated astrophysical dimensions.

## TR-05. Local four-momentum must be paid (paper proof)

An isolated free massive body cannot radiate a nonzero photon and remain on the same rest-mass shell. At a local emission event write p_i=p_f+k, k future nonzero null, p_i^2=-m_i^2, p_f^2=-m_f^2. In the emitter's initial rest frame p_i=(m_i,0), k=(epsilon,epsilon n) for unit n. Then
    m_f^2=m_i^2-2m_i epsilon,
    epsilon=(m_i^2-m_f^2)/(2m_i).
Thus m_i=m_f forces epsilon=0; nonzero emission requires internal mass loss, or additional incoming momentum/work from another system. For multiple future radiation momenta the corresponding sum is future causal and cannot be removed from the ledger. A degenerate qubit phase rotation is not itself a mass defect. The excitation E in TR-03 is supplied by the battery; actual rest-frame photon energy must include recoil, and the energy reaching a distant sink must include transport/redshift. Even steering one rail into another direction requires reaction momentum in the device.

There is an exact covariant local vertex criterion at the distributional stress level ON A SMOOTH METRIC. A freely moving particle leg with affine tangent p^m has stress integral p^m p^n delta_g d lambda (for a massive leg choose d lambda=d tau/m). Pairing its divergence with a compact smooth covector and integrating the derivative of p^n f_n yields +p_start delta_start-p_end delta_end. Summing legs at a shared event gives
    div T = (sum_out p - sum_in p) delta_event.
The vertex is conserved iff the complete incoming/outgoing four-momentum is conserved; include apparatus, observer, talisman and all return/radiation channels. Nongeodesic segments add their force-density terms. This does not construct a nonlinear Einstein solution with point-particle distribution products. We use a smooth spherical radiation sector for the continuum result. The finite internal gate action and this junction ledger are separate from a solved emitting worldline/bulk quantum interaction.

## TR-06. Covariant null flux, mass balance and a geometric observation instrument

For a spherical metric G=h_ab dx^a dx^b+r^2 dOmega^2, r>0 areal radius, define the Misner-Sharp mass with the Lambda background subtracted:
    m = r/(2 G_N) [1-(grad_h r)^2-Lambda r^2/3].
This is quasi-local energy in the declared spherical geometry, not a general globally conserved Killing energy. Classical context: Hayward, Gravitational energy in spherical symmetry, https://doi.org/10.1103/PhysRevD.53.1938 (arXiv:gr-qc/9408002). Let T_ab be total material stress on the base and T_2=tr_h T_ab. Warped curvature gives
    G_ab=-2 Hess_ab r/r + h_ab[2 Box_h r/r+((grad r)^2-1)/r^2].
Subtract its base trace times h_ab and use Einstein equations. Differentiating m yields EXACTLY
    partial_a m = 4 pi r^2 (T_a{}^b-delta_a^b T_2) partial_b r.
This is an evaluated tensor-flux integral. Integrating along a base path is path-independent on a solution; a comparison square measures closure of the proposed flux one-form. It is not valid to choose an arbitrary flux and conclude a metric exists just because that one-form is closed. Total stress must include the original carrier response, not only added photons. Without Lambda subtraction, the corresponding geometric mass length mu_geo=r(1-(grad r)^2)/2 obeys d mu_geo=4 pi G_N r^2(T_a{}^b-delta_a^b T_2)partial_b r dx^a+(Lambda r^2/2)dr. At constant areal radius the cosmological term is invisible. Independently calibrated total matter flux and geometry then give G_N from their ratio, when the denominator is nonzero. This is a calibration instrument, not a derivation of G_N.

For explicit radiation use the restricted irrotational null-dust action
    S_rad=-1/2 integral epsilon_G lambda g^mn partial_m V partial_n V.
Variation in lambda gives (grad V)^2=0; variation in V gives div(lambda grad V)=0. On solutions T_rad=lambda dV tensor dV. For lambda>=0 this obeys DEC. This is a single null-stream specialization, not the general dust phase space or electromagnetic one-photon QFT. Classical null-dust action context: Bicak/Kuchar, https://arxiv.org/abs/gr-qc/9704053.

**Vaidya control.** On r>0 choose ingoing metric
    ds^2=-f(v,r)dv^2+2dv dr+r^2 dOmega^2,
    f=1-2G_N m(v)/r,
    V=v, lambda=L(v)/r^2, L>=0 smooth.
Its dust equations hold (sqrt(-g) lambda g^(r v)=L sin theta is independent of r). The full Einstein tensor has just G_vv=2 G_N m'(v)/r^2. Choosing m(v)=m_0+4 pi integral_(v0)^v L(t)dt solves all Einstein and dust equations at Lambda=0, including stress conservation. The independent radiation profile comes first; m responds. For a smooth pulse w of integral one, L=E_cal p_alpha w/(4 pi) gives mass increment E_cal p_alpha in this classical fractional-flux model, where E_cal is energy in the chosen advanced-time mass normalization. The local battery energy and E_cal coincide only if an independently specified transport/energy calibration justifies it. This is a smooth spherical radiation model, NOT an exact single-photon or semiclassical measurement-collapse solution. Vaidya context: https://iopscience.iop.org/article/10.1088/1361-6382/acb9cd section 4.

Future null normals k=-partial_r and ell=partial_v+(f/2)partial_r have expansions -2/r and f/r. A marginal outer sphere has r=2G_N m(v)>0; the marginal tube is spacelike during strictly positive m', null when m'=0. This is a local trapping-horizon statement, not proof of global event-horizon formation or a recipe for producing black holes. The angular sectional curvature is (1-(grad r)^2)/r^2=2 G_N m(v)/r^3. A calibrated area/curvature measurement recovers the mass length mu=G_N m(v); it cannot identify which internal phase or matter species deposited the same energy.

**Observer inverse theorem.** For a radial unit timelike trajectory U, use its proper time tau and w=dv/dtau>0 in the calibrated advanced coordinate. The norm equation is f w^2-2w dr/dtau=1. The two relevant Christoffels are Gamma^r_vv=(f f_r-f_v)/2, Gamma^r_vr=-f_r/2, Gamma^r_rr=0. For a radial geodesic,
    d^2r/dtau^2= -G_N m/r^2-G_N m' w^2/r.
For a forced path add the measured acceleration projection a^r=a^m partial_m r. Thus define B=-r^2(d^2r/dtau^2-a^r). It satisfies
    B=mu+r mu' w^2.
One calibrated trajectory with known r,w,a^r determines mu(v) from a first-order linear ODE given ONE initial mass datum; no unique determination without it. Two distinct radial velocities at the same event (two observers or two independently prepared calibrated tests) with w_1^2 != w_2^2 give
    mu'=(B_2-B_1)/(r(w_2^2-w_1^2)),
    mu=B_1-r mu' w_1^2.
The geometric mass and accretion rate are then identifiable without assuming G_N. Equal velocities are rank-deficient. Unknown recoil/force is confounded with gravity. This is a local comparison instrument for the author's idea of reconstructing hidden energy from one's geodesic/history, not inference of a global event horizon or a source's internal phase from mass alone.

## TR-07. Exact obstruction to simply adding a mass function on the native SUCC exterior

Keep #829 CJ-02 or #830 IX-04's full Einstein-scalar-magnetic exterior with fixed matter coefficients. Locally reparametrize the scalar via d psi/d phi=sqrt(K(phi))>0, so its kinetic term is canonical; U(psi) is the existing potential, Z(psi)>0 the existing magnetic coupling, e_mag=Z q_m^2/(2r^4). In the original ingoing affine chart,
    ds^2=-F0(x)dv^2+2dv dx+r(x)^2 dOmega^2,
with r>0, r'>0 and psi=psi(x), F0 the original fixed-grade Oily lapse. The parent radial equation is
    kappa psi'^2=-2r''/r.
Consider adding any smooth ingoing null dust V=v, lambda=L(v)/r^2, L>=0, while FREEZING r(x), psi(x), U,Z and magnetic flux, and changing ONLY F(v,x)=F0(x)+delta F. This is not a general time-dependent solution ansatz.

Direct warped Einstein components for any F(v,x) and static r are
    G_xx=-2r''/r,
    G_vx=2F r''/r+F_x r'/r+(F r'^2-1)/r^2,
    G_vv+F G_vx=-F_v r'/r.
Matter T_vx=-(F psi'^2/2+U+e_mag), unchanged dust adds only T_vv. Subtract the parent vx equation and use the parent xx identity. The exact resulting constraint is
    partial_x(r r' delta F)=0,
so delta F=C(v)/(r r'). The vv+F vx equation then fixes
    L(v)=-C'(v)/kappa.
The canonical scalar equation changes by
    delta(Box psi-U_psi-e_mag,psi)
     = (1/r^2) partial_x(r^2 delta F psi')
     = C(v)/r^2 partial_x(r psi'/r').
Hence a nontrivial C(v) requires r psi'/r' constant on the patch. This condition is also sufficient for the restricted ansatz (given the original solution and L=-C'/kappa>=0): the three base Einstein components and scalar equation hold; magnetic Maxwell and dust conservation hold (their Hodge/current expressions are base forms); the only possible remaining Einstein residual is angular and its divergence in x is proportional to r'/r times that angular residual. Since r'!=0 and Bianchi plus matter conservation holds, the angular residual vanishes. Thus this is an exact characterization of when a pure-lapse accretion deformation is available in this class. It includes the linear-radius scalar-constant Vaidya control. For nonzero psi' the condition is equivalent, using the xx equation, to constancy of -r r''/r'^2.

**Failure on CJ-02.** For the explicit native r^2=beta y and D=y^2-c (c=rank(rank-1)>0), the ratio is
    -r r''/r'^2=(y^2+c)/D,
whose derivative in y is -4cy/D^2, strictly nonzero on the exterior. Thus no nonzero C, and no nonzero ingoing flux, is possible with the specified frozen fields. This is a statement about the exact classical native exterior, not a claim that all accretion is impossible.

**Failure on IX-03/04's source-fixed Fisher warp (paper proof).** There q(x)=-r''/r=(kappa xi_j/2) A_j(y)y'^2>0, with y'=y/sqrt(y^2-c) and A_j(y)=(log Z_j)''. For finite integer j the original pole expansion makes Z_j rational, so q as a function of y is rational. Positivity and concavity of the globally positive radius imply r'>0: a zero derivative would become negative by strict concavity and force a zero radius later. If the required ratio -r r''/r'^2 were a constant d>0 on any open interval, u=r'/r would obey u'=-(1+d)u^2; hence q(x)=d/[(1+d)^2(x+x0)^2] there. Differentiating as a function of y gives
    x(y)+x0 = -2 q(y) x_y(y)/q_y(y),  x_y=sqrt(y^2-c)/y.
The right side is meromorphic on the connected algebraic double cover w^2=y^2-c, and its derivative must equal x_y on that interval and hence as a meromorphic identity. At either point over y=0, y is a local coordinate and x_y=w/y has a nonzero residue w(0)=+/- i sqrt(c). A derivative of a meromorphic function has zero residue, contradiction. The argument uses only analytic continuation of rational/algebraic expressions, not extension of a physical metric through y=0. q_y cannot vanish identically on the interval for the displayed nonconstant inverse-square law. Therefore even this more source-independent radius cannot satisfy the frozen condition on an open interval. The exact native scalar and/or radius MUST react to radiation; changing only a mass/lapse parameter is not a valid completion.

TR-05 and TR-06: local paper proofs with explicit classical model. TR-07: PROVED LOCAL iff characterization under the frozen ansatz, and REFUTED nontrivial frozen accretion on both native families. General dynamical accretion survives; the constructive repair is TR-08/09. All matter normalization, emission-to-bulk junction, full global spacetime, and local quantum field implementation remain separate gates.
