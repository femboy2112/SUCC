# CH-01–08 — The coherence-carrying talisman

## CH-01. A chronological passive receiver

Fix b=16 and shell B..2B-1. Let v_n=k_n/H_n be the literal cofactor of PROOF_SPINE §1, not a sampled replacement. At one common origin u let j_i=floor(b {v_(B+i-1)+u}), i=1..B. Write e_j=|j>, q_j=B^-1 count(j_i=j), |+>=b^-1/2 sum e_j, D=I-|+><+|.

Use a single excitation among a source mode S, a receiver R with b internal channels, one arriving time-bin per encounter, and outgoing b-channel rails L_i. Empty modes represent vacuum; the one-excitation sector is a direct sum, not a tensor product of independently prepared digit photons. Initialize S=1, R=0, all other modes vacuum. At i with r=B-i+1 remaining emissions, an orthogonal rotation on S and a fresh mode emits amplitude 1/sqrt(B), leaving source amplitude sqrt((r-1)/B). Indeed the incoming source amplitude is sqrt(r/B) and the sine is 1/sqrt(r). A conditional permutation inserts this amplitude into internal channel e_(j_i); its inverse must be available and the input labels must be supplied without leaking excitation-path records. This can be an externally computed classical schedule at finite aperture, not a proof of a coherent source oracle. All relative propagation phases are calibrated.

Let T_i=e_(j_i)/sqrt(B). Apply the same rotation to each digit channel of R and T_i:

    R_i=sqrt((i-1)/i) R_(i-1)+T_i/sqrt(i),
    L_i=-R_(i-1)/sqrt(i)+sqrt((i-1)/i) T_i.

Each block is real orthogonal. Induction yields R_i=(Bi)^-1/2 sum_(k<=i)e_(j_k), hence R_B=sum_j q_j e_j. A basis change splits |+> and D. The bright probability is 1/b for every cloud, dark probability p_B(u)=||D R_B||²=sum q_j²-1/b, and total outgoing probability is 1-sum q_j². These add to one. In reverse order, inverse rotations and inverse digit permutations recover the original source excitation and vacuum, provided all outgoing modes and phases remain accessible. No irreversible deletion is required. Observing/tracing outgoing modes is not identical to reversible access to them.

All free modes may be assigned equal excitation gap E>0. On their finite Fock space or the one-excitation sector, number-preserving rotations commute with H_free=E N_total. With J=[[0,1],[-1,0]] real skew, A=iJ Hermitian, exp(-i theta A)=exp(theta J); a finite pulse H_gate(t)=g(t)A with integral g dt=theta (hbar=1) realizes each rotation, including its inverse. The readout transfers exactly E p_B(u) expected excitation energy into the dark receiver channels; the rest remains accounted for, including E/b bright. This is not total work of a physical controller, nor is E identified with the user's geometric momentum charge. One pulse consumed or emitted does not fund indefinitely many independent readouts; inverse evolution can reclaim it. External pulse scheduling, propagation, and digit preparation remain paid assumptions.

This is RC-01 with the global clock projection replaced by sequential recapture. Active receiver dimension b and each encounter's internal dimension are fixed; source/circuit/history and outgoing rail extent scale with B. Gates are local in the mode-interaction graph when arriving mode and receiver meet, not a proof of a local covariant QFT or bounded bandwidth. It is a one-pass construction conditional on shell length B and correct input labels. No autonomous BBP arithmetic or infinite single-shot computation. Uniform unweighted amplitude is optimal among passive one-output recombiners: a row w with norm <=1 and equal coefficients w_i=a for all B modes has B|a|²<=1. The construction saturates this, with the normalized incoming amplitude 1/sqrt(B) giving 1/B for each term.

