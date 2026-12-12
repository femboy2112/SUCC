# RC-01–07 — faithful optical and quantum completion

## RC-01. Exact shared-origin primitive detector

Let b=16, I_B=[B,2B), v_n=k_n/H_n be the literal original-zero four-pole BBP cofactor of PROOF_SPINE §1. Use common H=H_(2B-1), v_n=k'_n/H. For u in the circle, j_n(u)=floor(b{v_n+u}), counts c_j, q_j=c_j/B. Let s=B^-1/2 sum_n |n>, +=b^-1/2 sum_j |j>. A reversible finite circuit computes j_n from n and the shared origin u, copies the output, and uncomputes all temporary work. Keep n,u and the digit output; do not leave which-clock scratch records. Set

    |psi_u>=B^-1/2 sum_n |n>|j_n(u)>,
    P=|s><s| tensor (I-|+><+|).

Projection onto s gives sum_j q_j |j>, hence <P>=sum_j q_j²-1/b. This construction does not first compute a histogram or pair score. For one common uniform u, two digit labels coincide with probability (1-b||v_n-v_m||)_+, by translated circular intervals. Thus

    p_B=int <P> du = A_v(1)/b,
    A_v(1)= B^-2 sum_(n,m) [b(1-b||v_n-v_m||)_+-1].

0<=p_B<=1-1/b. This is the FULL positive one-digit-width tent, not the signed far mask. The canonical proof spine pays near-pair cost and rational-to-completed transport. Directly the kernel is b²-Lipschitz and each cofactor differs from the completed phase by <=1/H_B+(8B+1)^-2, so |A_v-A_z|<=2b² times that error. On all covering dyadic shells p_B->0 iff pi normal in base 16 by the inherited criterion. No harmonic cutoff is needed. Finite exact uniform origin u=l/(bH), 0<=l<bH, integrates exactly since all jumps occur on this grid and labels are right-continuous. A finite abstract uniform-state preparation and exact reversible arithmetic are stipulated and paid. No fixed universal gate exactness, spatial locality or size-independent cost is asserted.

## RC-02. Exact event sweep

p(u+1/b)=p(u) by global digit permutation. In t=bH u in [0,H), initial j=floor(bk'/H), one interior event t=(-bk' mod H) per record, absent if t=0 (right-continuous start). At an event move j to l=j+1 mod b. Maintain Q=sum_j c_j², update by 2(c_l-c_j+1) using old counts. Sort, including ties at zero intervening duration. Then

    p_B=[b sum_intervals (t_right-t_left)Q-H B²]/(b H B²).

O(B log B) comparisons and O(B) count operations for fixed b, excluding source preparation, large-integer bit complexity and common denominator construction. This is not an algorithm for the far mask. Compare independent O(B²) pair formula and full-circle midpoint interval enumeration. Exact observed receipt in probe_receipt.json.

## RC-03. Information conservation can destroy interference

If |psi_u^r>=B^-1/2 sum_n |n>|j_n>|r_n>, then

    p(u)=B^-2 sum_(n,m) (delta_(j_n,j_m)-1/b)<r_m|r_n>.

Identical records recover RC-01; orthogonal records give (1-1/b)/B for EVERY cloud, even a constant lock. A globally reversible realization need not preserve the specific accessible statistic. The inverse uncomputation is part of the measurement contract.

A second control: apply digit phases e^(i theta_j). Both marginals and all Schmidt weights of |psi_u> are unchanged. But

    p_theta=sum_j q_j²-|sum_j q_j exp(i theta_j)|²/b.

For q uniform and alternating signs on even b, p_theta=1/b instead of 0. Relative orientation and phase calibration matter, not simply entanglement amount. This is a finite marked joint gluing test, analogous to Luminis L8, not a derivation of a physical wormhole. The phase can be compensated if known, while a phase-blind marginal probe cannot distinguish it.

## RC-04. All-order statistical vacuum versus hidden information

For any stationary b-symbol process, let p_k be the law of k consecutive digits and chi_h(d)=exp(2pi i h d/b). Its joint character C_k(h)=E product_j chi_(h_j)(D_j) is indexed by h in (Z/b)^k. Orthogonality gives exactly

    b^k sum_d p_k(d)^2 -1 = sum_(h != 0) |C_k(h)|²,
    D_KL(p_k || Unif_b^k)=k log b-H(p_k).

