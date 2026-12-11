# AN-01–05 — Throat dimension, calibrated null compliance and the exact closed-loop false friend

## AN-01. Protected logical throat (PROVED LOCAL, finite-dimensional)

Let V:L -> R tensor E be an isometry, d=dim L. Let the complementary channel be constant on every density operator: Tr_R V rho V* = sigma_E. This is the operational version of zero leakage of logical information, not zero radiation energy. Write sigma_E=sum_(a=1)^r lambda_a |a><a| with lambda_a>0. On a logical basis expand V|i>=sum_a sqrt(lambda_a)|w_(i,a)>|a>. Constancy on matrix units follows by linearity (use basis states and real/imaginary superpositions). Partial trace of V|i><j|V* gives <w_(j,b)|w_(i,a)>=delta_ij delta_ab. Thus there are dr orthonormal vectors in R. Conversely any such family defines an isometry, a constant complement and a decoder: identify w_(i,a) with |i> tensor |a>, then trace out a. The bound dim R>=dr is sharp. On the occupied receiving subspace the isometry is exactly

    V|psi> = (W tensor I_E)(|psi> tensor sum_a sqrt(lambda_a)|a>_F |a>_E).

W:L tensor F -> R is an isometry. An exactly recoverable channel also has constant complement: dilate its decoder to an isometry R -> L tensor F'; the resulting pure logical output is |psi> for every pure input, so the full output factors as |psi> tensor |chi_psi>; linearity on basis superpositions forces the same ancillary ket. Trace all except E. This is the exact case of the established information-disturbance theorem (Kretschmann–Schlingemann–Werner, arXiv:quant-ph/0605009).

For a maximally entangled reference QL, I(Q:E)=0 and I(Q:R)=2 log d; the fixed exterior entropy S(E) may be as large as log r, entirely ancillary. At dimension d (minimal receiver), r=1 and the exterior is pure; exterior maximal mixing has a distinct resource price. A basis-copy isometry |i> -> |i>|i> is the hostile control: it leaks basis labels and destroys arbitrary off-diagonal coherence at R. A maximally mixed receiver cannot decode arbitrary messages from that same reduced state. Global reversibility plus a dark accessible view is weaker than recoverability at a designated endpoint. A Bell pair alone is not a signal channel: any trace-preserving local map at one endpoint leaves the other marginal unchanged. Neither this finite-dimensional theorem nor entanglement entropy determines a spacetime throat, stress tensor, or traversal.

## AN-02. Sharp calibrated null compliance (PROVED LOCAL)

Fix a common affine coordinate u on a null ray. R(u)>0 is the transverse optical scale (areal radius in spherical symmetry, scalar Jacobi scale for the isotropic plane wave below). Let a canonical real multiplet phi=a q with a(u)>=a0>0, ||q||=1; complex components may be split into real fields. Let K(u)>0 be a declared kinetic coefficient, so T_det,kk=K||phi'||^2. No inference from a relative quantum stress to total classical NEC is allowed. Define

    C(I)=int_I du/(R K),   E(I)=kappa int_I R T_det,kk du.

A prime denotes the fixed affine derivative. Orthogonality Re<q,q'>=0 implies ||phi'||²=a'²+a²||q'||²>=a0²||q'||². If q obeys i q'=H q, H Hermitian in units hbar=1, its Fubini–Study speed is sqrt(<H²>-<H>²). For a general differentiable normalized q the speed is sqrt(||q'||²-|<q,q'>|²). Either is <=||q'||. This uses the convention d_FS(q1,q2)=acos|<q1,q2>|. The projective path length is at least that distance (also follows by differentiating the overlap in a parallel phase gauge).

Let P be an orthogonal detector projector, q dark at the endpoints l,r of I and at the mark m have p=||Pq(m)||². The overlap of either dark endpoint with q(m) is <=sqrt(1-p) by Cauchy–Schwarz in ker P. Its projective angle is >=arcsin sqrt(p). Weighted Cauchy–Schwarz, separately on both halves, now gives

    E(I) >= kappa a0² (arcsin sqrt(p))² [1/C([l,m])+1/C([m,r])]
         >= 4 kappa a0² p/C(I).

Infinite compliance makes the bound vacuous. For scalar displacement D between endpoints the exact minimum of int R K |f'|² is D²/C, attained by f'=D/(C R K); hence the compliance dependence is sharp. The analogous projective reset bound before replacing arcsin sqrt(p) by sqrt(p) is attained kinematically by a constant-amplitude real great-circle arc out and back with constant speed in compliance time s=int du/(RK). This optimizer is not asserted to solve the full matter equations on an arbitrary specified metric. A finite discrete Cauchy–Schwarz and equality test is in probe.js.

A sign-independent receiver is possible without a biased baseline if the stored reference is a pure coherent state in ker P (RC-01/CH-01); CH-04 forbids a nontrivial positive dark effect on a full-rank marginal. A Hamiltonian with <H>=0 can have positive variance and a moving ray; zero mean internal generator is not zero stress. In the present matter representation stress includes the kinetic norm even if energy exchange between internal sectors averages to zero. Neither H nor its variance is a universal physical stress operator outside this representation.

