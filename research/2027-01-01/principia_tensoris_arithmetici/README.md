# PRINCIPIA TENSORIS ARITHMETICI
## Source-locked CUCC energy–momentum, boundary transport, and actual arithmetic rank comparison

2027-01-01. Additive research on draft #1254 parent 1ee9f94c4044c84e4d32db603e665539a0f5d6c5. No main merge, external comment, physical identification, or proof of the external transcendence theorem. This is a finite exact interface to specified statements in Paper XXIX, not a substitution of native BBP or Collatz objects for the paper's period category. The term energy in that paper denotes an arithmetic localization, not a squared-norm tensor. Keep those types distinct.

## TA-00 — Inheritance, target, and source lock

Leah's December 13 formulation: rest contribution / momentum contribution / total energy-information square correspond to SUCC / FUCC / CUCC; this is a recovered prompt summary, not an independently authenticated raw transcript. The October 30 [arithmetic mass shell](https://github.com/femboy2112/SUCC/blob/3d9c16063e7a0ec69f9713065f5007375ea3a917/research/2026-10-30/arithmetic_energy_momentum/OPERATION_ARITHMETIC_ENERGY_MOMENTUM.md), EM-8, already requires one shared source: E²−P²=4ρ(a) Cov(J+,J−), failing under independent posterior resetting. December 28 [TENSORIS CAUSALIS](https://github.com/femboy2112/SUCC/blob/fbda07ca03e58a9967eef2e5f2a38ba52803e3d5/research/2026-12-28/principia_tensoris_causalis/MANUSCRIPT.md), TC-05, retains the complex primary/complement phase pair and invariant Gram; it also shows exactly why zero transverse stress on a fixed chronology does not control longitudinal pressure. December 31 [CURVATURAE PRIMITIVAE](https://github.com/femboy2112/SUCC/blob/0702872232b6c87e52e3ad1b6f9d63f4667e51a3/research/2026-12-31/principia_curvaturae_primitivae/README.md), CP-04, uses a common log coframe, current J, second moment T, and contragredient primitive covector. Its formal log polynomial is not a proof of algebraic independence of evaluated logs. December 9 [TRINITATIS action](https://github.com/femboy2112/SUCC/blob/4c41f6e05742f71acbc764eaf01623240626db27/research/2026-12-09/principia_trinitatis/ACTION.md) is a declared physical variational model; do not substitute its physical stress for the arithmetic object here.

Actual external source: [Paper XXIX](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex), exact inspected blob 95b6aaea7ba9958efe2ca483823c6eac683bb30f. Labels and line anchors at that blob:

- localization:rooms (45009–45136): room lengths, legal receiving fees, fixed coefficient diagrams and valid residual denominators.
- localization:blocks (45163–45243): equal energy and arithmetic leading lengths for finite operand equations; integral intermediate-variable graph and residual leading rank inequality. Actual leading lengths are not ordinary finite rank. The text invokes arithmetic:operations, arithmetic:gauges, localization:external and [S2] Cor. 8.13/Prop. 4.2; these analytic/arithmetic dependencies are not proved by the following finite lemma.
- archimedean:signal (70896ff): scalar numerical zero leads to vanishing of the SUM of all traversals on the same operand kernel in the arithmetic energy object.
- archimedean:matching and archimedean:guarded/guard (71359ff, 71614ff): vary color on a prior hinge, require a right inverse commuting with external operand equations; top cochain data (not just its principal parts) matters.
- rank contradiction (71752–71803): block with first row E, second row S,d₁; compare actual leading ranks after guards and residue switch. The switch kills the boundary J and must have rank on the WHOLE SUM.
- archimedean:rank (61916–61937), cycle and free: rank of augmented reflected-character rows over the mixed-period field M.

Causal source lock = one diagram with fixed object, integral model/lattice, rational comparison, actual Betti/de Rham matrices, source/terminal pins, clock, word/cochain labels, intermediate variables and equations. Every derived observer report must give a map from this same marked source or a proved compatible lift. No pairing of independently attainable marginals. No numerical period reduced directly modulo a prime. This is the finite source-lock contract, not proof of its availability for the entire arithmetic tensor curve.

Sister work: #1255 NEXUS PERIODORUM already has reflected trace row coordinates, common-rational-gauge and field membership fork. #1259 LOCALIZATIONIS HILBERTIANAE already has the integral operand graph and quantitative singular-value/height bridge. Preserve credit and reuse both; our contribution is the metric-covariant factor/exterior tensor, explicit row/column boundary transport and exact rank-deficit ledger connecting them. See SISTER_HANDOFF.md.

