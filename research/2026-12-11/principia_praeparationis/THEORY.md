# PP-01–06 — Retarded preparation of future causal contacts

## PP-01. Add outgoing rails without an external friction force

At finite aperture take MOTUS MO-01's real positive definite A on a complex carrier q, regarded as pairs of real coordinates. b is a fixed real vector, h=A^-1 b, f_X=e^(iX)h; X a real unwrapped phase coordinate, P its conjugate. M>0, v=P/sqrt(M²+P²). For actual native graph N, B_inc has columns e_m-e_n for every marked successor and declared divisor arrow (parallel S,V2 retained). L=B_inc B_inc^T. Let A=(L+mu I) tensor I_16, mu>0, C=[B_inc^T; sqrt(mu) I] tensor I_16 so C^*C=A. The added vertex ports and their scale mu are crucial: edge differences alone annihilate constant-address modes. Do not silently project away the normality-bearing mode. A different impedance matrix would yield a different quadratic form; the choice C^*C=A is a declared native-incidence calibration.

Attach one complex massless wave field phi(t,s) per row of C, s>=0 with speed and impedance 1, boundary phi(t,0)=Cq(t). This can be formulated by a single classical constrained variational problem:

    S = int dt [-M sqrt(1-Xdot²) + ||qdot||²/2
                 - ||A^(1/2)(q-f_X)||²/2
                 + (1/2) int_0^infinity (||phi_t||²-||phi_s||²) ds].

Use compactly supported variations with delta phi(t,0)=C delta q(t), delta X independent. The boundary term at s=0 is Re<phi_s(t,0),C delta q>. Hence

    P'=Re<q-f_X,A f_X'>,  X'=v
    q''=-A(q-f_X)+C^* phi_s(t,0)
    phi_tt=phi_ss.

Here f_X' denotes partial derivative with respect to X, not t. This is the standard oscillator/elastic-string radiation mechanism (Lamb model; Olver and Sheils, Dispersive Lamb systems, J. Geom. Mech. 11 (2019), https://doi.org/10.3934/jgm.2019013) with a multiport native arithmetic stiffness and reciprocal nonlinear phase coordinate. We derive the actual equations rather than claim novelty for classical radiation damping.

Choose no incoming radiation and initial phi(0,s)=Cq(0), phi_t(0,s)=0. Require qdot(0)=0 for smooth first-order corner compatibility (otherwise an energy-solution wavefront). Constant background need not be in L²(ds), but it has zero gradient/kinetic energy. The exact wave profile at finite t is

    phi(t,s)=Cq(t-s)  if 0<=s<=t,
             Cq(0)    if s>=t.

The solution has a causal front; boundary derivative is phi_s(0)=-Cqdot, yielding exactly

    q''+A qdot+A(q-f_X)=0.

With no incoming wave, there is no reflection from infinity. Full action is time reversal invariant, but the outgoing boundary/initial-data sector is not invariant under reversal: the reversed record would arrive as an incoming field. No fundamental irreversible deletion postulated.

Local energy density e=(||phi_t||²+||phi_s||²)/2, flux j=-Re<phi_t,phi_s>, e_t+j_s=0. On outgoing profile e=j=||Cqdot(t-s)||² inside front. Consequently

    E_out(t)=int_0^t ||Cqdot||² ds
    E_core=sqrt(M²+P²)+||qdot||²/2+||A^(1/2)(q-f_X)||²/2,
    E_core'=-||Cqdot||², E_core+E_out=E_core(0).

There is a common global phase symmetry X->X+alpha, q->e^(i alpha)q, phi->e^(i alpha)phi. Its exact finite-time canonical charges are

    J_core=P+Im<q,qdot>,
    J_out=int_0^infinity Im<phi,phi_t> ds
         =int_0^t Im<q,A qdot> ds,
    J_core'=-Im<q,A qdot>, J_core+J_out=J_core(0).

The charge density is zero outside the front, so the integral is finite at finite times. Both identities follow also by direct differentiation. E_out is positive monotone energy transported into nonreturning wave channels, not an assumed irreversible deposit in a finite oscillator. It is cumulative emitted energy, not necessarily already at infinite spatial radius. The generalized charge is an internal phase momentum, not physical spatial momentum. Rail action lives on auxiliary one-dimensional half-lines, not a derived four-dimensional covariant stress of a spatially localized guide. No actual Hawking radiation or gravitational backreaction established.

## PP-02. Radiation contains a past record, not an oracle for the future

At any finite observation time t, given all channels and their profile on 0<=s<=t, q(t-s)=A^-1 C^* phi(t,s) exactly, since C is injective. For b!=0, the known outgoing equation gives

    e^(iX(tau))=<b,q''(tau)+A q'(tau)+Aq(tau)>/||b||².

