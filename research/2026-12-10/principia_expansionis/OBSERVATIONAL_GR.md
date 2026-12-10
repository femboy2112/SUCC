# EX-06–07, EX-09 — Probabilities of observer combinations as realized local field geometry

## Typed interpretation

The SUCC observer sees arithmetic operator laws acting on a realized state and its retained model. The opposite FUCC description represents marked laws as vectors by the EPR operator-state map in UNFOLDING.md, and coherent combinations as joint states of law/record labels. A measurement of a finite family is a Born instrument with actual outcome/causal access, not a probability assigned to a mathematical proposition's truth. Forgetting phases can lose a physically relevant distinction. A source-fixed law is not itself a new matter tensor until a local material realization is specified.

Use finite marked orthogonal family subspaces H_a, e.g. of actual source words, history stages or unfolded Gamma fibers (not arbitrary hidden physical realities). For a smooth normalized local ray z(x)=sum sqrt(p_a(x)) e^(i theta_a(x)) u_a(x), unit u_a in H_a, p_a>0 sum p_a=1. Equivalently absorb each theta_a into u_a and write z=sum sqrt(p_a) v_a with v_a normalized. Families are orthogonal in a FIXED internal Hilbert decomposition; if moving subspaces are used their connection must be paid. At a tangent k, define v_a connection b_a=Im<v_a,d_k v_a>, quantum metric G_a=||d_k v_a||^2-|<v_a,d_k v_a>|^2. The full ray metric Q_k=||d_k z||^2-|<z,d_k z>|^2 then satisfies exactly
    Q_k = (1/4) sum_a (d_k p_a)^2/p_a
          + sum_a p_a G_a + Var_p(b_a).
Proof: <v_a,d v_a> is imaginary by normalization. Different family blocks are orthogonal. Expanding the derivative norm gives sum (dp)^2/(4p)+sum p ||dv||^2, while <z,dz>=i sum p b_a (the real sum dp/2 is zero). Subtract its modulus square. The expression is invariant under rephasing the decomposition v_a by changes that leave z fixed. A common phase shifts all b_a equally and cancels from Q_k. Polarization gives the real tensor identity for two tangent directions. The Berry connection of z is b=sum p_a b_a, curvature db=sum dp_a wedge b_a+sum p_a db_a. With fixed one-dimensional family basis and phases theta_a, this reduces to the Fisher-Rao part plus phase covariance, and curvature sum dp_a wedge dtheta_a. All signs follow the convention b=-i<z,dz>. Zero p_a charts are handled by the original smooth projected derivative norm; no division by zero or artificial finite score at a support change. Classical sources: the usual Fubini–Study metric (convention without factor 4) and Fisher pullback, Facchi et al. Phys Lett A 374 (2010) 4801, https://www.sciencedirect.com/science/article/pii/S0375960110013204. We derive the orthogonal-family form here.

For nested fine probabilities p_ab=p_a q_(b|a) the exact Fisher chain rule is
    I_fine(k)=I_macro(k)+sum_a p_a I_(b|a)(k).
Expand d log p_ab=d log p_a+d log q; the cross term vanishes because sum_b d q=0. This is a quantitative hidden information geometry: coarse probability variation accounts for only part of the full motion. A macro-FUCC observer's probabilities can give the leading geometry, while unresolved families contribute a positive correction. The full state metric also contains the within-family quantum phase/shape geometry and relative connection variance. Thus the same macro probability table can give different responses. For example (|0>+e^(it)|1>)/sqrt 2 has constant probabilities but projective speed squared 1/4; e^(it) z0 is a fixed ray with zero projective metric yet its full realized complex field can carry a nonzero phase current. This prevents identifying probability-only data with all physical stress.

## Covariant physical realization

Use the existing local scalar multiplet of #837, now with an internal Hilbert space that explicitly includes the unfolded law-family labels. The fields remain CLASSICAL complex amplitudes, not a quantized field. Write Z(x)=a(x) z(x), a=||Z||>0, z unit (a common physical phase may be included in z). For a future null vector k, define b_k=Im<z,nabla_k z>. The canonical kinetic contraction is exactly
    ||nabla_k Z||^2=(k a)^2+a^2[Q_k+b_k^2].
All partial derivatives are of scalar components in the fixed internal basis. The cross term is zero by normalization, and Q removes the common phase from the kinetic norm; the physical U(1) current term must not be dropped. If a separate common phase e^(i phi) is chosen, replace b by dphi+b; the expression is invariant under compensation in the representative. At a=0 the original field kinetic norm is the definition; we restrict bounds below to a nonzero amplitude interval.

Take the parent independently specified covariant action (EH plus fixed native K,V,Z_mag and classical Z,chi):
    S_add=-integral sqrt(-g) [grad Z^* . grad Z + 1/2 (grad chi)^2 + W(Z,chi)] d^4x
with positive smooth potential e.g. #837's W=Z^* Omega^2 Z+eta chi Z^* O Z+eta^2 chi^2 |Z|^2/(2m^2), Omega>=m I, Hermitian O norm<=1. Global positivity W>=m^2 |Z|^2/2 by completing the square. The internal dynamics and source terms are fixed before variation, not defined by Einstein's tensor. The inherited classical DEC and on-shell conserved reciprocal stress remain:
    Box Z=partial_(Z*) W, Box chi=partial_chi W,
    div T_chi=W_chi grad chi, div T_Z=-W_chi grad chi.
