# DF-04–05 — A positive autonomous observer–history–wave interaction vertex

## Domain and assumptions

Take finite internal Hilbert space (including history clock and data) with positive H=H_hist(lambda), and Hermitian O of norm <=1. Optional constant commuting internal energy adds only a global phase on the selected block. A classical material center X in R^3 has mass M>0 and canonical P. A real massless scalar field phi on R^3 with canonical momentum pi_f lives in the energy space dot H^1 x L^2 (completion of compact smooth data for the gradient norm). Set wave speed 1; this is a nonrelativistic finite-size effective observer in a fixed inertial frame, NOT a fully local relativistic QFT or a covariant worldline point limit. Its spatial port is a smooth real f in C_c^infty(R^3), translated f_X(x)=f(x-X). Assume f nonzero, and for the explicit bright lower bound choose nonzero integral. Let
    F=||f||_2, G=||grad f||_2, c_f=||(-Delta)^(-1/2) f||_2.
The last is finite in 3D (near Fourier origin |k|^-2 is integrable, rapid high-frequency decay). Use unitary Fourier convention. Let z be a normalized internal amplitude, s=<z,O z>, I_X=<f_X,phi> (real pairing, defined by Sobolev duality). eta is a real calibrated interaction parameter independent of lambda. Initial field and field momentum zero; center X(0)=X0, P(0)=P0; fixed normalized history input z(0). Initial-state energy is supplied, not created by information.

## DF-04. Single reciprocal Hamiltonian

The autonomous total Hamiltonian is
    H_tot=P^2/(2M)+<z,H z>+E_f+eta s I_X+eta^2 c_f^2/2,
    E_f=(||pi_f||^2+||grad phi||^2)/2.
The last constant is a convenient energy zero; Cauchy and |s|<=1 give
    E_f+eta s I_X+eta^2 c_f^2/2
       >= ||pi_f||^2/2+(||grad phi||-|eta|c_f)^2/2 >=0.
Thus H_tot>=0. The constant is not a separately gravitating field energy in a future covariant model.

Use action integral dt [P.Xdot+integral pi_f phidot dx+(i hbar/2)(z^* zdot-zdot^* z)-H_tot]. Independent variations give
    Xdot=P/M, Pdot=-eta s grad_X I_X,
    phidot=pi_f, pi_fdot=Delta phi-eta s f_X,
    i hbar zdot=(H+eta I_X O) z.
Normalization conserved. Every source has reciprocal reaction. In particular the field is NOT a prescribed pulse, its source is the actual evolving internal history expectation, and the clock receives the actual field backreaction. The support of the source is X(t)+supp f; the field propagates within its ordinary wave causal cones. Simultaneous smearing over the finite material port is an effective nonlocal-in-space constitutive term; it does not establish relativistic microcausality. For bounded initial subluminal speed and sufficiently small eta on a finite horizon the below path bounds keep speed subluminal; no universal speed limit from P^2/(2M).

Conservation: dH_tot/dt=0 by Hamilton equations, or differentiate each term. The internal derivative of <z,H z> cancels eta I_X sdot; field derivative is -eta s <f_X,pi_f>; particle kinetic derivative is -eta s Xdot.grad_X I_X. The remaining interaction derivative cancels both. Total momentum
    P_tot=P-integral pi_f grad phi dx
is constant. Field momentum derivative is eta s integral f_X grad phi by integrating free wave divergence terms; grad_X I_X=integral f_X grad phi. Thus it cancels the center recoil. This is genuine momentum balance, not merely an internal canonical change. It may be zero for symmetric data; no guaranteed nonzero recoil for every word.

Existence on every finite time interval in the indicated energy norm: write the wave equation as free isometric energy-space evolution plus Duhamel forcing (0,-eta s f_X); z finite-dimensional Schrödinger integral and X,P ordinary integral equations. f_X and its derivatives are Lipschitz in the required L2/dual norms on bounded sets (indeed uniform by translation and smooth compact f). The pairings I_X,grad_X I_X are continuous in energy norm; the RHS maps are locally Lipschitz. Picard contraction on a sufficiently short interval yields a unique mild solution. Norm and energy/recoil estimates below bound every coordinate on any finite interval, and Lipschitz constants are uniform on those bounded sets, giving continuation. For the smooth initial zero field and smooth compact source, regularity by differentiated free-wave Duhamel on finite intervals justifies the conservation calculations; alternatively approximate smooth data. Norm preservation follows from Hermiticity along the actual path. Smooth dependence on finite parameters lambda,eta follows by the same integral equations, differentiating locally and solving the linear Volterra equation; derivatives through order four are available with smooth f and gate family, on each fixed finite horizon. No coupled Einstein or quantized field existence claim.

