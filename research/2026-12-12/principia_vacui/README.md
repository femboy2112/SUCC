# PRINCIPIA VACUI — normalized existence, symmetry, and the sharp zeta observational horizon

2026-12-12 (America/New_York). Author cue: "the vacuum is a byproduct of the fact that the only thing an observer truly knows is that they exist, everything else is probabilities." Follow-up: "please blast everything on repo, make sure we keep snowballing our framework into durable insights, theorems and proofs." Additive child of FR-19–23, PR #916, pinned 65e66262f6e496cab727d37e60b60adb78efdd51; Main XXIX observed at 4f36fefefd779962d8dd1f76a36e103bd8972408. No merge, main, archived source, canonical ledger, old receipt, or workflow modifications.

## Passport and scope

Read pinned AGENTS.md, docs/CUCC.md, VIRTUALIS VF-01/02 at research/2026-12-08/principia_virtualis/VIRTUAL_FIELD.md, FR-21/22 in research/2026-12-12/principia_fibonacci_recursiva/TWO_SECTORS.md, FR-17 in REFLECTION.md. Inherit DAEMONIS's conditional uncertainty/forgetting and ACTIONIS/CURVATURAE's finite query/storage distinction. Preserve the genuine heat spectrum pi*n² and authentic normalized zeta law on positive integers. Read-only PR survey: #912 ACTIONIS, #914 CURVATURAE, #915 QUADRATURAE, #916 FIBONACCII remain open at observation; #909–911 have integrated lineage through Main XXIX #908/#913. No claim of completing the whole research program or a full reconciliation of concurrent branches.

Classical ingredients: finite orbit averaging, conditional expectation, entropy chain rules and KL nonnegativity, CRT, ordinary convergent Dirichlet series for zeta/Hurwitz zeta, integral comparison, and elementary probability. All quantitative horizon statements below have direct proofs with no external zero input. The zeta probability law and its fixed-scale pole limit were established in FR-19/22; the delta-versus-uniform residue horizon, uniform moving-aperture bounds, compression and CRT interaction laws are the new local synthesis. Mathematical priority beyond this project is UNVERIFIED. No physical quantum-vacuum, consciousness, thermodynamic heat, ER=EPR, RH, Collatz or pi-normality proof. All logs natural; TV is half the L1 distance.

## VA-01 — epistemic normalization does not determine a prior (DEFINITION, PROVED LOCAL)

In a unital observable algebra a normalized state omega satisfies omega(1)=1. On the scalar subalgebra C1 every state has the same restriction. This is a mathematical model of a minimal existence anchor, not a proof that consciousness is the identity operator or that an external world is unknowable. A lack of distinguishing observables is not a uniform probability measure or an assertion that all other facts are intrinsically random.

Classical finite version: let X be a nonempty finite set of possible marked states; the report R:X->Y defines observational fibers. A constant report cannot distinguish any two probability laws. Without a specified prior or additional symmetry, each point mass and their mixtures are equally consistent with that report. A finite group G of declared admissible symmetries acts on X. Its averaged probability p_G(x)=|G|^-1 sum_g p(g^-1 x) is constant on every orbit O_j and has p_G(x)=p(O_j)/|O_j|. To see this, each point of O_j is reached from x by equally many group elements; orbit mass is unchanged. Invariant laws are precisely mixtures of orbit-uniform laws, with arbitrary orbit masses w_j. Hence the invariant law is unique iff the group is transitive. With fixed orbit masses the invariant law is unique and is the maximum-Shannon-entropy extension of those masses. Indeed

    H(p_G)-H(p)=D(p||p_G)
              =sum_j p(O_j) D(p(.|O_j)||Unif(O_j)).

Terms on zero-mass orbits are zero. The first equality follows from constancy of log p_G on each orbit and equality of orbit masses; the second by grouping. Positivity proves the entropy maximum and equality iff p=p_G. For any invariant reference q covering the support of p, D(p||q)=D(p||p_G)+D(p_G||q) by splitting logarithms and preserving orbit masses. This is a reference projection and its exact discrimination ledger, not a physical irreversible erasure. Group averaging as a randomized instrument requires a declared action and randomness; replacing an actual source by its average is not a theorem about the original.

