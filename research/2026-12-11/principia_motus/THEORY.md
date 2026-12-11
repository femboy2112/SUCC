# MO-01–07 — A dynamic rather than prescribed momentum charge

## MO-01. Reciprocal dragged equilibrium

Finite complex carrier space, regarded as a real symplectic space with each complex coordinate a pair of real coordinates; real canonical inner product Re<.,.>. Let A real positive definite, b a fixed real vector. Set f(X)=exp(iX) A^-1 b. X is a dimensionless phase coordinate (on line or circle), P its canonical conjugate. In declared dimensionless units M>0 and

    H=sqrt(M²+P²)+1/2||pi||²+1/2<q-f(X),A(q-f(X))>.

The positive square is the FM-02 reciprocal carrier term plus constant counterterm 1/2<b,A^-1 b>; no X-dependent external drive. The mass-like kinetic dispersion is a supplied Hamiltonian function, not proof of a Lorentz-covariant physical coordinate. The talisman is represented by the coupling rule, not by an independently moving material field or a new energy supply. Hamilton equations (v=P/sqrt(M²+P²)):

    X'=v, P'=Re<q-f,A f_X>, q'=pi, pi'=-A(q-f).

Write E_O=sqrt(M²+P²), E_C=H-E_O. Direct differentiation gives E_O'=vP', E_C'=-vP'. Complete autonomous energy conserved. Because A>0 and f bounded, energy bounds P,pi,q; X' bounded. Smooth ODE extends globally at each finite aperture. No uniform control across increasing aperture (A^-1 can grow). The simultaneous rotation X->X+alpha,q->exp(i alpha)q,pi->exp(i alpha)pi gives the exact conserved canonical charge

    J=P+Im<q,pi>.

Indeed d Im<q,pi>/dt=Im<q,A f> = -P'. This is a Noether charge for the declared internal phase symmetry. Mechanical spatial momentum and physical stress are NOT derived. The observer's bare P is dynamic, not conserved by itself. A cyclic neutral transducer can mediate work; a real talisman with its own stress/energy and reaction must be included in a physical realization.

## MO-02. The native BBP drag instrument

Initialize X=0,P=P0,q=f(0),pi=0, i.e. equilibrium displacement but no carrier velocity (a genuine preparation cost, not an automatic reset). Then P'(0)=0, q'(0)=0, and

    P''(0)=-v0 ||A^1/2 f_X(0)||² = -v0 <b,A^-1 b>.

Thus for v0 nonzero the sign-normalized initial force derivative D=-P''(0)/v0 is a positive susceptibility, and E_C(t)=v0² D t²/2+O(t³) for each fixed finite aperture. At v0=0 this preparation is stationary; do not divide by zero. This is an actual reciprocal Hamiltonian signal, not a prescribed phase readout.

Use native address graph L of MT-01 (successors and all declared divisor arrows, parallel labels retained), N=2B-1 and mu>0, A=(L+mu I) tensor I_16. On shell n=B..2B-1 let v_n=floor(H_n {U_n})/H_n, H_n=lcm(3,odds<=2n-1), U_0=0,U_n=16 U_(n-1)+r(n), four literal poles as in proof spine. At shared origin u put F_n=|floor(16{v_n+u})>-1/16 sum_j|j>, phi_B=B^-1/2 sum_(shell)|n>F_n; zero elsewhere. Choose calibrated b=sqrt(N mu/B) phi_B, real in digit basis. This uses actual cofactor and actual graph; the scaling, mu, phase coordinate X, shared origin, kinetic normalization and initial field preparation remain supplied. By MT-04 root-star gap L>=I-P_const,

    p_B(u) <= D_B(u)=(N/B) mu <phi_B,A^-1 phi_B>
      <= p_B(u)+(N/B)(15/16) mu/(1+mu),