For shared uniform u, coincidence probability of two labels is (1-b ||v_n-v_m||)_+ (circle distance). Thus mean p_B=A_v(1)/b where A_v is the full positive primitive tent of RC-01. Canonical PROOF_SPINE and RC-01 pay source completion; on covering dyadic shells p_B->0 iff base-16 normality. This uses the actual source, not a histogram chosen to fit normality. It is not a new asymptotic arithmetic estimate.

## CH-02. A cheap, uniform origin quadrature

p_B(u+1/b)=p_B(u) by global digit permutation. Set t=b u modulo 1. Each of B labels changes once around the period (ties counted sequentially, including the endpoint on the circle). One move from j to l changes sum c_j² by 2(c_l-c_j+1), using old counts; c_j>=1 and 0<=c_l<=B-1, so its absolute contribution to p is <=2(B-1)/B². Consequently total variation of the right-continuous periodic function f(t)=p_B(t/b) is <=2(B-1)/B <=2. On each grid cell of length 1/M the deviation from its left endpoint is bounded by the variation on that cell, counting jumps consistently. Therefore

    | M^-1 sum_(m=0)^(M-1) p_B(m/(bM)) - mean_u p_B(u) | <= 2/M.

This is uniform in B, denominators and digit law. The grid may be much smaller than the exact common-denominator origin bank. For M_B->infinity the average dark grid readout converges to zero iff the canonical mean does. Finite fixed M leaves a fixed error; individual origins can be blind. This is a deterministic quadrature bound, not an estimate of the selected source or a sampling-confidence statement. State preparation per origin and repetitions to measure a Born probability remain separate.

## CH-03. Hidden records and sharp coherence lifetime

If the time-bin labels leave normalized hidden marks r_i, the receiver amplitude vector is B^-1 sum e_(j_i) tensor r_i (the ideal transport with marks attached). Hence its dark probability is

    p_G=B^-2 sum_(i,j) (delta_(j_i,j_j)-1/b) <r_j|r_i>.

The ideal reference is all marks identical and phase aligned. Orthogonal records give (1-1/b)/B for EVERY source, including a constant lock. For a sign-alternating even-length lock, r_i=(-1)^i r gives p_G=0. Global reversibility alone cannot pay the marked phase readout. Both examples preserve total excitation.

Choose the explicit real exponential Gram model G_ij=lambda_B^|i-j|, 0<=lambda_B<=1. This is realizable: r_1=f_1 and r_(i+1)=lambda_B r_i+sqrt(1-lambda_B²)f_(i+1) with orthonormal f_i, giving unit norm and the claimed overlaps. For a lock all digits identical,

    p_lock=(1-1/b) [B+2 sum_(d=1)^(B-1) (B-d)lambda_B^d]/B².

For lambda<1 the response is <=(1-1/b)(1+lambda)/(B(1-lambda)). If B(1-lambda_B) is unbounded along a subsequence the response tends to zero along a further subsequence. Conversely if B(1-lambda_B)<=C eventually, then for B>=2C and B large enough, every overlap is >=exp(-2C) using log(1-x)>=-2x on 0<=x<=1/2. This yields

    liminf p_lock>0 iff B(1-lambda_B)=O(1).

The case lambda_B=1 needs no geometric-series bound. This result concerns visibility of the constant lock only. For uniform faithful recovery of arbitrary clouds in this model, sufficient is B(1-lambda_B)->0, since 1-lambda_B^d<=d(1-lambda_B) and

    |p_G-p_ideal| <= (1-lambda_B)(B²-1)/(3B).

Use the sum of |i-j| over ordered pairs and |delta-1/b|<=1. If lambda_B=exp(-gamma_B Delta u_B) for equal encounter spacings Delta u_B, fixed positive physical decoherence rate and growing B Delta u_B do not retain uniform visibility. The dimensionless coherence requirement is on the elapsed aperture, not merely each instantaneous gate. No physical law here requires exponential decoherence; it is a calibrated hostile family with exact threshold. A general sufficient condition is vanishing mean absolute Gram deviation from 1, and marked calibration must be established before inferring darkness of the authentic source.