## AN-03. Positive asymptotic affine slope would close a conditional normality route (PROVED LOCAL, hypothesis-dependent)

Use one future-complete isotropic twist-free null congruence satisfying the exact focusing equation R''=-kappa R T_total,kk/2, R>0 on [1,infinity), total null stress nonnegative and >=T_det,kk. These hypotheses hold along radial null rays in spherical symmetry and the isotropic plane-wave congruence used in AN-04; no general metric extension inferred. Concavity forces R'>=0 forever, so v_inf=lim R'>=0 exists and

    kappa int_1^infinity R T_total,kk du = 2(R'(1)-v_inf) <=2 R'(1).

For dyadic B and actual shell readout p_B, place a dark-reset window [2B,4B] with one interior mark. This starts after shell I_B=[B,2B-1] has arrived; fixed affine normalization, disjoint interiors. Assume K>=K0>0 and a>=a0>0, the same receiver realizes p_B at each mark with certified source/phase/delay, and v_inf>0. Since R(u)>=v_inf u/2 eventually, C([2B,4B])<=2 log(2)/(v_inf K0). AN-02 then yields

    sum_(B dyadic, large) p_B <= [2 R'(1) log(2)]/[2 kappa a0² v_inf K0].

(The displayed upper bound uses E>=2 kappa a0² v_inf K0 p_B/log 2; retain actual smaller budget if known.) Thus p_B -> 0. This is stronger than just normality; existence of a schedule with summable p_B must not be inferred from normality.

Arithmetic input is the canonical primitive detector. For x_n={U_n}, the exact zero-seeded four-pole BBP recurrence of Main XXVIII, define q_a(u) as the fraction of shell points in translated digit bin a (u is an independent shared circle origin, not the affine coordinate). Define

    p_B=int_0^1 sum_(a=0)^15 (q_a(u)-1/16)^2 du
       = (1/B²) sum_(n,l in I_B) (1-16||x_n-x_l||)_+ -1/16.

Proof: integrate pair bin collisions over one shared origin. Thus p_B=A_x(1)/16 in PROOF_SPINE.md and RC-01. It is nonnegative, <=15/16. The triangular kernel has absolutely summable Fourier coefficients, positive for nonzero h not divisible by 16 and zero for the other nonzero h. For completed z_n={16^n pi/16}, x_n and z_n have circular distance O(n^-2) by the paid BBP tail; the triangular kernel is Lipschitz so defect difference vanishes. Any weak limit of completed dyadic shell laws is invariant under x->16x mod 1 by the two end terms. If p_B->0, all primitive coefficients vanish on every such limit, and invariance gives the others, hence Haar. Conversely Haar implies defect decay. Dyadic shell Haar implies dyadic prefix Haar by weighted summation of shells; for any arbitrary N choose next dyadic prefix M with N<=M<=2N. Any subsequential prefix law is dominated by 2 Haar (inequality against continuous nonnegative functions) and is invariant. An absolutely continuous invariant measure for multiplication by 16 must be Haar by Riemann–Lebesgue and invariance of Fourier coefficients. Therefore every prefix converges to Haar; classical Weyl gives base-16 normality. The same reasoning proves the contrapositive: persistent native bias under the stated complete, faithful positive-amplitude readout forces v_inf=0 or loss of a different hypothesis.

The new conditional link is a geometric observable, v_inf, sufficient for uniform compliance even at exponentially separated source clocks. Not an assumption that bias costs constant energy by definition. If v_inf=0, then R(u)/u->0 by integrating the derivative, and for K=1 the dyadic compliance diverges. In particular R~sqrt(u) (the naked native radial growth cited in DM-08) has C([L,2L]) of order sqrt(L): no uniform gain from this distance bound alone. It neither disproves another detector coupling nor justifies substituting the naked radius into a reacting solution. A sparse biased subsequence can exploit vanishing gain even if the full sequence of gains is not summable.

## AN-04. A fully reacting closed-loop Einstein–scalar false friend (PROVED LOCAL)

Not just a prescribed scalar stress on a frozen background. In four-dimensional classical Einstein gravity, Lambda=0, choose u>0, v,x,y real, 0<alpha<1, kappa>0 and two minimally coupled free real massless scalars. Consider

    ds²=-2 du dv + R(u)²(dx²+dy²), R=u^alpha,
    omega=2 pi/log 2, A=sqrt(2 alpha(1-alpha)/kappa)/omega,
    phi_1=A cos(omega log u), phi_2=A sin(omega log u).

Use the ordinary Einstein–Hilbert plus scalar action, with matter Lagrangian -1/2 sum g^mu,nu partial_mu phi_i partial_nu phi_i. Its stress is derived by variation, not defined from the Einstein tensor. Because each scalar depends only on u and g^uu=0, Box phi_i=0 and its kinetic scalar contraction vanishes. The only nonzero stress component is

    T_uu=A² omega²/u².

The only nonzero Ricci component of this Rosen plane wave is Ric_uu=-2R''/R=2 alpha(1-alpha)/u² and scalar curvature zero. Thus all Einstein and scalar equations hold exactly, with no negative energy. The curves v,x,y constant have affine tangent partial_u; the congruence has zero twist/shear, optical scale R>0 and expansion 2alpha/u. From u=1 they run to infinite affine parameter without caustics. No past completeness claimed, and no wormhole/topological shortcut exists in this metric. Infinite transverse plane idealization; no claim of finite global Killing energy.

With |q>=cos(omega log u)|0>+sin(omega log u)|1>, the normalized internal ket obeys exactly

    i d|q>/du = H_int(u)|q>, H_int=(omega/u) sigma_y,
    <H_int>=0, Var(H_int)=omega²/u²,
    T_uu=A² Var(H_int).

This Schr equation is an exact kinematic representation of the classical two-component scalar solution; it is not an independent quantum matter or metric quantization. At u=2^j, |q>=|0>; at u=2^(j+1/4), |q>=|1>; at u=2^(j+1) it resets. The projector P=|1><1| therefore reaches probability 1 every period, or any prescribed fixed probability p in [0,1] at a fixed fractional mark (including the locked primitive defect 15/16). It preserves full pure state information and exact phase. Yet the focusing expenditure is

    E_j=kappa int_(2^j)^(2^(j+1)) R T_uu du
       =2 alpha (1-2^(alpha-1)) 2^(j(alpha-1)),
    sum_(j>=0) E_j=2 alpha=2 R'(1), v_inf=0.

The detector dark/bright/reset cycle is infinite, the signal remains order one, the total focusing budget is finite, and Einstein backreaction is fully included for these classical fields. This improves the generic attenuation counterexample by supplying a smooth closed internal trajectory with fixed dyadic cadence on an exact reacting geometry. It is not independent evidence of authentic BBP dynamics: the locked mark and geometry are supplied by initial/boundary data, with no demonstrated observer source-computation or autonomous receiver. The geometry realizes the missing-cost loophole even when phase fidelity and internal norm are perfect. It refutes the general inference from cofinal faithful reset plus finite focusing to scrambling; the extra positive slope/calibration condition cannot be dropped. Its null-field degrees of freedom are co-propagating in the phase sense (physical flux vector along partial_v); the transverse congruence partial_u measures their stress. Do not confuse a receiver's local clock with an independent null propagation channel.

A minimum of spherical areal radius R along a radial affine ray requires R''>0 at a nondegenerate minimum; hence T_total,kk<0 in the same Einstein equation. More generally a two-ended radial crossing with R' changing from negative to positive has negative integrated R T_kk on that interval. A protected logical throat is not such a geometric minimum. Maldacena–Susskind (arXiv:1306.0533) propose an entanglement/bridge relation, not a general traversable information tube; Gao–Jafferis–Wall (JHEP 2017, DOI 10.1007/JHEP12(2017)151) obtain traversability by an extra interaction and negative averaged null energy in a specified model.

## AN-05. Exact fixed-background null Schrödinger/Heisenberg probe (PROVED LOCAL; backreaction OPEN)

For an independent Klein–Gordon probe Z on AN-04, mass m, let Z=R^-1 exp(-i p_v v) psi(u,x,y), p_v>0. The wave operator is -2 partial_u partial_v -2(R'/R) partial_v + R^-2 Delta_perp. Substitution yields

    i partial_u psi=H(u) psi,
    H(u)=P_perp²/(2 p_v R²)+m²/(2 p_v), P=-i grad_perp.

On L²(R²), Fourier multipliers supply the exact unitary from u0 to u; the operators commute at distinct u. On the Schwartz core X'=P/(p_v R²), P'=0. The accumulated transverse propagation time is int du/R², finite to infinity exactly when alpha>1/2, logarithmic at alpha=1/2. Hence cofinal affine time need not supply cofinal transverse resolution in a fixed momentum sector. This is another operational discriminator; it is not a statement about arithmetic normality. Quantizing a probe on this background is a separate operation from quantizing the metric.

The nonzero p_v massive/complex probe has T_vv>0 wherever nonzero for the positive kinetic action, whereas the Rosen ansatz has G_vv=0. As CH-06 emphasizes for the Brinkmann chart, this mode cannot be inserted at finite backreaction into the same ansatz with other NEC matter. Either solve the two-null interacting geometry, use a genuinely null source, or declare a probe limit. The AN-04 source is genuinely null (partial_v phi=0), which is precisely why the exact geometry works. A zero mean gate generator, a dark reference, a coherent relative stress or a tracial reduced state alone never justifies replacing the total renormalized stress by a positive classical contribution. A semiclassical extension needs a Hadamard state, common renormalization, conservation and controlled fluctuations plus a signed/averaged focusing law (see Caloris and Fewster–Hollands arXiv:math-ph/0412028 for scoped 2D QEI theory, not a generic 4D bound).
