# FM-04–05 — Reacting expansion and a reciprocal Schrödinger path model

## FM-04. An independent Einstein–Hilbert realization of relaxing path order parameters

Construct a designed generally covariant scalar model with fields chi,theta,ell, theta a circle angle, and positive target kinetic metric diag(1,I_theta,I_ell). ell is a dimensionless log impedance parameter. Fix k,g,K>0, J>=0, C chosen in FORMS.md. Let

    V_total = k chi²/2-g chi cos(theta)-J sin(theta)+C
                  + K(cosh ell-1).

The last term is a chosen matching energy. It does not arise automatically from the previously derived wave-map or scattering action. Choose Lambda>0,kappa>0, units c=1, action

    S=int sqrt(-g)[(R_scalar-2 Lambda)/(2 kappa)
       - ((grad chi)^2+I_theta(grad theta)^2+I_ell(grad ell)^2)/2
       -V_total] d^4x.

The fields are classical order parameters; theta's path amplitudes are a calibrated representation, not a quantized spacetime or true quantum measurement. Positive kinetic and nonnegative potential imply classical DEC/NEC for the matter. On spatially flat homogeneous FLRW, metric ds²=-dt²+a(t)²dX², put phi=(chi,theta,ell), G=diag(1,I_theta,I_ell),

    E=dot(phi)^T G dot(phi)/2+V_total,
    P=dot(phi)^T G dot(phi)/2-V_total,
    ddot(phi)+3H dot(phi)+G^-1 grad_phi V_total=0,
    H=dot(a)/a=+sqrt((Lambda+kappa E)/3),
    dot(H)=-kappa dot(phi)^T G dot(phi)/2.

These equations follow from independent action variation and the expanding Friedmann constraint. Multiply the field equations by G dot(phi):

    dot(E)=-3H dot(phi)^T G dot(phi).
    d(a³ E)/dt=-3H a³ P.

No external damping agent is inserted: H depends on total stress and the last identity is covariant cosmological continuity. E is a homogeneous local density; do not equate it to conserved global energy in an expanding universe. Infinite spatial extent is idealized (or use a flat periodic spatial section).

Coercivity of V_total in chi,ell (theta compact), and positivity of Lambda ensure phi,velocities stay in a compact sublevel set, H bounded above and below by positive constants. The finite-dimensional autonomous smooth system extends to every t>=0. a(t)>0 and grows at least exponentially, and the remaining Einstein equation propagates by continuity. The omega-limit set of the reduced (phi,velocities) trajectory is compact/invariant; monotone E has a limit and is constant on that set. The energy identity then forces velocities zero throughout the invariant set, hence gradient V_total=0. This elementary LaSalle argument can be read as: any converging subsequence of shifted trajectories on a compact sublevel gives an entire limiting trajectory of constant E by continuous ODE dependence, so it is stationary.

For J<A0, initial E<C-J guarantees cos(theta) never vanishes, since at cos(theta)=0 the potential is >=C-J (ell and chi terms nonnegative). Each sign sector has exactly one critical point: chi=g cos(theta)/k, ell=0, and cos(theta)(A0 sin(theta)-J)=0, so sin(theta)=J/A0. Thus every such trajectory converges to its corresponding broken minimum with velocities zero and H->sqrt(Lambda/3). This includes J=0 for the classical angle field. For J>=A0 there is one global minimum; the other stationary point sin(theta)=-1 is higher, and initial E below its energy C+J excludes it, giving convergence to the balanced minimum by the same argument. At equality the minimum is degenerate, no exponential rate claimed. Exactly symmetric initial chi=0,theta=pi/2 with their velocities zero remains symmetric even with ell evolving; it need not choose a branch when the symmetric state is unstable. Finite deterministic symmetry breaking requires perturbation/initial asymmetry; no random quantum selection postulate. The fixed positive Lambda is a model assumption, not a proof of primordial inflation or its exit.

