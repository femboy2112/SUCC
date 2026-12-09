# IN-07–09: two exact four-dimensional Einstein realizations of the signed BBP pulse data

This section is an existence and discriminating-control theorem, not an isometry from the old Oily posterior metric or proof of actual physical GR from SUCC. Work in a declared 3+1 patch; choose geometric and field units. The matter action is specified FIRST, and its characteristic data are obtained from the actual signed arithmetic. Then solve the geometric equations. No inverse assignment T=(G+Lambda g)/kappa. Neither the Lorentzian metric dimension nor the pulse interpolation or material kinetic weights have been derived uniquely from the native carrier.

## IN-07. Signed characteristic source and an independently specified tensor (paper proof)

Use b=16, original literal zero seed and four lanes as in #821:
    R_0=0, R_n=b R_(n-1)+g(n),
    A_n=15[4/(8n-7)-2/(8n-4)],
    C_n=15[-1/(8n-3)-1/(8n-2)],
    g(n)=A_n+C_n.
The symbol A_n is a lane-group coefficient, not the three-form A. At each n retain the signed vector r_n=(R_n/b^n,A_n,C_n). Let w be a fixed smooth nonzero real bump supported inside (0,1), integral w=1. Define three real fields on a null coordinate u by
    phi'(u)=sum_(n>=1) r_n w(u-n),
    phi(u)=integral_(-infinity)^u phi'(s) ds.
The sum is locally finite. Each pulse integral recovers exactly its signed r_n and the original recurrence, without future arithmetic terms or imported digits; group definitions are pinned. It is a characteristic-data preparation, not a derivation of the observer's natural geodesic, intrinsic matter field, or exact BBP action from geometry. The 2+2 lane grouping and choice of bump/units are declared design choices. A changed seed s changes the first component by s in every pulse, detected by the signed port. Squared stress alone need not distinguish all such orientation data.

