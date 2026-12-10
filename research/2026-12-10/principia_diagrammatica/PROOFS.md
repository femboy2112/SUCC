# Formal semantics and proofs (DG-01–07)

## DG-01. Finite diagram semantics

A marked diagram consists of ordered boundary ports, typed wires with finite bases, and a tensor at each vertex over a specified commutative scalar ring R. Each internal wire joins exactly two matching ports; a boundary wire occurs once. Copy requires an explicit tensor. For fixed boundary labels b define

    [[D]](b) = sum_internal_labels product_vertices T_v(incident_labels).

Finite distributivity proves that gluing is contraction (matrix composition in the one-input/output case); disjoint union is tensor product; alternatives are sums; wire renaming and finite sum reordering preserve evaluation. Replacing a subdiagram by an equal boundary tensor preserves every compatible surrounding contraction. Dagger in the complex Hilbert version reverses variance and conjugates. Trace connects matching output/input with ordinary identity pairing. State preparation, coevaluation, stochastic kernel, effect and field propagator have different types.

This gives a sound, not necessarily complete, rewrite calculus. Mark source family, exact seed, clock, conductor, ordered source labels, observation algebra, character/sign, normalization, reader and approximation budget. Scalar equality does NOT certify these marks. Source-preserving rewrites additionally require a map on marks and preservation of declared readouts. The executable v0.1 checks dimensions, sorts, multiplicities and integer tensor contraction. Rational coefficients and character exponents are separately checked exactly; full variance, complex and provenance typing are proposed, not implemented. Duplicate amplitude graphs add their amplitudes if summed; they are not automatically distinct physical paths.

## DG-02. Arithmetic Feynman rules

Use the literal unscaled original forcing:

    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)
    U_0=0, U_n=16 U_(n-1)+r(n).

For horizon N choose K divisible by all denominators of r(1),...,r(N), j_n=K r(n), e_K(a)=exp(2 pi i a/K). In Z/KZ,

    <y|V_n|x> = delta_K(y-16x-j_n).

Each column has one 1; this is a permutation iff gcd(16,K)=1. A residue describes the fractional state; unwrapped seed authentication requires the original source identity. The first terms r(1)=47/15, r(2)=106/819 have common conductor 4095.

With Z_l|y>=e_K(l y)|y>, initial ket |s>, unnormalized summation bra <1|=sum_y<y|,

    A_s(l)=<1| Z_lN V_N ... Z_l1 V_1 |s>
          = K^(-N) sum_(y_1,...,y_N,k_1,...,k_N)
             e_K(sum_n [k_n(y_n-16y_(n-1)-j_n)+l_n y_n]).

Here y_0=s. Fourier orthogonality gives the equality. Sum k first: exactly one selected path, not a statistical sample. Sum y first: k_n=-P_n, with P_n=l_n+16 P_(n+1), P_(N+1)=0. Hence

    A_s=e_K(16 s P_1 + sum_n j_n P_n).

Exact exponent equality mod K suffices for equality of these single characters. Averaging s changes the diagram. Setting s=0 is source data, not normalization.

### Growing native conductor (inherited CA-05/06)

Let D_n=lcm(den r(1),...,den r(n)), D_0=1. The combined even-denominator terms equal -(3n-1)/[(2n-1)(4n-1)], so reduced denominators are odd. Set m_n=D_n/D_(n-1), c_n=D_n r(n). The rectangular isometry is

    V_n |x> = |16 m_n x+c_n mod D_n>,  x in Z/D_(n-1).

Injectivity follows from oddness. Fourier basis |k>_D=D^(-1/2) sum_x e_D(kx)|x> gives

    <k_n|V_n|k_(n-1)> =
      m_n^(-1/2) e_Dn(-k_n c_n) 1_[k_(n-1)=16 k_n mod D_(n-1)].

