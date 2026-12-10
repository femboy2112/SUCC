# IC-06–07 — Calibration survives nonlinear gravitation

## Exact dark symmetry and a nonzero bright reference

Use the actual local solutions of ACTION.md and NATIVE.md on a common regular compact domain. Work in the transported source block and initial-data normalized chart. At eta=0, the solution (g_0,Y_0,z_0,chi=0) is independent of theta; z_0 lies in the qubit |0> sector. This baseline is self-gravitating (unless epsilon=0) and has the nonzero terminal intensity proved in IC-05. Denote its terminal field intensity by A(t,x)=|P_N z_0|^2. The initial chi and normal derivative are zero.

At theta=0 the terminal port is sigma_x, so its expectation in qubit |0> is zero. For every eta, the very same solution chi=0 and z_0 solves all coupled equations. Uniqueness gives exact darkness, not an arbitrarily switched-off coupling. The same holds at any theta with sin(2theta)=0. Reversal eta->-eta, chi->-chi leaves the action and all other variables invariant. Reversal theta->-theta, chi->-chi and z->(I_clk tensor sigma_z)z also leaves the equations invariant since sigma_z O_theta sigma_z=-O_(-theta); initial state and derivative are unchanged under this latter qubit conjugation. Thus g,Y are even separately in eta and theta, chi odd in each, and z is even in eta (with the stated qubit transform in theta). These are exact comparisons through Einstein dynamics.

Differentiate chi in eta at eta=0. Its linearized wave equation on the SELF-GRAVITATING dark baseline is
    Box_(g_0) chi_1=A
with zero Cauchy data for the unit reference source; the derivative for any theta is sin(2theta) chi_1. This sign convention agrees with NATIVE.md, e.g. in conformal t,x chi_1,tt-chi_1,xx includes -e^(2sigma_0) A. Because A is nonzero on an open subdomain by IC-05, chi_1 cannot be identically zero there and on its causal development. If all its derivatives vanished everywhere in that domain, it would be constant on each connected component, equal to zero from initial data, contradicting the wave equation. Select a compact causal observation region where at least one null derivative is nonzero (or both orientations together with a positive smooth receiver weight). It is selected in the BRIGHT UNIT calibration before considering C, not by inspecting the actual pi signal. It need not be in a pure radiation vacuum; emitter stress can overlap the field and must be subtracted below. Finite propagation follows from the wave system: no arbitrary future source data are supplied.

## Relative perturbation estimates

Fix this finite aperture, positive epsilon and common regular compact observation domain. By IC-03 the family is smooth to every finite needed parameter derivative there, for sufficiently small eta uniformly on |theta|<=pi/4. Constants below are local bounds on those derivatives and metric norms. Parity in eta and exact darkness at theta=0 give in C^1

    chi(eta,theta)=eta sin(2theta) chi_1+R_chi,
    ||R_chi|| <= K_1 |eta|^3 |sin(2theta)|.

Proof: Taylor in eta with integral third-derivative remainder (even coefficient vanishes by parity), then apply the mean value bound in theta to that remainder, which is zero at theta=0 for every eta. The mixed fourth derivatives are bounded on the compact parameter set. Use |theta|<=pi |sin(2theta)|/4 on this interval. No division by C or lower bound on its magnitude is required. Similarly g-g_0 and Y-Y_0 are O(eta^2 theta^2) in C^1, since even in each parameter and vanish relative to baseline at either zero. This follows by two successive second-order integral Taylor formulas, using the bounded mixed fourth derivative. The transported emitter z-z_0 is O(eta^2 |theta|) in C^1 by even eta and dark zero theta, with the mixed third derivative bound. These are finite-aperture bounds with constants determined by the local Cauchy family, not uniform large-N claims. In particular geometry responds at second order to the virtual amplitude while the entire classical interaction remains reciprocal. The numerical test at large eta is not a proof that these small-coupling estimates have any particular numerical prefactor there.

Any relational observable defined with common initial-data normalized null labels or fixed smooth receiver conditions obeys exact parameter factorization
    Obs_selected(lambda,eta)=Obs_ref(lambda C,eta)
by IC-04. This includes the full geometry. Raw metric components in that chart can have zero or indefinite second response, however; factorization alone supplies no positive reference. A coordinate-dependent metric difference is not a calibrated physical curvature measurement. The next construction gives a positive paid observable.

## The gravitational instrument (IC-07)

Use the two radial null directions k_v=e^(-2sigma) partial_v and k_u=e^(-2sigma) partial_u, affinely tangent to their respective rays with scale fixed at the initial curve sigma=0. This follows from Gamma^v_vv=2sigma_v and the analogous u equation. Match ray labels at the initial curve and use the same coordinate window or an independently specified relational receiver window; the scalar and emitter derivatives must be measured in the same local null directions. For either direction, Ricci contraction on the full solution gives exactly

    D_k = r^2 [Ric(k,k)-kappa K(Y)(kY)^2-2kappa |k z|^2]
        = kappa r^2 (k chi)^2.

