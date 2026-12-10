# AV-01–06: the affine virtual-field state

Use #765 VF-01–07 and #764 CS-02. On the unit circle with Haar m, H=-partial_x^2/2 on nonzero modes, define Phi(x)=H^-1/2(delta_x-m) in the complexification of the real Green field. The real form satisfies conjugate symmetry. Write w_h=1/(2 pi^2 h^2), h!=0. Then <Phi(x),Phi(y)>=B_2({x-y}), ||Phi(x)||^2=1/6, int Phi dm=0. The admissible forms are the compact convex hull of the Phi(x); the original source-labelled compatibility fiber is additional data and cannot be reconstructed from a marginal cloud.

## AV-01. A fluctuation-preserving affine lift

Add an orthogonal reference ket v and set chi_x=sqrt(5/6)v+Phi(x). These are unit vectors, with real overlap 1-d(1-d), d=||x-y||. Define
    Omega_mu=int |chi_x><chi_x| dmu(x).
The integral exists in trace class: x->chi_x continuous in Hilbert norm and the rank-one projectors continuous in trace norm. Omega is affine on probability measures, positive and trace one. The v-excitation off-diagonal block is sqrt(5/6) psi_mu, where psi_mu=int Phi dmu. Thus the map is injective by Fourier uniqueness. The excitation block is
    int |Phi(x)><Phi(x)| dmu(x)
      = |psi_mu><psi_mu| + Cov_mu(Phi).
The covariance operator is positive trace class, with trace 1/6-||psi_mu||^2. This is a stronger statistical readout than the mean-only pure/discrepancy encoding. Haar has zero mean but positive covariance:
    Omega_m=(5/6)|v><v| + sum_(h!=0) w_h |h><h|.
The zero vector in the Green field, the pure reference ket, the mixed symmetric statistical state, and an unobserved source fiber are DIFFERENT typed objects. The 5/6 coefficient is chosen to retain the original point capacity 1/6 without rescaling; it is not a uniquely mandated physical constant.

All Omega_mu share the above diagonal in the declared basis. For any real r>1,
    Tr(Omega_m^r)=(5/6)^r+2(2 pi^2)^(-r) zeta(2r).
In particular Tr(Omega_m^2)=7/10. The usual normalized positive inverse spectral trace zeta(2) remains literal; the negative special value -2 zeta(-1)=1/6 is a normalization identity, not a negative probability. The higher moments come from even spectral orders, not an assertion of new zeta functional equations.

## AV-02. Exact Hilbert-Schmidt geometry and minimum purity

For sigma=mu-nu, mass zero, let J(sigma)=||H^-1/2 sigma||^2. The rank-one overlap squared is
    (5/6+B_2(x-y))^2=7/10+2 B_2(x-y)+B_4(x-y).
Here periodic Bernoulli polynomials B_2(t)=t^2-t+1/6, B_4(t)=t^4-2t^3+t^2-1/30 on [0,1]. Integrating against sigma tensor sigma yields
    ||Omega_mu-Omega_nu||_HS^2=2J(sigma)+int int B_4(x-y)d sigma(x)d sigma(y).
Indeed the left side is the double integral of the rank-one Hilbert-Schmidt pairing. The Fourier coefficient of B_4 at h!=0 is -3/(2 pi^4 h^4) (integration by parts four times). The coefficient of B_2 is w_h. Absolute summability justifies both integrations. Therefore
    (2-3/pi^2)J(sigma) <= ||Omega_mu-Omega_nu||_HS^2 <=2J(sigma).
Since the diagonal of Omega_mu equals that of Omega_m, their Hilbert-Schmidt inner product with Omega_m is Tr(Omega_m^2)=7/10, so
    Tr(Omega_mu^2)=7/10+||Omega_mu-Omega_m||_HS^2.
Equality at the floor iff mu=m. Point forms have purity 1. More generally each r>1 trace power is minimized at the common diagonal: if lambda_j and f_j are a complete spectral decomposition including the kernel, the diagonal entries d_i=sum_j |<i,f_j>|^2 lambda_j. Convex Jensen gives sum_i d_i^r<=sum_j lambda_j^r. Equality for strict convexity requires each basis vector to have spectral support at just one eigenvalue, hence the operator diagonal, hence mu=m. This is exact for the declared field, not a claim that nature minimizes these trace powers.

## AV-03. Topology and virtual entropy capacity

Off-diagonal testing against |v><u|+|u><v| with u a normalized signed mean difference gives
    ||Omega_mu-Omega_nu||_1 >=2 sqrt(5/6) sqrt(J(sigma)).