Proof: sum old x by orthogonality. The normalization telescopes to D_N^(-1/2) for terminal momentum of |0>. Retain all m_n new lifts and their phases. Terminal k fixes a unique backward charge history. The exact path integral uses D_n^(-1) for each defect sum and variable domains. External phase insertions propagate P_n=l_n+16P_(n+1) mod D_n and give phase sum_n c_n P_n/D_n plus initial boundary 16sP_1/D_0 in turns, by telescoping. No autonomous unitary on a fixed finite register is asserted.

### Real-time oscillatory kernel (inherited #444), coherent loop (#445)

On L2(R,dx) W_n psi(y)=16^(-1/2) psi((y-r(n))/16) is unitary by change of variable. Its generator is the Weyl-ordered affine dilation -i hbar_* log(16)[(x+r(n)/15) d/dx+1/2] on a test core; hbar_* is chosen. Ordered P_N=W_N...W_1 has kernel

    16^(N/2) delta(y-16^N x-U_N)
    = 16^(N/2)/(2 pi hbar_*)^N
      integral exp(i sum_j p_j(x_j-16 x_(j-1)-r(j))/hbar_*)
      d^(N-1)x d^N p.

Equality as tempered distributions, endpoints fixed. It is not an absolutely integrable infinite path measure. The unregulated position history is deterministic. Prior Fresnel regularization is a distinct split unitary model with finite-horizon limit and bandwidth restrictions; never infer normality from smoothing.

Let M_h multiply by exp(2pi i h x). Direct substitution gives

    P_N^* M_h P_N M_(-h16^N)=e(hU_N) I.

Replacing P_N by P_N T_s adds h16^N s in turns. On any normalized state, controlled loop plus reference reads the phase; without reference global phase alone is not observed. Clock superposition with controlled loops reads |N^(-1) sum e(hU_n)|^2. No random seed, hardware claim or speedup. The probe evaluates the finite odd conductor analogue for every input of K=4095.

### Computational graphs

For differentiable maps F_n with Jacobians J_n on the actual forward history, local readout covectors ell_n propagate by P_n=ell_n+J_(n+1)^T P_(n+1). Chain rule proves this, and matrix multiplication expands it as weighted tangent paths. In scalar affine BBP J_n=16, yielding the charge recurrence. Fourier character transport is exact for the affine group; it does not replace general nonlinear derivatives. A backward covector is not reverse physical time.

## DG-03. Gamma cups and cap firewall