Thus the entire preceding phase trajectory on the recorded interval is recoverable, with continuous unwrapping and initial phase to fix multiples of 2pi. Derivatives give v and P=Mv/sqrt(1-v²) when smooth and |v|<1. This is an exact algebraic decoder on ideal calibrated smooth full records. It need not be stable in an energy or noisy field norm: differentiation can amplify high-frequency errors, division by ||b||² or inversion of C can be poorly conditioned. No quantum tomography, superluminal access or physical horizon recovery follows. A scalar flux measurement alone is insufficient, e.g. simultaneous phase rotations leave flux invariant. A receiver without the full port/basis and causal access cannot generally invert. This complements LIMINIS's hidden record horizon. If b=0, the observer can travel but emits no record from q=0, proving the need for coupling.

For incoming as well as outgoing waves, write phi(t,s)=g(t-s)+a(t+s). Boundary condition gives g(t)+a(t)=Cq(t) and phi_s(t,0)=-Cqdot(t)+2a'(t). Then

    q''+A qdot+A(q-f_X)=2C^* a'(t).

Compare two initial exterior field states: same local X,P,q,qdot and same field in a neighborhood of s=0, but different incoming compactly supported pulse at s>d>0. Before t=d (wave speed 1) the boundary cannot distinguish them. Later, if C^* a' is nonzero, their q equations differ. There is no advance influence. The hidden field already contains additional data that make later coupling possible; the reduced local state is not a sufficient predictive state for arbitrary incoming fields. On the strictly outgoing sector, by contrast, the reduced ODE is a closed Markov model. Do not claim hidden incoming effects in that sector. This separates unforeseen causal contact from emitted radiation: a new incoming disturbance can require adjustment, and the resulting outgoing disturbance can carry the adjustment history away. Neither requires the future to cause the past.

At a general interface, "future compatibility" must be specified as a measurable state/constraint at a subsequent event. Here closeness to the transported equilibrium f_X is one explicitly declared target. Future existence alone is merely continuation of the chosen dynamical law; it does not prove this readiness target or uniqueness of any physical trajectory without complete Cauchy data.

## PP-03. Fixed aperture cannot sustain infinite advance

Assume fixed finite A>0, b!=0, M>0 and strictly outgoing sector of PP-01 with finite initial energy. The finite reduced ODE is smooth and globally forward defined: E_core nonincreasing bounds P,qdot and q (since ||f_X|| fixed and A>0), Xdot bounded. To remove the unbounded coordinate use z=e^(-iX)q, w=e^(-iX)qdot. Then

    z'=w-i v z, w'=-A(z-h)-A w-i v w,
    P'=Im<b,z>, v=P/sqrt(M²+P²).
    V=E_core-M=sqrt(M²+P²)-M + ||w||²/2+||A^(1/2)(z-h)||²/2,
    V'=-<w,A w>.

V has compact sublevel sets in the quotient variables. Any omega-limit trajectory stays at the limiting energy by continuous dependence and monotonicity. Hence w=0 on it; w'=0 then gives z=h. Invariance of z=h gives -i v h=0, so v=P=0 because h!=0. The only invariant subset of V'=0 is the origin of the shifted quotient. Thus z->h, w->0, P->0. This is a direct LaSalle proof (no independent dissipative axiom). E_out(infinity)=E_core(0)-M.

Stronger finite advance: near this equilibrium the linearization, with y=z-h, p=P, is

    y'=w-i h p/M, w'=-A y-A w, p'=Im<b,y>.

Positive quadratic V2=p²/(2M)+||w||²/2+<y,A y>/2 obeys V2'=-<w,A w>. Its real linear flow is bounded, excluding eigenvalues with positive real part or Jordan growth on the imaginary axis. Any imaginary-axis eigenmode would give a nonzero periodic (or stationary) real solution with V2 nonincreasing and returning to itself, forcing w=0 at all times, then y=0, p=0, contradiction. All eigenvalues strictly in left half-plane. Smooth nonlinear terms are O(||(y,w,p)||²) locally. For example use a positive Lyapunov matrix obtained by integrating exp(t Llin^T)exp(t Llin) on t>=0, yielding a derivative <=-c||state||² in a small ball. Hence exponential convergence once the global orbit enters that ball. |v| integrable, X(t) converges to a finite real value and the total phase variation int |Xdot| dt is finite. The constants depend on A,b,M and need not be uniform as aperture grows.

This is a genuine obstruction to an infinite observer loop in this fixed calibrated outgoing model. Unlike MOTUS's nondissipating co-moving states, constant nonzero phase velocity with nonconstant q would radiate indefinitely, incompatible with the finite reservoir. Exact zero coupling b=0 permits indefinite free travel with q=0, no radiation, so the proof uses b!=0. Even an exactly balanced finite digit cloud has nonzero centered feature vector phi_B at its separate address components, and thus b!=0 and stopping; p_B=0 is not zero b. Both the actual and locked source stop in this model. Infinite source progress is not proved by a choice of initial momentum. A varying aperture/interaction with fresh local modes requires a single autonomous construction and cannot be inferred from repeated finite experiments.

## PP-04. A quantitative readiness cost and the arithmetic gate

