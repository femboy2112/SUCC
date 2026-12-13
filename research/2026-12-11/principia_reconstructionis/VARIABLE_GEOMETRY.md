# RE-05–06 — Allow the reconstructed field to vary inside the knowledge metric

INTERIORIS IT-05 computed h_mu at fixed source and warned against substituting a time-varying external metric. We now compute the full geometry with independently variable coefficients. It provides a candidate local covariant target, distinct from the auxiliary wave-boundary action.

## Full paired projective metric

Let r=(r_k) in the real Hilbert K of positive primitive Green labels, c_k=r_k/k, s0=||c||²<1, v0=sqrt(1-s0). Use the actual fixed orthonormal disjoint real triangular bumps g_k and trivial vacuum of IT-05:
    psi(c)=v0 vac+sum c_k g_k.
At finite truncation all c are independent complex coordinates, treated as real variables. The infinite construction on the K ball is valid for first derivatives in the required graph norms. To avoid strong K² domain issues we use first derivatives and the explicit quadratic forms; no higher differentiability of triangular bumps asserted. Define
    beta=sum k |c_k|²,
    M=sum k² |c_k|²=||r||²,
    V_S=M+s0/160-beta²,
    V_F=48 M+3s0/4.
P and K act trivially on vacuum. Since g_k are real with disjoint supports and int g_k (p g_k'+g_k/2)=0 by integration by parts, K psi is orthogonal to the span of all g_k and vacuum. In particular <K>=0 and <d psi,K psi>=0 for coefficient variations. The preparation metric is the ordinary ray metric
    G_prep(dc)=||dc||²+(Re<c,dc>)²/(1-s0)-(Im<c,dc>)²,
since dv0=-Re<c,dc>/v0 and <psi,dpsi>=i Im<c,dc>. It is positive with
    (1-s0)||dc||²<=G_prep<=||dc||²/(1-s0).
It is not uniformly comparable to the original infinite-dimensional r-norm because dc=dr/k. The finite second moments V_S,V_F retain IT-05's comparison to M on the source ball. This avoids claiming that source motion is free or that its preparation metric is the original Green norm.

Let R denote parity mapping positive to negative momentum. Form the normalized coherent pair
    Psi(c,g,theta)=(exp(i theta) U(g)* psi tensor |->+
                    exp(-i theta) U(g)* R psi tensor |+>)/sqrt(2).
Here g is the affine law coordinate, not the physical metric. In the transported common frame the two derivative vectors are
    D_±=dpsi+i K psi omega_F ± i(P omega_S+dtheta)psi.
The two tag sectors are orthogonal, mean of their squared norms equals the sum of squared norms of the common and opposite pieces, and mean of their inner products with psi is <psi,dpsi> (K mean zero). Subtract common phase norm. K psi is orthogonal to dpsi as above, and the opposite piece gives V_S omega_S²+(dtheta+beta omega_S)². Therefore the EXACT full projective metric is
    h=G_prep(dc)+V_S omega_S²+V_F omega_F²+(dtheta+beta omega_S)².
This extends IN-03 beyond a frozen c. There are no omitted cross terms in this specific mirror/bump construction. Without the retained chiral tags, correct relative phase, and bump orthogonality the calculation changes. The common Berry form is -i<psi,dpsi>; the relative connection eta=dtheta+beta omega_S has full curvature
    d eta=d beta wedge omega_S+beta omega_F wedge omega_S.
Changing source preparation can generate new phase curvature even at fixed dilation coordinate; replacing beta by a function in the old fixed-source curvature formula would miss the first term.

## Full varying-source area uncertainty

For tangent vectors v,w in the variables (c,g) excluding theta define the two branch quantum tensors Q_± as Gram matrices of centered first derivatives
    A(v)=Pi_perp(dpsi(v)+i K psi omega_F(v)),
    B(v)=i(P-beta)psi omega_S(v),
    Q_±(v,w)=<A(v)±B(v),A(w)±B(w)>.
The real part of their mean is G0=G_prep+V_S omega_S²+V_F omega_F². The Hermitian tensor Q_rel=(Q_++conj Q_-)/2 is positive (conjugate Gram also positive). Its real part is G0. Its imaginary part is (d eta)/2: this follows from the cross terms using d beta(v)=2 Re<dpsi(v),(P-beta)psi>, and Im<K psi,P psi>=beta/2 by the affine commutator form (or by integration by parts on the bumps). In detail Im(Q_+-Q_-)(v,w)=d beta(v) omega_S(w)-d beta(w) omega_S(v)+beta[omega_F(v)omega_S(w)-omega_F(w)omega_S(v)]. No assumption of a twice-differentiable orbit needed for this form calculation. It agrees with the explicit smooth Berry forms. Positivity of the two-by-two Hermitian minor implies
    G0(v,v)G0(w,w)-G0(v,w)^2 >= [(d eta)(v,w)]²/4.
Extend to theta tangents: G0 and d eta are independent of theta; adding eta² is a positive rank-one Gram contribution and cannot decrease the determinant. Thus the same lower bound holds with h. This is the variable-source extension of IN-04, including the d beta term, not just the fixed-source affine covariance inequality.

As a useful special case |d beta(v)|<=2 sqrt(V_S G_prep(v,v)) for pure preparation tangent v by Cauchy-Schwarz. In the fixed-packet case d beta=0 the earlier Berry/area relation is recovered. At c=0, V_S=V_F=beta=0 and d beta=0: the affine coordinate directions are degenerate. This is a real boundary of the chosen representation, not proof that physical spacetime becomes singular.

## RE-06. Covariant comparison with independent preparation fields

At fixed finite momentum cutoff, use (c,g,theta) as independent real classical scalar field coordinates on a 4D Lorentzian spacetime (or a finite local chart of the target). Restrict to s0<1, c!=0. The metric h just computed is smooth positive definite there; V_S>0 follows from the positive vacuum component and nonzero positive momentum, V_F>0 similarly. Put it in the independently varied Einstein-wave-map action
    S=int sqrt(-g_phys)[R_scalar/(2 kappa_G)- (1/2) g_phys^mu,nu h_AB partial_mu Phi^A partial_nu Phi^B] d^4x.
This is one specified classical action that DOES vary the preparation coordinates, not an externally substituted h_mu(t). Its positive matter stress is conserved by the wave-map equations; as in DY-03, local smooth positive-radius plane-symmetric characteristic solutions exist and the null constraints propagate by the same contraction and metric-compatibility proof. At Lambda=0, Ric=kappa_G Q with Q=Phi* h, and for null vectors u,v, T_uu=Q_uu etc. The full area bound yields
    Ric_uu Ric_vv-Ric_uv² >= kappa_G² (d eta)_uv²/4,
    T_uu T_vv >= (d eta)_uv²/4.
All derivatives are pullbacks on the physical chart, including the varying preparation. No quantitative integrated radiative cost follows from this inequality alone. No new spacetime PDE integration performed. At the degenerate c=0 limit one may add independent positive baseline terms to extend a nondegenerate target; that is a different physical model and would change the stress budget. Infinite-dimensional field well-posedness, variable cutoff, source interactions selecting actual c(X), and quantum matter stress are all open.

Important separation: the explicit dynamic reconstruction plus two outgoing ports in RE-02/04 has an exact reciprocal energy/impulse budget on auxiliary half-lines. The above covariant matter action gives a varying quantum-geometric classical target and local Einstein constraints. We have NOT derived an embedding of the boundary apparatus or its stress into this 4D action, nor a solution of the 4D equations which implements the exact source profiles or audit. Combining the two demands a dynamical source/observer/controller and localized guides with one conservation law. The improvement here is that the old missing variable-preparation tangent and curvature terms are now known, so a future combined action need not prescribe a time-dependent field metric.