# IX-09. The local-driver obstruction and paid spectral leakage

This addresses the next gate in IX-02/05: can an ordinary localized field interaction supply the required encoded arithmetic kick while leaving the exact finite-band representation intact? We prove a restricted no-go and quantitative approximation constraint on the same CJ-02 exterior. No claim about all interacting quantum field theories, gravity-changing drivers, or all possible encodings.

Let A be the direct sum of the spatial operators A_l of IX-01 on H_1=L2(R_s x S^2,ds dOmega), after the parent rho rescaling. In angular coordinates its positive quadratic form on test functions is
    <u,A u>=integral [|partial_s u|^2+(F/rho^2)|grad_S2 u|^2
                     +(F mu^2+rho_ss/rho)|u|^2] ds dOmega.
All coefficients are smooth on the exterior; the last coefficient is nonnegative by CJ-06. For a finite closed frequency band 0<omega_1<omega_2 define P=1_[omega_1^2,omega_2^2](A). IX-02's exact one-particle code is contained in this spectral subspace with omega_1=2pi/Delta, omega_2=4pi/Delta. For a compact radial interval C=[s_1,s_2], let M_C multiply by its indicator (all angular directions included).

## 1. No nonzero compactly supported band vector (paper proof)

First work in one angular channel. Suppose a band vector u is supported in C. Spectral boundedness puts it in the domains of all powers of A_l. Its powers A_l^k u are also supported in C, by locality of the distributional differential operator. Their closed span is nonzero if u!=0, invariant under the bounded restriction of A_l to the band, and all its vectors remain supported in C. The unit ball of this cyclic subspace has bounded H1 norm: ||v'||^2<=<v,A_l v><=omega_2^2||v||^2. Restriction to C and Rellich compactness make the unit ball precompact in L2. Hence this cyclic subspace is finite dimensional (an infinite orthonormal sequence would have no convergent subsequence). Its self-adjoint A_l restriction has an eigenvector, contradicting IX-01's no-point-spectrum theorem. Thus u=0. A full band vector supported in C has every angular component similarly band-limited and supported there; all components vanish.

This uses locality of the differential operator and the proven lack of point spectrum, not an assumed Paley–Wiener formula for the curved metric.

## 2. Quantitative concentration bound (paper proof)

M_C P is compact, including all angular labels. Indeed band norm bounds give an H1 bound on C x S^2 by the form above: F/rho^2 has a positive minimum on any fixed finite interval C inside the exterior. Rellich on this compact cylinder yields compact restriction to L2(C x S^2), followed by extension by zero. Therefore
    c_C=||M_C P||=||P M_C||<1.
If its norm were one, the compact operator would attain it on a unit vector; both projections would then preserve that norm, producing a nonzero band vector supported in C, impossible. The use of all angular labels is legitimate because of the positive local angular coefficient; it would fail to give a uniform estimate if C reached infinitely far toward the horizon.

For any v supported in C,
    ||P v||<=c_C||v||,
    ||(I-P)v||>=sqrt(1-c_C^2)||v||.
When c_C>0 this gives the equivalent lower bound sqrt(c_C^-2-1)||P v||. For any desired band vector w and any such v, orthogonal support projection gives
    ||v-w||>=||(I-M_C)w||>=sqrt(1-c_C^2)||w||.
The constant is model/region/band dependent, not claimed numerically evaluated here. A simple explicit estimate for short regions is c_C^2<=min(1,2 omega_2 |C|): for a band vector the radial L2(S^2)-valued function satisfies sup_s||u(s)||^2<=2||u||||partial_s u|| by integrating the derivative of its squared norm. Integrate on C and use the form bound. Strictness for arbitrary finite C is supplied by compactness and the no-support lemma, not this short-interval estimate. There is no uniform positive gap asserted as the interaction region grows or approaches the horizon.

## 3. Exact finite-duration local implementation is obstructed