where p_B(u)=||B^-1 sum F_n||². The normalized initial force derivative can therefore serve as a calibrated detector of the canonical primitive tent. Averaging independent equally weighted shared origins and choosing mu_B=1/B yields O(1/B) error; mean D_B->0 on covering dyadic shells iff pi base-16 normal by the proof spine. Fixed origin is not necessarily the full tent. This is a new mechanical realization of the existing equivalence, not new selected cancellation. A constant-lock cloud has p_B=15/16, remains bright. Probe records selected finite shells and constant lock at u=0, so values differ from origin-averaged p_B. No cofinal resets, physical force calibration or finite-energy measurement duration derived. If gain, v0, or aperture-normalization deteriorates, raw drag can go dark on a lock.

Preparation debt: ||f||²=<b,A^-2 b>; its constant-sector contribution is p_B(u)/mu, because ||P_const phi_B||²=(B/N)p_B(u). Thus at a fixed nonzero lock bias and mu->0 the required equilibrium displacement norm diverges, even though the shifted potential calls it zero energy. In an unshifted bare elastic field its energy is <b,A^-1 b>/2, paid against the linear coupling and counterterm. This does not itself prove physical energy divergence or bound the actual trajectory. Must distinguish dressed versus bare energy and derive physical stress rather than simply subtracting a reference. The static counterterm is constant in X but aperture-dependent. A field instantiated once at each aperture does not supply a single ongoing observer trajectory.

## MO-03. Drag does not imply radiation

For constant speed v with |v|<1 and v² outside spectrum(A), set

    X=X0+vt, P=Mv/sqrt(1-v²),
    q=exp(iX) a, pi=i v q, a=(A-v² I)^-1 b (real).

Then q''=-v² q=-A(q-f), and P'=0 because q-f and f_X are rotated real and imaginary vectors, respectively. Thus exact co-moving dressed solutions have no net power transfer and can advance without bound on the line. A nonzero coupling and a moving equilibrium do not imply irreversible work, radiation or scrambling. For a prescribed constant speed at resonance v²=lambda_j with projection b_j nonzero, the forced oscillator has a secular term proportional to t exp(i v t); its energy cannot remain bounded. The autonomous finite-energy model cannot sustain that resonant prescribed motion indefinitely. No theorem that a particular trajectory reaches resonance or relaxation; the finite system can return energy. Continuous spectrum/escaping ports, irreversible or spatially outward energy, and reaction of observer are separate work. The rotating phase is a finite coordinate representation, not a spacetime wave cone.

## MO-04. Finite momentum reservoir and the cost of a radix clock

In MO-01 nonnegative excitation energy E_C and rest energy M imply E_C(t)<=H_initial-M, a uniform finite reservoir within each finite system. For an extension with actual escaping nonnegative energy E_esc(T) monotone (no double counting), positive remaining energy, and no external supply, conservation gives E_esc(T)<=E_initial-M. Infinite continuation is possible only if the integrated escaping flux is finite; a positive lower bound per clock or constant positive power cannot persist. Returning energy is not escaping radiation. This statement does not assume that energy in a finite oscillator is irreversible.