On any interval [t0,t1] of length T>0 with fixed C and q absolutely continuous, Cauchy–Schwarz gives

    E_out(t1)-E_out(t0) >= ||C(q(t1)-q(t0))||²/T.

It is sharp for affine interpolation of port values among freely chosen paths, not necessarily for the autonomous equations. Define endpoint readiness errors eps_i=||C(q(t_i)-f_(X_i))||. Since C f_X=e^(iX) C h and D=||C h||²=<b,A^-1 b>,

    E_increment >= [2 sqrt(D)|sin((X1-X0)/2)|-eps_0-eps_1]_+²/T.

For a fixed nontrivial phase step delta (e.g. pi/2) and eps_i<=epsilon sqrt(D), epsilon<|sin(delta/2)|, this is >=4 (|sin(delta/2)|-epsilon)² D/T. One full 2pi endpoint step is blind; to charge it require intermediate checkpoints or a separately measured path length. The estimate compares actual endpoint closeness and does not assume the field always tracks equilibrium. It quantifies work of adjusting to the next target in the chosen quadratic geometry. Readiness is paid, not postulated by future existence.

Use exactly MO-02's b=sqrt(N mu/B) phi_B at native shell [B,2B), N=2B-1, shared origin u, phi_B=B^-1/2 sum |n> tensor D_digit|floor(16{v_n+u})>, actual v_n cofactor. Then the same MT-04 resolvent inequality gives p_B(u)<=D_B(u)<=p_B(u)+(N/B)(15/16)mu/(1+mu). Set mu=1/B for a declared calibration; mean D_B differs from p_B by O(1/B). The preparation-cost coefficient is the same arithmetic Green form as MOTUS's initial drag derivative, now a lower bound on actual nonreturning energy IF readiness and duration hold.

Conditional cofinal implication: suppose ONE consistent physical/model trajectory with a finite positive total reservoir and no unaccounted incoming work supplies nonoverlapping calibrated intervals at each covering dyadic shell; all shared-origin weights properly realized without duplicating budget; fixed phase step and relative error as above, and T_B bounded above. If its actual outgoing increments satisfy the bound, sum p_B<infinity by the finite reservoir, so pi is base-16 normal by canonical criterion. For variable duration, only sum p_B/T_B<infinity follows (with the other assumptions). No actual such cofinal realization or uniform duration/readiness has been proved. Do not allocate the same reservoir to fresh independently initialized runs, or average origins after observing only a chosen one. Aperture-dependent f and C need their own reaction and switch/preparation costs. Constant-phase locks, wrong seeds, disabled coupling and fading clocks remain controls. In the fixed-aperture dynamics PP-03, cofinal phase progress itself is impossible for b!=0.

Adiabatic countermodel to the energy inference: on a merely prescribed exactly tracked path q(t)=f_(log(1+t)) in the same fixed norm, ||Cqdot||²=D/(1+t)² and the total outgoing-wave energy is D despite unbounded phase advance. This is a kinematic allowed boundary motion, NOT a solution of the autonomous coupled equations; sustaining it may require unaccounted work. It proves that finite integrated wave power alone cannot exclude indefinitely many slower calibrated phase turns. Compare MOTUS's conformal logarithmic-clock budget. A nonvanishing per-shell escaped cost or another genuinely source-specific regularity theorem is still owed. The energy bound also does not turn a transient drag response or exact record retention into statistical scrambling.

## PP-06. Decisive Gedanken tests

1. Future-contact test: two states agree on the observer and all nearby carrier variables but have distinct incoming wave packets outside the accessible region. They have identical local histories until arrival, then different reaction and outgoing records. Which native arithmetic coupling implements this missing data, without imposing a future value? Need actual finite-speed locality and retarded source preparation.
2. Prepare and release: compare full outgoing profiles, scalar energy only, and missing port cuts. The full profile decoder is exact; scalar energy can hide phase. Derive physical causal access and noise/phase conditioning, rather than equating radiated energy to hidden entropy.
3. Observe the stop: actual and locked finite source both dissipate their initial kinetic energy in this fixed model. The no-bath MOTUS and zero-coupling controls survive. To make the author loop work, show how expanding Gamma apertures activate fresh ports, decrease gain or lengthen clocks while preserving calibrated access, with reciprocal energy and stress. Do not assume infinite continuation to prove it.
4. Native geometry: the half-line action has positive wave energy, but its physical embedding, transducer material stress and localized geometry are not supplied. Derive a single covariant action with moving observer, ruler, outgoing field and controller. Quantization requires independent state and stress; a classical retarded reduction does not automatically produce quantum noise, thermal radiation, a gravitational horizon or general ER=EPR.
5. Arithmetic: if a cofinal mechanism enforces the paid readiness bound with uniform duration, distinguish actual source from deleted winding and same-forcing moving lock; if all sources stop, no normality theorem. Direct TARGET PS/LC-10 remains open. The strongest result here is a finite exact causal-energy/recovery model, not a proof of the selected infinite history.
