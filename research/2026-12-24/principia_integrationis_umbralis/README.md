# PRINCIPIA INTEGRATIONIS UMBRALIS
## Euler–Newton shadow integration on the selected Gamma–Aphex rail

**Stack:** VS draft #1028, head `8916c5144af764b545a80af71546ced086bc4a7d`, tree `9b87a0ff4f2f02f1271e54c72b683468f0861a62`. Research-only additive packet. **Native signed asymptotic cancellation and pi normality remain OPEN.**

**Question:** combine the modular integration constant and historical mixed phase term with the authentic Gamma source and original SUCC kinetic geometry, instead of seeking independent vanishing. Acceptance: exact inverse Hamiltonian and sewing, a positive selected kinetic witness (not a virtual independent source ensemble), exact Newton current driven by the native Gamma increment, a strictly specified residual cancellation target; controls must distinguish phase stationarity from Haar. This is mathematical arithmetic geometry, not a calibration of physical time, mass or EHHS stress.

**Domain and precedence:** b=16, canonical Duck/IR A=pi/b, m=b^k-1 with fixed k>=1 and native chronological phases z_i=m b^(s+i) A (s>=0). The fixed k,s=0 normality equivalence is SA-04/SC/VA/VS. M denotes any integer grid size >=2; the b-grid is the native selected branch. CR-04 already derived the finite Bernoulli Green kernel; SA-02 fixed H_M and its declared continuum clock calibration; historical PC-05 (PR #934) proved the renormalized cycle Green/resolvent convergence at the factor-one Laplacian convention. NG, IG and RG distinguish their arithmetic kinetic readouts from physical EHHS. This packet does not claim the classical Fourier/cycle identities as novel or replace those results: the additional join is **continuous cell interpolation of the exact Aphex complement, genuine common-shift kinetic square, native row-based collision certificate, and exact Gamma-driven refinement current**.

## IU-01 — Euler: the integration constant is a midpoint Green mode

Let B2(x)=x²-x+1/6 on [0,1], periodically extended. On the normalized M-cycle put

    Lf(a)=2f(a)-f(a-1)-f(a+1), H_M=(M²/2)L,
    <f,g>_M=(1/M) sum_a conjugate(f_a)g_a.

The mean-zero inverse kernel relative to normalized counting measure is

    G_M(a)=B2(a/M)-1/(6M²),
    H_M G_M=M δ_0 - 1,
    sum_a G_M(a)=0.

The wrapped second difference gives the equation at every vertex including the seam, and uniqueness follows since the null space of L is constants. Its eigenvalues are lambda_h=2 M² sin²(pi h/M), h=1,...,M-1. Consequently

    G_M(a)=sum_(h=1)^(M-1) exp(2pi i h a/M)/lambda_h,
    Tr' H_M^-1 = G_M(0)=(1-M^-2)/6.

For x=(a+t)/M mod1, 0<=t<1, define the two-vertex deposition Lambda_M(x)=(1-t)e_a+t e_(a+1 mod M), carrying the full unreduced x separately. Then

    <G_M,Lambda_M(x)>_sum
       = (1-t)G_M(a)+t G_M(a+1)
       = B2({x})-M^-2 B2({Mx}) =: K_M(x).

Proof: the straight interpolant of a quadratic B2 exceeds it by t(1-t)/M². Subtract the constant 1/(6M²) and combine the terms. In particular K_b is precisely the authentic Aphex kernel, not a fitted numerical approximation. For M=b,

    b² (G_b(a)+G_b(a+1))/2 = C_a=c_a²-sigma²,
    b² (G_b(a+1)-G_b(a)) = 2c_a,

with sigma²=(b²-1)/12 and c_a=a-(b-1)/2, as in VS. Thus C_a is specifically the **midpoint** of the vertex Green potential, and the mixed-phase term is its exact linear interpolation. Their cyclic Poisson charges are L C=b(δ_0+δ_(b-1))-2 and L c=b(δ_(b-1)-δ_0), so

    L(C+(2t-1)c)=2b[(1-t)δ_0+t δ_(b-1)]-2.

At t=0 and t=1 the source sits on adjacent vertices; no seam charge is removed. The discrete integration constant and phase debt form one moving source-potential system.

Taking the Fourier transform of the midpoint identity gives

    C_a=b² sum_(h=1)^(b-1) cos(pi h/b) exp(2pi i h(a+1/2)/b)/lambda_h.
    For b=16: C_a=sum_(h=1)^7 cos(pi h/16)/sin²(pi h/16)
                                   *cos(2pi h(a+1/2)/16).

The Nyquist midpoint mode vanishes; the original vertex Green Nyquist mode does NOT vanish, and the slope retains it. The shape is a periodic sampled quadratic with a dominant cosine, not a pure sinusoid. The exact fundamental amplitude is cos(pi/16)/sin²(pi/16); the higher harmonics are essential.

## IU-02 — Newton: original SUCC Hamiltonian and the finite variational action

The declared SUCC arithmetic circle Hamiltonian is H=-1/2 d²/dx² on the unit circle. H_M is its exact linear finite-element stiffness operator **with the normalized vertex mass inner product**: if I_M f linearly interpolates f between vertices,

    <f,H_M f>_M = (M/2) sum_a |f(a+1)-f(a)|²
                 = (1/2) integral_0^1 |(I_M f)'|² dx.

The continuum L² mass matrix of the interpolant is not being equated to the lumped normalized counting mass. This is exact stiffness, not an exact finite-dimensional spectral equivalence of the full continuum operator. Centered Fourier windows give lambda_h->2 pi² h² at fixed h; sin(pi |h|/M)>=2|h|/M for |h|<=M/2 yields lambda_h^-1<=1/(8h²). Dominated summation gives convergence of inverse traces to 1/6=zeta(2)/pi²=-2zeta(-1). PC-05 used L scaled by M², so its trace is half ours; no hidden factor of two. No physical clock or Einstein–Hilbert scale is fixed.

For a probability vector p_a, set rho=M p-1 and let psi=H_M^-1 rho (mean zero). The exact Euler–Lagrange equation of

    A(f)=1/2 <f,H_M f>_M-<rho,f>_M

on real mean-zero vectors is H_M psi=rho, with unique minimizer by positive definite H_M there. The on-shell action is -<rho,psi>_M/2. Put u_a=p_a-1/M, F_a=sum_(v=0)^a u_v, Fbar=(1/M)sum_a F_a. Newton's cyclic primitive solves

    psi(a+1)-psi(a)=-(2/M)(F_a-Fbar),
    E(p)=<rho,H_M^-1 rho>_M
        =(2/M) sum_a (F_a-Fbar)².

The integration constant Fbar is forced by zero net winding of the potential, not by discarding a degree of freedom. This is a nonnegative square of the complete signed cumulative occupancy debt, not an independent positive covariance assumption.

## IU-03 — The selected Aphex sum is a common-shift kinetic square

For ANY actual finite cloud z_0,...,z_(N-1) in the circle, introduce one common grid offset u uniformly integrated over [0,1) in cell units, not independent samples and not an average over source hypotheses. Let p_u(a)=N^-1 #{i: floor(M z_i+u) mod M=a}. Define ordered pair deposition

    P_M=(1/N²) sum_(i,j) Lambda_M(z_j-z_i).

For fixed pair i,j, write M(z_j-z_i)=a+t modulo M. Since {M z_i+u} is uniform, the difference of the cell labels is a with probability 1-t and a+1 with probability t. Thus the exact deterministic-grid integral is

    P_M(d)=integral_0^1 sum_a p_u(a+d)p_u(a) du.

This does NOT average over A or assign a probability law to its digits. It is a mathematical identity for the original selected pair cloud, including self-pairs. The sorted-event probe independently reconstructs the integral from the exact times at which the common offset crosses each raw cell boundary. Combining IU-01/02 gives

    E_M(z)=(1/N²) sum_(i,j) K_M(z_j-z_i)
          =sum_d G_M(d) P_M(d)
          =integral_0^1 E(p_u) du
          =(2/M) integral_0^1 sum_a (F_(u,a)-Fbar_u)² du.

At M=b this equals the signed Aphex energy E_N. This is the promoted **finite signed cancellation identity**: all branch and mixed terms have combined into one positive kinetic norm. It does not say that the norm tends to zero. Positivity is proved for a single cloud; inconsistent row-reference coordinates do not inherit it for free.

**Euler aliases kept:** for h=0,...,M-1 let P_hat(h)=sum_a P_M(a)e^(2pi i ha/M). Then

    P_hat(h)=integral |sum_a p_u(a)e^(2pi i h a/M)|² du >=0,
    E_M = sum_(h=1)^(M-1) P_hat(h)/lambda_h.

For empirical mu=N^-1 sum_i δ_(z_i), hat of the continuous character interpolant is given by the periodic translate of the cardinal tent. Integrating the tent over its two linear segments (or convolving two length-1/M boxes) yields Fourier coefficient sinc²(pi n/M) at n≡h mod M, zero otherwise. Here sinc(x)=sin(x)/x, sinc(0)=1. The coefficients follow directly from the Fourier integral of the normalized triangular pulse; they are absolutely summable. Hence

    P_hat(h)=sum_(n≡h mod M) sinc²(pi n/M) |mu_hat(n)|².

Multiplying by lambda_h^-1 cancels the sin² factor EXACTLY, yielding 1/(2 pi² n²) for each n not divisible by M. In particular the b-grid finite channels preserve the entire infinite primitive Fourier bank with correct alias weights, not merely a low-mode sample. h=0 gives P_hat(0)=1, with all n≠0 multiples of M invisible because sinc vanishes there; their Green energy is a distinct complementary rail. For 16, the probe independently verifies every channel and weighted sum in exact Q(zeta16)=Q[X]/(X^8+1). Nonnegative channel values follow from the square representation, not from coefficient signs of an algebraic number.

The continuum Green rail is recovered by exact telescoping

    K_(b^r)(x)=sum_(l=0)^(r-1) b^-2l K_b(b^l x).

For chronological z_i=m b^(s+i)A, shifting by l replaces at most min(l,N) observations, so |E_b(b^l z)-E_b(z)|<=4 K_b(0) min(l/N,1) by total-variation comparison of the ordered pair laws (K_b has sup norm K_b(0)). Therefore, uniformly in r>=1,

    |E_(b^r) - (sum_(l=0)^(r-1)b^-2l) E_b|
      <=4 K_b(0) b²/[N(b²-1)²].

The omitted Green tail is bounded by b^-2r/6 from the B2 identity. Taking r→infinity recovers the original arithmetic H^-1 energy with the same boundary estimate against E_b/(1-b^-2). A refinement does not magically force the coarse norm to zero.

## IU-04 — One scalar near-collision statistic is the exact remaining target

Define the dimensionless shifted-bin collision excess

    Xi_M=M P_M(0)-1
        =integral_0^1 [M sum_a p_u(a)²-1] du
        =sum_(h=1)^(M-1) P_hat(h) >=0.

Because 8<=lambda_h<=2M² (use sin concavity), IU-03 yields

    Xi_M/(2M²) <= E_M <= Xi_M/8.

This is a source-independent identity on a genuine cloud, not yet a source-specific bound. It is also a direct criterion requiring only one rational proximity observable on the native cut array:

    tau_M(x)=max(1-M ||x||_T,0),
    P_M(0)=1/N+(2/N²)sum_(i<j) tau_M(z_j-z_i).

The maximum formula holds for all M>=2 (at M=2 the midpoint is zero); no artificial bin boundary. Psi's cumulative current, the Fourier bank and the signed branch-moment sum all vanish asymptotically iff this excess vanishes, at the fixed b.

Use VA's native critical cuts J=D_j, p_ij=q_ij B_J, q_ij=m(b^(s+j)-b^(s+i)). Retain the exact amplitude shift from the true phase q_ij A, bounded by e_ij=q_ij delta_J times VA's normalized source upper-gap cap. Define

    P_M^0=(N e_0 + sum_(i<j)(Lambda_M(p_ij)+Lambda_M(-p_ij)))/N²,
    Xi_M^0=M P_M^0(0)-1,
    eps_M=2/N² sum_(i<j) min(1,M e_ij).

The tent coordinate is M-Lipschitz and the vector deposit is 2M-Lipschitz in l1, so |P_M^0(d)-P_M(d)|<=eps_M, ||P_M^0-P_M||_1<=2eps_M; |Xi_M^0-Xi_M|<=M eps_M. Since VA proved 2/N² sum min(1/4,L e_ij)<=128/N, L=(b-1)/b, we have eps_M<=128 max(4,M/L)/N. For fixed M, this tends to zero; the receipt uses tighter pair-specific bounds. Common certified A_J is a different true finite rational cloud with coherent phases and a single shared completion interval. Its collision and positional error intersect the row-reference certificate; the signed four-lane refinement is retained. A row-reference Xi^0 may have either sign at finite N, within error; never apply PSD directly to it.

For s=0 and any one fixed k>=1, by VA/SA and the inequality above,

    pi base-16 normal <=> Xi_b^0 -> 0
      <=> (2/N²) sum_(i<j) tau_b(q_ij B_(D_j)) -> 1/b.

This is a single concrete *source-selected* overlap/collision target. No hypothesis distribution, no assumption of independent radix branches. Its advantage is avoiding independent cancellation of the signed variance and mixed correlations. It remains an open number-theoretic estimate. No generic triangle inequality proves it. A bound on this one scalar suffices; the coordinate itself is not an unqualified physical probability.

## IU-05 — Newton flux: the native Gamma diagonal pays transport, not selection

For M-grid deposit, define signed edge current along a raw segment x->y,

    J_a(x,y)=M integral_x^y 1_[a/M,(a+1)/M)({t}) dt.
    Lambda_M(y)-Lambda_M(x) = div J, (div J)_a=J_(a-1)-J_a.

This follows by differentiating the piecewise-linear deposit away from boundaries and integrating. For a complete turn every J_a=1, divergence=0: the circulation is retained, not inferred to be absent. The exact Green work is

    K_M(y)-K_M(x)=sum_a J_a (G_M(a+1)-G_M(a)).
    sum_a J_a=M(y-x),    ||J||_1=M|y-x|.

The latter holds because the segment is oriented monotonically in raw turns. This is finite Newton calculus at all corners, no smooth Taylor approximation at the seams. The probe integrates via the primitive floor(x)+clip(M{x}-a,0,1), preserving integer deck counts.

For native j, VS-03 gives D_(j+1)-D_j=e∈{0,1}; H_j=0 if plateau and H_j=m b^(s+j-D_j)g_(D_j) if step. Then on the + diagonal,

    p_(i+1,j+1)=b p_ij-h_ij,
    h_ij=(1-b^(i-j))H_j>=0.

On the negative diagonal the signed kick reverses. The same four signed Gamma lanes that drive the dyadic address lift and odd drift in VS now drive this exact **edge current**. No fitted transport. VA critical_motion bounds H_j<=b(1+8/(8D_j+1))² *16/(8D_j+1). Using D_j>=floor(j/2), 8D_j+1>=j, gives the conservative H_j<=20736/j for j>=1. Current receipt uses exact rational H_j. No infinite mass or kinetic rescaling asserted.

Two exact maps from the (bM)-grid are necessary. R deposits a fine vertex at its own circle position on the coarser grid, and T sends its index a to a mod M. For every x,

    R Lambda_(bM)(x)=Lambda_M(x),
    T Lambda_(bM)(x)=Lambda_M(bx).

The first uses linear interpolation across nested vertices; the second follows from bM x=a+t. Thus R P_(bM)^0=P_M^0 exactly. T is the forward radix map, distinct from R: the coarse histogram alone cannot reconstruct it. For example, the equally weighted pair of x=0 and 1/M has the same coarse averaged deposit as the point x=1/(2M), but their radix-pushed deposits differ for suitable M (take M=16); the fine measure is not silently replaced by coarse probabilities.

Let D_M(x)=Lambda_M(x)+Lambda_M(-x). Define boundary vectors F=sum_(j=1)^(N-1)D_M(p_0j), L=sum_(i=0)^(N-2)D_M(b p_(i,N-1)). Let J be the sum of the two signed currents J(b p_ij,b p_ij-h_ij) and J(-b p_ij,-b p_ij+h_ij) over j<=N-2, i<j. The diagonal self-pair terms cancel. Reindexing the exact triangular array proves the Newton equation

    N²(P_M^0 - T P_(bM)^0)= F-L + div J.

This retains both endpoint boundaries and the full current. Consequently

    ||P_M^0-T P_(bM)^0||_1
      <= 4(N-1)/N² + (4M/N²)sum_(i<j<=N-2)h_ij
      <= (4+4M*20736)/N.

Tested on actual steps/plateaus and several resolution marks. This is a genuine vanishing **native signed transport defect**, even for M=o(N); coordinate-source errors also paid for fixed M. The Green work of that defect is bounded by ||G_M||_infty times its l1 norm. The identity does NOT show that P_M^0 approaches a uniform vector. Radix invariance has many non-Haar invariant measures. The unclosed piece is precisely the selected collision excess in IU-04, not the Gamma transport defect.

**Hostile witness:** z_i alternates 1/(b+1), b/(b+1), a moving nonlocked two-cycle preserved by radix b. For an even-size cloud, T P_(bM)=P_M EXACTLY for every M, but at M=b its pair overlap is P_b(0)=1/2 (the different phases have circular distance 2/(b+1)>1/b), Xi_b=b/2-1=7. Its Green energy is strictly positive. This is not the BBP source. It refutes any universal inference from even exact transport closure to selected cancellation, without relying solely on a locked zero counterexample.

## IU-06 — Carry, scope and next discriminating lamp

Preserved: raw source-selected p with CRT marks and binary/odd conductor, signed lane Gamma kicks and actual critical staircase; all tent weights, clock offset event boundaries and raw cell addresses, individual cyclic cumulative primitive and zero-mode constraint, original phase pair and signed error; both signs of edge current with integer winding and explicit first/last boundary; fine-grid forward and restriction maps, infinite Fourier alias weights, shared source unknown interval and signed refinement. Observed positive norm is not a physical stress or general truth certificate. Unspecified future information is not mathematically encoded merely by calling it unknown-unknown; the admitted completion fiber and obstruction are explicitly marked.

**Next:** prove a source-specific asymptotic upper bound on Xi_b^0, i.e. native excess near-collision count (tent weighted) at the authentic row centers. Need a mechanism beyond transport invariance, e.g. quantitative anti-clustering across odd historical Gamma kicks in high dyadic depth, with cut-plateau and same-binary odd mutation controls from VS. New positivity turns the target into a nonnegative collision defect plus paid error. It does not supply the estimate. A useful experiment is to compare tent-overlap cross-window covariance at fixed resolution on separately prepared late windows, use exact signed step/plateau currents to identify unexplained occupancy, then prove a uniform bound, not extrapolate charts. No pi-normality proof.

Reproduce from root: `python research/2026-12-24/principia_integrationis_umbralis/probe.py`; compare stdout to `gzip -dc research/2026-12-24/principia_integrationis_umbralis/receipt.json.gz`. See CLAIMS and VALIDATION. No canonical claims modified.