## DF-05. Absolute finite-aperture reaction estimates

Let z_free(t)=exp(-itH/hbar)z(0), X_free=X0+P0 t/M, s_free=<z_free,O z_free>. Write y=(grad phi,pi_f) with energy norm ||y||, and y1(t) the free wave Duhamel response to source -s_free(t) f_(X_free(t)) (without eta). Let S denote free wave evolution on energy data. All norms below concern fixed finite horizon t<=T, not uniform in growing N.

Duhamel and |s|<=1 give ||y(t)||<=|eta| F t. Also |I_X|<=c_f ||y|| and ||grad_X I_X||<=F||y||. Hence
    ||z-z_free||<=eta^2 c_f F t^2/(2 hbar) = Z(t),
    |P-P0|<=eta^2 F^2 t^2/2,
    |X-X_free|<=eta^2 F^2 t^3/(6 M).
The first follows using the unitary propagator of either exact or free Hermitian evolution and integral of |eta I_X|. A clock event whose free probability is one has failure probability <=||z-z_free||^2 (projection onto its orthogonal complement). At TT-03's terminal time this is O(eta^4), not a first-order clock cost. This is distinct from the exact free history-clock independence.

Since |s-s_free|<=2||z-z_free|| and ||f_X-f_Y||_2<=G |X-Y|, subtract the linear response. The result is
    ||y-eta y1|| <= |eta|^3 K(t),
    K(t)=c_f F^2 t^3/(3 hbar)+G F^2 t^4/(24 M).
Proof: integrate |eta| [F |s-s_free|+|s_free|G |X-X_free|] using the above bounds. Also ||eta y1||<=|eta| F t, so
    |E_f-eta^2 ||y1||^2/2|<=eta^4 F t K(t).
These are nonperturbative finite-time inequalities, not merely formal O symbols. Positive field energy is supplied by total observer/internal/interaction energy; the local clock can be disturbed even while the logical register coordinate is protected.

## Relative error and exact dark solution

Suppose s_free(t)=S0 a(t) with |a(t)|<=1, S0 in [-1,1] (terminal clock readout of CALIBRATION.md). Put L=2 eta^2 F c_f/hbar, A_T=cosh(sqrt(L) T). Norm error of z is <=|eta|c_f/hbar integral_0^t ||y(u)||du. Hence e(t)=||y(t)|| obeys
    e(t)<=|eta| F |S0| t+L integral_0^t (t-u)e(u)du.
Iterate the nonnegative Volterra kernel on a finite interval; remainder bounded by sup e (L T^2)^k/(2k)! ->0. Summing gives e(t)<=|eta|F|S0| sinh(sqrt(L)t)/sqrt(L) (limit t when L=0), <=|eta|F|S0| t A_T. Repeat the preceding three reaction estimates with factor |S0| A_T. Then
    ||y-eta y1||<=|eta|^3 |S0| A_T K(t),
    clock failure<= |S0|^2 A_T^2 Z(t)^2
at a free perfect arrival. This follows without any lower bound on |S0|, using |s| and |s_free|<=1 for the mechanical/source-shift factors. In particular S0=0 implies y=0, z=z_free, P=P0 exactly, by uniqueness (or Volterra bound). Dark signal is not produced by a disappearing actuator; the same calibrated coupling remains present.

This relative bound is the critical protection against false vacuum from detector backreaction. A fixed aperture has finite positive calibration; the eta required for a prescribed relative error may shrink with N/T, and the absolute signal may become hard to measure. Normalize and pay detector precision; never infer decay from unnormalized small eta. The result is separate from any theorem asserting bounded cumulative energy over infinitely many fresh runs.

Calibration replay in VALIDATION.md: finite periodic two-wave-mode analogue of the full reciprocal ODE (not a simulation of the continuum). It evolves the actual nonlinear coupled internal clock, scalar mode coordinates and moving center, compares against independent Simpson quadrature of the free-source solution, tests zero and near-zero signal, bright, opposite sign, moving and stationary preparations. No external driving waveform supplied to the coupled integration.