## CH-04. Why the coherent history cannot be replaced by the mixed marginal

Let rho_ref be full rank on finite-dimensional accessible input H, with rho_ref>=m I, m>0. For any positive effect 0<=F<=I (including a fixed ancilla, unitary processing and positive readout pulled back to H),

    tr(F rho_ref)>=m tr(F)>=m tr(F rho)

for every density rho, since rho<=I. Therefore exact darkness on rho_ref forces F=0 and darkness on every input. In particular if rho_ref=I/d, signal probability <=d times the reference probability; finite tensor powers remain full rank. The approximate bound need not be uniform in growing dimension. This is an obstruction to a positive absolute null-stress readout depending only on a tracial reduced digit state, not a prohibition on signed relative measurements, state-dependent supplied reference preparations or coherent history access. CH-01 instead uses a marked coherent clock superposition whose reference is in a proper kernel. Dark amplitude is a nonlinear function of empirical distribution implemented via coherent history, not an effect linear in a single mixed digit marginal.

All-order statistical vacuum means every fixed authentic empirical cylinder tends to uniform (RC-04); it is not disappearance of the carrier's exact global structure. Purification by sum sqrt(p(w))|w>|w> yields tracial accessible states iff p(w) uniform, while global records remain. A one-time pad masks a lock just as well, so no inference without authentic recovery. A globally conserved hidden phase Gram is insufficient unless its accessible overlap is calibrated. This is a marked relational analogue, not Maldacena–Susskind's conjectured spacetime bridge (https://arxiv.org/abs/1306.0533).

## CH-05. Local covariant null-clock gates with reciprocal equation

This is a fixed-background classical field realization of orthogonal mode rotations, distinct from the autonomous finite history register of RC-05. Work in units c=hbar=1; choose a Lorentzian pp-wave chart

    ds²=-2 du dv+dx²+dy²-V(u)(x²+y²)du²,

including V=0. Take a real dynamical clock scalar chi and complex d-component field Z with the independent generally covariant matter action

    S_m=-int sqrt(-g)[ (grad chi)^2/2 + grad Z^dagger . grad Z
                      + Z^dagger M²(chi) Z ] d^4x.

Here d is finite, not necessarily fixed over all shell apertures. Choose fixed constants omega>0,m>0 and a real skew-symmetric J_l for each local mode pair, with smooth bounded, disjointly supported pulse functions g_l. Set

    M²(chi)=m² I+2 omega sum_l g_l(chi) i J_l.

This Hermitian matrix is positive if m²>2 omega sup_chi ||sum g_l iJ_l||; omega is a calibrated model parameter. The potentials are functions of a field, not of coordinate u in the action. Variation gives

    Box Z=M²(chi) Z,   Box chi=Z^dagger (M²)'(chi) Z.

The two matter tensors have reciprocal divergences proportional to +/-Z^dagger (M²)' Z grad chi; the sum is conserved on shell. Their canonical total null contraction is (k.chi)^2+2||k.Z||²>=0; potential nonnegative. No Einstein tensor has been used to define stress.

In the prescribed pp-wave, det g=-1, g^(uv)=-1, g^(vv)=V(u)|x_perp|² and g^(uu)=0; Box u=0. Put chi=u and Z=exp(-i omega v) psi(u,x_perp). The equation for Z is exactly

    i partial_u psi = [P_perp²/(2 omega)
        + omega V(u)|X_perp|²/2 + m²/(2 omega)
        + sum_l g_l(u) iJ_l] psi,

with P=-i grad_perp. On intervals where the transverse evolution is defined, choose psi=f(u,x_perp) exp(-i m² u/(2 omega)) a(u), with f solving the transverse scalar Schr equation and a'=sum g_l J_l a, a initially real. Then a stays real, its norm is constant, and a^T iJ_l a=0 for every real skew generator, including derivatives of the pulse combination. Thus Z^dagger (M²)' Z=0 pointwise. The clock equation holds exactly, not by omission of its reaction. The clock stress is not zero: dchi=du has null flux. This particular solution has zero scalar exchange term even during rotation. It does not imply zero energetic preparation cost, arbitrary control with no backreaction, or an observer-sourced finite controller. The transverse wave may be a normalized quantum test function, but the classical Z ansatz is a generalized fixed-longitudinal-frequency mode, nonnormalizable along the whole v direction. A finite spatial wave packet and source/reception geometry require new work.

For isolated pulses the internal propagator is exp(theta_l J_l), theta_l=int g_l du. The direct-sum mode-pair rotations of CH-01 and real digit-channel permutations up to signed extra idle channels can be implemented by these rotations. On the fixed background the normalized internal amplitude obeys Schrödinger evolution and any constant internal observable O has Heisenberg law

    d O_H/du = i U^dagger [sum g_l iJ_l,O] U.

The transverse Heisenberg variables obey X'=P/omega, P'=-omega V X, matching Jacobi optics as in LUMINIS. This is a field-local coupling between components at the same spacetime event; not yet a demonstrated mode-local spatial source/receiver realization for all B (the number of field components can grow, gates and data labels are prescribed). No automatic conservation of the finite register's physical free energy under changes of spacetime or gate control is inferred.

## CH-06. A direct backreaction obstruction

Now attempt to promote the very same massive fixed-frequency Z gate to a source of the pp-wave geometry above. Its covariant stress has

    T_vv=(partial_v chi)^2+2||partial_v Z||²=2 omega² ||Z||².

But pp-wave Ric_vv=0, g_vv=0, and hence (G+Lambda g)_vv=0. With positive kinetic matter and nonzero Z, the vv Einstein equation is impossible, even adding further matter satisfying the null energy condition on partial_v. This obstruction is independent of choice of transverse profile or rotation schedule. The declared solution of the reciprocal matter equations on the fixed background is not a self-consistent Einstein solution. To go beyond it, either use a probe limit, a different interacting geometry, or a different dynamical encoding; never silently insert the matter as a pure uu source. A null-clock field alone also contributes actual baseline stress. The next EHHS task is to solve the coupled characteristic constraints with both null directions and observer/controller stress, not to assume the old plane-wave metric survives.

## CH-07–08. The actual infinite-loop test

DEMONIS DM-08 needs calibrated integrated positive detector stress and one complete caustic-free actual ray; LUMINIS and RC-06 distinguish normalized optical recovery from mere continuation. CH-01 gives a finite signed coherent input to such a detector without an all-clock terminal interaction. CH-03 shows a new necessary calibration for its survival in one hostile class. CH-05 supplies exact local reciprocal matter equations for the finite rotations, but CH-06 prevents claiming the desired full backreaction on the old ansatz.

Next tests, with pass/fail/ambiguous outcomes: (a) feed authenticated original-zero cofactor, changed seed and deleted-winding lock through identical chronological marked instrument. Pass if exact primitive statistic recovered and lock remains uniformly bright, fail if either source or phase calibration lost; ambiguous if only a finite family survives. (b) derive a uniform cofinal phase-memory/resource law or independently bound total Gram deviation; test exponential loss, phase sign changes and orthogonal marks; no false darkness allowed. (c) solve a two-null-direction Einstein-matter initial-value problem with physical clock, receiver and observer stress, not frozen geometry. Pass finite constraint and stress checks first, then require one common affine normalization, independently calibrated detector charge, regular continuation and baseline budget. Finite existence remains ambiguous for cofinal existence. (d) attack TARGET PS actual complementary carry bound directly in parallel; a conditional optical normality theorem cannot discharge its own hypothesis.

No asserted energy per abstract bit, no proof of a physical horizon, no autonomous infinite loop or selected pi normality.