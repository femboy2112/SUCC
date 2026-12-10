# TT-06–07 — A reciprocal oscillator bath: impedance, history and phase-to-energy

## TT-06. Causal elimination and exact passivity (paper proof)

Use one real relative coordinate x (e.g. a transported model/computation discrepancy) with positive inertia M and potential V_0>=0. Couple to hidden oscillator coordinates q_a with unit mass, frequencies omega_a>0 and real c_a. The single autonomous Lagrangian is
    L=M xdot^2/2 - V_0(x) + sum_a [qdot_a^2/2 - omega_a^2(q_a-c_a x/omega_a^2)^2/2].
For a finite bank the Hamiltonian is positive. The shifted square (counterterm) matters for stability. Variation gives
    M xddot=-V_0'(x)+F_b, F_b=sum_a c_a(q_a-c_a x/omega_a^2),
    qddot_a+omega_a^2 q_a=c_a x.
Thus the reaction is reciprocal, not an externally imposed drag. For given x path solve the bath equations from past data and integrate by parts:
    F_b(t)=eta(t)-integral_0^t Gamma(t-s) xdot(s) ds,
    Gamma(t)=sum_a c_a^2/omega_a^2 cos(omega_a t),
    eta(t)=sum_a c_a[(q_a(0)-c_a x(0)/omega_a^2) cos(omega_a t)+qdot_a(0) sin(omega_a t)/omega_a].
This is the generalized Langevin-type retarded oscillator-bath kernel (classical mechanism). It is a causal dynamical reduction, not the Hessian of a one-copy time-symmetric effective action. In the full action the bath remains present, so retarded/advanced ambiguity is resolved by initial data.

For matched initial bath q_a(0)=c_a x(0)/omega_a^2, qdot_a(0)=0, the exact bath energy
    E_b=1/2 sum_a [qdot_a^2+omega_a^2(q_a-c_a x/omega_a^2)^2]
satisfies
    E_b(t)=-integral_0^t F_b(s) xdot(s) ds
           =1/2 sum_a c_a^2/omega_a^2 |integral_0^t exp(i omega_a s) xdot(s) ds|^2 >=0.
Derive the last identity by expressing the displacement from the moving equilibrium as -(c_a/omega_a^2) integral cos(omega_a(t-s)) xdot(s) ds and its momentum as (c_a/omega_a) integral sin(omega_a(t-s)) xdot(s) ds. The kinetic+potential energy of x plus E_b is conserved on the coupled equations. Passivity is integrated, not pointwise: a finite bath can return its stored energy. The memory term may depend on earlier phases and can vanish for nonzero histories. A finite spectral bank does not prove irreversible attraction or positive work on every step. A continuum bath with positive density on a frequency interval and compact-time L1 nonzero xdot gives strictly positive terminal energy (Fourier transform entire, cannot vanish on interval unless xdot=0); convergence/finite total measure and finite integration interval required. This is not an irreversible continuum limit of SUCC.

## TT-07. Exact phase-selective terminal work from zero-net-displacement pulses

For a finite phase word z_n=e^(2 pi i h D_n), n=0,...,B-1, choose two real drive coordinates x_1,x_2, one oscillator on each, equal frequency omega and coupling c. Here D_n is the actual raw BBP step phase in ARITHMETIC.md on a named block (index n local to block). Let Delta=2 pi/omega, and, in each step interval, prescribe
    xdot_1(n Delta+s)=2 Re(z_n)/(B Delta) cos(omega s),
    xdot_2(n Delta+s)=2 Im(z_n)/(B Delta) cos(omega s),
    0<=s<Delta.
These are bounded, piecewise smooth input velocities. x_j returns to its same value at each clock boundary, since cosine integrates to zero. The resonant Fourier integral equals B^-1 sum Re(z_n) (or Im), because exp(i omega n Delta)=1 and integral_0^Delta exp(i omega s) cos(omega s) ds=Delta/2. Thus TT-06 gives the exact terminal energy
    E_b(B Delta)=c^2/(2 omega^2) |B^-1 sum_n z_n|^2.
The work is supplied by the drive's reaction, despite zero net displacement per pulse. In a prescribed-drive experiment the external actuator supplies or receives that work. In the autonomous action the actual coordinate must solve its coupled Euler–Lagrange equation; these velocities are not asserted to be that solution. The phase code does not automatically follow from the observer's free momentum. A clock-driven finite controller can compile the phase word via actual source gates, but implementing this spatial field drive and paying its energy are separate obligations.

If only the even statistic is wanted, use only the real rail, with energy c^2/(2 omega^2)(Re W_h)^2. Choose c_h^2/(2 omega_h^2)=epsilon w_h, w_h=3/(pi^2 h^2), h nonzero; use a finite symmetric bank and common clock Delta (all omega_h can be the same in independent modes). Then exact total energy is epsilon sum w_h (Re W_h)^2. In the ideal all-mode limit it equals 6 epsilon J(nu_B^+) by ARITHMETIC.md. Tail beyond |h|>H is <=6 epsilon/(pi^2 H) from sum_(h>H)h^-2<=1/H. Separate signs may be combined as two identical cosine modes with doubled weight. This is a positive scalar readout of selected coherence, not an energy budget inferred from pi. No infinite-bank implementation or absolute physical epsilon inferred. To estimate signed full phase rather than the statistical even criterion, retain both rails and quadrature reference; terminal squared energy alone loses sign.

For fixed prescribed classical x(t), quantize each oscillator about its initial equilibrium: the forced oscillator is a quadratic free Hamiltonian plus linear drive and scalar counterterm. In the interaction picture its linear generators have scalar commutators. The time-ordered exponential is a Weyl displacement times a scalar phase (integrate the linear term; higher commutators vanish). The initial vacuum evolves to a coherent state; at the terminal return x(T)=x(0), its excess mean energy is the classical expression above. Equivalently the Heisenberg q,p solve the same affine linear equations, so their expectations follow the classical driven solution and their variances remain the vacuum variances under the free rotation. This is exact for a fixed drive, not a renormalized quantum field stress tensor or a self-consistent interacting quantum oscillator plus quantized actuator. Single photon detections need not equal mean deposited energy.

Controls: a locked word has E=c^2/(2omega^2); an alternating equal-length word and a complete roots-of-unity word have zero terminal response though energy may circulate during the block. Summing all complementary outgoing modes without labels loses the coherent distinction. A depleted actuator, out-of-phase clock, or absent pulse must not be certified as a dark arithmetic mode. A static attractive mediator and the above retarded impedance have different signs and functions; no claim that positive mass necessarily repels a trapped observer.

Conditional finite-budget theorem: if over dyadic blocks a calibrated detector has irrecoverable (not merely temporarily stored) energy E_B>=6 epsilon_0 J(nu_B^+) minus summable nonnegative errors, epsilon_0>0, and the total such energy has a finite independently established upper bound, then sum_B J(nu_B^+)<infinity and pi normal by TT-09. This is strictly stronger as a hypothesis than vanishing energy per block. The parent #832 records the finite battery problem; no native uniform sensitivity plus finite cumulative irreversible work law has been established. A finite battery can become dark on a perfectly locked source. The oscillator identity itself is NOT a proof of that bound. Next lamp: derive autonomous phase drive/rail flux with independent maintained normalization and control the actual signed arithmetic.