To compare with the FL-03 conservative junction, take source tension a_src>0 and output total T=a_src exp(ell), with T_L=T(1+cos(theta))/2, T_R=T(1-cos(theta))/2. Here a_src denotes impedance weight, not cosmic scale factor. For T_L or T_R zero use the limiting two-port graph with that side edge omitted. The static instantaneous scattering fractions are

    R=((a_src-T)/(a_src+T))²=tanh²(ell/2),
    eta_L=(1-R)(1+cos(theta))/2,
    eta_R=(1-R)(1-cos(theta))/2.

They sum to one with R. K(cosh ell-1)=2 K R/(1-R), so the stipulated matching potential strictly penalizes reflection. As the homogeneous model relaxes, ell->0 and reflected fraction goes to zero; for J<A0 the selected output approaches (1+sqrt(1-(J/A0)²))/2, and for J=0 unity. Zero reflection alone is not pure path: the symmetric control and J>=A0 both split equally while matched. This is a family of calibrated frozen-junction diagnostics on the evolving fields, not a combined dynamical junction action. Rapid time dependence, signal loading, travel delays, return phases and lateral stresses invalidate treating the frozen coefficient as a solved physical transmission. The matter potential includes selection and matching incentives by design; the actual geometry reacts to these fields but no localized rail spatial profile is derived. In particular the underlying homogeneous ansatz cannot display a narrow localized channel. FL-01/02 and AN-03/04 remain relevant for physical geometry and energy budgets.

## FM-05. Reciprocal Schrödinger–Heisenberg dynamics: what damping and mixing actually buy

A distinct finite hybrid model has classical carrier coordinate chi and momentum p, normalized quantum path vector c, and Hamiltonian expectation

    E=p²/2+k chi²/2+<c|H(chi)|c>+C,
    H(chi)=-J sigma_x-g chi sigma_z.
    dot(chi)=p, dot(p)=-k chi+g <sigma_z>-gamma p,
    i dot(c)=H(chi)c, hbar=1.

For gamma=0 these are reciprocal Hamilton/Ehrenfest equations and E is conserved by cancellation of the coupling terms. For constant gamma>0, dot(E)=-gamma p²; one may add a bath accounting variable with dot(E_bath)=gamma p², but that does not construct a microscopic reversible bath or covariant stress. The Schr equation along each trajectory is norm-preserving, the hybrid self-consistency is nonlinear, and constant operators obey dot(<O>)=i<[H,O]>. It is not a fundamental nonlinear quantum theory or the classical FLRW action above. The damping is a declared effective law, not derived gravity.

Write n=(x,y,m)=<sigma> on the unit Bloch sphere; n'=-2(J,0,g chi) cross n. In particular m'=-2J y and y'=-2(g chi x-J m). If 0<J<A0, E(0)<C-J, gamma>0, compact sublevel and energy argument as above force p=0 throughout any limiting invariant trajectory. Then k chi=g m constant, m'=0 implies y=0, and y'=0 implies g chi x=J m. Since the barrier keeps m nonzero, x=J/A0 and m has the initial sign with magnitude sqrt(1-(J/A0)^2). Thus the classical carrier and actual quantum path ray converge to the corresponding broken minimum (global phase irrelevant). For gamma=0 energy is conserved; if initially E>0, cannot converge to a zero-energy minimum with p=0. For J=0, sigma_z commutes with H so m is exactly conserved for all time, even with arbitrary carrier damping. The statically pure minima cannot generally be reached by this quantum evolution when the only inter-path mixing vanishes. This is an important order-of-limits obstruction: setting J=0 before selection is not equivalent to taking J->0 after relaxation at J>0. A gradual control schedule would require separate work and rate estimates; no autonomous adiabatic pure selection theorem. Finite numerical checks in receipt use a fixed gamma, with a conservation and zero-mixing control.

## What a real rail requires

The static quadratic form is a candidate energy landscape, not a derivation of native source-based physical couplings. Next choose operators from actual complementary winding, derive stiffness and spectral mixing from a local wave action on the reacting metric, and solve a spatially localized field configuration including controller and junction stress. Check signal-dependent loading, leakage, coherence and absolute non-fading gain on one cofinal chronology. Quantization of the full geometry and actual observer energy source remain OPEN. A positive kinetic scalar action still cannot supply a strict null flare-out throat under NEC (FL-05). No general ER=EPR or superluminal channel.
