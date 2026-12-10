# IC-05 — Realizing the autonomous history clock as a covariant wave clock

## What changes relative to TT-03

TT-03 is a finite first-order Schrödinger history Hamiltonian with exact transfer at t*=pi/(2J) in hbar=1 units. A genuinely local relativistic complex scalar field is second-order in time. It is incorrect to identify its arbitrary solutions with the exact first-order clock. The present encoding instead uses the positive mass operator Omega=m+H_clk (or its physical history dressing) and initializes positive-frequency normal data. In homogeneous flat spacetime and no spatial gradients, z(t)=exp(-it Omega) z(0) is an EXACT solution of z_tt+Omega^2 z=0 with those data. The m term is a common phase. Thus homogeneous free evolution exactly realizes TT-03, while spatial localization, metric redshift and feedback must be paid.

We prove a finite-aperture approximation on the actual native geometry, then stability for a sufficiently dilute coupled source. No physical high-frequency continuum limit, efficient infinite gate encoding or global exact clock is claimed.

## Native background estimate

Fix finite N, fixed compact radial coordinate patch away from the horizon, smooth compact profile a(R), and take m=J m_*>0 with fixed m_*. In the normalized native conformal chart of NATIVE.md, initial sigma=0, sigma_t=r_t=0 and r>0. On a sufficiently short smooth compact slab the bounds
    |sigma(t,x)|<=C t^2, |r_t(t,x)|<=C t
and bounded r_x/r, derivatives of sigma, etc., follow by smoothness and the initial data. Constants here depend on the fixed native patch and profile, not J. Let Omega=J B_N, with B_N=m_*I+H_clk/J fixed positive matrix. Work first with a test emitter on the FIXED native metric and eta=0. Write A(x)=a(R_native(0,x)). The exact linear equation is
    z_tt-z_xx+2(r_t z_t-r_x z_x)/r+e^(2sigma) Omega^2 z=0.
The comparison
    z_app(t,x)=epsilon A(x) exp(-it Omega)e_0
has the same initial value and normal derivative, as sigma=0 at t=0. Substitution gives residual
    (-A''-2r_x A'/r) epsilon exp(-it Omega)e_0
    +2r_t/r partial_t z_app+(e^(2sigma)-1) Omega^2 z_app.
For t<=T=pi/(2J) these terms have L2 norm bounded by C_N epsilon uniformly in large J: the last two terms have factors t J and t^2 J^2. The profile and coefficients are smooth, support can be chosen within a larger native patch and a fixed smaller receiver domain considered by finite propagation. For an energy proof, extend the smooth coefficients with bounded derivatives, r positive and e^(2sigma)>0 across a larger spatial interval or the real line; the exact solution on the desired common causal domain is unchanged. The extension may be chosen to preserve the stated time bounds. There is no imposed reflective boundary in the local proof.

Let w=z-z_app. Its initial data vanish. Use the time-dependent positive energy
    E_w=1/2 integral [|w_t|^2+|w_x|^2+e^(2sigma)|Omega w|^2] dx.
Multiplication of the inhomogeneous equation by w_t, spatial integration by parts, and Cauchy–Schwarz give
    d sqrt(E_w)/dt <= C sqrt(E_w)+C_N epsilon.
For instance the mass coefficient derivative is bounded by 2|sigma_t| times its own energy; the first-derivative terms are controlled by the kinetic terms. Constants are independent of J on the stated slab. Smooth approximation or the integrated inequality handles E_w=0. Gronwall yields sqrt(E_w(T))<=C_N epsilon/J, and the lower mass gap m_* J yields
    ||z(T)-z_app(T)||_2 <= C_N' epsilon/J^2.
The norm is a spatial L2 amplitude norm, not a probability norm. It may be converted to slice-volume L2 on a compact receiver region because the weights are uniformly bounded above/below there.

At T, TT-03 gives z_app(T)=epsilon A(x) times a scalar phase times |N_clk> tensor |0_L> in the transported reference. In the physical dressed frame it contains exactly W_N e_data, so the logical gate output is correct in this reference. On a receiver interval I with ||A||_(L2(I))>0, the normalized integrated terminal intensity
    P_term= integral_I |P_N z|^2 dVol / integral_I |z|^2 dVol
obeys 1-P_term=O_N(J^-4). More explicitly if the error in dVol norm is <=epsilon b_J and the reference norm is epsilon a_J, with a_J bounded below and b_J<=C_N J^-2, then 1-P_term<=b_J^2/(a_J-b_J)^2. This is an intensity ratio, NOT a Born completion probability of a quantized relativistic clock. No limit J->infty at fixed physical energy is claimed: mass energies scale with J, initial energy density scales as epsilon^2 J^2 times finite aperture factors. Increasing J without reducing epsilon can gravitate strongly. The resource bounds of TT-03 still apply to its internal gates.

## Transfer to the self-gravitating dark/reference baseline

First select J large for the desired finite target clock error on the regular native slab. Then hold J,N fixed and choose sufficiently small epsilon. The exact constraint solution IC-02 differs smoothly from native at order epsilon^2 on the compact annulus. For z=epsilon w the full eta=0 Cauchy equations have smooth epsilon dependence, and at epsilon=0 the metric is the native solution and w is the fixed-background test solution with the scaled initial profile. The local continuation statement IC-03 gives existence on the same smaller compact slab for small epsilon. Smoothness and the sign symmetry epsilon->-epsilon (in scaled variables) imply the metric and scaled field differ from their epsilon=0 values by O_J(epsilon^2) in the common conformal chart on that slab. The initial radial coordinate x depends on epsilon but converges smoothly with the same anchor by the initial ODE; this is part of the data comparison. Consequently the nonzero terminal intensity persists, and any finite tolerance achievable in the native comparison is preserved up to an arbitrarily small paid additional error. The order of choices matters.

For eta small and arbitrary theta in the compact calibration range, continuity of the full interacting solution in the same norm preserves this terminal-intensity calibration on the common slab. More sharply CALIBRATION.md derives relative field and emitter perturbation bounds in eta on fixed aperture. Free clock exactness is not used to establish the gravitational detector identity; only the existence of nonzero terminal population is needed for a nonzero reference source. At eta=0 the positive-frequency setup gives terminal population on an open region before or at T, and by continuity before T. This is enough to select a finite causal receiver with nonzero response. No physical measurement of energy at future t is used to generate the gate at past t.

Numerical replay uses a finite moderate J and a constraint-adjusted, nonzero epsilon source rather than the theorem's ordered small-parameter limits. Its terminal field intensity is about .999607 in the central window. The result is an observed discretized amplitude fraction with a paid clock choice, not exact unit probability or a rigorous continuum error enclosure.
