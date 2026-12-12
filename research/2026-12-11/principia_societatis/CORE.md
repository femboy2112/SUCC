# SO-01–03 — Triadic coupling and guarded observer dynamics

## SO-01. Source-conditioned CUCC and the pure three-way contrast (PROVED LOCAL)

Let R be a finite marked carrier, with reports s:R→S, f:R→F, t:R→T and fixed source/version/clock/basis. E=im(s,f,t) is the *realized* support. On signed real or complex arrays on E define M=(M_SF,M_ST,M_FT), the three pair-marginal sum maps. Two joint laws have the same three pair marginals iff their difference d is in ker M. This follows by linearity and holds without any product assumption. The orthogonal projector in counting inner product is P_3=I-M* (MM*)^+ M (SVD); dim ker M=|E|-rank M. Positive laws must additionally obey nonnegativity and normalization. A strictly positive law on E can be perturbed ±εd for any nonzero real d∈ker M and sufficiently small ε. This provides exact paired indistinguishability, not source authentication.

For complete support S×F×T, write each vector space as span(1) ⊕ zero-sum. A pair marginal sums along the missing coordinate; its kernel is the tensor with the missing coordinate in the zero-sum space. The intersection of all three kernels is the tensor of the three zero-sum spaces. Thus
\[
P_3=(I-J_S)\otimes(I-J_F)\otimes(I-J_T),\quad
\dim\ker M=(|S|-1)(|F|-1)(|T|-1).
\]
Here J is the constant orthogonal projector in counting measure. This formula is not valid on arbitrary partial support by simply deleting entries; use M on actual E. The product formula is an algebraic ANOVA/Hodge decomposition, not a claim of physical tripartite entanglement. A lawful observable z distinguishes a specific signed contrast iff <z,d>≠0; effects in im M* cannot. Need actual access to z independently of the existence of the mathematical contrast. Restoring a complete source mark can collapse a hidden sector by making reports deterministic; no observer generates new reality labels.

The two probability laws uniform on parity-even versus parity-odd vertices of a binary cube have identical pairwise laws, with signed difference ±1/4 at each of eight vertices, squared counting norm 1/2, and expectation +1 versus -1 for the parity character. This is a genuine three-way distinction and it disappears if any vertex is removed from this particular complete binary cube (ker M is one-dimensional and every nonzero vector in it has all entries nonzero). COLLATZ.md realizes this control by actual positive seed paths.

Conditional on a retained anchor t, the source-marginalized law p(s,f) can hide opposite signed cycle modes in different anchor strata. This is distinct from a new physical field. In an arbitrary weighted source space, conditional-expectation projections for different report pairs need not commute; do not transport the product projector to such a space without a proof.

## SO-02. Fellowship guard Hamiltonian, Green stability and intervention (PROVED LOCAL, classical projection theory)

Work in a finite-dimensional Hilbert space with declared basis. P is the orthogonal projector onto the jointly allowed SUCC/FUCC model subspace; Q projects onto a separately authenticated talisman constraint. For coherent effects, these may not commute. For literal diagonal support filters, they commute. Set R0=P_{ran P ∩ ran Q}. Define P0=P-R0,Q0=Q-R0 and c=||Q0 P0||. Then c<1: if norm one attained on a unit vector in finite dimensions, equality of both projection contractions would imply a nonzero common vector orthogonal to the common subspace. Degenerate cases c=0 included.

The guard generator and reciprocal Green operator are
\[
H_G=(I-P)+(I-Q),\qquad G_G=H_G^+.
\]
Its kernel is ran R0, since the two nonnegative projection defects sum to zero only in their common range. On R0⊥, for p=P0 v,q=Q0 v, |<p,q>|≤c||p||||q||. Therefore ||(P0+Q0)v||²≤(1+c)<v,(P0+Q0)v>. By diagonalization, P0+Q0≤(1+c)I. Hence
\[
H_G\ge (1-c)(I-R0),\qquad
\|G_G\|\le (1-c)^{-1}.
\]
For any normalized ket or density operator ρ,
\[
1-\operatorname{Tr}(R0\rho)\le \operatorname{Tr}(H_G\rho)/(1-c).
\]
The reciprocal is zero on the kernel. This bound prices sensitivity when the constraints approach tangency; it does not certify that Q really anchors the source.

