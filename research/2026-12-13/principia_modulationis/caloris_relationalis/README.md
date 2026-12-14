# PRINCIPIA CALORIS RELATIONALIS — relational heat, exact loading/cooling, Wallis action and source-preserving horizon transport

2026-12-13 America/New_York. Author cue: the entire carrier is a superposition of relations between relations; the finite observer implicitly discards causal information, which flows as heat through the hidden relational structure relative to that frame. Steelman: distinguish stored unresolved norm, transfer current, information entropy, and calibrated physical heat. Derive genuine global conservation and a native arithmetic loading/cooling law; retain the entire original source and its marks. A bounded local packet norm or an apparently whitened spectrum must not substitute for global source closure.

## Passport and scope

Additive continuation of NEXUUM on draft #924, parent 31a7b330b180248ab0c20ad81df68543a606ac4f, main observed 4f36fefefd779962d8dd1f76a36e103bd8972408. Read AGENTS.md, docs/CUCC.md (DAEMONIS corrected joint-support and correlation ledger), docs/GEOMETRY_FRONTIER.md (moving frames, SEMICONDUCTORUM finite returns), NEXUUM NX-01–07; RADICIS RD-03/04/07/08 and MODULATIONIS MD-01–04 are inherited. ROTATIONIS #923 6ce059eb7e1479e4d499a50deb40914e6f9a2bfe RO-07–18 supplies the state-marked return/odd-clock compiler and the full-state versus log-phase spectrum. Read latest advancing QUADRATURAE #915 at cbffac8b4929d6c9656e716fd54fc95558b2d1ca, BACKREACTION_BRIDGE.md BR-02/03/05–09; its signed-sheet conditional-variance Hamiltonian, coherent reservoir, and regulated physical calibration are distinct from this positive Collatz clock law. No merge, no transplant of the signed source or gravitational claims. Earlier CALORIS #859 is a different 2D conformal-field packet; this is explicitly CALORIS RELATIONALIS.

Classical inputs: finite-dimensional unitary/continuity equation, conditional expectations, Fourier uniqueness, elementary Frullani integral (derived below), Gamma and eta functions. Verified NIST DLMF https://dlmf.nist.gov/5.2, https://dlmf.nist.gov/5.4, https://dlmf.nist.gov/25.6 (zeta(0), zeta'(0), psi(1)); https://dlmf.nist.gov/25.12 (Fermi–Dirac integral convention). For the actual thermodynamic firewall, Reeb and Wolf, An improved Landauer principle with finite-size corrections, New J Phys 16 (2014) 103011, DOI 10.1088/1367-2630/16/10/103011, publisher abstract and author abstract inspected: initial product Gibbs-bath model. The correlated-input equality is derived here and credited to the earlier DAEMONIS correction in the main CUCC documentation. No claim of priority for the classical components or full literature audit. No physical temperature, stress tensor, unitary arithmetic of bare Collatz labels, quantum speedup, ER=EPR, BBP normality, RH or universal Collatz proof.

Notation: actual positive n>=1 with w_n=8/[pi²(2n-1)²]. Odd map A(y)=(3y+1)/2^v2(3y+1); y_0(n)=oddpart(n). In the history ket Xi_rho retain orthogonal n,j tags and full arithmetic edge e_(n,j)=(y_j,A(y_j)). 0<rho<1, g_j=(1-rho)rho^j. The root 1 is absorbing on this odd clock; the shortened clock has period two. For a genuine eventually periodic seed n let T_n be first entry of its eventual primitive odd cycle and p_n its period. E denotes the genuine nonrepeating seeds, W_E their total mass; W_bad includes all n not reaching 1. For a root-terminating seed T_n is its odd first-hit depth. D_L(rho) is NX-03's unresolved full-state clock packet norm, with same source and residue modulo L, not an independent-pair source marginal. We reserve u=-ln(-ln rho) for the logarithmic observational horizon and s=ln L for logarithmic resolution; neither is physical time. Use a=-ln rho=e^-u and t=rho^L=e^(-aL). All arithmetic conclusions below are dimensionless.

## CRL-01 — exact closed relational current and moving observer frame [PROVED LOCAL]