## TA-01 — CUCC competitor: the full source-locked block and its vertical fiber (paper proof)

Let R be a ring over which all admitted maps are defined; initially take a field k and finite-dimensional spaces V,W,Z,C. V is the operand source and C the boundary input (carry; it is not a second free observation source). Given linear maps

    E: V -> W, S: V -> Z, d: C -> Z,
    B(v,b) = (Ev, Sv + db).

Set K=ker E, J=im d, Q:Z->Z/J, D:K->Z/J, D=Q S|K. The vertical fiber of im B is identified with S(K)+J by (0,z) ↔ z: any preimage of (0,z) necessarily obeys E v=0, with the same v used in the second row. Projection of im B onto im E is onto. Its short exact sequence gives

    rank B = rank E + dim J + rank D.                 (TA-1)

This is exactly the ordinary vector-space shadow of the decomposition in the actual XXIX matching proof. It is not the paper's proof of equality of normalized lengths. For any quotient presentation q with ker q=J, D=0 iff for every v in K there is b with Sv=db. In particular lost visible distinction can survive in the complement; independent choices of v for the two rows would falsify TA-1.

A concrete rank receipt consists of: full (E,S,d), bases and embeddings of K, J, the quotient q, all elimination pivots and inverse maps, the uncontracted matrix D, and all candidate witnesses v,b. The ambient CUCC joint report remains the realized image of B, with source history; the quotient D intentionally forgets the boundary and is not a lossless replacement. In Python the rank calculation is independently checked using a null basis K and rows spanning the annihilator of d. Even where the primary kernel is zero, the boundary rank is kept.

## TA-02 — The exact two-sided intertwiner and all carry

Take invertible source-defined frame maps A:V->V', P:W->W', C_Z:Z->Z', F:C->C'. Use distinct symbol C_Z for the output change. Let L:W'->Z', H:V'->C' be admitted shears. Set

    E' = P E A^-1,
    d' = C_Z d F^-1,
    S' = C_Z S A^-1 + L E' + d' H.

The new block is EXACTLY

    B' = [[I,0],[L,I]] diag(P,C_Z) B diag(A^-1,F^-1) [[I,0],[H,I]].

Every factor invertible over the declared ring when A,P,C_Z,F are units there. Given the original source variables (v,b), transport the whole ledger:

    v'=A v, b'=F b−H v',
    E'v'=P Ev,
    S'v'+d'b'=C_Z(Sv+db)+L(P Ev).

Inverse: v=A^-1 v', b=F^-1(b'+H v'). Even a zero primary component does not discharge the carry. This is the exact CUCC intertwiner; it preserves the original operand equation and pays the boundary shift. On ker E, the L term is zero, the d'H term lies in J', so it induces

    K'=A K, J'=C_Z J,
    D' = bar(C_Z) D A_K^-1.                          (TA-2)

Here A_K is the restricted map K→K' and bar(C_Z) is the induced quotient isomorphism. This proves invariant rank of D and invariant zero-defect predicate; full source witnesses are carried with the frame. Composition is ordinary composition of the invertible augmented blocks, not multiplication of contracted tensors. Every admitted coordinate change must preserve the diagram/marks; arbitrary real isometries do not qualify as arithmetic maps. Outside a unit chart, retain original equation graph and use a different valid chart, not a division by zero.

## TA-03 — Metric covariance and the full signed exterior rank tensor

For a fixed real realization choose a positive definite contravariant input metric G on K. The energy–momentum/pressure analogue of CP-04 on the complementary quotient is

    T = D G D^t.

Then T is positive semidefinite and rank T=rank D (factor G via a positive square root, or use positive bilinear form; rank over R). For complex coefficients use Hermitian adjoint and a Hermitian positive metric. For a real basis change A_K on K and Cbar=bar(C_Z) on the quotient, the SAME metric has G'=A_K G A_K^t. From TA-2,

    T' = D' G' D'^t = Cbar T Cbar^t.
    l' = l Cbar^-1 implies l'T'l'^t = l T l^t.

This is the tensor form of source-locked CUCC transport. Important correction: holding G=I after a nonorthogonal input shear changes the instrument. The standard Gram D D^t alone does not transform covariantly under arbitrary input basis change.