For k≥1, alternating unnormalized projections satisfy
\[
\|(QP)^k-R0\|\le c^{2k-1}.
\]
Indeed (QP)^k-R0=(Q0P0Q0)^{k-1} Q0P0, with norm ||Q0P0Q0||=c². This is classical Aronszajn/Kayalar–Weinert alternating-projection theory (equality in operator norm in the general classical theorem), here applied as a proposed observer repair instrument. See Kayalar and Weinert, "Error bounds for the method of alternating projections", Math. Control Signals Systems 1 (1988), 43–59. Also ||exp(-u H_G)(I-R0)||≤exp(-u(1-c)) for u≥0 by the spectral theorem. This is a dissipative computational flow, not a Schrödinger unitary or physical heat transfer. Do not silently normalize an annihilated vector; R0ψ=0 means the attempted correction has no surviving component. A zero guard energy can also occur on a wrong source alias if Q is inadequate.

Example: adjoin a common one-dimensional direction to a two-dimensional plane. On the plane take P=diag(1,0), Q=vv*/25 with v=(3,4). Then c=3/5, H_G=(1/25)[[16,-12],[-12,34]], eigenvalues 2/5,8/5. The gap bound is sharp and successive projection sweeps have explicit contraction factor. Q=P gives one-step repair to P; mutually orthogonal filters with no common vector give zero, not a successful output. A genuine source-compatible component must be independently retained.

Connection to CNJ-03: H_rel=H_S⊗I-I⊗H_F^T, iℏ Jdot=H_S J-J H_F. It is a different generator, potentially signed. A fixed allowed subspace is preserved by its unitary for all times iff [H_rel,R0]=0 (differentiate and exponentiate). Otherwise use transported P,Q,R0 or openly specify a constrained/dissipative dynamics. Under a simultaneous unitary chart change U the guard, Green and R0 conjugate and c stays invariant; for time-dependent U the ordinary derivative requires the connection term. No physical Einstein-Hilbert action or native spacetime metric is inferred. No uniform gap as aperture grows is proved.

## SO-03. Identifiability and leadership rule (PROVED LOCAL finite set; policy proposal)

Given a finite candidate set V of source worlds, any deterministic probe a partitions V into fibers. A truly authenticated answer restricts to one fiber. A candidate can be uniquely reconstructed after a transcript iff the corresponding common fiber is a singleton; necessity follows because identical transcripts cannot distinguish distinct worlds, sufficiency by lookup. If N worlds have the same presently available transcript, any deterministic additional fixed-length binary transcript separating all N requires at least ceil(log2 N) bits by counting. A wrong but internally admissible report is not detected by any probe constant on that fiber. Two trusted-looking banks in conflict do not identify which is wrong without an independent reliability condition or third discriminating probe.

A proposed adaptive protocol: keep actual marks, allowed candidate supports, raw/transported effects, and cost separate. If support empty, reject conflict and seek a calibrated source check. If support nonsingleton, select a lawful probe that splits it (or report ambiguity if none exists); FUCC may propose alternatives, never authenticate them merely by agreement. If a certified singleton results, forward chronology can resume. If each successful probe strictly reduces finite V and the true source stays in V, at most |V|-1 successful refinements are needed (no guarantee such probes are accessible). New observations, rather than alternating already-known reports, pay the information cost. This is a finite conditional theorem, not a universal progress theorem.

TLICA: source-map adequacy σ, contact κ, probe availability μ, toolkit-relative discrimination φ, commitment ρ, and phase/coherence are separate. Empty support can mean wrong chart, source or measurement. Large overlap can mean redundancy, not truth. Zero marginal signal can mean a valid high-order interaction, noise, or normality; only a source-authenticated experiment distinguishes them. Do not define a composite truth score.

