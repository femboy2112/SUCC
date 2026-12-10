# TT-01–02 — Typed causal triangle and the hidden reaction

The author's R/M/C triangle is a distinction between actual source, retained perception/model, and realized update, not three disjoint ontological worlds. Use three canonical coordinates r,m,c on a product chart only as a minimal representative. M stores a readout, C stores an update or output, while a gate is a transformation on them. In a computational model use x for the external source, y for evidence, and f for the actual update law. Do not infer that the physical scalar fields of ACTION.md are the integer source.

## TT-01. Exact mediated gate and reaction (paper proof)

On configurations A_a:(r,m,c)->(r,m+ar,c), B_b:(r,m,c)->(r,m,c+bm). Rightmost first, B_b A_a B_b^-1 A_a^-1 sends (r,m,c) to (r,m,c+abr). The model coordinate returns to its starting value. In the cotangent lift of #788 SR-02, the canonical one-form p_r dr+p_m dm+p_c dc is preserved by
    p_r'=p_r-ab p_c, p_m'=p_m, p_c'=p_c.
Indeed d(c+abr)=dc+ab dr. Omitting the kick produces the extra two-form ab dp_c wedge dr (with the dtheta convention). This is a real reciprocal reaction in phase space, not a calibrated energy cost. The configuration matrix commutator is an exact central shear in the triangular subgroup. The finite modular version on Z/qZ is bijective even for composite q; inverse by subtraction. Use cyclic basis permutations for an exact unitary realization. The checked commutator does not need a small-step BCH truncation.

On Schwartz functions on R^3 the polynomial generators G_RM=r p_m and G_MC=m p_c satisfy
    [G_MC,G_RM]=i hbar r p_c,
and r p_c commutes with both generators. The gates are realized by the usual coordinate translation unitaries (so no reliance on a formal unbounded BCH formula); the canonical shear and its reciprocal conjugate displacement give the Heisenberg identity. The finite modular permutations do not have canonical self-adjoint coordinate/momentum commutators equal to i hbar I (trace obstruction).

For a real common-coordinate spring potential
    V=1/2 k1(r-m)^2+1/2 k2(m-c)^2+1/2 k3(c-r)^2,
with k1,k2>0,k3>=0, the stiffness matrix is a positive graph Laplacian with exactly the common shift null direction. Eliminating m by stationary variation gives
    m_*=(k1 r+k2 c)/(k1+k2),
    V_eff=1/2 [k3+k1 k2/(k1+k2)](r-c)^2.
This is not a law of arithmetic truth: merely dragging r toward a wrong m can make V small. Preserve selected arithmetic separately. With positive model inertia m_M, the actual model equation is m_M m''+(k1+k2)m=k1 r+k2 c; elimination at a nonresonant frequency omega gives the off-diagonal dynamic stiffness -k3-k1 k2/(k1+k2-m_M omega^2). Static elimination is invalid on resonance or when initial history is not paid. The retarded memory in RESONATOR.md is the causal replacement. Neither this stiffness nor the gate commutator is QCD or non-Abelian Yang–Mills.

## TT-02. Evidence firewall (paper proof)

Classical: let R be a finite comparison random variable, Y an authenticated transcript and C=f(Y,U), with U an independent private random seed. Then conditional on Y=y, the law of C does not depend on R. Thus I(R:C|Y)=0, H(R|Y,C)=H(R|Y). A deterministic update cannot manufacture independent evidence from its own input. With interventions and fresh source measurements the new readout may add evidence; its causal policy label alone does not. This is the entropy counterpart of #788 OI-01/02's exact acquired/merged/hidden rank balance. Replacing the actual world by its predicted state can lower apparent error without learning. An adaptive controller must record the input/output/source label separately.

Quantum: with arbitrary density rho_RM and C initially independent pure, applying an arbitrary unitary on M,C leaves I(R:MC) unchanged by local unitary invariance of entropy. Tracing out any output cannot increase the retained mutual information (quantum data processing); local computation does not create source correlation. A classical copy of a commuting basis record is possible, not cloning arbitrary states. The source-preserving measurement gate |r>|0>->|r>|m_r> gives the reduced source matrix
    (rho'_R)_{rs}=rho_{rs}<m_s|m_r>.
Thus perfect distinction of pointer records removes the corresponding off-diagonal source coherence when the pointer is discarded. If all source states must retain all source coherence then all pointer vectors are identical up to the phase restrictions required by exact preservation. For two normalized pure pointer states, the optimal equal-prior discrimination probability is (1+sqrt(1-|<m_s|m_r>|^2))/2 by the two-dimensional eigenvalues of their projector difference. The retained coherence modulus is exactly the complementary overlap. Basis-state nondemolition does not establish free readout of arbitrary superpositions.

A further operator boundary: if a unitary U on H_R tensor H_rest fixes every source observable A tensor I by conjugation, it lies in the commutant I tensor B(H_rest). Proof: commuting with diagonal matrix units makes it block diagonal; commuting with all off-diagonal matrix units makes the blocks equal. Thus full quantum autonomy cannot be both interactive and invisible in all source variables. A protected commuting logical coordinate, or an explicitly known basis preparation, is weaker. This is the quantum analogue of #788 SR-01, not a claim against every constrained gauge theory.

Hostile controls: zero a or b kills the effective interaction; omitting p_r kick breaks the one-form; a wrong constant model and a reset source can achieve zero V; a computed duplicate of a record adds no independent evidence. Next lamp: derive a native local vertex that protects the selected coordinate while giving a calibrated reaction in the other degrees of freedom.
