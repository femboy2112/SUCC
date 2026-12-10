# IX-08. Quantizing the gravitational boundary-calibration pairs without losing positive coupling

This is kinematical, not Dirac quantization or reduced quantization of the full Einstein constraint system. Use IN-01 of #828. Its geometric part is
    integral [(a R-lambda) epsilon_g + lambda dA + a dB], a>0.
The bulk equations enforce da=d lambda=0 and dA=epsilon_g,dB=-R epsilon_g. kappa=1/(2a)>0 and Lambda=kappa lambda. Its boundary symplectic potential from the two form terms is lambda delta A + a delta B. On a slice Sigma, with boundary/side flux and higher-form gauge treated so that the integrals are well-defined global boundary variables (or regulated variables in a declared finite region), put
    Q_A=integral_Sigma A, Q_B=integral_Sigma B.
Then the displayed boundary contribution is
    Theta=lambda d Q_A+a d Q_B.
Thus on this declared canonical boundary sector {Q_A,lambda}=1,{Q_B,a}=1, with zero cross brackets. The full gravitational symplectic potential, constraints, possible gauge degeneracies and boundary conditions may reduce this sector further; we do NOT infer an independent physical oscillator for each flux on every topology. If the constants are fixed as superselection or boundary data, this particular quantization need not apply. The difference of the Q variables across a slab, with side flux paid, measures its four-volume and negative integrated curvature as in IN-01.

**Positivity obstruction.** There is no self-adjoint canonical translation generator Q_B with a positive self-adjoint a satisfying the full regular Weyl translation relation for every real translation. Such conjugations would preserve the spectrum while translating it by arbitrary real constants, inconsistent with positivity. This is the usual spectral obstruction for a half-line canonical variable, not a denial of formal infinitesimal commutators on a restricted domain. In particular a naive self-adjoint Weyl pair for a and Q_B is incompatible with choosing positive gravitational coupling globally.

**An affine/scale repair.** Choose a_ref>0 as a unit, eta=log(a/a_ref), Pi=-a Q_B classically. Up to the exact differential d(a Q_B),
    Theta=lambda dQ_A+Pi d eta.
The variables eta,Pi take real values and have {eta,Pi}=1. On the declared boundary Hilbert space L2(R_eta x R_QA), use
    eta,Q_A multiplication,
    Pi=-i hbar partial_eta,
    lambda=-i hbar partial_QA,
    a=a_ref exp(eta), kappa=(2 a_ref)^-1 exp(-eta), Lambda=kappa lambda.
Pi and lambda have their ordinary self-adjoint momentum realizations; a,kappa are positive multiplication operators. Fourier transform in Q_A gives strongly commuting self-adjoint multiplication representations of kappa,lambda and Lambda (the latter is the joint product with its natural domain). On the common invariant smooth compact support domain, direct differentiation yields
    [eta,Pi]=i hbar,
    [Pi,kappa]=i hbar kappa,
    [Pi,Lambda]=i hbar Lambda,
    [Q_A,Lambda]=i hbar kappa,
    [kappa,Lambda]=0.
Hence for normalized vectors with the necessary finite variances and common commutator domain,
    Delta Pi Delta kappa >= (hbar/2)<kappa>,
    Delta Q_A Delta Lambda >= (hbar/2)<kappa>.
These are Robertson inequalities for the declared boundary kinematics. The two gravitational constants can commute; it is their conjugate flux/scale variables that give uncertainty. No independent measured relation fixes hbar or a_ref here. Exact kappa and lambda eigenvalues generally require generalized nonnormalizable states in this representation, while treating them as classical parameters is a different boundary choice. The symmetric formal Q_B=-(a^-1 Pi+Pi a^-1)/2 is not asserted to be a self-adjoint Weyl generator. The symbolic boundary oracle verifies all five commutators on a generic smooth test function, along with the band energy matrix entries in IX-05.

## Calibration and reaction are still physical inputs

The free spectral encoding selects a step duration Delta and hbar; the boundary sector selects a_ref and an allowed state/constraint interpretation. Their classical normalization gauge from CJ-05 cannot be broken merely by assigning them operator symbols. If hbar and a phase action difference were independently calibrated, an overall action scaling would generally change interference at fixed hbar, unlike classical field solutions; however no such measurement or native action phase has been derived here. IX-05 shows the signed source operations have a nonzero worst-case energy response in the band code. A closed local interaction would need to account for that work and produce independently normalized stress and boundary fluxes, then satisfy the two-region and directional calibration instruments of CJ-04. Do not infer an actual Newton or cosmological constant, a physical hbar, or quantum metric dynamics from this kinematical repair. The positive-coupling obstruction and affine algebra are disclosed within the explicitly declared boundary phase space; whether it survives gravitational constraint reduction and physical observation remains unverified.