All fixed-order nontrivial characters vanish iff each p_k is uniform; this is the uniform Bernoulli law. For the actual empirical chronology (any stationary subsequential limit), uniqueness of this law is equivalent to normality. In a stationary process conditional predecessor entropy given L future digits decreases to the entropy rate h=lim H(p_k)/k, by the chain rule and Cesaro convergence of conditional entropies. If h=log b then all these conditional entropies equal log b, hence every p_k is uniform. This is a finite-cylinder version of CVL-04/L2. The reverse-branch condition specifies the same selected measure and is not a choice to replace it by a uniform reference.

Countercontrol with higher-order data: take independent blocks of 3 digits (A,B,-A-B mod b), A,B independent uniform, and randomize the origin phase uniformly over 0,1,2, giving a stationary process. Every two distinct sites are independent uniform, within or across blocks. Yet for three consecutive digits E exp(2pi i(D_1+D_2+D_3)/b)=1/3: aligned phase gives 1, other phases include an independent uniform digit. P(sum=0)=1/3+2/(3b). Even exact second-order whiteness does not imply third-order whiteness. For b=16 the exact triple-sum probability is 3/8 versus 1/16. The same construction with blocks of length k+1 defeats any fixed order k. Separately a biased independent product process has trivial tail sigma-algebra but biased marginals; no-discernible-infinite-tail does not imply Haar. These are stationary reference countermodels, not zero-seeded BBP histories.

For a k-digit distribution p, purify via |Omega_p>=sum_d sqrt(p(d)) |d>_O |d>_C. The accessible diagonal state is tracial iff p uniform; in that case global state still has k log b entanglement entropy and exact shared records. A stronger masking countermodel: append uniform independent key K in (Z/b)^k, perform unitary permutation |d>|K> -> |d+K>|K>. Output uniform for every input law (including deterministic lock), and all information recoverable with the key. With independent keys across clocks even all observed orders are white. Thus invertibility of the virtual field plus a tracial accessible output alone gives no inference on the authenticated input. A decoder needs a source-preserving access contract. Quantitative finite repair: if stochastic recovery R maps the observed uniform reference to source uniform, and ||R q-p||_1<=epsilon, then ||p-u||_1<=epsilon+||q-v||_1, because stochastic maps contract l1 and Rv=u. Cofinal recovery for every fixed cylinder suffices. This is a sufficient operational transport condition, not proved for the native virtual field. In the exact marked projector RC-01 the uncomputation supplies a finite phase-preservation contract, not a global field theorem.

"Vacuum heat" is a statistical analogy: tracial state of a finite nontrivial digit algebra. It is not the ground state of a general quantum Hamiltonian, nor does it determine physical temperature. A Gibbs state is tracial at beta=0 or for degenerate energies; a pure global ground state may have mixed marginals and nontrivial correlations. No stress follows merely from the number of indistinguishable alternatives.

## RC-05. Reciprocal energy exchange rather than an external displacement

At a finite aperture let Q be a two-level observer battery and D a two-level detector with equal gap E>0 and H0=E(N_Q+N_D). Prepare |1,0>. On the data and battery/detector use

    G=(I-P) tensor I + P tensor SWAP,
    H_int=J P tensor (I-SWAP), J>0.

G is self-adjoint unitary, [G,H0]=0; H_int is positive and commutes with H0. At t*=pi hbar/(2J), exp(-it* H_int/hbar)=G by the eigenvalues +/-1 of SWAP. Free evolution is a common phase in the one-excitation sector. For any data state psi,

    G|psi>|1,0>=(I-P)|psi>|1,0>+P|psi>|0,1>,
    Delta <H_D>= E <P> = -Delta <H_Q>.

Average over shared u gives E p_B. Detector gain is exact and independent of B in this ideal gate model. All source/clock/origin registers may have degenerate free internal energies, then source gates and G commute with H0. TT-03 compiles the gate sequence (including compute/uncompute and G) into an autonomous finite positive history Hamiltonian, retaining H0 conservation. The clock has its own preparation, finite hopping/time costs and eventual recurrence. The interaction is global on the clock register; not a localized covariant material coupling. Equal internal battery gaps are not a derivation of the author's physical momentum charge. A catalytic talisman can be a spectator returned by construction, but that does not pay acquisition/transport resources.

