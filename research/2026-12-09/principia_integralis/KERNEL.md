# IN-04–06: causal coupling kernels, four-corner polarization, and conservation

Keep the action and conventions in ACTION.md. On a globally hyperbolic domain (or a region with well-posed explicitly specified boundary conditions), the formally self-adjoint normally hyperbolic scalar P=Z(m^2-Box_g) has advanced and retarded Green inverses. Standard input: Christian Baer, Green-hyperbolic operators on globally hyperbolic spacetimes, https://arxiv.org/abs/1310.0738 . Below + denotes RETARDED support and - ADVANCED support, independent of other authors' sign notations.

## IN-04. The causal response and the adjoint rail (paper proof)

Use the density-valued operator Ptilde=epsilon_g P, pairing a compact source density j and scalar chi as integral j chi. Retain the density j when varying the metric, so changes in the volume do not silently alter the source. Write G_+,G_- for inverses with the stated supports, chi_B^+=G_+ j_B, chi_A^-=G_- j_A. Formal symmetry and integration by parts on the causal overlap prove

    <j_A,G_+ j_B>=<G_- j_A,j_B>.

For compactly supported smooth metric deformations preserving the well-posed domain and past data, differentiate Ptilde G_+ = I, use retarded uniqueness, to obtain

    delta G_+ = -G_+ (delta Ptilde) G_+.

Consequently the exact directional response of the ordered two-source interaction is

    delta <j_A,G_+ j_B> = -<chi_A^-, (delta Ptilde) chi_B^+>.

For independent fixed densities (no delta j), write the weak bilinear form
    <u,Ptilde v>=Z integral epsilon_g (grad u . grad v + m^2 uv).
Its metric derivative gives

    delta <j_A,G_+ j_B> =
       -Z integral epsilon_g [
          partial_(m chi_A^- partial_n) chi_B^+
          -1/2 g_mn (grad chi_A^- . grad chi_B^+ + m^2 chi_A^- chi_B^+)
       ] delta g^mn.

If j_A/B=epsilon_g J_A/B(phi), the additional source variations must be included; this is a fixed-density directional instrument, NOT alone the full conserved matter tensor. The advanced factor is the adjoint of response differentiation, not a backwards physical signal or use of future data to evolve chi_B^+. The full local Hilbert tensor is IN-03. On a static self-adjoint Green problem the advanced/retarded distinction is absent, giving the cross-stress polarization of the earlier inverse-Hamiltonian model.

Let Q(j)=1/2 <j,G_+j>. The four-corner mixed increment at sources A,B is
    Q(j_A+j_B)-Q(j_A)-Q(j_B)+Q(0)
    = 1/2 (<j_A,G_+j_B>+<j_B,G_+j_A>).
It retains the reciprocal symmetrized interaction, not the orientation of the directed retarded response. The ordered bilinear response retains orientation by labeling source and detector separately. Differentiating Q with respect to j yields (G_++G_-)/2 j, so in general Q is not a causal reduced action for the source. More generally a twice differentiable single-copy real scalar functional on a linear source space has symmetric Hessian; a strictly retarded response with nonzero ordered off-diagonal kernel cannot be that Hessian. Exact finite comparison: P=I-16S, where S is the one-step lower shift, G_+=sum_(r=0)^(N-1)16^r S^r. G_+[1,0]=16, G_+[0,1]=0, and sym G has both 8. This is the genuine finite BBP recurrence response matrix with zero initial data; its transpose is the discrete adjoint. The full affine map retains b^n times any changed initial seed. It is not the continuum wave operator. The probe checks the exact inverse derivative with respect to b and mixed source response using the literal forcing vectors.

**Repair without pretending the adjoint is a physical trajectory.** The full local dynamical action retains chi and all sources and uses causal Cauchy data. Eliminating chi in its equations gives the retarded interaction plus its homogeneous initial field. This is sufficient for Einstein-matter evolution on globally hyperbolic well-posed patches; it does not require a single-copy retarded functional. If a reduced variational description is desired, use independent plus/minus histories with common initial data and matching final variations, e.g. Galley's doubled/in-in construction https://doi.org/10.1103/PhysRevLett.110.174301 . At fixed metric and linear mediator, change to chi_c=(chi_++chi_-)/2, chi_delta=chi_+-chi_-, similarly j_c,j_delta. The bilinear bulk difference is
    -<chi_delta,Ptilde chi_c>+<j_c,chi_delta>+<j_delta,chi_c>.
With zero initial response, final adjoint conditions and the appropriate boundary terms, variation in chi_delta gives Ptilde chi_c=j_c (retarded), variation in chi_c gives Ptilde chi_delta=j_delta (advanced); evaluation yields <j_delta,G_+j_c>. Its derivative with respect to j_delta at j_delta=0 gives the retarded answer. Nonzero homogeneous data add their explicit response; do not silently discard them. This is a fixed-metric linear elimination and boundary prescription, not a proof of the complete nonlinear doubled gravitational action. The original local action is the closed bulk model.

## IN-05. A causal conserved-tensor projection, and a hard limitation (paper proof)