Quantum caveat: transitivity of a permutation action on classical basis labels does not imply uniqueness of an invariant density matrix. In dimension two, I/2 and |+><+| with |+>=(|0>+|1>)/sqrt(2) are both invariant under label swap. In general invariance is membership in the commutant of the unitary representation. A one-dimensional commutant (e.g. an irreducible finite-dimensional complex unitary representation by Schur's lemma) gives uniqueness of I/d. Do not infer quantum uniqueness from classical transitivity. Physical vacuum as a Hamiltonian ground state is yet another definition and need not equal any twirl.

## VA-02 — knowledge and unresolved-field ledger under actual conditioning (PROVED LOCAL)

Fix an actual law P on a finite marked carrier and a real or complex finite-dimensional Hilbert-valued feature F; more generally use any square-integrable Hilbert-valued F for which conditional expectations exist. Let R be a report and M_R=E[F|R]. For mu=EF,

    E||F-mu||²=E||M_R-mu||²+E||F-M_R||².

Orthogonality: conditional expectation of F-M_R given R is zero; its inner product with any R-measurable square-integrable function is zero. If R' refines R, M_R=E[M_R'|R], so the gain in resolved variance equals E||M_R'-M_R||² and equals the decrease in unresolved variance. For a nested finite sequence, these increments are pairwise orthogonal and telescope. This restates VF-02 in a general finite epistemic setting. It does not equate resolved variance, entropy, norm, information about a physical state, or physical energy. An unchanged report need not mean zero underlying variance; a constant feature can miss every source distinction.

