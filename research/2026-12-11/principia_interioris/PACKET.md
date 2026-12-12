# IT-05–06 — A regularized source-marked affine preparation with non-fading covariance

Use the actual original-zero BBP measure mu_B on the canonical cofactor shell. The following mathematical preparation works for ANY probability mu, not just actual source. It resolves the previous IN-07 infinite first/second moment obstruction in a new declared representation; it is not an implementation of native arithmetic hardware.

Let H_plus=C|vac> direct sum L²(R_+,dp), with vacuum the trivial affine representation, and on the positive component let P be multiplication by p, K=i(p partial_p+1/2). DY-05 and IN-01 give [K,P]=iP on the common core; vacuum also obeys that affine commutator (P=K=0). The log-|P| canonical relation is restricted to the nonvacuum part, since vacuum has zero momentum. Work in dimensionless momentum units.

Choose delta=1/4 and the real even triangular H^1 bump

    g(t)=sqrt(3/(2 delta)) (1-|t|/delta)_+.

For each positive primitive integer k, g_k(p)=g(p-k); these supports are disjoint, bounded away from p=0, with orthonormality in L². They are in the form domains of P and K. Assign the actual source's COMPLEX Fourier phase with smoothing s=1:

    c_k=muhat(k)/(sqrt(2) pi k²),
    s0=sum |c_k|²,
    M=sum k² |c_k|²=J_p(mu)/2,
    beta=sum k |c_k|²,
    |psi_+(mu)>=sqrt(1-s0)|vac> + sum c_k |g_k>.

Since s0<=M<=1/12, this is a normalized state retaining the unnormalized statistical defect rather than dividing by it. The momentum labels and phases are preserved, known amplitudes allow reconstruction of the finite charges by the inverse multiplier on the appropriate domain. This inverse is unbounded; no stable all-frequency tomography is asserted.

The exact bump moments (elementary polynomial integrations) are

    int g²=1, int t g²=0, int t² g²=1/160,
    int (g')²=48, int t (g')²=0, int t² (g')²=1.

The cross contribution in ||K g_k||² is int p g'_k g_k=-1/2 by integration by parts, and the last term is 1/4. Thus

    <P>=beta, <K>=0,
    <P²>=M+s0/160,
    ||K psi_+||²=48 M+3 s0/4,
    Re covariance(P,K)=0.

There is no cancellation among disjoint supports, and K acts by a local derivative; the graph-norm convergence of the sum follows from summability of the displayed second moments. The functions are not claimed twice differentiable in the strong domain of K²; the displayed second moments mean quadratic forms of self-adjoint K. They are enough for the projective metric. Indeed all orbits are strongly differentiable along each generator; the tangent metric uses these first derivatives. Cauchy-Schwarz yields beta²<=s0 <P²>. Therefore the exact variances V_S,V_F satisfy

    (11/12)M <= V_S <= (161/160)M,
    48 M <= V_F <= (195/4)M.

For M=0 both vanish and the affine part of the projective metric degenerates; for a nonzero finite odd atomic cloud M>0. With the fixed marked reflected companion and phase as IN-03, at each fixed preparation mu the target metric is exactly

    h_mu=V_S omega_S²+V_F omega_F²+(dtheta+beta omega_S)².

Here the relative phase of the two marked vacuum components remains a measurable ancilla degree if coherent; it is not a zero-statistical-defect contribution to affine curvature. Robertson's determinant bound extends to these form-domain states by integration by parts on each bump, or directly by norm positivity. Thus V_S V_F>=beta²/4. The previous IN-07 singularity is avoided without an aperture-dependent normalization by J_p. Both covariance coefficients are uniformly comparable to the full primitive Green defect. In particular for the authenticated chronological BBP shell,

    pi base-16 normal <=> V_S(mu_B)->0 <=> V_F(mu_B)->0

along covering dyadic shells, by GE-02 and the proof spine. This is a newly calibrated finite-moment affine preparation and an exact equivalence, NOT a selected asymptotic bound.

The first moment beta is not uniformly comparable to M: 0<=beta<=M, and beta->0 iff M->0 on any probability family by the fixed-low-mode/tail argument of IT-04. Uniform odd q-grid has only multiples of q, and beta/M = q^-1 times the ratio of fixed primitive reciprocal-cube and reciprocal-square sums, tending to zero. Thus forcing a cost proportional ONLY to beta or beta² can lose linear gain even though V_S,V_F maintain it. This distinction matters to the DYADIS null-curvature bound, which charges beta² times the mixed two-plane area, not automatically a positive multiple of p_B. In particular a determinant bound does not furnish a per-shell escaped-energy lower bound on V_S or V_F without an actual history that moves these coefficients through a calibrated path.

The vacuum, bump shapes and mode units are design choices. A single fixed unitary affine representation on an infinite marked register is used here; no physical cost-free creation of its state from a finite empirical histogram is implied. A smoothing filter does not physically erase the original unsmoothed source or transfer its divergent energy into an observed reservoir. Our preparation is a different state encoding, with a positive finite expectation, not a renormalized physical stress of the old ray. Variation of mu along a cofinal trajectory also creates additional state derivatives, cross terms, and possible singularities at M=0; do not substitute h_mu(t) as an external metric in a supposedly autonomous Einstein action. No physical stress or energy scale is fixed. A bounded-source-moment state family is a new possible instrument, not a completed EHHS system.