Suppose an arbitrary proposed metric-dependent linear coupling kernel maps a symmetric stress T to S0=K_g T, where S0 is smooth symmetric and j_n=nabla^m S0_mn has compact (or suitable past-compact) support. A necessary condition for ordinary Einstein coupling is divergence-free evaluated stress, not merely divergence-free input. There is a concrete retarded correction on globally hyperbolic domains. Set

    (L V)_mn=nabla_m V_n+nabla_n V_m-g_mn nabla^a V_a,
    P1 V_n=Box V_n+Ric_n{}^m V_m.

The commutator of covariant derivatives gives div L=P1. It is a normally hyperbolic one-form operator. With V=G1_+ j and vanishing past data, define

    C_g S0 = S0 - L G1_+ div S0.

Then div(C_g S0)=0. It is linear for fixed g, causal, and acts as identity on already conserved tensors (zero source yields zero correction), so it is a projection on a declared space where these operations and support extensions are defined. Any two conserved completions differ by a divergence-free tensor. In particular this is a way to construct a formally integrable retarded response, not a proof that the chosen response arises from a covariant matter action, is stable, or satisfies energy conditions.

Exact hostile NEC control in Minkowski: take a smooth compactly supported scalar u with Hessian_tt=2 and all other Hessian entries zero at a point (a local quadratic times a bump equal to one near that point). Let S0=f eta, f=Box u. It saturates every null energy contraction. The divergence is df; P1=d'Alembertian commutes with d, and V=du is the retarded solution by compact support and uniqueness. Thus
    C S0 = 2 f eta - 2 Hess u.
For null k=(1,1,0,0), C S0(k,k)=-4 at the point. Hence conservation by a causal correction alone can introduce negative null energy even starting with NEC-saturating input. No universal positive-energy matter derivation follows. This counterexample is independent of BBP. It motivates keeping the local mediator and independently conserved total stress, rather than imposing an arbitrary response projector as physical matter.

More generally if Ric^TF=S^TF, set j=div S. Bianchi implies d(R+tr S)=4j. Four-cycle comparison of paths requires dj=0 and all global periods vanish if constructing the scalar integral from j alone. With j exact, subtract the resulting scalar metric term to make a conserved effective source; j=0 gives a constant Lambda. These are necessary compatibility conditions and conditional algebraic closure, not existence/uniqueness for an unknown nonlinear metric. If a kernel agrees with ordinary Einstein coupling for every allowed conserved source modulo a constant multiple of the metric, its trace-free action on those sources is exactly kappa times their trace-free part; a genuinely different nonlocal response changes the field equations. A varying scalar kappa with conserved T and constant Lambda would require T_mn nabla^m kappa=0; if T is nondegenerate this forces constant kappa. The three-form equation da=0 supplies this consistently.

## IN-06. Where the integral operator really belongs (paper proof, linearized and null closure)

In Minkowski background let h be a small metric perturbation and hbar=h-eta tr(h)/2. Linearized Einstein in harmonic gauge partial^m hbar_mn=0 is G^(1)_mn=-Box hbar_mn/2. For smooth compactly supported conserved T on the background, prescribe no incoming homogeneous perturbation and set

    hbar_mn = -2 kappa G_Box,+ T_mn.

Commutation of flat derivatives with the translation-invariant retarded Green function gives partial^m hbar_mn=0; applying Box gives G^(1)=kappa T exactly at first order. A homogeneous wave adds free gravitational data. This is an actual retarded spacetime integral operator transporting stress into the metric response, whose evaluation under the local differential curvature returns the calibrated stress. It is not a nonlinear formula on arbitrary curved backgrounds, nor is kappa alone the inverse. Nonlinear exact examples below exhibit a different integral, the transverse Poisson solve at fixed characteristic time. Both show precisely how an integration kernel can implement the response without replacing the local Einstein equation.

For trace-free reconstruction independently of the Einstein–Hilbert action variation, use the inherited OGS-05 nine-null theorem (#623 follow-up, research/2026-11-14/operational_gr_source_action/RESEARCH.md). In a calibrated Lorentz-orthonormal tetrad choose six k_i^+=(1,e_i),k_i^-=(1,-e_i), and three k_ij=(1,3 e_i/5+4 e_j/5), i<j. A symmetric residual S with S(k,k)=0 in these directions satisfies S_0i=0, S_ii=-S_00 and S_ij=0, hence S=f g. Apply to Ric-kappa T with the same constant kappa for every direction throughout a connected region, then conservation and Bianchi give f=R/2-Lambda with constant Lambda. This derives the full local field equation from an independently established null relation, not from the number of cycles. A concrete known route is Jacobson's local equilibrium horizon flux/area/entropy relation https://doi.org/10.1103/PhysRevLett.75.1260 ; its assumptions (area entropy density, calibrated heat and temperature, local equilibrium) are not supplied by the native arithmetic. This packet supplies a local action and exact solutions, not an independent general proof that the arithmetic must satisfy the null relation.

## Status

IN-04 directional response and no-go, IN-05 causal projection and NEC hostile witness, IN-06 conditional first-order and null closure: DISCLOSED within their stated domains. Deriving a unique native physical kernel, its calibration and global nonlinear initial data is OPEN.