**Arithmetic-safe rank tensor.** Keep for every k≥1 the uncontracted exterior map X_k=∧^k D, i.e. its signed k-minor matrix in chosen bases. Cauchy–Binet gives

    X'_k = (∧^k Cbar) X_k (∧^k A_K^-1).

Over any field D has rank r exactly when X_r≠0 and X_{r+1}=0 (rank zero convention ∧⁰D=1). Unlike a Gram contraction, the full exterior map is valid in every characteristic. Its nonzero entries give signed rank witnesses; over Z[1/N] their denominators and numerators, not an arbitrary real norm, certify good reduction. This exterior description is compatible with residue reduction IF K and J and their quotient presentations commute with that base change; the original integral block graph is mandatory when that condition fails. Do not reduce a real orthogonal projector or choose residue bases independently and then call it an intertwiner.

The positive tensor is therefore an analytic reading of the factor ledger. It is not a replacement for the factor, source, integer equations, minors, operands or boundary. Example D=(1,2)^t over F5: D is nonzero but D^tD=0; no universal positive Gram rank criterion in finite fields. The uncontracted first exterior map still sees rank one. Even over R a contracted tensor does not reconstruct signed chronology (D and −D have the same Gram).

## TA-04 — Fixed-matrix arithmetic comparison and exact leading-rank loss budget

Work over R=Z[1/N] with a FIXED finite B, E, d. For each choose a nonzero minor of maximal rank (rank-zero witness 1). All higher minors vanish in R. Multiply the selected minor numerators and N to obtain a nonzero integer n*. For p not dividing n*, each chosen minor survives mod p and all higher minors remain zero. Thus rank of each of B,E,d agrees with characteristic zero, so TA-1 gives rank D_p=rank D_Q. A proof of admissible bases for K,J is needed to specialize D itself; rank equality of the obstruction does not depend on a chosen quotient basis. This is constructive ordinary finite rank comparison, not a claim about the paper's infinite adelic lengths. One fixed matrix, finitely many excluded primes. No uniform bad-prime bound for an unbounded family follows.

For ANY field rank computations on comparable diagrams, put e=rank E, j=rank d, delta=rank D, b=e+j+delta. Use subscripts en (energy-side finite model) and res (residual-side finite model). If b_res≤b_en and e_res+loss_E=e_en, j_res+loss_J=j_en, subtract exact TA-1:

    delta_res ≤ delta_en+loss_E+loss_J.               (TA-3)

This is the exact "rank energy/carry ledger": a hidden direction may be paid by a lost primary or boundary rank. Rank transfer on the block alone is insufficient. If delta_en=0 and both losses vanish, any positive residual switch rank is impossible. More generally use an error loss_B=max(0,b_res−b_en), add it to the right; the triangle inequality is not needed because this is an exact signed difference of ranks. For leading ranks with a common positive normalization A_n, a sufficient verdict-changing probe is:

    (delta_en + loss_E + loss_J + loss_B)/A_n -> 0,
    liminf delta_res/A_n >= c > 0.

This is impossible pointwise by TA-3 with its added block error, and limits. Signed losses may be negative; for an upper bound take positive parts. One may use a switch U annihilating J_res to lower-bound delta_res by rank(U S|ker E_res). This is exactly the comparison pattern of XXIX 71752–71803 (where e is amplified by the common room multiplier, and |J| is fixed). The actual paper calls on the geometry/localization lemmas to supply energies, leading lengths and the corresponding common bounds. TA-4 is not that proof.

**Hostile exact control:** E=[p], S=[1], d=[0]. Over Q the kernel is zero and delta=0; mod p, E vanishes, delta=1, and total block rank stays one. Similarly E=0, S=1, d=p has boundary rank loss. Another family E_n=[product of the first n primes] defeats uniform good-prime claims even though each fixed n has finitely many bad primes. This is exactly why fixed-source/coherent diagram is mathematically important and why changing the finite cutoff cannot silently purchase a fresh prime. This example is not a counterexample to the paper's leading-rank lemma, whose hypotheses are far stronger.

**Connection to #1259 (not duplicated):** LOCALIZATIONIS HILBERTIANAE LH-03 derives a finite singular-value/height criterion for an integral block approximant with operator bound H, rank r and error ε. It gives rank_res ≤ r + r log H/log(1/ε), with appropriate conditions, and explicit auxiliary-volume/precision debt. Put its certified excess directly into loss_B after subtracting the same actual auxiliary rank; pay denominator height and base losses separately. TA-3 exposes precisely what must be bounded to turn that sister estimate into a contradiction. No claim of uniform decay of that excess for actual XXIX room geometry.