Compare free propagation of the probe on the parent fixed metric with a linear classical KG perturbation supported in a finite time slab and a fixed compact radial interval C0 (e.g. a smooth time-dependent local potential). Assume well-posed causal equations and identical initial data before the slab. Outside the driver's support the operator agrees with the free KG operator. The difference between the driven and free solutions solves the free wave equation with zero initial difference and forcing supported in the driver region (move the local differential perturbation acting on the driven solution to the right-hand side). Finite propagation for the normally hyperbolic free equation implies that at the final time the difference of both rescaled field configurations and their time derivatives is supported in a compact radial interval C, obtained by enlarging C0 by the elapsed Killing-time duration in the s coordinate. Indeed the metric in (t,s) is F(-dt^2+ds^2)+rho^2 dOmega^2, so causal propagation has |ds/dt|<=1. This is a statement of domain of dependence on the fixed exterior, not instantaneous propagation of the positive-frequency square root.

If both final states are positive-frequency and spectrally supported in the same finite band, their configuration difference is a band vector. It is compactly supported, hence zero. The same applies to the momentum data (or follows from positive-frequency relation). Thus any such driver that returns the code to the exact band can implement only the free final evolution on those inputs. In particular it cannot implement a nontrivial arithmetic translation kick of IX-02 while staying exactly in the specified finite-band representation. This includes instantaneous multiplication by a compactly supported phase perturbation as a simpler case: (V-I)u is compactly supported, and if V preserves the band then it is zero. The general argument concerns linear, causal local field evolution on the fixed geometry with finite spacetime support; it does not rule out arbitrary interacting Fock-space operations, infinite-support devices, changing geometry, different unbounded-band codes or approximate control with leakage.

## 4. A paid fixed-character witness on the authentic odd clocks

The normalized positive-frequency amplitude can be converted to rescaled classical configuration by u=A^-1/4 psi (fix this conventional overall normalization). On the band this map and its inverse are bounded:
    omega_2^-1/2 ||psi||<=||u||<=omega_1^-1/2 ||psi||.
Choose the freely arriving code amplitude from the arithmetic superposition psi=(chi_(1/2)+chi_8)/sqrt(2) via J_1 (precompensate the free interval at initial time if needed). Under the authentic kick T_(a_n), on odd n the first phase tends to -1 and the second to +1 by IX-04, so |<psi,T_(a_n)psi>|->0 on odd clocks. This is a relative-phase witness, insensitive to a single global phase. For any real phase theta,
    ||exp(i theta)T_(a_n)psi-psi||>=sqrt(2-2|<psi,T_(a_n)psi>|).
The target final configuration change w_theta, obtained by applying the bounded conversion to these two code amplitudes, is a band vector with norm at least omega_2^-1/2 times the right-hand side. Any local driver in the specified region gives a configuration difference v supported in C. Hence for every theta its configuration error against the desired kick is at least
    sqrt(1-c_C^2) omega_2^-1/2 sqrt(2-2|<psi,T_(a_n)psi>|).
For fixed C and band this has a strictly positive lower limit along the actual odd clocks. This is a classical rescaled configuration-norm error bound, NOT a measured quantum channel diamond norm or a universal error for arbitrary interactions. It rules out an increasingly accurate approximation in this fixed-region, fixed-duration, exact target encoding even when arbitrary amplitudes of the allowed drivers are used. A growing region/time, a changing code, leakage/decoding scheme, or genuinely different coupling is necessary to escape this specific bound. In addition, the work of IX-05 must still be accounted for; locality and energy are different obstructions.

Validation: locality_probe.js checks an exact finite-field Fourier analogue of the no-support statement. Over F_97 with a primitive order-16 root, evaluations of k contiguous Fourier monomials at k distinct cyclic nodes have rank k (Vandermonde after row factors). Removing one evaluation drops rank to k-1. 384 full-rank checks, 384 rank-defect controls and 9792 exact phase shifts passed. This is only finite rank calibration, not a real Hilbert spectral-concentration calculation. Native_probe independently checks the actual odd-clock character relation, and the continuum theorem is proved above. No c_C numerical evaluation, local field control experiment, full interacting QFT simulation, or local BBP action is claimed.

Ledger: IX-09 DISCLOSED for the declared fixed-background linear driver and bounded spectral aperture. Exact local implementation and arbitrary accuracy with a fixed compact driver region are REFUTED within that model. A growing-support/approximate code design, physically calibrated driver with reaction, and renormalized dynamical gravitational backreaction remain OPEN. This is a constructive obstruction pointing to a necessary design choice, not an assertion that local quantum gravity is impossible.