A coupling gamma of the two laws gives an upper bound by int |||chi_x><chi_x|-|chi_y><chi_y|||_1 dgamma. The two-pure-state formula bounds the integrand by 2 sqrt(2d); Jensen and the inherited circular inequality 2 W_1^2<=J (#762 CHRONOLOGICAL_TRANSPORT.md) imply
    ||Omega_mu-Omega_nu||_1 <=2^(5/4) J(sigma)^(1/4).
Both bounds are uniform; no optimal exponent claim. Thus weak convergence of probability forms, Green convergence and trace-norm convergence of the affine states are equivalent.

The common diagonal has finite Shannon entropy
    S_* = -(5/6) log(5/6)+(1/6) log(2 pi^2)-2 zeta'(2)/pi^2.
Concave Jensen for -t log t in the same spectral decomposition gives S(Omega_mu)<=S_*. Because log Omega_m is diagonal and the diagonal expectation finite, the quantum relative entropy satisfies
    D(Omega_mu||Omega_m)=S_*-S(Omega_mu).
Klein positivity and the equality condition (or strict Jensen) give equality iff mu=m. Quantum Pinsker in natural logs yields S_*-S(Omega_mu)>=1/2 ||Omega_mu-Omega_m||_1^2 >=(5/3) E(mu), E=J(mu-m). These are classical operator entropy facts used on mathematical states, not physical entropy production. Along trace-norm convergence to Omega_m, entropy tends to S_*: sorted eigenvalues converge individually by the min-max bound and Fatou for their nonnegative entropy terms gives liminf S>=S_*; the common diagonal supplies the upper bound. Conversely Pinsker suffices.

For the actual #765 shell cloud mu_B, the following are necessary and sufficient for base-16 normality (all integer shells):
    Tr(Omega_(mu_B)^2)->7/10;
    S(Omega_(mu_B))->S_*;
    ||Omega_(mu_B)-Omega_m||_1->0.
These are exact equivalent gates, not a dynamical proof of their occurrence. The same HS identity gives a signed comparison of the actual ordinary and shuffled clouds. No source label or chronology can be recovered from the affine state alone.

## AV-04. Exact refinement budget for the virtual field

Let a finite observation label C be obtained jointly with a sampled X~mu. For positive-probability labels let mu_c=Law(X|C=c), Omega_c=Omega_(mu_c), so Omega_mu=sum_c p_c Omega_c by affinity. Then
    S_* = D(Omega_mu||Omega_m)
          + sum_c p_c D(Omega_c||Omega_mu)
          + sum_c p_c S(Omega_c).
The second term is S(Omega_mu)-sum_c p_c S(Omega_c), by expanding the relative entropies. The mixture supports contain the conditional supports; integrability follows from the finite common-diagonal entropy, or finite partition truncation and the mixture bound. This identity describes coherent/global deficit, resolved statistical information and unresolved conditional entropy, respectively. For a refining finite label D with C a function of D, the increment of the middle term is sum_d p_d D(Omega_d||Omega_(c(d)))>=0; exactly the same amount leaves the final term. This is the entropy counterpart of VF-02's Hilbert capacity split. At full point conditioning Omega_x is pure and conditional entropy is zero; for finite cloud this is already a finite label. For continuous X the point-conditioned statement is about the declared disintegration, not a finite access claim. This is conservation of a specified information budget under refinement, not a physical information conservation axiom. It applies to real BBP clocks with declared observation labels, not randomization of their numerator.

## AV-05. Why an affine vacuum cannot be a pure vacuum

A nonconstant affine injective map of the full probability simplex into density operators cannot send Haar to a pure state: split Haar into the equally weighted laws on two disjoint half-circles. Affinity expresses its image as their midpoint; extremality of a pure state forces both images equal, contradicting injection. The pure discrepancy vacuum of CS-02 and VF-03 is a valid nonlinear reference encoding, but it is not an affine ensemble representation. This is a decisive distinction between symmetric zero and the absence of fluctuations. Translation acts covariantly on the affine field by the diagonal Fourier unitary (fix v).

## AV-06. Expanding arithmetic is not a quantum channel on this field alone

No fixed CPTP map sends every Omega_(delta_x) to Omega_(delta_(b x)) for b>=2. Take x=0, y=d with 0<d<1/(2b). The point-state overlap is 1-d(1-d); after multiplication by b it strictly decreases because bd<1/2. Their trace distance strictly increases by the two-pure-state formula, contradicting contractivity under CPTP. This also excludes a fixed unitary acting only on this representation. Enlarged source/history registers, a nonlinear reconstructed readout, or a classical pushforward on measures are distinct possible implementations; the theorem does not exclude them. The original radix amplitude map is the nonunitary A_b=b V_b^* of OP-07. Thus a field having a quantum-shaped state space does not supply the source's dynamics or cancellation mechanism. This is a concrete representation boundary, not evidence against the arithmetic field.

Statuses AV-01/02/05/06 exact paper operator deductions; AV-03/04 use the stated standard trace distance, entropy and relative entropy facts. The finite probe checks the Bernoulli kernel and signed energies by exact rational arithmetic. No entropy or purity extrapolation to the original infinite orbit.
