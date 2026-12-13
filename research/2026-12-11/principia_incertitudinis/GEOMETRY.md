# IN-03–04 — The DYADIS phase connection induced by a reflected affine quantum pair

## State-derived quantum geometry

Use DY-01 affine coordinates lambda=log a, x=c/a, right-invariant coframe omega_S=dc-c d lambda=a dx, omega_F=d lambda. It obeys d omega_S=omega_F wedge omega_S. The declared Lorentzian null metric on the space of laws is -2 omega_S omega_F; distinct null directions are not Lorentz-orthogonal. Quantum projective metric below is positive Riemannian geometry of a different object.

By differentiating U(a,c)=exp(-icP) exp(-i lambda K) and conjugating K by translation, dU U*=-i(P omega_S+K omega_F). For the inverse orbit psi_g=U(g)* psi0, d psi_g=i U(g)* (P omega_S+K omega_F)psi0. With Berry convention A=-i<psi_g,d psi_g>,
    A=<P> omega_S+<K> omega_F,
    dA=<P> omega_F wedge omega_S.
The quantum geometric tensor Q=<dpsi,(I-|psi><psi|)dpsi> has real part the covariance G of P,K and 2 Im Q equal to Berry curvature components in this convention. Gram positivity gives det G>=<P>²/4. These are the familiar quantum metric/Berry identities (e.g. Hetenyi–Levay, PRA 108 032218, https://doi.org/10.1103/PhysRevA.108.032218) calculated on the explicit arithmetic-law representation. They derive a projected connection, not curvature of the pure-gauge full operator dU U*. A phase obtained by enforcing projected horizontal transport can have holonomy even when the full affine representation has exact endpoint composition.

Let psi+ be normalized positive-frequency, finite variance reference, psi-=Parity psi+, with Parity P Parity=-P and Parity K Parity=K. Thus mean momenta +/- beta, beta=<P>_+>0, mean dilation kappa0 equal, variances V_S,V_F equal, cross covariance signs opposite. Attach orthogonal opposite chiral labels e_-,e_+, and define
    Psi(g,theta) = (exp(i theta) U(g)*psi+ tensor e_-
                    +exp(-i theta) U(g)*psi- tensor e_+)/sqrt(2).
This is a coherently correlated two-branch ray, not arbitrary independently prepared observers; the second label can be a retained FUCC/chiral record. This phase sign is our convention; changing it transports the connection orientation. The two branch tangent spaces remain orthogonal. The branch Berry forms are kappa0 omega_F +/- (dtheta+beta omega_S), and their mean is kappa0 omega_F. Subtracting the common phase norm from ||dPsi||² gives exactly
    h = V_S omega_S² + V_F omega_F² + (dtheta+beta omega_S)².
Proof: the within-branch centered covariances average to diagonal, while the variance of the branch Berry forms is eta², eta=dtheta+beta omega_S. The overall Berry connection of the balanced pair has zero curvature (kappa0 d lambda exact); the relative connection does not. If the coherent branch relation is removed, theta is not a measurable relative phase of that reduced mixture. In particular a single reduced density spectrum does not supply this connection.

This is precisely DY-03's positive target metric when V_S=V_F=1. The coefficient is now constrained, not arbitrary:
    V_S V_F >= beta²/4.
For unit variances the specified state-derived family demands |beta|<=2. With the IN-01 positive gamma packet alpha=2,r=1,kappa0=0, f(k)=sqrt(8/3) k^(3/2)e^(-k), one has beta=2,V_S=V_F=1 and equality. Thus DYADIS has an exact quantum-metric realization at beta=2. For other packet preparations the geometry can change; there is no source theorem selecting this packet or fixing beta. Full Γ transpose, circular Hilbert transform and physical null propagation are not automatically the same map as this real-line affine orbit. Geometric phase transport must be implemented coherently; it is not an automatic physical force.

For independent verification the overlap of inverse-orbit states of this packet is exactly
    <psi_(a,c),psi_(A,C)> =
        16/(a A)^2 / (1/a+1/A-i(C/A-c/a))^4.
This follows by the gamma integral, with f_(a,c)(k)=a^-1/2 exp(i k c/a) f(k/a). The reflected branch overlap is the conjugate. The pair overlap at different theta is the real part of the positive overlap times the relative phase factor exp(i Delta theta). The independent quadrature and finite-difference metric replay in affine_probe.py checks the formula and the metric away from the identity. It checks 3 base points, 5 tangents, 3 step sizes. This is not a physically prepared BBP quantum state.

## IN-04. A causal-area bound on actual stress in a specified classical field action

Promote (x,lambda,theta) to a classical field map Phi on a separately varied four-dimensional Lorentzian spacetime g. Use h above as the positive target metric in the DY-03 wave-map action
    S=int sqrt(-g)[R_scalar/(2 kappa_G) - (1/2) g^mu,nu h_AB partial_mu Phi^A partial_nu Phi^B] d^4x
with kappa_G>0. As in DY-03, the classical stress T=Q-(1/2)g tr_g Q, Q=Phi* h, is conserved on wave-map solutions, T_kk=Q_kk>=0. Einstein trace reversal with zero Lambda yields Ric=kappa_G Q. Local double-null characteristic existence/constraint propagation from DY-03 applies to this smooth positive target (same proof). This is a classical Einstein–wave-map solution class whose target is induced by a quantum ray family. It is not the quantization of gravity and not a semiclassical expectation of a quantized field stress.

Write s_i=(omega_S)_i, f_i=(omega_F)_i, e_i=eta_i on any two physical tangent vectors labelled u,v (they may be the two null directions). Gram determinant/Cauchy–Binet gives
    Q_uu Q_vv - Q_uv²
       = V_S V_F (s_u f_v-s_v f_u)²
          + V_S (s_u e_v-s_v e_u)²
          + V_F (f_u e_v-f_v e_u)²
       >= (beta²/4) (s_u f_v-s_v f_u)²
       = (1/4) [(d eta)_(uv)]².
Hence every solution of the stated action obeys
    Ric_uu Ric_vv - Ric_uv² >= (kappa_G²/4)[(d eta)_(uv)]².
For null u,v also T_uu T_vv>= [(d eta)_(uv)]²/4. These are tensorial two-plane inequalities (all terms transform as squared area under a change of plane basis); no assertion that a Lorentzian null frame is a Euclidean orthogonal frame. Mixed Ricci in the inequality is the trace-reversed quantity, not T_uv. In particular nonzero phase curvature in a rank-two causal sheet requires nonzero responses in both null stress channels. This is a local geometric stress obstruction and a meaningful bridge between quantum geometric uncertainty and our selected classical Einstein action. It does not establish escaping radiative energy, integrated finite focusing budget, or an asymptotic arithmetic bound.

A possible amplitude extension (not implemented): choose separate scalar amplitude A0>=0 and target cone metric dA0²+A0² h on A0>0. The determinant inequality then has factor A0^4 on the lower bound, since adding the positive gradient Gram cannot reduce the determinant. If source-dependent preparation produced A0² calibrated to a selected defect, this would link the curvature cost to the defect without normalizing away its amplitude. The actual preparation, time evolution, stress and behavior at A0=0 are OPEN. A freely chosen amplitude or packet cannot be used to assume the normality conclusion.