# MA-01–03 — Which mass can the observer acquire?

## MA-01. Rest mass, coordinate inertia, and redshift

Set c=1 and use positive energy. Ordinary special relativity gives E=sqrt(m²+P²), v=P/E. At fixed finite P, m->infinity makes v->0, not 1. A massive trajectory can approach null speed if P/m->infinity. A null signal and a massive observer have different local mass shells. If RE-02's worldline factor is extended to -m(X)sqrt(1-Xdot²), with prescribed positive smooth m, the same reconstruction and audit ports yield
    Pdot=-(m m')/sqrt(m²+P²) - Re<qdot,f'> -gamma(X)v,
    qdot=f(X)-q, Xdot=v.
The exact energy E_core=sqrt(m²+P²)+||q-f||²/2 loses precisely ||qdot||²+gamma v² to outgoing channels, by differentiating with respect to X and P. Hence in this stationary positive closed energy model m(X)<=E_initial. A genuine unbounded rest-energy load cannot be supplied by finite initial kinetic energy. Prescribed m(X) represents a static interaction potential; not a dynamical carrier mass source, covariant matter field or mass creation law.

A different model uses ds²=-dt²+w(X)²dX², w>0, Y=int w dX. Constant rest mass m0 and low X-speed give coordinate inertia m0 w²; exact free motion has Y=Y0+vt. For w=X on X>0, X=sqrt(X0²+2vt), and null X-speed is 1/w. This metric is flat: no gravitational mass or curvature follows from increasing w. To turn this into a physical computational burden requires independently calibrated stage distances. For the RE-04 audit boundary z(X), canonical Y-coordinate impulse per stage is int ||dz/dY||²dY=int ||z'(X)||²/w(X)dX. Thus stretching the clock can fade a formerly non-fading detector. An unchanged unit-X excursion with w=X has dyadic impulse O(V_F/B), summable even on a lock. A fixed unit-Y excursion restores the original impulse but changes the schedule; no free calibration.

A relativistic redshift comparison preserves the part of the author's null intuition that is kinematically viable. In static metric ds²=-N(x)²dt²+dx², a worldline action with m(x)>0 has Killing energy E=N sqrt(m²+p²); local speed magnitude is sqrt(1-(Nm/E)²). On a Rindler wedge N=kappa x, x>0, prescribe m=m0 N^-alpha, alpha>0. As x->0, m diverges. If alpha<1, Nm->0 and the local speed tends to 1; if alpha=1, the limiting speed is constant and allowed only for E>=m0; if alpha>1 the near-boundary region is inaccessible at finite E. The allowed alpha<1 case requires local energy E/N->infinity; it does NOT establish a closed finite-local-energy source or a null massive particle at the endpoint. Rindler is flat and the prescribed singular mass coupling is not a self-consistent gravitational or matter solution. Local rest energy, Killing energy, observer frame and causal boundary must not be conflated.

## MA-02. An exact effective inertial mass from hidden field motion

Let X in R, q in a finite real Hilbert space (complex modes treated as pairs of real coordinates), m0>0, A=A^T>0, and d fixed. Use the ordinary nonrelativistic Lagrangian
    L=m0 Xdot²/2 + ||qdot||²/2 - <q-dX,A(q-dX)>/2.
This is the tangent/linear equilibrium version of MO-01, with kinetic normalization declared. Independently varying both variables gives
    m0 Xddot=<d,A(q-dX)>, qddot=-A(q-dX).
Conserved positive energy is the sum of the two kinetic energies and spring energy. Translation symmetry X->X+s,q->q+d s yields
    P_tot=m0 Xdot+<d,qdot>.
It also follows by differentiating and canceling forces. Exact co-moving solutions q=d X, X=X0+vt have
    P_tot=(m0+||d||²)v, E=(m0+||d||²)v²/2.
This proves the dressed inertia, not an uncontrolled adiabatic approximation. At fixed P_tot the speed and kinetic energy of this branch fall as inertia grows; maintaining fixed speed requires more energy. No time arrow or radiation is implicit: this is a conservative co-moving solution, a hostile control for any inference that mass loading necessarily dissipates.

More generally, use an external infinitesimal monochromatic test force on X, choose the particular response at frequency omega with homogeneous oscillator solutions absent, and assume omega²<lambda_min(A). The carrier solves q_omega=(A-omega² I)^-1 A d X_omega. The test force must be -omega² m_eff(omega) X_omega, where
    m_eff(omega)=m0+<d,A(A-omega² I)^-1 d>.
This is a frequency-dependent positive susceptibility in the subgap regime, converging to m0+||d||² at zero. For a projection onto retained eigenspaces commuting with A, ignoring the complementary response removes the positive term from omitted components of d in this same formula. This is an exact finite example of model-dependent *effective* inertia produced by eliminating hidden variables. Observing less does not itself alter the full system's physical momentum or energy. The formula need not hold for arbitrary projections or strong nonlinearities; resonance and outgoing damping require a separate response calculation.

Write d=A^-1 b for a specified force derivative b. Then the added inertia is <b,A^-2 b>, whereas MO-02's initial drag coefficient is <b,A^-1 b>. Stiffness, inertia and dissipative drag are distinct measurements. The kinetic units, gap and state preparation cannot be removed from the model. A true relativistic gravitational rest mass would require a covariant localization and a measured stress-energy/current. It is not derived from ignorance alone.

## MA-03. Native BBP squared-resolvent load and a finite capacity theorem

Use the MT-01 native marked unit-conductance graph L_N (all declared divisor arrows and successors, parallel marks kept). N=2B-1. The root star yields L_N>=I-P0, where P0 projects on constants, and L_N P0=0. For b_rad=16 actual cofactor v_n, shared u, F_n(u)=|floor(16{v_n+u})>-1/16 sum_j |j>, put phi=B^-1/2 sum_(n in [B,2B)) |n>F_n. Then ||phi||²=15/16 and ||P0 phi||²=(B/N)p_B(u), where p_B(u) is the squared digit histogram deviation. Its origin average p_B is canonical tent /16 (RC-01/GE-02). As in MO-02 set A=(L_N+mu I) tensor I and b=sqrt(N mu/B) phi, mu>0. The above d=A^-1 b and Delta m=||d||² give, on putting R_mu=mu(L_N+mu I)^-1,
    mu Delta m=(N/B)<phi,R_mu² phi>,
    p_B(u) <= mu Delta m <= p_B(u)+(N/B)(15/16)[mu/(1+mu)]².
Proof: spectral projection onto P0 and the complementary gap. This is a second-resolvent version of MT-04; the first-resolvent detector is larger since 0<=R_mu²<=R_mu<=I. No approximation in the bound. Integrate u for the actual p_B (one shared origin, not independently shuffled marks). For mu=1/B,
    mean Delta m=B p_B+O(B^-1),
with absolute bound <=15N/[16(B+1)²] on the error. For fixed nonzero persistent primitive bias (equivalently a positive p_B subsequence), the calibrated load is unbounded along that subsequence for ANY mu_B->0. Normality does not imply bounded B p_B: a rate is unpaid. FOCALIA IB-3 supplies normal sparse-patch controls for stronger rates. All this applies to actual original-zero chronology, not seed-optimized data.

Exact adaptive theorem, independent of a rate:
    pi base-16 normal iff there EXISTS a sequence mu_B>0, mu_B->0 on covering dyadic shells, with sup_B mean Delta m_B<infinity.
Necessity of p_B->0 follows from lower bound. Conversely if p_B->0 choose mu_B=sqrt(p_B)+1/B; then mean Delta m<=sqrt(p_B)+ (N/B)(15/16)mu_B, tending to zero. This also gives eventually arbitrarily small positive load caps. The choice uses the actual measured shell statistic, and does not supply an independent proof that such a schedule is feasible. For a fixed finite cap C the lower bound demands mu>=p_B/C. No bound on oscillator preparation energy, switch cost, cofinal acquisition or time follows. In the spectral response model the nonzero smallest A-eigenvalue is mu on the constant sector; its frequency sqrt(mu) tends to zero. A uniform subgap approximation cannot keep a fixed nonzero drive frequency as mu->0. If the constant projection of the forcing vanishes, that particular soft-mode drive is absent; do not assert a universal time bound independent of observable. The mean over u represents an ensemble of preparations or a coherently marked origin bank, not one free repeated realization. The actual local relativistic mass scale, physical apparatus and finite-budget dynamics remain OPEN.

The probe computes R=(B L_N+I)^-1 by exact rational elimination and checks its product with the matrix and R² row sums. Exact shared-origin pair kernel C_nm=(1-16||v_n-v_m||)_+-1/16 then gives p_B=B^-2 sum C_nm, normalized load=(N/B²) sum R²_nm C_nm on the shell. The exact values in the receipt distinguish actual, lock and equally spaced grids. Small grids with size less than 16 need not be primitive-dark; only the 16-grid is exactly balanced in that finite bank.