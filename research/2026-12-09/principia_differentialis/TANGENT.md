# DF-01 — The virtual observer as a transported causal differential

The three functional roles of #833 are reality R, retained model M and computation C. Let Z=(R,M,C,T,P,...) be a smooth local chart of a realized finite-dimensional observer/carrier state, with T the clock/talisman/history and P conjugate momenta. The family Z_(n+1)(lambda)=F_(n,lambda)(Z_n(lambda)) is a declared admissible causal update, C^1 in the required chart. The logical arithmetic seed and forcing stay fixed. A variation of the policy or interaction is not a change of the arithmetic truth.

Define V_n=partial_lambda Z_n|_0. Then
    V_(n+1)=A_n V_n+b_n,
    A_n=D_Z F_(n,0)(Z_n), b_n=partial_lambda F_(n,lambda)(Z_n)|_0.
Iterating gives V_N=A_(N-1)...A_0 V_0+sum_(j=0)^(N-1) A_(N-1)...A_(j+1) b_j, with empty product I. This separates transported historical sensitivity from newly generated sensitivity. It is a tangent cocycle over the actual trajectory, not an extra independent source state. Reparameterizations push V by the Jacobian; compare components only after transporting to a common chart. For a scalar observable a_lambda, delta a=D a_0 V+partial_lambda a. For non-smooth hard policy decisions, derivatives exist only on a fixed smooth branch; exact alternative histories or finite perturbation bounds replace them at a seam.

For a symplectic update family F_lambda, the tangent map D F_0 preserves the symplectic pairing (when compared at matching base points); differentiate F_lambda^* omega=omega. For a smooth Hamiltonian family H_lambda=H_0+lambda K+..., write J for the canonical symplectic matrix. On the actual trajectory,
    dot V=J Hess H_0 V+J grad K.
The forced term comes from a real perturbation of an interaction; it cannot be selected independently of the Hamiltonian and reaction. If a logical source coordinate remains invariant under the perturbation, its conjugate variable may still react (#788 SR-02, #833 TT-01). Full canonical autonomy plus interaction is excluded by SR-01. A pure coordinate gauge variation is not a detectable physical tangent.

## Quantum causal transport

On a finite data Hilbert space let V_j be unperturbed gates, W_j=V_j...V_1, W_0=I; perturb the gates on their INPUT by V_j(lambda)=V_j exp(-i lambda K_j), K_j=K_j^* (dimensionless generators, divide by hbar if using actions). Write W_N(lambda) for the ordered product. Product differentiation gives
    i W_N^* W_N'(0)=K_eff=sum_(j=1)^N W_(j-1)^* K_j W_(j-1).
Thus at fixed initial eta, psi'= -i W_N K_eff eta. For output-inserted gates the reference uses W_j instead. All noncommuting products retain order. The sum is in ONE common initial frame; summing untransported K_j would generally be wrong. The tangent modulo global phase is W_N[-i(K_eff-<K_eff>)eta]. Its norm squared is Var_eta(K_eff); this is the pure-state projective metric (the conventional quantum Fisher information of this pure-state parameter is four times it). It is NOT generically the field energy or physical gravitational mass. Phase-only K_eff proportional to I has zero projective response.

For a fixed bounded positive effect or energy operator E and a C^2 normalized family psi_lambda with E psi_0=0,
    e(lambda)=<psi_lambda,E psi_lambda>,
    e'(0)=0, e''(0)=2 <psi',E psi'>.
Proof: ordinary product differentiation; both terms involving psi_0 vanish. Positivity and e(0)=0 imply E psi_0=0. For two independent interaction knobs lambda,mu, the mixed Hessian is 2 Re<partial_lambda psi,E partial_mu psi>. The four-corner finite difference isolates the mixed term to leading order under C^2; the identity is exact at the derivative. Pure reference-frame phase derivative is annihilated by E at a dark baseline. With a bright baseline the second derivative generally has extra interference with psi'' and is not a positive norm. This is a controlled response instrument, not quantum gravity or a probability of truth.

The field counterpart: on a real energy Hilbert space y=(grad phi,pi), E_f=||y||^2/2. If y_0=0 then E_f''=||y'||^2 and mixed derivative is the real energy inner product. Actual deposited energy at nonzero knob is physical in the declared model; the derivative is a sensitivity, not independently stored matter.

Hostile controls: untransported generators with noncommuting V; a global phase; a non-dark baseline; discontinuous update at a branch switch; omitted reciprocal source momentum; reset of arithmetic seed. The first probe tests integer-matrix ordered derivatives independently by product recursion and pulled-back sum. These matrices calibrate the algebra (formal first jets), not finite-dimensional canonical CCR or physical unitaries for the perturbed integer jets.
