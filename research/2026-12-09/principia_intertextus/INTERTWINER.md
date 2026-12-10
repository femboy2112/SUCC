# IX-05–06. A source-preserving stroboscopic quantum bridge on the native exterior

## IX-05. A genuine incoming channel of the geometric Hamiltonian

Use either CJ-02's explicit exterior or IX-03/04's new source-fixed-kinetic exterior. Both retain the same F(x) and a smooth positive rho(x) at the nonextremal horizon. Add a real or complex test Klein–Gordon field with mass mu>=0, zero background value, so its quadratic stress has zero first variation there; at finite amplitude this is a probe approximation, not a self-consistent semiclassical or quantized gravitational field. Let s be tortoise coordinate, ds/dx=1/F. It ranges over R, with s=(1/(4h)) log x+O(1) near the horizon. Separate the scalar as chi=rho^-1 psi(t,s) Y_lm. The radial operator on L2(R,ds) is
    A_l=-d_s^2+W_l(s),
    W_l=F[mu^2+l(l+1)/rho^2]+rho_ss/rho.
This is the inherited CJ-06 Hamiltonian construction (classical KG positive spatial operator, Ishibashi–Wald https://arxiv.org/abs/gr-qc/0305012). For the new warp, put w=rho_s/rho. The kinetic operator is (-d_s-w)(d_s-w). The form is nonnegative, and W_l is bounded below: rho_ss/rho=F F' u-F^2 q, with F^2 q bounded by IX-03. The smooth potential is O(exp(4h s)) as s->-infty, since x=O(exp(4h s)), rho stays positive with smooth derivatives and F=O(x). For the old explicit warp these properties also hold by CJ-06. The cutoff essential-self-adjointness argument of CJ-06 applies with A_l+C+1 if W_l>=-C; on the distributional kernel the cutoff integration has positive (W_l+C+1), proving dense range and unique self-adjoint closure. Nonnegativity of the form survives closure; ker A_l=0 since zero form energy implies (d_s-w)psi=0 hence psi=C rho, not L2 at the horizon. Use H_l=hbar sqrt(A_l). Time t and hbar are calibrated/model quantities, not derived from the arithmetic. The formula for H_l is positive-frequency KG evolution in the spectral-amplitude normalization (see CJ-06).

**Incoming isometry theorem (paper proof).** Let K=L2((0,infty),dp), a positive-momentum free channel, A0 multiplication by p^2. Let J:K->L2(R,ds) be inverse Fourier transform (zero extension to negative p), followed by a smooth spatial cutoff chi(s), 0<=chi<=1, chi=1 on s<=-1, chi=0 on s>=0. Then
    Omega_- = strong-lim_(t->-infty) exp(i t A_l) J exp(-i t A0)
exists and is an isometry, with
    exp(-i tau A_l) Omega_- = Omega_- exp(-i tau A0)
for every real tau. In particular its range is reducing, and the spectral calculus implies
    exp(-i tau H_l/hbar) Omega_- = Omega_- exp(-i tau p).
This establishes a positive absolutely continuous channel, not just essential-spectrum membership. We give the proof so no unsupported inference from Weyl packets to spectral type is used. This is a Cook-method application to the native exterior, not a claim of new general scattering theory.

For f in C_c^infty((0,infty)), supported in [a,b] with 0<a<b, put v_t(s)=Fourier^-1(exp(-it p^2)f(p)). For t<0, stationary phase lies near s=2tp<0. On s>=-a|t|, the phase derivative s-2tp>=a|t|, and is comparable below to |t|+|s| there for |t| large. Repeated integration by parts in p, using compact support, gives bounds for v_t and d_s v_t by C_N(1+|t|+|s|)^-N on that region; derivatives of the phase denominator introduce powers of |t| bounded against the same denominators. In particular their L2 norms there are O(|t|^(1/2-N)). On s<=-a|t| the cutoff potential W_l chi is exponentially small. On the remaining region W_l chi is bounded, and the derivative terms chi',chi'' are compactly supported. Therefore
    ||(A_l J-J A0) exp(-it A0)f||
      = ||W_l chi v_t-2 chi' d_s v_t-chi'' v_t||
is integrable on (-infty,-1]. The differentiations are on the operator domain: chi v_t is smooth rapidly decaying, with bounded potential on its support, and compact cutoffs approximate in graph norm. Cook integration proves strong convergence on the dense test domain. Also ||J exp(-itA0)f||->||f||, by the same nonstationary bound on the omitted half-line. Uniform contractivity extends the limit isometrically to K. Time-translation of the defining limit proves the unitary-group intertwining for all tau; spectral measures and then positive square-root functional calculus follow. No complete scattering or global black-hole state is asserted.

## IX-06. Exact stroboscopic embedding of all signed BBP histories

Inherit the full additive rational solenoid S=(R x Zhat)/diag Z, native additive source lift iota, b=16, R_n=b R_(n-1)+g(n), R_0=0. In the Hilbert space H_S=L2(S,Haar), characters chi_q, q in Q, are an orthonormal basis. From CJ-07 use translation T_a psi(X)=psi(X-a), U_b psi(X)=psi(X/b), and native exact step
    U_n=T_(iota(g(n))) U_b
       =T_(iota(R_n)) U_b T_(-iota(R_(n-1))).
The nonconstant labels partition into disjoint infinite orbits {q_j b^k:k in Z}; choose one representative q_j with 1<=|q_j|<b and enumerate all these countably many signed rational representatives, j=0,1,... . This enumeration is a choice, not a native gravitational law.

Fix a positive clock duration Delta. In K introduce disjoint bands
    I_j=[2pi j/Delta,2pi(j+1)/Delta),
    e_jk(p)=sqrt(Delta/(2pi)) 1_(I_j)(p) exp(i k Delta p).
Their union is an orthonormal basis of K by Fourier series on each band. Multiplication by exp(-i Delta p) sends e_jk to e_j,k-1, just as U_b sends chi_(q_j b^k) to chi_(q_j b^(k-1)). Define the isometric encoding I by chi_(q_j b^k)->Omega_- e_jk. The constant character is not identified with a normalizable zero-energy KG mode; adjoin a separate scalar line C with Hamiltonian zero and send chi_0 to its unit vector. This is a declared enlarged one-particle-plus-reference-line Hilbert space, not a Fock vacuum claim. Write H_G=0 direct-sum H_l, U_G=exp(-i Delta H_G/hbar), and I for the extended isometry. Its range is C direct-sum ran Omega_-. Then
    I U_b=U_G I.
This is an exact isometric intertwiner of the homogeneous discrete evolution on the actual lifted exterior (with the auxiliary constant line). The continuous evolution acts within the geometric channel, but does not induce continuous affine point automorphisms of S at intermediate times, consistent with CJ-07's no-go.

**Signed source preservation.** Use the marked moving encoding I_n=I T_(-iota(R_n)). Then
    I_n U_n=U_G I_(n-1),    I_0=I.
For the character multiplication observable M_q, define Mhat_(q,n)=I_n M_q I_n^* on the invariant encoded space. Exact Weyl covariance gives
    Mhat_(q,n)=chi_q(iota(R_n)) I M_q I^*,
    U_G^* Mhat_(q,n) U_G=chi_q(iota(g(n))) Mhat_(bq,n-1).
The proof is multiplication by the known source translation and the identity R_n=b R_(n-1)+g(n); the recurrence phase uses only the authenticated prefix. Therefore the actual signed Heisenberg evolution (both quadratures), multitime products, and the matching Schrödinger unitary histories are represented on the same exterior Hamiltonian. This is a representation of the discrete computation, not a claim that the geometric wave equation generates the source forcing spontaneously. The moving readout is necessary: a time-independent injective encoding satisfying I U_n=U_G I at every n with the SAME free step would force all U_n equal, and hence all g(n) equal by faithful translations on S. The literal source fails this control already at two clocks. A fixed encoding is also possible if one supplies explicit time-dependent translation unitaries before/after the homogeneous step; their implementation cost is not proved. We have not proved that the encoded Mhat are spatially local geometric observables or that their moving control follows from a covariant O/T/R action. The geometry contains the Hilbert dynamics and an exact labelled embedding, not an autonomous native physical computation.

Status: IX-05 paper theorem uses classical Cook/spectral theory with explicitly verified geometry assumptions; IX-06 exact labelled discrete intertwiner and source covariance are DISCLOSED in this model. No scattering numerical run, unique quantization, actual quantum device, local control realization, full dynamical GR quantization or selected normality.