Use the specialization of IN-03 with U=J=0, chi=0, and constant H=I+c L_triangle, c>0. All three field coordinates are dynamical under this action, with kinetic cross-terms between sectors, although on the null characteristic solutions the contracted gradients vanish and the scalar equations simplify. H is positive definite. Its squared norm is the independently defined null flux
    E(u)=phi'(u)^T H phi'(u)
        =sum_i (phi'_i)^2+c sum_(i<j)(phi'_i-phi'_j)^2>=0.
No prescribed stress is inferred from the curvature. The general mediator action in IN-03 has nontrivial interactions/retarded response; in THESE wave examples its potential and mediator are turned off. Do not claim a nontrivial retarded source J or actual three-sector backreaction along this special null family. They are a compatible specialization and a full tensor equation positive control.

## IN-08. Exact nonlinear solution at Lambda=0 with integral response

On coordinates (u,v,x,z) choose the Brinkmann ansatz
    ds^2=-2 du dv+H0(u,x,z) du^2+dx^2+dz^2.
Here H0 is a metric profile, not the field kinetic matrix H. The determinant is -1; g^uu=0 and g^uv=-1. For any functions of u the scalar wave operator is zero (divergence of a vector along v independent of v). Therefore every field equation of this specialization is satisfied and the independent stress is
    T=E(u) du tensor du.
The stress divergence is zero (also by IN-03). Direct contraction yields Ric_uu=-1/2 (partial_x^2+partial_z^2)H0 and all other Ric components zero; scalar curvature zero. These formulas and stress divergence were checked for arbitrary smooth H0(u,x,z) by a separate SymPy symbolic implementation. Classical context: Matthias Blau's Plane Waves and Penrose Limits notes; see also Exact parallel waves in general relativity, https://doi.org/10.1007/s10714-023-03083-x .

Thus the full four-dimensional Einstein equations at Lambda=0 reduce exactly to one transverse Poisson equation:
    -Delta_perp H0=2 kappa E(u).
On a disk of radius L with zero Dirichlet boundary,
    H0=2 kappa G_D E(u)=kappa E(u)(L^2-x^2-z^2)/2,
where G_D=(-Delta_perp)^-1 with the declared boundary. On the unbounded plane the explicit choice
    H0=-kappa E(u)(x^2+z^2)/2
also solves the local equations. The additive term depending only on u changes the null v coordinate; further harmonic transverse functions give free wave geometry. This is an exact nonlinear Einstein solution (not perturbation theory) with an integral response acting on independently given matter and a local curvature operator evaluating it back to kappa T. The elliptic transverse kernel is not a retarded spacetime Green function; the profile is fixed by characteristic data/boundary conditions, no superluminal propagation is asserted. The construction is local or on the declared patch and makes no finite total transverse energy/global Cauchy completeness claim.

The three-form equations are explicit: epsilon_g=du wedge dv wedge dx wedge dz, A=u dv wedge dx wedge dz, B=0. Then dA=epsilon_g,dB=0=-R epsilon_g and a=1/(2kappa),lambda=0. All equations of the selected specialized action are satisfied.

**Four-cycle tidal response.** With u as affine parameter when du/ds=1, the transverse geodesic equation is X''=1/2 grad_perp H0, hence for the isotropic solution X''=-(kappa E/2)X. The curvature tidal matrix R_i u j u=-1/2 partial_i partial_j H0=(kappa E/2)delta_ij, and its trace is Ric_uu=kappa E. This makes the two screen loops and integrated matter flux concrete. The earlier triangle-to-square holonomy reasoning measures these components, assuming its transported edge frame and area are calibrated. It does not supply the value of kappa by itself.

**Gravitational free-data control.** H0+f(u)(x^2-z^2)+2g(u)xz has the same Ricci tensor, stress and scalar but different tidal components if f,g not both zero. Matter determines Ricci in this model; it does not determine Weyl curvature without boundary/initial data. A scalar-only curvature test misses all of this.

## IN-09. Same source, negative Lambda; null stress and boundary ambiguity (paper proof)

On z>0 take the conformally Brinkmann (Siklos-type) patch
    ds^2=(ell^2/z^2)[-2 du dv+H1(u,x,z)du^2+dx^2+dz^2], ell>0.
The scalar fields of u alone still satisfy Box phi=0; g^uu=0 and the only component of their stress is the same coordinate T_uu=E(u). Their total divergence vanishes. The arbitrary-profile symbolic calculation gives
    Ric_mn=-(3/ell^2)g_mn + S(u,x,z) (du)_m(du)_n,
    S=-1/2(H1_xx+H1_zz-2 H1_z/z),  R=-12/ell^2.
The metric therefore satisfies all Einstein equations at Lambda=-3/ell^2 if S=kappa E(u), for example take
    H1=kappa E(u) z^2.
Indeed H1_zz-2H1_z/z=-2 kappa E. This is a second full exact solution with precisely the same signed characteristic fields and independently prescribed kinetic action but different metric curvature scale and integration constants. Its volume primitive is A=u ell^4/z^4 dv wedge dx wedge dz; B=-R A since R is constant. Thus the two three-form equations hold, and lambda=Lambda/kappa, a=1/(2kappa). This is a local z>0 solution; a global AdS problem would need appropriate timelike-boundary conditions.

Both examples have T=0 and nonzero directional stress E; in particular the scalar action density of these massless scalar fields is identically zero since all gradients are proportional to du and g^uu=0. Nevertheless the kinetic metric response is nonzero. Even on the Lambda=0 patch all algebraic complete scalar curvature contractions vanish: the only nonzero lowered curvature components have the form R_i u j u and symmetries; raising u gives a v, and no such lowered curvature has a v. This is a precise null-information-style control: scalar invisibility does not imply zero stress or zero curvature. It is not the SUCC compact-observable vacuum or pi normality. Similarly phi->-phi retains all quadratic stress and metric but changes the signed characteristic data, so recovering only geometry is not FULL YONEDA of the actual source.

The two cosmological sectors show that the BBP waveform does not select Lambda or metric scale. They do not have identical full calibrated geometry: volume and curvature probes distinguish them. The rank defect for T=0 explains why the two-region TRACE calibration cannot fix kappa here, even though nonzero E allows an independent null ratio in either metric. The field equations are satisfied for every positive chosen kappa and corresponding profile, not calibrated by the literal arithmetic alone.

Relation to earlier obstructions: these examples are not stationary circle lifts of the Oily base. #786/#788 exclude precise stationary circle classes, not all four-dimensional geometries. #826's compact-policy NEC obstruction concerns a different auxiliary metric. The new Lorentzian matter here satisfies NEC because E>=0 and T(k,k)=E (k^u)^2. We do not assert that these new examples repair the original Oily exterior or that they implement the AR policy geodesic. To make them native one would need an independently derived characteristic-data coupling, a carrier-to-metric map that preserves calibrated clocks/connection/energy, and a solution with actual observer/talisman reaction. Those are the next gates.