On the finite N-address Hilbert space (positive integers, NOT BBP's initial address), G=diag(n!), Z=tr(G^-2), C=sum_n (1/n!)|n,n>, Omega=C/sqrt(Z). Put M_G(A)=G^-1 A^T G. Comparing coefficient matrices gives

    (A tensor I) Omega=(I tensor M_G(A)) Omega.

M_G(AB)=M_G(B)M_G(A); M_G^2(A)=A since G is real symmetric. For S|n>=|n+1>, V_p|n>=|pn>, compressed at the marked aperture, opposite maps have weights n+1 and (pn)!/n! on corresponding reversed addresses.

**New graphical typing constraint:** C corresponds to G^-1; its algebraic inverse cap has coefficients G. Both snake contractions give identity. For normalized Omega the inverse cap has matrix sqrt(Z) G. Its Hilbert-adjoint bra instead has G^-1/sqrt(Z), giving the density G^-2/Z, not identity. Thus arbitrary compact-dagger isotopy with the same weighted cup is invalid. The physical cap measures overlap, not the algebraic inverse. A mirror is linear and product-reversing, unlike the conjugate-linear dagger. For N>1 a matrix unit with unequal factorial weights rejects replacement by ordinary transpose or dagger. Infinite G is unbounded; extend only on verified domains with paid normalization. #842 covers specified injections, not every bounded operator.

## DG-04. Spectral chart and projection excursions

#841 gives unitary Bohr map B|n>=chi_n(z)=product_p z_p^(v_p(n)) onto the analytic subspace of L2(product torus), by unique factorization and orthogonality. B V_p B^-1=M_(z_p); additive S becomes B S B^-1, not a coordinate shift. Retain residual cores, clock, phases and observables. Inserting B^-1 B on each paired edge leaves a fully transported diagram invariant. Spectral marginals are not the whole state.

For orthogonal projection P and Q=I-P,

    P B A P - P B P A P = P B Q A P.

Proof: split intermediate I=P+Q. Countermodel: P projects onto |0>, A=B=X exchanges |0>,|1>; full result P, projected composition zero. The hidden excursion is the missing contraction, not evidence of universal physical information conservation.

For finite H and z with indicated inverses, solving the Q component gives

    P(z-H)^-1 P = [z-H_PP - H_PQ(z-H_QQ)^-1 H_QP]^-1 on P H.

A Neumann walk expansion requires its own convergence bound. Static response, resolvent, partial trace and conditionalization have different readers; no superluminal transport follows from effective edges.

## DG-05. Activation fan Gaussian reader

Actual #842 fan at m>=2: predecessor m-1 plus m/d for every divisor d>1 of m; keep labels even if addresses coincide. Let c_i count channels to old address i, k=sum c_i>0, w=(m!)^-2. For old values f_i and hidden x,

    E=w sum_i c_i(x-f_i)^2
     = wk(x-mu)^2+(w/k)sum_(i<j)c_i c_j(f_i-f_j)^2,
    mu=sum_i c_i f_i/k.

Minimization gives Schur increment w[diag(c)-cc^T/k]. The Euclidean reader exp(-E/2) instead gives the exact integral

    integral exp(-E/2) dx =
       sqrt(2 pi/(wk)) exp[-(w/(2k))sum_(i<j)c_i c_j(f_i-f_j)^2].

For m=6 fan 5,3,2,1, all six pair conductances equal 1/2073600. Parallel channels at m=2 give no effective edge. General quadratic L with L_HH positive definite yields L_AA-L_AH L_HH^-1 L_HA and prefactor (2 pi)^(dim H/2)(det L_HH)^(-1/2). Singular hidden blocks need gauge fixing or explicit measure. This is static, not the retarded mediator of DG-06. Factorial-concentrated mass is not a native spacetime continuum.

## DG-06. Genuine Feynman diagrams from inherited local action

IC-01 supplies classical potential

    V=Z^* Omega_lambda^2 Z + eta chi Z^* O Z
      + eta^2 chi^2 |Z|^2/(2m^2), m>0, O=O^*, ||O||<=1.

Source history is in Omega_lambda and terminal port O; the model was chosen, not derived from intrinsic geometry. Take a declared finite Euclidean regulator on fixed background, positive definite real symmetric free scalar operator K; absorb positive site volume factors into fields/couplings. Hold history multiplet Z_i fixed externally, J_i=Z_i^* O Z_i real, D=diag(|Z_i|^2)>=0. No generic dynamical metric Wick rotation claimed. In model units hbar=1,

    S(chi,Z)=S_Z+chi^T K chi/2+eta chi^T J+eta^2 chi^T D chi/(2m^2).
    Delta=K^-1, K_eta=K+eta^2 D/m^2.

K_eta>0 for real eta. Normalize chi integral by free value. Completing the square gives

    S_eff-S_Z=(1/2)log(det K_eta/det K)
                    -(eta^2/2)J^T K_eta^-1 J.                 (DG-EFF)

The determinant is the fluctuation contribution, not classical tree elimination. Put t=eta^2, A=Delta^(1/2)D Delta^(1/2)/m^2. For |t| ||A||<1 (entire if A=0),

    [eta^(2k)] (S_eff-S_Z)
     = (-1)^(k+1)/(2k m^(2k)) tr[(Delta D)^k]
       +(-1)^k/(2 m^(2k-2)) J^T Delta(D Delta)^(k-1)J.          (DG-WICK)

Proof: log det(I+tA)=tr log(I+tA); use spectral theorem and convergent log/Neumann expansions. Cyclic trace and congruence yield formula. DG-EFF remains valid for every real eta.

### Wick graph proof and multiplicities

Under normalized free Gaussian, labeled one-leg J vertex has weight -eta J_i; labeled two-leg D vertex has weight -eta^2 D_i/(2m^2). Sum sites; pair half-edges with Delta_ij; divide by a! b! for a J and b D insertions. These are actual Wick rules from exp(-S_int) and Gaussian moments. Each pairing decomposes uniquely into labeled connected components; summing set partitions exponentiates the connected series. Effective action is minus log. Retain loops and multiple edges.

Every connected graph with only valences 1,2 is a path (a=2,b=k-1) or a cycle (a=0,b=k), total 2k half-edges. Include one-vertex tadpole and two-vertex double edge. No connected graph has four or more J leaves.

Path count: fix first labeled J, order k-1 D vertices, choose which of each D's two legs faces first endpoint: 2^(k-1)(k-1)! pairings. Cycle count: fix distinguished vertex, order others cyclically, choose orientations, divide reversal by two: same 2^(k-1)(k-1)! (k=1 directly one, k=2 directly two). The path tensor is J^T Delta(D Delta)^(k-1)J; cycle tr[(Delta D)^k]. Multiply counts by exponential coefficients and negate for effective action:

    path: -(-1)^(k+1) 2^(k-1)(k-1)!/[2! (k-1)! 2^(k-1)m^(2k-2)]
    cycle: -(-1)^k 2^(k-1)(k-1)!/[k! 2^k m^(2k)].

These are precisely DG-WICK for all k>=1. At eta^2 exchange -J^T Delta J/2 and tadpole tr(Delta D)/(2m^2). At eta^4 +J^T Delta D Delta J/(2m^2) and -tr(Delta D Delta D)/(4m^4). At eta^6 -J^T Delta D Delta D Delta J/(2m^4) and +tr((Delta D)^3)/(6m^6). Removing stabilizer D deletes cycles and longer chains, changing model. Dropping determinant gives tree-only action. Zero J,D gives no correction. Negative definite K is invalid.

This is bona fide regulated Wick/Feynman diagrammatics. It is not a QED rule, photon, quantum graviton or quantum stress calculation. Z held fixed; its fluctuations or metric fluctuations add propagators/vertices. Causal in-in/retarded kernel is not generally Euclidean or time-ordered covariance. Lorentzian diagrams need state, contour, boundary, causal clock, gauge, regulator; do not analytically continue by notation alone. Next test: causal response of IC-01 to compact support, checking vanishing outside future cone, compared to separately defined time-ordered amplitude. Full EHHS needs native carrier-to-material interaction, stress conservation/constraints, renormalized quantum stress.

## DG-07. Selected normality diagram

For shell B of N clocks define |psi_h>=N^-1/2 sum_(n in B)e(hU_n)|n>, |+>=N^-1/2 sum|n>. Then

    W_(B,h)=<+|psi_h>,
    |W_(B,h)|^2=N^-2 sum_(n,m in B)e(h(U_n-U_m)).

Doubled contraction with conjugate phase, not independent histories. The phase loop realizes this finite readout using a prepared clock. Since U_n+T_n=16^n pi/16, T_n->0, Cesaro phase error vanishes for fixed h. Weyl criterion gives base-16 normality iff all fixed nonzero h have vanishing initial segment means, equivalently means on all integer shells [B,2B) by bounded-endpoint decomposition. Finite identity proved, asymptotic selected cancellation OPEN.

Same-forcing nonnormal completed seed s=1/5-pi/16 produces coherent limit e(h/5), since 16=1 mod 5. It obeys the propagation laws, Gamma address geometry and generic rewrites. It rejects normality inferred from those rules alone. Seed averaging, omitted complementary winding, intensity-only tomography and fixed-width smoothing erase decisive information. Retain actual CRT/primary/complement coupling, zero seed and errors. #807 reference Gaussianity and #841 off-diagonal conductor estimates are not selected cancellation. No RH, Collatz or quantum gravity proof.