For Shannon entropy on a finite carrier, H(X)=H(R)+H(X|R) for deterministic R. The gain in resolved entropy from a refinement is H(R'|R), paid by the corresponding loss of H(X|R). On actual distributions rather than a uniform orbit reference, conditional expectation weights the states by their actual conditional probabilities; the orthogonal projection in L²(P) is not generally the unweighted group twirl. These two constructions coincide for appropriate uniform conditional laws, not by definition. The tests explicitly distinguish the actual conditional average from the uniform one.

The complete CUCC joint report is the realized pair (R,S), not the product of all individually possible reports. Even if separate report marginals look vacuum-like, their joint law may carry information. Example uniform bit X, R=X, S=X: each marginal is uniform, the joint is supported on the diagonal, and I(R;S)=log 2. Conversely uniform independent bits have the same marginals and zero mutual information. A prior on actual marked states and joint probes is required; this is not a theorem that all such correlations are physical entanglement.

## VA-03 — the exact finite zeta vacuum coefficient (PROVED LOCAL)

Take the positive law from FR-19, with sigma=1+epsilon>1,

    P_e(N=n)=n^(-1-e)/Z_e,   Z_e=zeta(1+e).

Use e=epsilon throughout. This law is not a uniform prior over the naturals and not the empirical distribution of a selected BBP or Collatz orbit. For integer M>=1 let R_M be the representative in {1,...,M} of N mod M, with zero represented by M. Its exact distribution is

    p_r = M^(-1-e) zeta(1+e,r/M)/Z_e.

This follows just by collecting n=r+jM. It is strictly decreasing in r for M>1, and p_M=M^(-1-e) by summing exact multiples of M. Consequently

    p_r >= M^(-e)/M,   w=M min_r p_r=M^(-e).

Here w is the largest possible mass of a uniform component in a positive mixture p=w Unif_M+(1-w) q: feasibility requires w<=M min p_r and at equality subtraction leaves a nonnegative normalized q when M>1. At M=1 the report is uniform and w=1. The canonical residual has q_M=0 for M>1. This uniform-component coefficient is exact at every finite e,M. It is not a norm of a physical vacuum, a posterior probability that reality is random, or the TV overlap (the latter is sum min(p_r,1/M) and may be larger). It immediately gives TV(p,Unif_M)<=1-M^-e.

There is also an independent tail mixture. Put A=P(N<=M), B=1-A. On the head N<=M, the report is the integer itself. Write t_r=P(N>M,R_M=r)=Z_e^-1 sum_(j>=1) (jM+r)^(-1-e). Comparison with jM and (j+1)M gives

    M^(-1-e)(1-1/Z_e) <= t_r <= M^(-1-e),
    M^-e(1-1/Z_e) <= B <= M^-e.

Thus the normalized tail residue law T_r=t_r/B has density relative to Unif_M between 1-1/Z_e and (1-1/Z_e)^-1. In particular

    0<=D(T||Unif_M)<=-log(1-1/Z_e).

The tail is quantitatively uniform in this instrument, uniformly in M as e->0, without destroying the actual N. The exact maximum uniform mixture and the head/tail split are distinct decompositions.

## VA-04 — sharp moving-aperture TV horizon and residue-shape limit (PROVED LOCAL)

For L<=M, R_M<=L includes every N<=L, so

    TV(p,Unif_M)>=P(N<=L)-L/M
                 >=1-L^-e/(e Z_e)-L/M.

The last inequality is the decreasing-function tail integral bound. Also 1<=e Z_e<=1+e from integral comparison. Set c_e=e log M. For 0<e<=1/2 choose delta=e. If M>=2/delta, choose L=floor(delta M)>=delta M/2; then the lower bound is at least 1-M^-e-[(2/delta)^e-1]-delta. For M<2/delta, use TV>=0 and 1-M^-e<=e log(2/delta). Together with VA-03:

    0<= (1-M^-e)-TV(p,Unif_M)
       <= max{(2/e)^e-1+e, e log(2/e)} = O(e log(1/e)).

This is uniform over every positive integer M, not merely fixed moduli or a preselected sequence. Hence for e↓0, e log M->c in [0,infinity],

    TV(p,Unif_M)->1-exp(-c),   w->exp(-c).

At c=0 vacuum-like uniformity; c positive finite gives nontrivial distinction; c=infinity gives asymptotic total separation. A finite fixed aperture is in c=0; the sharp moving transition is exponential in 1/e. This is a genuine statement about the source zeta ensemble, not universal observer ignorance. For M~exp(c/e) the actual integer may be beyond the observer's label aperture or may lie within it. The role of the latent magnitude is explicit, not a physical causality claim.

FR-22 showed X_e=e log N ->_law Exp(1). A uniform strengthening follows directly: L=floor(exp(x/e))>=1 for x>=0. Integral comparison gives

    2^-e/(1+e) exp(-x) <= P(X_e>x) <= 2^e exp(-x).

Indeed L<=exp(x/e)<L+1 with L>=exp(x/e)/2 and L+1<=2 exp(x/e); apply the integral bounds and 1<=e Z_e<=1+e. Consequently for any c>=0,

    |E min(X_e,c)-(1-exp(-c))| <= b_e,
    b_e=max{2^e-1, 1-2^-e/(1+e)} = O(e),

by integrating survival over [0,c], including c=infinity. This also gives e E log N<=2^e.

If M->infinity and c_e->c, the actual normalized residue R_M/M has weak limit

    (1-exp(-c)) delta_0 + exp(-c) Unif[0,1].

Proof: the tail residue law is uniformly close to Unif_M (density ratio above), whose normalized grid tends to Lebesgue measure. The head lies arbitrarily close to zero in the unnormalized measure: for fixed delta in (0,1), P(delta M<N<=M) <= [sum_(floor(delta M)<n<=M) 1/n]/Z_e = O_delta(e) as M->infinity. B tends to exp(-c), and the head measure tends to its mass at zero. For M fixed, do not replace its uniform discrete law by a continuous one. This is another explicit form of the mixed continuum/hidden arithmetic reference, not an assertion that an arbitrary deterministic source becomes Haar.

## VA-05 — entropy horizon and optimal observation budget (PROVED LOCAL)

With A,B,T from VA-03, let I0 indicate the head event N<=M. Since R_M is injective on the head, the entropy of its head law is H_head=H(N|N<=M). On the tail, H_tail=log M-D(T||Unif_M). The entropy identity is

    H(R_M)=A H_head+B(log M-D_tail)+I(R_M;I0),

where 0<=I<=log2. Moreover

    A H_head=(1+e)E[log N;N<=M]+A log Z_e+A log A.

Subtract E[min(log N,log M)] to get the exact error

    H(R_M)-E min(log N,log M)
      =e E[log N;N<=M]+A log Z_e+A log A-B D_tail+I(R_M;I0).

Since A log A>=-1/euler_number, e E log N<=2^e and D_tail<=-log(1-1/Z_e), uniformly over M,

    -1/euler_number+log(1-1/Z_e)
      <= H(R_M)-E min(log N,log M)
      <= 2^e+log Z_e+log2.

In the lower bound the symbol euler_number means exp(1), not the small regulator e. Every entropy is finite at each e>0. Multiplying by e and applying VA-04 gives the uniform estimate

    | e H(R_M)-(1-M^-e) |
      <= b_e + e max{1/exp(1)-log(1-1/Z_e), 2^e+log Z_e+log2}
      = O(e log(1/e)).

Since H(N)=(1+e)E log N+log Z_e, e H(N)->1. Consequently for c_e->c (including infinity)

    e H(R_M)->1-exp(-c),
    e H(N|R_M)->exp(-c).

For finite c, e D(p||Unif_M)->c-1+exp(-c) because D=log M-H(R_M). If c=infinity, that scaled reference defect diverges. In contrast, the ordinary unscaled entropy can grow even when TV to uniform tends to zero; do not replace these metrics by each other. E.g. the TV limit does not alone imply that the entropy defect tends to zero for arbitrary growing alphabets. The uniform scaled result explicitly specifies the units of uncertainty.

**Optimal exact guessing.** For any deterministic observation with at most M labels and any decoder into positive integers, at most M different inputs can be decoded correctly. The sum of their probabilities is <=A, because the first M integers have the largest probabilities. Modulo M and the least positive representative decoder attain A. This also bounds randomized encoders and decoders: for a fixed encoder choose a deterministic maximizing decoder for each output, then the success probability cannot exceed the total mass of its at most M guessed integers. Thus modulo M is genuinely optimal for exact single-guess recovery under this resource contract. It does not mean exact reconstruction of arbitrarily large N is possible. A lies between 1-M^-e and 1-M^-e(1-1/Z_e), hence its limit is 1-exp(-c), the same leading value as the TV horizon.

**Near-optimal retained entropy.** For any deterministic M-valued report Q, conditioning on the same head/tail indicator yields H(Q)<=A H_head+B log M+H(I0), because no deterministic head report has more entropy than the head integer and there are at most M outputs on the tail. The modulo report achieves at least A H_head+B(log M-D_tail). Hence

    0 <= sup_{|im Q|<=M} H(Q)-H(R_M)
      <= H(I0)+B D_tail <= log2-log(1-1/Z_e).

This is a uniform bounded additive gap, and it vanishes in scaled units as e->0. It is not a statement that modulo M exactly maximizes entropy at finite e, or that it minimizes physical energy. In a computational observation action model it supplies a precise finite alphabet capacity optimum and an analytic criterion to calibrate the cost of opening more distinctions. Randomized reports could produce arbitrary independent extra entropy; for such reports maximize mutual information with N rather than the entropy of the raw report. For a randomized M-valued Q, I(N;Q)<=H(I0)+A H_head+B log M by the chain rule, so the same gap bound to the deterministic modulo report holds for mutual information. This is a source-derived resource law, not a universal action principle of physics.

## VA-06 — CRT bridges become quantitatively coupled at the horizon (PROVED LOCAL)

Take d fixed pairwise coprime positive integer moduli M_i (each allowed to depend on e); in particular M_1=2^k and M_2=3^l. All residues are reports of the SAME zeta-weighted integer. For a nonempty subset S, the joint report is bijective to R_{M_S}, M_S=prod_(i in S) M_i, by CRT; hence their entropies agree exactly. Let e log M_i->c_i in [0,infinity]. Apply the uniform VA-05 bound to every subset:

    e H((R_i)_(i in S))-> 1-exp(-sum_(i in S)c_i).

For d=2 the exact finite identity I(R_1;R_2)=H(R_1)+H(R_2)-H(R_{M_1 M_2}) gives

    e I(R_1;R_2)-> (1-exp(-c_1))(1-exp(-c_2)).

This is the leading cross-radix dependency under the authentic zeta law, not the uniform finite CRT law, and not quantum entanglement. At a fixed finite aperture, both residue laws and the full joint law converge to uniform by VA-04; the limiting components are then independent. At moving horizons with both c_i>0 the mutual information grows at order 1/e even though the same CRT pairing remains bijective on residues. The dependence arises from the selected zeta ensemble, not a failure of the arithmetic CRT. If either c_i=0 the scaled limit is zero; this alone does not assert unscaled MI decay for arbitrary growing moduli. Conditional on the normalized Gamma clock U, the full integer law is unchanged by FR-19's independence, so these arithmetic entropies and MI are also conditional entropies/MI given U.

For a disjoint set S of other moduli,

    e I(R_i;R_j | R_S)
      -> exp(-sum_(l in S)c_l)(1-exp(-c_i))(1-exp(-c_j)).

For the empty S take zero conditioning entropy. This follows by substituting four joint entropies in the conditional MI identity. The fixed-d alternating entropy interaction (co-information, declared sign convention)

    J_d = sum_(empty!=S subset [d]) (-1)^(|S|+1) H(R_S)

has limit e J_d -> prod_i(1-exp(-c_i)), by expanding the product. This is a complete subset contrast, not evidence of a unique physical interaction mechanism or a phase. For growing d, the uniform single-entropy error does not automatically control all 2^d terms. No unsupported independence claim. In fact one can make each individual aperture look uniform while their joint is not: take d increasing, pairwise coprime moduli e.g. successive distinct primes p_i; choose regulator e_d=1/log(prod_(i<=d) p_i) if max_i log p_i/log product tends to zero, or guarantee that condition by choosing exponents on a finite increasing set to approximate equal log sizes. An explicit construction needs no prime distribution theorem: for each d choose distinct primes p_1,...,p_d, set L_d>=d*max_i log p_i, a_i=ceil(L_d/log p_i), M_i=p_i^a_i, e_d=1/(d L_d). Then e_d log M_i in [1/d,1/d+1/d²], the total tends to 1, and VA-04 gives uniformly vanishing individual TV but joint TV->1-exp(-1). This is an exact family-level observation-horizon obstruction to inferring joint uniformity from marginal uniformity. It is not a selected physical history.

## VA-07 — the limit cannot be a uniform probability on the actual natural states (PROVED LOCAL)

For every fixed M, VA-04 yields uniform residue convergence, with mutually compatible finite CRT reports. But no countably additive probability measure on the ordinary positive integers can have uniform residues mod 2^k for every k: for each fixed n, P({n})<=2^-k for all k, so every singleton has mass zero; the countable union then has mass zero rather than one. The zeta laws escape every fixed finite set as e↓0 (FR-22 and the obvious finite-sum bound), so there is no ordinary probability limit on the discrete carrier. No profinite completion is assumed or needed for this obstruction. Finite observations, compatibility and actual source support remain separate. The vacuum limit on bounded apertures cannot replace the actual infinite source by a uniformly selected natural integer. This is a precise boundary of the finite observer program, not a declaration that reality is literally an ensemble of infinitely many possible worlds.

## VA-08 — completed-zeta boundary, Fellowship and the next discriminating probe

The genuine Gamma/zeta separation FR-19 is valid on sigma>1, with U=pi N² T. The result here attaches a sharp finite arithmetic horizon to its discrete sector; the continuous Gamma sector remains tight at sigma->1. FR-21 supplies a different normalized positive xi kernel for all real tilts after removal of the two pole reservoirs; it does NOT make P_e a positive law at e=0 or below. VA-07 is consistent with the necessity of the boundary correction. We do not identify the maximal uniform-component coefficient M^-e with either factor of s(s-1)/2, the unit Fourier vacuum mode or physical vacuum energy. The normalization 1, symmetry reference, residue uniform mixture, and analytic zero mode are four separately typed objects. Their conceptual relationship is that they provide references or mark missing distinctions under specified instruments, not that they are equal. FR-21's signed curvature measure remains signed; no positivity or RH conclusion follows from the entropy/TV laws.

**Selected-source firewall:** a reference law can be uniform locally even when a selected trajectory is completely deterministic and nonnormal. Choosing the actual residue representative n to be divisible by arbitrarily many moduli, or restricting to an arithmetic progression, can yield very different reports. The true zeta weights and the genuine countable arithmetic carrier are the premises of VA-03–06; even a different decreasing law with matched pole-scale tails may share the leading formulas, so they are not an identifier of zeta alone. In particular none of these are BBP or Collatz branch-distribution estimates. The next discriminating probe is to construct the actual selected source law on a marked chronological shell and compare its joint reports with the zeta reference across matched moving binary/ternary apertures. Need actual same-source sampling, marked guards, joint-law and resource constraints, with periodic-lock and alternative weighting controls. A bound on the actual selected defect, not a substitution of the reference, is the remaining proof debt. For RH the earlier signed Weil-form boundary remains open; no zero positions were used.

Frodo retains the actual integer label and chronology; Sam records the law, modulus, scale and hidden tag; Smeagol proposes the symmetry reference or decoder; Gandalf certifies actual orbit weights, uniform minorization, entropy bound and CRT joint recovery. Gollum silently replaces the actual source by a symmetry average or confuses a moving limit with a probability law on ordinary integers. CUCC retains both raw and normalized observations and the source/metric/clock passport.

## Validation receipts

All new tests were actually executed in this round. Exact JS finite_probe.mjs: 420 positive integer-weight finite models for variance and symbolic-prime-log Shannon chain identities, 6,300 explicit cyclic twirl/weight checks, 1,260 conditional orthogonality checks, 1,092 decreasing finite residue tape configurations, 22,932 TV event-bound checks, and 44,780 CRT label checks. Initial redundant orbit identity replaced by explicit cyclic averaging and the script replayed before final commit. These finite tape models are controls for the algebra, not finite rational approximations claimed to equal the infinite zeta law.

Independent local Python residue_probe.py (NumPy/SciPy/mpmath): 70 residue configurations, 35 binary/ternary CRT configurations; 1,281,049 enumerated sites across those listed joint/direct configurations (does not count all additional marginal sites). Compared direct Hurwitz residue evaluation and explicit head/tail, checked exact formula for min p, TV/entropy bounds, normalized tail KL bound, independent CRT marginals and finite MI equality. Nine additional high-precision (60 digits) moving-aperture envelopes using Hurwitz tails, including a 652-digit modulus. At e=.002, target c=1 (218-digit modulus), the numerical lower/upper TV envelope was approximately [0.6259491871,0.6328554691] around limiting 1-exp(-1)=0.6321205588. No enumeration of that modulus, no certified interval arithmetic; analytic formulas supply the rigorous bounds and numeric evaluations are smoke checks. Final local Git blob 809fa88e4864d4b9bc915ebc709d0982171997bb exactly matched committed source. Different implementations by same researcher, no blind independent witness. No prior PR Python receipt is claimed newly rerun. Run node finite_probe.mjs; python residue_probe.py. Full root/provenance/observer/ordinal/Lean and hosted CI not certified here.

Claim ledger: VA-01–02 classical scoped results; VA-03–07 exact derived theorems of the genuine normalized zeta law and finite arithmetic apertures (novelty priority unverified); VA-08 interpretation and selected-source research protocol. Refuted: ignorance alone forces Haar; classical label transitivity alone forces unique quantum density matrix; all finite residue uniformities can be realized by one countably additive law on N; marginal whiteness always implies joint whiteness at increasing aperture. Physical and selected-source claims OPEN.