Use g signature (-+++), c=hbar=1 in the declared model, kappa>0, and the parent's Einstein variation. Local U(1) charge is conserved since the potential is invariant under common phase. The internal probability amplitudes are not independently gravitating abstract knowledge; their actual field realization supplies stress.

The exact null equation is
    Ric(k,k)=kappa[T_native(k,k)+(k chi)^2
               +2(k a)^2+2 a^2 (b_k^2+Q_k)].
On the native positive-matter range T_native(k,k)>=0. Insert the family formula above. In particular, independently subtracting native, chi, density and common-phase current contributions gives 2 kappa a^2 Q_k, whose probability component is (kappa a^2/2) I_macro(k), with nonnegative hidden within-family and phase-variance components. Equality of measured probability-only contribution with the whole residual requires all remaining terms zero (when a>0), not a philosophical assertion that all geometry is probabilities. The field normalization a, units and kappa are independently supplied/observable; changing a while holding z fixed changes physical stress without changing ray probabilities. The exact law is a link from realized distinguishability to curvature, not a definition of the metric as a Fisher tensor.

## Observational focusing theorem

Consider a smooth twist-free affinely parametrized null congruence segment, before caustic, k=d/dlambda, expansion Theta, shear sigma. The standard four-dimensional equation with the indicated signature is
    Theta'=-Theta^2/2-||sigma||^2-Ric(k,k).
Integrate between lambda_0,lambda_1. For the actual coupled field model with a>0 and calibrated family probabilities p, positivity implies
    Theta_0-Theta_1 >= 2 kappa integral a^2 Q_k d lambda
                       >= (kappa/2) integral a^2 I_macro(k) d lambda.
Let A(p0,p1)=arccos sum_a sqrt(p0_a p1_a), the Hellinger/spherical angle in [0,pi/2]. The curve sqrt(p(lambda)) on the unit sphere has speed sqrt(I)/2, so its length bounds that angle. Weighted Cauchy-Schwarz yields, if integral a^-2 finite,
    Theta_0-Theta_1 >= 2 kappa A(p0,p1)^2 / integral a^-2 d lambda.
In particular a>=a_min>0 on duration Delta lambda gives >=2 kappa a_min^2 A^2/Delta lambda. The stronger full-ray angle bound replaces A by arccos |<z0,z1>| with the same constants, since the length of the projective curve bounds its endpoint distance. The proof uses the usual normalized sphere/projective geodesic distance convention (no factor 2); a direct proof of the projective length inequality follows by horizontal phase lifting and the spherical angle lower bound for every endpoint phase. All terms have the appropriate affine scaling if k is rescaled consistently. There is no absolute scale derived from arithmetic.

In spherical symmetry, radial affinely parametrized null k obeys r''=-(r/2) Ric(k,k) by the warped Ricci identity / IC-03 constraint. Thus an even more directly measurable bound is
    r'(lambda0)-r'(lambda1)
        >= kappa integral r a^2 Q_k d lambda
        >= kappa A(p0,p1)^2 / integral (r a^2)^-1 d lambda.
The hypotheses r>0,a>0 and finite calibrated interval are essential. This is a classical exact focusing inequality on actual solutions of the declared action, not an entropy-area law or a prediction of a horizon or a spacetime singularity. Constant probabilities, pure relative phase motion, loss of access and vanishing amplitude are hostile controls; positivity of the information metric alone is insufficient for gravitational dynamics. It also does not show that the signed selected BBP correlations must decay.

## EX-09. Causal structure and volume, not a Euclidean covariance masquerading as Lorentzian metric

At a smooth event in a 4D Lorentzian spacetime, a positive semidefinite real Fisher or fidelity metric cannot equal the Lorentzian g as a bilinear form, even up to a positive scalar; evaluate a timelike vector. This is a signature obstruction, not a no-go against reconstructing g by additional information.

The local tangent null cone, time orientation, and calibrated volume density suffice to identify g. Proof: in a g-orthonormal frame e0,e1,e2,e3, suppose another symmetric bilinear form B vanishes on all g-null vectors e0+u, |u|=1. Comparing u and -u forces B0i=0. Evaluating u=e_i gives B_ii=-B_00; evaluating u=(e_i+e_j)/sqrt2 forces B_ij=0. Hence B is a scalar multiple of g. If B is a Lorentzian metric with the same timelike sign convention and future cone, the factor c is positive. In dimension 4 the volume scales by c^2, so an independent positive volume calibration fixes c uniquely. Pointwise recovery of the smooth field on an open set determines its derivatives and curvature; finite noisy cone data require stability estimates not proved here. The cone and physical volume are independent inputs, not derivable by choosing a density on a set of Hilbert states.

Analogously calibrated null contractions T(k,k) determine a symmetric stress tensor only modulo g. Directional sums/differences recover time-space, diagonal combinations and off-diagonal spatial entries; the single missing scalar is repaired by an independently observed trace (e.g. #828's declared boundary trace instrument subject to its rank condition). At no stage may trace information be assumed from null data. Thus the operational GR architecture requires two kinds of information: causal arrows for the Lorentzian conformal metric, unfolded physical volume for its scale, and realized state dynamics for the independently calibrated stress source. The countable factorial unfolding has not by itself supplied a calibrated spacetime density or cone. The full native emergence claim remains open.