The cosmological term, all potentials and the magnetic base stress vanish on a radial null vector; the emitter's kinetic term does not. The subtraction is essential and requires separately calibrated matter readout. Its validity uses the full equations, NOT a stress defined as an Einstein tensor. On a nonzero reference ray, knowing both independent total null stress and curvature could calibrate kappa as in TR-10; here kappa is a supplied parameter shared across all comparisons. No physical kappa or energy-unit derivation.

Choose nonnegative smooth weights w_k of compact support on the already selected common observation domain in initial-data calibrated labels, positive where the corresponding chi_1 derivative is nonzero. For example integrate dt dx with coordinate weights fixed by the chart; alternatively a positive geometric volume density may be included, in which case its change is also paid below. Define the scalarized observation
    D_total(theta,eta)=sum_k integral w_k D_k dt dx >=0,
    Q= kappa sum_k integral w_k r_0^2 (k_0 chi_1)^2 dt dx >0.
The background r_0,k_0 here belong to the actual dark self-gravitating clock baseline, not the naked CJ-02 exterior. The calibrated Q is independent of the selected arithmetic signal. Define an energy vector q(theta,eta) in the fixed real Hilbert direct sum of two L2 receiver channels, with entries sqrt(kappa w_k) r k chi. The previous C^1 relative estimates and smooth metric dependence give
    ||q - eta sin(2theta) q_1|| <= K_2 |eta|^3 |sin(2theta)|,
    ||q_1||^2=Q.
In particular the changed r and k multiplying the small field derivative are included, not ignored; their errors are bounded by O(eta^2 theta^2). With optional positive geometry density the same smooth argument applies. Choose nonzero eta small enough that eta^2 K_2 <= rho sqrt(Q) for some fixed 0<rho<1; this is possible on each fixed aperture. It follows by the triangle inequality that

    (1-rho)^2 sin^2(2theta)
       <= D_total(theta,eta)/(eta^2 Q)
       <= (1+rho)^2 sin^2(2theta).

Thus the calibrated null curvature response cannot become falsely dark due to gravitational feedback, even for arbitrarily small C. The constants may deteriorate with N or shrinking observation window; no uniform sensitivity is inferred without paying calibration. For fixed eta satisfying the bound, the reference curvature Hessian is positive: D_ref''(0) >= 8 eta^2 Q(1-rho)^2 (lambda is the angle in the C=1 reference). By exact factorization and the chain rule,

    D_selected''(0) / D_ref''(0) = C^2.

This is an EXACT statement through full local nonlinear Einstein dynamics, not just a perturbation identity on a fixed metric. A matched signed field projection onto q_1 retains the sign of sin(2theta) at this tolerance; the positive curvature response alone is deliberately even and cannot distinguish sign-reversed histories. Physical stress remains a quadratic quantity, not a virtual extra matter sector.

At lambda=pi/4 and theta=lambda C, use C^2<=sin^2(pi C/2)<=pi^2 C^2/4. Thus actual finite-strength curvature, normalized by eta^2 Q, is bounded above and below by fixed positive multiples of C^2. One may also use the actual finite-strength BRIGHT readout D_ref(pi/4,eta)>0: the comparability constants become ((1-rho)/(1+rho))^2 and ((1+rho)/(1-rho))^2 pi^2/4. A signed matched field readout is optional for the normality decision because TT-09 uses only cosine means; it is required for general phase reconstruction.

For actual C=C_(B,h) of the raw detuning, sum over harmonics with w_h=3/(pi^2 h^2), h nonzero. By TT-09 and DF-02,
    sum_h w_h [D_selected,h''/D_ref,h'']=6 J(tilde nu_B^+).
Hence along dyadic shells the left hand side tends to zero iff pi is base-16 normal. A growing finite harmonic bank with H_B->infty and tail <=6/(pi^2 H_B) suffices for the curvature-Hessian criterion. Likewise the fixed-strength normalized detector gives the equivalence with uniform rho<1 and aperture-specific bright normalization. Actual measured errors must vanish in the normalized weighted statistic. The amplitude epsilon, clock frequency, eta, receiver aperture and resource costs must be calibrated for each B; their raw weakening cannot establish decay. The same-forcing changed-seed lock still has C->1 and is bright. Omitted harmonics, primordial clock only, or a failed receiver can give a false pass. No arithmetic decay theorem has been supplied.

## Scope of the gravitational bridge

IC-07 is a local, full coupled Einstein-matter curvature readout with exact stress exchange and source-derived finite programmed phase. It is not a statement that raw Hawking mass change equals the oscillator energy, that curvature alone reveals signed phase, or that an event horizon forms. Emitter field and chi can overlap, and the paid matter subtraction is a real observation/access debt. The proof uses actual native K,V,Z_m without changing them, but the emitter's positive mass matrix and port are still chosen constitutive inputs. The strongest unproved remaining target is an interaction law derived from the arithmetic carrier itself with cofinal energy-normalized observation and actual selected cancellation. The nonrelativistic particle observer in DF-04 has not been fully identified with this local relativistic multiplet; doing so with a localized dynamical center and exact proper-time history is a distinct research problem.