For a normalized differentiable state psi(t_phys) in a Hilbert space with i hbar dot psi=H psi, take a finite complete orthogonal resolution I=sum_b P_b. Assume bounded self-adjoint H (or domain/convergence conditions adequate for every displayed differentiation). Write psi_b=P_b psi and p_b=||psi_b||². The oriented norm current is

    J_(b<-c)=2/hbar Im <psi_b,H psi_c>,
    dot p_b=sum_c J_(b<-c) + <psi,dot P_b psi>.

Differentiate <psi,P_b psi>; self-adjointness gives J_(b<-c)=-J_(c<-b). Since sum dot P_b=0, sum dot p_b=0. For any union of sectors, internal currents cancel, leaving only boundary current and changing-frame term. For a fixed visible P and hidden Q=I-P,

    d<psi,Q psi>/dt_phys = (i/hbar)<psi,[P,H]psi> - <psi,dot P psi>.

A countable tower can be handled first by finite coarsenings with the complementary sector and then justified limits; do not silently assume absolute summability of all double sums. The same current for a density state is 2/hbar Im Tr(P_b H P_c varrho). Exact block dephasing removes instantaneous intersector current because P_b H P_c is off-block; it need not prevent later coherent current. The sector probabilities alone do not determine the current.

For a differentiable common frame unitary V(t), psi'=V*psi, P'_b=V*P_b V and K=V* H V-i hbar V* dot V, the same balance holds; the inertial term is load-bearing. The total derivative of each probability is invariant under this consistent coordinate change. This is a concrete connection with the earlier static-carrier geometry. For a changing projection rank no such fixed-rank unitary chart is automatic.

An elementary reversible two-sector control is H=hbar omega sigma_y, P=|0><0|, psi(0)=|0>. Then Q(t_phys)=sin²(omega t_phys): outward and inward current both occur, total norm remains one. This rejects any universal monotonicity of stored hidden norm. A clock-tagged reversible arithmetic lift can also be built on a bilateral label space |n,j>, j in Z, encoding the actual e_(n,j) for j>=0 and distinct declared dummy prehistory marks for j<0. Shift |n,j>->|n,j+1> is unitary on this retained history space; it is NOT the noninjective bare arithmetic map. The lift does not identify a preferred physical Hamiltonian or the Abel aperture with its autonomous time.

For the arithmetic Xi_rho, its dependence on rho is a declared family of preparations, not derived unitary time. The NEXUUM projector norm is a population; calling it heat content is shorthand. A sector-weighted energy observable K=sum_b epsilon_b P_b has flux with these energy weights only after specifying K and dynamics, and total <K> is conserved only when the appropriate commutator and explicit time-change conditions hold. No automatic conversion of norm into joules.

## CRL-02 — factor the causal collision law into universal loading and structural debt [PROVED LOCAL]

NX-03 samples n by w, residue r in 0..L-1 by p_r=(1-rho)rho^r/(1-t), then two independent geometric indices k,k' with law (1-t)t^k. This is two times from ONE selected history, not independent arithmetic trajectories. Their probability of unequal times is

    F(t)=1-(1-t)^2 sum_(k>=0)t^(2k)=2t/(1+t).