## TA-05 — A typed guard, not a fictitious independent observer

Let F_i:V_i→V be the lawful color maps, E_i the source operand maps, with E F_i=P_i E_i. Assume an actual common right inverse R:V→⊕V_i, ∑_i F_i R_i=I, and R_i(ker E)⊆ker E_i. If q S F_i kills ker E_i for every i, then q S v=∑_i q S F_i R_i v=0 on ker E. Thus D=0. The finite Lean form uses a common V in all slots and a genuinely assumed right inverse preserving the kernel. This is the precise role of the common contraction of archimedean:guard, not a claim that our finite color construction supplies their arbitrary de Rham basis coverage.

For the residue contrast, take a legal switch U with U J=0. Then U S|K factors through D, so rank(U S|K)≤rank D. It is essential to evaluate this on the whole sum S=Σ S_f; a nonzero individual summand can cancel against another. Missing-color mutation: coordinate guards onto the first and second disjoint slices, opposite masks; the first may see zero while the second contains a live kernel. A source-specified right inverse is the load-bearing condition. A positivity-only argument or common real mean cannot replace it.

## TA-06 — Reflected zeta seam in the native tensor chart

Exactly as #1255 NP-02 and our FIDELITATIS derivation already observe, the paper's reflected degree-one augmented rows for a dual pair of dimension one are (1,−1,1) and (−1,1,1). Without the last trace channel rank one; with it rank two. Their Gram in this formal coefficient basis:

    R=[[1,-1,1],[-1,1,1]], RR^t=[[3,-1],[-1,3]].
    A=[[1,1],[1,-1]], AR=[[0,0,2],[2,-2,0]],
    A RR^t A^t=diag(4,8).

The common and relative directions are orthogonal in this declared finite row metric. A has determinant −2 and is not a unit mod 2. Preserve R, signed sum/difference numerators, denominator 2 and original lattice for the characteristic-two observer; neither the transformed Gram nor inverse over Q is a valid replacement there.

In the two zeta charts L=log(2π), g=γ, the exact Hadamard readings are ξ=L+g and η=L−g, with ξ²−η²=4Lg. This is a mass-shell-shaped coordinate decomposition, not an assertion that those numerical values are physically energy/momentum or a canonical arithmetic Lorentz orbit. In the actual degree-one trace formula ξ is the common extra coordinate. The paper's theorem claims AR's formal rank equals actual transcendence degree over M; the coordinate transform itself does not establish that equality. A fixed M-defined invertible basis change preserves the generated field; a merely real one need not. The guard and arithmetic comparison must be obtained from the actual category/torsor/cochains, including every spectator period coefficient. No arbitrary shift of the actual numerical constant is admitted without proof of such a map.

## TA-07 — Frontier / scope and falsification

Finite block equality, rank budget, metric transport, exterior custody, guard implication: proved on paper from stated algebraic hypotheses; independent exact Fraction/residue tests in verify_tensoris.py. Lean file presents the finite vertical fiber, quotient/zero witness, relabeling, additive shear, guard, metric covariance, conditional rank-budget and residue mutation interfaces. The full finite dimension statement is now also submitted as pair_rank/block_rank for strict hosted kernel verification; good-reduction and exterior-power arguments remain paper proofs. See exact-head validation for status. Hosted result is documented separately. No argument has verified Paper XXIX's energy locality, leading-length transfer, numerical comparison, cycle isolation, actual period field or transcendence endpoint.

To advance: pin one authentic arithmetic category object/marked cochain and one common operand graph from the paper. Compile EXACT maps E,S,d and lawful guard F,R, including the same source/terminal and spectator coefficients. Verify all commutative squares and inverse costs. Attach signed minor witness and explicit p-denominator ledger. At the selected prime prove a nonzero normalized residual rank on the SUM; on real side link numerical zero with energy zero using the actual period comparison (not assumed from equality of scalar charts). Establish uniform localization estimates paying losses in TA-3 and then the paper's rank/free step. Positive and negative probes: real-only isometry, Gram-isotropic p, source resetting, wrong spectator, missing guard color, dropped reversal, rank-loss E/d, unmatched cochain, and fake priming with same scalar finite part.

This connects the native source-locked tensor to the actual proof's finite comparison structure; it neither attributes external work to Leah nor infers that structural similarity proves the analytic/arithmetic endpoint.