G²=I, so a second application reverses the transfer and restores the detector/battery even on a lock. Thus transient energy transfer and energy conservation do not imply irreversible charge. With fresh ground-state detectors and a single initially excited battery, after the first successful transfer it is depleted; uniform independent gain on all shells is NOT available for free. Reusing or recharging pays a separate ledger. This is an explicit obstruction to the naive infinite loop and a target for cofinal source-specific dynamics.

## RC-06. Delayed optical realization and quantum stress

Let B=2^j. Its shell readout p_B is available after clock 2B-1. Assign it to u in [L,2L], L=2B, fixed common affine normalization. Choose smooth g>=0 supported in (1,2) with integral one, and set V(u)=gamma p_B L^-2 g(u/L), gamma>0 small enough that 4 gamma max(g)<=1/4 (strict). Thus u²V<1/4 and L integral_L^(2L) V=gamma p_B. On a finite or infinite prescribed input chronology V is smooth locally, and total integral V finite even for a lock. As in Luminis L5 use the exact plane-wave metric ds²=-2du dv+dx²+dy²-V(u)(x²+y²)du² and a real classical massless scalar phi with phi'=sqrt(2V/kappa), choosing g a normalized smooth bump square. Box phi=0, T_uu=phi'^2, Ric_uu=2V; independent Einstein-scalar action with Lambda=0 solves the equations. This is a prescribed encoding, no autonomous source/controller stress. Infinite transverse plane is not finite total energy.

For y''+Vy=0, y(1)=y'(1)=1, define F=uy'/y, tau=log u, Q=u²V. Fdot=F(1-F)-Q; barrier 1/2<=F<=1, hence y positive, for all inputs including lock. Eopt=1-F satisfies Edot+F Eopt=Q. On each dyadic interval in tau, integral Q lies between gamma p_B and 2 gamma p_B. Variation of constants bounds endpoint Eopt above by 2^-1/2 previous Eopt+2 gamma p_B, below by gamma p_B/2; same upper control inside intervals. Thus F->1 iff p_B->0 iff selected normality. This does not demand summability of p_B. The complete rail and finite affine focusing alone hold even on the lock. The missing theorem is autonomous native recovery F->1 or a stronger resource law; prescribing the optical source does not prove it. For the probe-limit quantum transverse field in L7, i hbar psi'= [P_perp²/(2m)+m V X_perp²/2]psi, X'=P/m, P'=-mVX. Thus the same coefficient governs quantum canonical transfer and Jacobi optics, subject to units (m a fixed null-momentum parameter). Luminis already proves the transfer bounds for any such small integrated shell profile. No probe backreaction is inferred.

Separate fixed-background bridge: a free minimally coupled real scalar, centered Hadamard reference, smooth classical solution f, coherent displacement. Conditional displacement on P followed by trace over orthogonal data branches produces (1-p)rho0+p rho_f. By the quadratic stress and zero reference one-point function, Delta <T_kk>=p(k.grad f)^2 at null k. Both states Hadamard, use same renormalization; relative stress is conserved for on-shell f. But total renormalized stress need not obey pointwise NEC. For a smeared self-adjoint stress A with finite second moments, exact mixture variance is (1-p)Var0+p Var_f+p(1-p)(mean_f-mean0)^2. Thus a small mean excess does not establish small relative stress fluctuations. Semiclassical gravity is not justified by the finite mean identity alone. This is not a dynamical preparation, self-consistent semiclassical solution or quantized metric.

## RC-07. Next discriminators

(1) Implement source-authenticated local gates on actual rails with uncomputed which-clock marks, phase alignment and clock motion; pay source size, delay and finite coupling. Intertextus IX-04/05/09 and Demonis DM-06/07 constrain this. (2) Attempt genuine battery momentum exchange in the local covariant action, independently vary all fields including the native ruler and controller. (3) On one reacting solution test cofinal fixed-strength detector calibration and optical relative recovery, or prove the DM-08 positive focusing budget with all its hypotheses. A conditional summable budget is stronger than normality. Quantum renormalized null stress requires a separate positivity/averaging argument. (4) In parallel attack TARGET PS actual complementary carries. The gate and all-order vacuum criterion only identify the missing limit; no source-specific estimate is supplied. Required controls: same-forcing wrong seed, deleted winding, phase twist, orthogonal clock records, uniform roots outside chronology, fixed-order parity blocks, reversed battery transfer, fading gain. No claim of independent witness from two encodings of one input.