Conditional on unequal times, let J=r+L min(k,k') be the earlier odd clock and ell=|k-k'|>=1 the lag in units of L. Direct geometric multiplication, including the two time orderings, gives independent J and ell, with laws

    Pr(J=j)=(1-rho)(1+t) rho^[r+2L floor(j/L)], r=j mod L,
    Pr(ell=h)=(1-t)t^(h-1), h>=1.

Indeed the conditional min-index law given r is (1-t²)t^(2k); the residue weights do not change because unequal-time probability does not depend on r. These laws are normalized, and the lag is independent of the earlier clock and source. No independent assumption on the arithmetic labels is made.

Define C_L(rho) as the conditional probability that y_J(n)!=y_(J+ell L)(n) under this sampling. Then

    D_L(rho)=F(t) C_L(rho), 0<=C_L<=1.

For any integer T>=0 write T=mL+v, 0<=v<L. The exact minimum-clock survival function is

    B_L(T)=Pr(J>=T)=t^(2m)[(1+t)rho^v-t].

Proof: sum over r>=v with min index at least m and over r<v with at least m+1. For all rho,L,T,
    rho^(2T)<=B_L(T)<=rho^T,
    0<=B_L(T)-rho^(2T)<= (1-t)^2/4.
Set x=rho^v in [t,1]; the difference is t^(2m)(1-x)(x-t). The upper bound uses (1+t)x-t<=x and t^(2m)<=t^m. This is exact, uniform in T.

For periodic seed (T_n,p_n), put d=p_n/gcd(p_n,L). Once the earlier clock reaches the cycle, equality of actual labels is equivalent to d|ell. Its geometric probability is

    q_d(t)=(1-t)t^(d-1)/(1-t^d)=t^(d-1)/(1+t+...+t^(d-1)).

It equals one if d=1 and lies in (0,1/d] otherwise. Hence the per-seed and full-source factorizations are

    C_(n,L)=1-B_L(T_n) q_d(t)   (eventually periodic),
    C_(n,L)=1                  (nonrepeating),
    C_L=1-sum_(n eventually periodic) w_n B_L(T_n) q_d(t).

This refactors NX-04's collision expression; the independent conditional-min and lag laws, uniform quadratic approximation to the minimum, normalized cooling and associated stable tail estimates are new deductions. No classification of positive integer cycles assumed.

## CRL-03 — monotone normalized cooling, nonmonotone actual heat [PROVED LOCAL]

For every fixed L, B_L(T) is nondecreasing in rho: the residue r with weights proportional to rho^r increases stochastically (monotone likelihood ratio on finite ordered support), and the min index is an independent geometric variable with ratio t², also increasing stochastically. Their ordered sum J increases. For d fixed, q_d(t)=1/(sum_(i=0)^(d-1)t^-i) increases with t. Thus each return term B q increases and C_L decreases with rho, by nonnegative averaging. This holds for arbitrary fixed full-support deterministic histories with transient/cycle or nonrepeating classification; no Collatz assumption.

Set u=-ln a, s=ln L. F=2/(1+exp(e^(s-u))) is increasing in u. At fixed L the exact balance is

    partial_u D_L = C_L partial_u F - F (-partial_u C_L).

Both displayed loading and cooling terms are nonnegative. Equivalently it holds as a Stieltjes identity without smoothness. In the present source the conditional-pair series is differentiable on compact rho subintervals by uniform geometric domination of derivative weights (polynomial factors in indices, source sum one). In particular both integrated loading and integrated cooling over all u have mass at most one: integrate dF and -dC, using 0<=C,F<=1. A nonrepeating seed has no structural cooling (C=1), so pure loading; a resolved finite cycle starts cold if T=0, otherwise can load and subsequently return. This is an aperture law, NOT thermodynamic entropy production or an autonomous evolution of the arithmetic system.

A useful distinction: C_L is monotone in rho at FIXED L. It is not generally monotone in L even along divisibility. For a pure odd period-three control, C_2=1-q_3(rho²)>1-q_3(rho)=C_1. D_L itself is nonincreasing along divisibility at fixed rho by nested Hilbert projections. The distinct normalized and raw ledgers must not be confused.

For the actual root-terminating seed T>=1 at L=1,

    C_(n,1)=1-rho^(2T),
    D_(n,1)=2rho/(1+rho) (1-rho^(2T)).

Its derivative with respect to rho is 2[1-rho^(2T)(1+2T(1+rho))]/(1+rho)^2. The bracket strictly decreases from 1 to -4T, proving a unique maximum and eventual decay to zero. For T=1 (actual n=5), D=2rho(1-rho). The peak equation gives 2T(-ln rho_peak)=ln(1+2T(1+rho_peak)); as T grows rho_peak->1 and 1-rho_peak~ln(4T)/(2T), D_peak->1. Thus near-unit hidden norm at a long finite horizon does NOT establish escape.

Native arbitrary-depth terminating controls: start y=1, odd ternary unit. Choose a>=3 among three consecutive exponents of the parity for which 2^a y=1 mod3, e.g. (4,6,8) or (3,5,7). Exactly one of these choices gives 2^a y=1 mod9, since 4 has order three mod9; select another. Then x=(2^a y-1)/3 is an odd positive ternary unit strictly greater than y, and its exact odd map is y with gap a. Iterating backwards gives first-hit depth increasing by one (strictly increasing inverse labels, no premature root). This proves existence at every integer T>=0 without universal capture. Exact local probe constructs all depths 1..256 (max seed length 721 bits), replaying 32896 native odd steps.

## CRL-04 — the continuous heat packet, transport and its Gamma–eta spectrum [PROVED LOCAL]

Only for the actual escape contribution (weight W_E, not presumed positive), the exact D_L^E=W_E F(rho^L) has natural smooth interpolation to real L>0. Its logarithmic-scale tail and density are

    D^E(s,u)=2 W_E/[1+exp(e^(s-u))],
    q(s,u)=-partial_s D^E=2 W_E c exp(c)/(1+exp(c))², c=e^(s-u).

Then partial_u q+partial_s q=0 and int_R q(s,u) ds=W_E. At each fixed scale the packet fades as u grows; its integrated norm migrates to s~u. The discrete dyadic Haar shell is precisely int_(ln L)^(ln 2L) q ds, because the endpoints use actual integer L. This continuum interpolation is derived from the exact escape-sector clock law; it is not an assertion that the full mixed D_L is continuous in L (divisibility matters).

For W_E=1 the amplitude chi_u(s)=sqrt(q(s,u)) is a normalized translated L²(R,ds) packet, chi_u(s)=chi_0(s-u). Translation is unitary and generated by the self-adjoint momentum -i d/ds on H¹; chi_0 is in that domain by the exponential left and superexponential right tails and their derivatives. For general W_E scale its norm accordingly. This is an explicit coherent effective advection model, not a derivation of a positive physical Hamiltonian or a native Collatz amplitude at noninteger L.

The positive variable c has normalized density f(c)=2 exp(c)/(1+exp(c))². The Mellin transform is
    M(z)=int_0^infty c^z f(c) dc=2 Gamma(1+z) eta(z), Re z>-1,
    eta(z)=(1-2^(1-z)) zeta(z).

For Re z>0 integrate by parts to get 2z int c^(z-1)/(1+e^c) dc. Expand the alternating geometric series: its partial sums are bounded by e^-c and dominated against c^(Re z-1), yielding Gamma(z) eta(z). Both sides analytic on Re z>-1 (eta entire, simple pole of zeta canceled; density bounded at zero and exponentially decaying), so equality extends to that half-plane. Negative arguments outside the convergence domain are not positive packet moments. The logarithmic Fourier transform is int exp(iks) q(s,u) ds=W_E exp(iku) 2 Gamma(1+ik) eta(ik), a literal spectral translation law.

In particular E[c]=2 ln2, E[c²]=pi²/3. With eta(0)=1/2, eta'(0)=(1/2)ln(pi/2) from zeta(0)=-1/2, zeta'(0)=-(1/2)ln(2pi), and Gamma'(1)=-gamma, differentiation under the integral gives
    E[ln c]=ln(pi/2)-gamma.
This is an arithmetic-clock-derived Fermi-type profile, not evidence of a physical Fermi–Dirac gas. It provides an explicit shared-origin Gamma/Euler normalization for the observational horizon rather than an arbitrary fitting constant.

## CRL-05 — exact release spectrum, Wallis heat action and logarithmic causal cost [PROVED LOCAL]

At fixed L=1 a root-terminating T>=1 has normalized cooling cumulative B_1(T)=rho^(2T)=exp(-2T exp(-u)). Its derivative
    h_T(u)=2T exp(-u) exp(-2T exp(-u))
is a probability density: set v=2T exp(-u), which has Exp(1) law under h_T du. The release time in u is ln(2T)-ln V, a translated Gumbel distribution with mean ln(2T)+gamma. The universal loading CDF F at L=1 has derivative q(s=0,u) for W_E=1 and mean gamma-ln(pi/2) by CRL-04, since c=e^-u. The centroid separation is exactly ln(pi T), with common Euler finite part canceled. For general fixed L the loading centroid is ln L+gamma-ln(pi/2); do not reuse the L=1 release formula for the general resolved L.

Define the dimensionless action of a per-source profile
    A_L(n)=int_R D_(n,L)(rho(u)) du.
For a periodic seed whose p divides L, write T=mL+v, 0<=v<L. Substituting B_L and dividing the odd geometric polynomial by 1+t gives the exact positive-difference expansion
    D_(n,L)=2 sum_(i=0)^(m-1) (rho^((2i+1)L)-rho^((2i+2)L))
                +2 (rho^((2m+1)L)-rho^((2m+1)L+v)).
Each summand integrates via a=e^-u, du=-da/a and
    int_0^infty (exp(-b a)-exp(-d a)) da/a = ln(d/b), 0<b<=d.
Proof: express the numerator as int_b^d a exp(-r a)dr, then Tonelli and integral 1/r. Therefore
    A_L(n)=2 ln[4^m/binom(2m,m) * (1+v/((2m+1)L))].
Empty products handle T=0 and m=0. For escape or a cycle with p not dividing L, the limiting D_(n,L)>0 by NX-04, so A_L(n)=infinity. This is a genuine full-profile action, not a finite-height estimate of a physical energy.

For the root at L=1,
    A_1(T)=2 ln[4^T/binom(2T,T)] =2 ln prod_(j=1)^T (2j)/(2j-1).
The Wallis normalization has a particularly transparent rigorous estimate without asymptotic fitting. Introduce independent mathematical random variables X,Y with CDFs F(u) and B_1(T)(u), respectively (only an auxiliary product measure on the two calibrated densities). Then D=Pr(X<=u<Y) and A_1=E[(Y-X)_+]. Since E[Y-X]=ln(pi T),
    A_1-ln(pi T)=E[(X-Y)_+]
              =int_R (1-F(u)) B_1(T)(u)du
              =int_0^infty tanh(a/2) exp(-2T a) da/a.
It lies between zero and 1/(4T) by 0<=tanh(a/2)<=a/2. Thus
    ln(pi T)<=A_1(T)<=ln(pi T)+1/(4T), T>=1.
For T=0 action zero. Values T=1,2,4,16,256: approximately 1.386294,1.961659,2.593364,3.932941,6.690884. The positive Wallis/central binomial factor is produced by integrating the causal collision law, and gamma cancels between the loading and release clocks. This is a new exact occurrence of pi in the relational model, not normality or a derivation of selected BBP digits.

For the full original source, Tonelli gives A_L=sum_n w_n A_L(n), including infinity. In particular A_1 finite implies universal Collatz, because a single genuine bad seed of positive w contributes infinity. More precisely A_1 finite iff every n terminates AND sum_n w_n ln(1+T_n)<infinity. The logarithmic moment condition follows in both directions from the displayed bounds; it is an additional unpaid premise, not implied merely by the conjecture. For fixed L, finite action requires no escape, all actual cycles have periods dividing L, and the analogous entry-depth log moment (equivalent at fixed L). No global bound proved. Native long finite examples can make large actions while terminating.

## CRL-06 — source-capture release tomography and the conditioning debt [PROVED LOCAL]

Let b(r)=sum_(n reaching root) w_n r^T_n (RD-03), with T_n=0 allowed and non-hitters excluded. Define the positive root-release measure on u by

    H_root(du)=partial_u b(rho(u)^2) du
              =sum_(1<=T_n<infty) w_n h_(T_n)(u) du.

Its total mass is W_1 minus the known initial-root mass sum_(T_n=0) w_n. Differentiation on compact u intervals is justified by uniform boundedness of v exp(-v), or define the positive distributional derivative and use monotone convergence. Every finite root-capture contribution releases exactly its original probability, no probability is created or deleted. The total root-release law may be subprobability; do not normalize away the missing mass. The log first-hit distribution need not have finite mean, so global centroid claims require the corresponding log moment.

With Fourier convention exp(iku),
    Hhat_root(k)=Gamma(1-ik) sum_(1<=T_n<infty) w_n (2T_n)^(ik).
Proof: Exp(1) integral after v substitution. Gamma has no zeros, hence exact complete release-spectrum data uniquely identify the finite source-weighted measure on log(2T) by Fourier uniqueness. This is a source-preserving spectral rotation into the first-hit distribution, not selected fast computation. Inverting finite-noise data is ill-conditioned: |Gamma(1-ik)|²=pi k/sinh(pi k) (reflection and recurrence, continuous at k=0), so high-frequency errors are amplified exponentially. The k=0 mass determines the true root basin weight once the initial root mass is added. No physical temperature or precision-free inversion.

## CRL-07 — a uniformly normalized escape detector and a positive moving Haar shell [PROVED LOCAL; selected bound OPEN]

Write b_per(r)=sum_(n eventually periodic) w_n r^T_n and P_not(L)=sum_(period p_n not dividing L) w_n. By CRL-02, C_L>=W_E. For resolved cycles q_d=1; other cycles contribute at most their mass. Uniformly,
    1-b_per(rho²) - (1-t)^2/4 <= C_L <= 1-b_per(rho²)+P_not(L),
and the particularly useful positive estimate
    0<=C_L-W_E<=P_not(L)+sum_(p_n|L) w_n min(1,2T_n(1-rho)).
Proof: for resolved cycles use B>=rho^(2T), and for unresolved bound the difference from rho^(2T) below by -(1-t)^2/4 since q<=1 and above by 1. For the second inequality use 1-rho^(2T)<=min(1,2T(1-rho)). In particular for ANY schedule L(rho) eventually divisible by every fixed integer (including clocks much larger than the horizon),
    lim_(rho->1) C_(L(rho))(rho)=W_E.
Each periodic seed eventually resolved and B>=rho^(2T)->1; bounded convergence over sources. This improves the raw moving-scale D limit NX-05 as an identification: even over-resolution does not suppress the NORMALIZED structural debt. However D/F division is unstable as F->0, and direct conditional-pair evaluation must pay rare-event or large-lag costs. No computational free lunch. At fixed rho, cofinal L->infinity gives B_L(T)->rho^T, hence C_L->1-b_per(rho); both iterated limits then recover W_E. Generic noncofinal schedules do not have this conclusion.

For an alternative strictly positive packet measurement define
    S_L(rho)=D_L(rho)-D_(2L)(rho)>=0.
By nested projections it is a squared Haar-detail norm, not a generic subtraction of independent noisy readings. Each genuine escape contributes exactly
    K(t)=2t(1-t)/[(1+t)(1+t²)].
Hence W_E<= S_L/K(t) at every finite aperture. K(1/3)=3/10; K(t)>=1/5 on [1/4,1/2] by elementary numerator/denominator bounds. For a cofinal moving clock with aL->ln3,
    S_L->(3/10) W_E.
This follows from NX-05 or CRL-02 and the exact per-escape shell. The finite bound does not require any period cutoff; the limiting exact isolation uses cofinality. Thus a genuine source-derived vanishing bound on a SINGLE moving positive Haar shell near the correct horizon suffices to exclude escape. Choosing clocks much farther out makes K too small and cannot certify anything at fixed precision. Nontrivial cycle exclusion is separate.

A further coercive resource sufficient criterion uses a declared scale cost exponent z>0:
    M_z(rho)=sum_(m>=0) 2^(zm) [D_(2^m)-D_(2^(m+1))].
It is finite for each rho because D_L<=F(rho^L) and the tail is superexponential in m. Nonnegative packet weights and the escape interpolation give
    a^z M_z(rho) >= 2^-z W_E int_a^infty c^z f(c) dc.
Proof: for L in [2^m,2^(m+1)), the shell weight 2^(zm) is at least 2^-z L^z; integrate the conditional escape density over these disjoint bins. Consequently
    liminf_(rho->1) a^z M_z >= 2^(1-z) Gamma(1+z) eta(z) W_E.
A subcritical source bound M_z=o(a^-z) excludes escape. Other unresolved odd-factor periods can also contribute to dyadic scale debt; this is a sufficient test, not an iff or physical energy without a calibrated scale Hamiltonian. The unweighted norm alone need not grow unbounded (it is <=1); the added coercive weights are a specified resource choice. No proof of the needed selected bound.

## CRL-08 — stable finite normalized return compiler on the original source [PROVED LOCAL]

CRL-02 makes C_L a positive normalized pair-difference observable without dividing a small raw packet norm. For n<=H, j<J, 1<=ell<=K, include the term

    w_n (1-rho)(1+t) rho^[r+2L floor(j/L)]
        (1-t)t^(ell-1) 1_(y_j != y_(j+ell L)),  r=j mod L.

The equal-label version gives the return probability. The two retained sums bracket C_L between retained difference mass and one minus retained return mass. For the true original prior the total omitted probability is exactly
    1-(sum_(n<=H)w_n)(1-B_L(J))(1-t^K)
    <=4/[pi²(2H-1)] + rho^J + t^K.
The last inequality is the earlier source-tail integral plus B_L<=rho^J and geometric lag tail. The terms retain the original source weights and may be enclosed rationally by the raw half-cell normalization interval (RD-09). They can be evaluated by the existing finite affine word decoder up to odd-event depth J-1+KL, at shortened length <=floor(log_2 H)+2(J-1+KL). This cost can be exponential and large even when t is tiny.

An exact alternative return gate: for k=ell L odd events, enumerate positive integer gaps (a_0,...,a_(k-1)) with total Kword<=2k; every positive odd cycle satisfies the bound by multiplying 2^Kword=prod_j(3+1/y_j)<=4^k. Construct C recursively from C=0,Kprev=0 via C<-3C+2^Kprev,Kprev<-Kprev+a_j. At closure candidate y=C/(2^Kword-3^k) must be positive odd integer; explicitly verify the prescribed valuations and literal return. Every actual y with A^k y=y has precisely one such chronological gap tuple, and every accepted tuple is genuine. For each selected earlier label, equality at lag ell L is precisely membership in this finite bank. This is a normalized return-compiler application of the inherited integer closure gate, not a classification for arbitrary k. Independent forward replay is a comparison oracle, not used to choose an admitted word. For the multiplier-five control the loose bound Kword<=3k suffices and includes genuine nontrivial cycles. The source-normalized pair formula and finite positive bracket are valid without assuming ultimate capture.

Next analytical target: bound C_L or the directly nonnegative S_L uniformly on the actual compiled source near the moving horizon, OR prove a subcritical resource bound on M_z. The exact finite formula gives upper/lower certificates but no uniform decay. High source/clock cutoffs cannot be discarded before the horizon; replacing selected visits by the Haar parity reference, or claiming that an artificially normalized clock creates return, fails the source test.

## CRL-09 — information entropy, thermal calibration and correlation firewall [PROVED LOCAL]

The Haar packet norm is collision/linear-entropy information, not a universal entropy unit. In the same-residue pair model let Z=(n,r) be the retained report, Y the full arithmetic label at one geometric time. Then
    1-D_L=E_Z sum_y Pr(Y=y|Z)^2.
Shannon H(Y|Z)>=-ln(1-D_L): for each conditional law Jensen against its own probabilities gives H>=-ln sum p², and another Jensen averages the convex -ln. This holds with infinite conditional entropy allowed; here H(Y|Z) is finite at fixed rho by the clock entropy bound. In the opposite direction there is NO distribution-free small-entropy bound from small D. For the control p=(1-epsilon,epsilon/N,...,epsilon/N), D=1-(1-epsilon)^2-epsilon²/N tends to zero as epsilon->0, yet H=h_2(epsilon)+epsilon ln N can diverge (epsilon=1/k,N=2^(k²)). This prevents identifying linear endpoint disentanglement with entropy of all remaining history. For nested coarse/fine reports C=f(D), the conditional Shannon decrease is I(Y;D|C)>=0 by the chain rule; its precise amount and units differ from a Haar norm split. On the history state the full tag entropy H(n,j)=H(w)+H(g_rho) is finite for rho<1; H(w)<infinity from n^-2 tails and H(g_rho)=-ln(1-rho)-rho/(1-rho) ln rho. Deterministic full label Y gives H(n,j)=H(Y)+H(n,j|Y). After endpoint merging the source distinctions remain in the other term.

For actual physical heat require a specified finite bipartite observer O and bath B, a fixed bath Hamiltonian H_B, a faithful initially Gibbs B marginal gamma_B=exp(-beta H_B)/Z, beta>0, and global unitary evolution (initial O:B may be correlated). Let S be dimensionless von Neumann entropy, I=S(O)+S(B)-S(OB), Delta denotes final minus initial, Q_B=Tr H_B(rho'_B-gamma_B). Direct calculation with log gamma_B=-beta H_B-ln Z gives
    beta Q_B=Delta S_B+D(rho'_B||gamma_B)
            =-Delta S_O+Delta I(O:B)+D(rho'_B||gamma_B).
The second equality uses conserved total entropy. For initially uncorrelated input I_initial=0, this is the Reeb–Wolf equality and implies Landauer's bound for entropy decrease. With initial correlations Delta I can be negative; the correction is load-bearing (already DAEMONIS main). Exact control: uniform supported classical pairs (X,B)=(0,0),(1,1), flat bath, reversible XOR permutation (X,B)->(X xor B,B). The observer becomes certain, bath marginal and energy unchanged, and the initial correlation pays ln2. Thus discarded visible entropy or hidden packet norm is not necessarily heat dissipated into a Gibbs bath. No physical bath is derived from the Collatz source; BR-08's modular calibration and BR-09's stress conservation require further hypotheses. A fully physical version of the proposal must supply the energy observable, the system-bath partition, the actual coupling and its reversible journal, and any irreversible reset or coarse-graining protocol. The arithmetic construction gives a precise informational current and cost ledger, not a second law in physical time.

## Execution, adversarial controls and claim ledger

- caloris_probe.mjs executed in connector JS runtime (exact reduced BigInt rationals): 1368 min-tail closed forms, 1368 stochastic-order and 2736 nested-min comparisons, 1368 min bounds, 12312 lag checks, 3888 loading/return factorization and 3888 normalized cooling checks (2448 actual positive 3x+1 or 5x+1 histories), 2880 resolved-cycle bounds, 36 mixed-model comparisons, 32896 root-ladder direct steps, 256 finite Wallis products and 96 exact peak derivative checks. Distinct-label shift is a declared synthetic control. Odd-period normalized-refinement failure tested. Receipt c69238f761c3bd4c0ce384857169190394e27782; probe blob 291a23e2754941cf5041aa5c9b418639c92e41dd.
- independent.py actually executed in local Python using Fraction, complex-integer arithmetic and mpmath 50 dps: 1872 exact resolved-cycle polynomials, 2016 shell comparisons, 4872 exact current antisymmetry tests, 672 cut-flux and 4872 phase-frame comparisons. Seven Mellin quadratures (real and complex arguments including -1/2), nine Wallis action quadratures, four release centroid quadratures are numerical smoke only, maximum errors ~7.15e-28, 5.35e-51, 1.07e-50 respectively. Analytical proofs above do not rely on quadrature. Committed probe blob 6c12f2620ec362e275c6e7ce20ebb420f066e303 matches executed local bytes SHA256 fe4f389abe8b917e27721865d13aeae213eea1bbffc58f468dffb4ffb14e9def; receipt 6b05c28ef82f9c2c951e4b70368ceb5e252f2f42. Separate language/method, still same-model authored, not independent human review.
- bank_probe.mjs exact connector replay: 3456 conditional pair factor checks, 544 minimum-tail checks, 23438 gap compositions across 3x+1 and 5x+1 periods 1..6, 99 valuation checks and 24 accepted cycle words (count includes repeated-period representations, not distinct primitive cycles); 6000 direct finite positive odd label/return comparisons (up to999), 6475 inverse-word entries selecting 90 labels (n<=15, odd j<=5), 1080 paired return gate checks and 16 exact normalized finite mixture brackets. Tests normalize the finite source to H=15 for comparison; full-source omitted weights handled by the analytic tail bound, no global numeric estimate. Probe 5fb02f1b6aa1992cadf7c35d076549d33798fdfe, receipt a457cd28b4359869dbbf52047eae938107859ec4.
- Run node caloris_probe.mjs, node bank_probe.mjs, python independent.py (mpmath dependency). Local full git checkout attempted; github.com DNS resolution failed. Connector immutable branch/tree comparison and readbacks are separate; required full provenance/unittest/observer/ordinal/Lean suite and hosted CI not certified. All additions only; no core/donor/canonical claims overwritten.

Ledger: CRL-01–09 PROVED LOCAL under explicit mathematical/source/physical hypotheses; test counts OBSERVED; no new global arithmetic proof. REFUTED generic implications: raw hidden norm is monotone; fixed-scale whitening implies global packet loss; normalized debt necessarily decreases when merely changing clock divisor; over-resolving raw packet amplitude certifies closure; tiny linear entropy implies small Shannon entropy; information discarded from a frame necessarily heats a bath. OPEN: uniform source-selected C_L/S_L or coercive moment control, all positive nontrivial cycle exclusion, finite global Wallis action, physical identification of the relational carrier and its Hamiltonian. The loading/cooling, release spectrum, and source bank share the same actual selected history; different representations do not create independent witnesses. Preserve the full Gram/journal, both directions of currents, actual arithmetic integer gate, finite tail, and source provenance. Frodo preserves labels and chronological return; Sam preserves w_n, pair normalization and bath/clock budget; Smeagol proposes the heat transport and Wallis/Fourier rotation; Gandalf checks positivity, current continuity, tail, fixed-clock monotonicity and thermodynamic calibration; Gollum deletes the source term, replaces actual selected histories by an iid law, or identifies observational aperture with physical time. CUCC conserves their joint relational ledger.