In the distinct 2D conformal vacuum ray-map model of LIMINIS, let p'>0, K=-p''/p', flux F=hbar C/(24pi)(K'+K²/2), C>0. If K tends to zero at both endpoints of the full line, ordinary F integrable and K square integrable, then

    E_rad=hbar C/(48pi) int K² du.

For any disjoint consecutive clock intervals I_j with duration Delta_j and actual redshift ratio p'(u_j)/p'(u_(j+1))=16, integral K over I_j equals log16. Cauchy-Schwarz gives

    E_rad >= hbar C (log16)²/(48pi) sum_j 1/Delta_j.

This is a necessary clock-budget inequality. A fixed cadence cannot realize infinitely many such logarithmic redshift increments from finite right-moving radiative energy. Slowing cadence with summable reciprocal durations is allowed by this necessary bound, not sufficient for a physical solution. This condition concerns redshift p', not directly the gap U_H-p(u); those are related only in specific asymptotic ray maps. The fixed Schwarzschild-shell thermal flux has nonzero limiting K, so the above finite-energy endpoints are not satisfied. No identification of the conformal field energy with the oscillator field energy without an independent source map.

## MO-05. Finite radiative energy can coexist with a horizon and divergent entropy

As an explicit prescribed ray-map comparison, choose T>0, alpha>=2; set K=0 for u<0 and K=alpha u²/(T+u)^3 for u>=0. Define p'(u)=exp(-integral_0^u K ds) and p(0)=0, p(u)=u for u<=0. K is C1 at zero; p is at least C3, so flux well-defined. Direct integration:

    I(u)=alpha[log(1+u/T)+2T/(T+u)-T²/(2(T+u)²)-3/2],
    p'=exp(-I).

Then p'~exp(3alpha/2)(u/T)^(-alpha); since alpha>1, p approaches finite p_infinity (right-side ray horizon). Cut entropy S=C I/12 diverges logarithmically; K->0. For u>=0

    K'+K²/2 = alpha u [2T³+3T²u+(alpha/2-1)u³]/(T+u)^6 >=0.
    int_0^infty K² du=alpha²/(5T).
    E_right=hbar C alpha²/(240pi T).

Hence nonnegative, integrable right-side flux and a horizon with unbounded cut entropy; late flux not fixed nonzero thermal flux. This is not a self-consistent gravitating or reflecting-object solution. Related established moving-mirror literature: Good and Linder, Phys Rev D 99,025009 (2019), https://doi.org/10.1103/PhysRevD.99.025009; Radiation from an Inertial Mirror Horizon, https://doi.org/10.3390/universe6090131. Our explicit profile and budget are elementary deductions in the same prescribed conformal framework, not a claim of novelty in finite-energy horizon models.

Important hostile control: if the ray map is literally a reflecting massive mirror in Minkowski space with v_m=p(u), its rapidity is eta=(1/2)log p', speed (p'-1)/(p'+1), and mechanical energy M_m cosh eta. Thus p'->0 entails E_m>=M_m/(2 sqrt(p'))->infinity for any fixed M_m>0. Finite one-sided radiated energy does not establish finite total radiative or mechanical energy. In a closed positive-energy model with fixed nonzero mirror rest mass and bounded total energy, this particular horizon trajectory is impossible. A gravitational horizon is not necessarily a material mirror approaching light speed in a fixed inertial frame; do not export this obstruction to all collapse. Need independently varying gravity/field and stress. This clarifies why an indefinitely advancing observer with finite charge is different from a prescribed eternally accelerating boundary.

## MO-07. Next discriminators

1. Replace the chosen rotating phase equilibrium by a field-local interaction with the actual talisman trajectory and marked BBP histories. Derive physical momentum and stress rather than importing the relativistic-looking dispersion. Compare same phase information at different powers, opposite phase and stationary controls. Actual A and b are native-input constructions, but scales and moving coupling are not uniquely derived.
2. Couple to outward continuum channels with a positive energy ledger, distinguish return from escape, and derive spectral overlap/resonance conditions. A nonradiating co-moving dressed state is a compulsory control. Prove an aperture-uniform readout calibration on a single evolving observer; no reset into each new dressed state for free.
3. Compare constant-temperature horizon, decreasing peeling rate, and temporary trapping/return. Derive actual stress, mass and clock reaction; physical state and all energy directions must be included. Do not equate one-sided conformal flux with full reservoir cost, entropy with BBP labels, or finite energy horizon with unitarity.
4. For normality, if an independently derived irreversible escaped-energy cost >=c p_B for each cofinal shell with fixed c>0 and finite total reservoir, sum p_B finite forces normality. This is conditional and stronger than normality. MO-02 supplies a transient force derivative, NOT a positive nonreturning energy cost. It does not establish a lower bound on integrated escaped energy. A fading signal or nonradiating dressed lock survives. Direct TARGET PS and selected LC-10 cross products remain open. The user's momentum hypothesis gives a candidate reservoir and dynamical transduction, not an infinite free energy source or an arithmetic proof.
