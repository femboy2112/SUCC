# PRINCIPIA INFERENTIAE CAUSALIS
## Bayesian disintegration, marked chronological transport, and observer information geometry

**Research packet, 2026-12-31.** Direct additive child of PRINCIPIA FLUXUS COHAERENTIS (#1203). No RH, Collatz, OT-08, physical spacetime, or autonomous-learning closure is claimed. All probability statements quantify over a declared law; a fixed arithmetic source need not be a random draw from it. See [claim ledger](CLAIMS.md), [Nous transfer](NOUS.md), [provenance](PROVENANCE.md), [validation](VALIDATION.md).

### 1. Recover the two directions, do not assume their equivalence

Leah's observation: a SUCC observer performing the scientific method (propose a form, act, observe, revise) is the same *marked history* seen from the side by a FUCC observer correlating families of forms along causal time. Idealize this on the native CUCC correspondence, not by redefining the canonical integer successor and multiplication or asserting an equivalence of their categories.

Let the native `CouplingSheet` be a finite marked source W with maps S: W→H (hypothesis/target chart), F: W→O (observation chart), context c=(source, version, basis), and an exact declared law μ. For any h,o,

    J(h,o) = Σ_{w:S(w)=h,F(w)=o} μ(w).
    p(h)=Σ_o J(h,o), q(o)=Σ_h J(h,o).

The joint is the pushforward of μ through (S,F). **Universal property:** (S,F) is the unique map W→H×O with the two prescribed projections; its realized image is the smallest subset through which both factor. For two columns of a common `JointFamily`, the pullback over the identical marked W aligns observations, before taking images. A disjoint family's product of marginal images is not that pullback; equal margins do not supply the missing coupling. The factor criterion is precisely constancy on realized fibres, as in the original operational Yoneda spine.

On positive marginals there are unique normalized disintegrations

    K_p(o|h)=J(h,o)/p(h),    K†_p(h|o)=J(h,o)/q(o).
    p(h)K_p(o|h)=q(o)K†_p(h|o)=J(h,o).

These are the two orientations of one common marked charge. This is Bayes, derived by normalizing the two native cuts. Zero-mass rows are undefined, not uniform, and their underlying possible worlds remain marked. Many occurrences may share an (h,o); their weights and marks are not identified with that cell. The native four-world cycle has two opposite diagonal joint laws with identical uniform marginals and opposite inference. Therefore CUCC is load-bearing; two marginal sheets alone cannot infer a posterior.

**Causal dagger.** In the category of finite probability spaces with stochastic arrows K carrying p to q=pK, identify kernels only on source-positive rows. Composition is ordinary Markov composition, identities are identities on support. Define the contravariant Bayesian dagger K†_p. For composable K,L (r=qL), on positive r,

    r(z)(KL)†_p(h|z)
      = Σ_o p(h)K(o|h)L(z|o)
      = Σ_{o:q(o)>0} r(z)L†_q(o|z)K†_p(h|o).

Dividing establishes the composition reversal; the identity and involution follow by the same joint equation on positive support. This is a dagger, not an inverse: K†K need not be identity, and no claim about all SUCC/FUCC categories follows. The actual marked histories are an extension above this quotient; the quotient does not reconstruct all hidden paths. Arbitrary temporal correlations cannot be composed by multiplying marginal transition matrices; history or a sufficient state must appear in the kernel.

### 2. The scientific method is the chronological lift

Fix an original source target H and public history F_t=σ(a_1,o_1,...,a_t,o_t). The full carrier additionally records each original mark, evolving state, action, readout, intermediate transition, event epoch and source/basis. An admissible policy uses public history (possibly independent paid randomization), with actions enabled on all logically compatible states. Define L_t(h)=P(o_t|h,F_{t-1},a_t), the actual conditional likelihood, not unconditional frequency. Then

    π_t(h)=π_{t-1}(h)L_t(h)/Z_t,
    Z_t=Σ_h π_{t-1}(h)L_t(h).
    π_t(h) = P(H=h | F_t).

An adaptive policy factor P(a_t|F_{t-1}) cancels because it is common to all hidden forms. If selection depends on hidden H, it does not cancel; include that selection mechanism. Posterior prediction is not a causal intervention without a specified operation model. E.g. U uniform binary, A=U, Y=U: observational P(Y=1|A=1)=1, but surgically setting A=1 leaves P(Y=1|do(A=1))=1/2. In the native `FiniteCarrier` action transducer, `advance` records (origin,current,event tape,weight) and the paid transition for each compatible source BEFORE conditioning. Erasing before reading destroys future access to origin even though origin remains in the audit. This is entirely classical and causes order-dependent operational effects. No secret-state-dependent action sneaks into the public policy.

The SUCC direction is the prospective action and prediction. The FUCC direction is conditioning the source families against the arriving record. CUCC supplies the common joint witness and preserves the unobserved complementary fibre. The same chronology gives retrodiction, not retrocausal intervention. Scientific practice additionally needs hypothesis invention, replication, controls, source authentication and misspecification handling; Bayes is the update skeleton, not a claim that all science reduces to a known finite probability model. See Nous for an explicit open-world boundary.

### 3. Native N-marked J*0 and Gamma: no discarded normalizers

Give a finite canonical target coordinate i its reversible native natural address n_i=nat_address((0,i)); carry the source/context version and the actual label dictionary separately. On the free rational measure over the natural address line let J_t=Σ_i π_t(i)δ_{n_i}. The innovation is ΔJ_t=J_t−J_{t-1}. Apply PE's neutral operator δ_1−δ_0:

    C_t = ΔJ_t * (δ_1−δ_0).
    Γ_{1,1}(J_0,ΔJ_1,...,ΔJ_N) = (J_0,J_1,...,J_N).

The code uses native PE convolution on the full signed unfused input (including zero weights and cancelling contributions), saving every ordered product atom and the folded output. This convolution is injective on finite measures on the integer line: if a nonzero input has a largest occupied index m, the output coefficient at m+1 is its nonzero last coefficient. This finite argument does not assert uniqueness on unrestricted distributions or a cyclic quotient. Gamma runs separately on each exact coefficient with the initial value retained, and native Γ_{−1,1} inverts it. A zero total charge or a coincident output is not a zero history. Repeated or opposite evidence may cancel visibly while leaving the signed journal.

For positive odds O_t(h,k), use the same conditional likelihoods:

    O_t(h,k)=O_0(h,k) Π_{j≤t} L_j(h)/L_j(k).

Retain both numerator and denominator cumulative masses and each conditional pair, hence evidence normalizers are reconstructible for the complete hypothesis vector (the pair alone does not give total model evidence). For reduced positive rational ratios, the unique prime valuation map gives integer impulses e_{ℓ,j}. Apply native Gamma to (v_ℓ(O_0),e_{ℓ,1},...), obtaining cumulative integer exponents. PE convolves each prior exponent delta with the new impulse delta and retains the ordered pair; each signed exponent is represented as the difference of nonnegative chiral counts on distinct natural addresses keyed to the declared prime lane dictionary. The finite implementation factors only within a declared bound; beyond it the exact rational product and support ledger survive without prime lanes. Zero likelihood is a support event (first/second/both zero), never log(0) or a fictitious infinite valuation. The chronological Gamma here has rate 1, because successive log-odds multiply without BBP scaling. We have not identified Bayes' likelihood with BBP's four-pole force or imposed its rate 16.

### 4. Fisher cleavage: the exact geometry of the hidden orientation (IC-03)

On a fixed support p_i>0 take a tangent v of sum zero (v=0 on zero coordinates), hold K fixed. Write q=pK, w=vK, s_i=v_i/p_i, t_o=w_o/q_o on positive q. The Fisher metric is g_p(v,v)=Σ_i v_i²/p_i. From the joint equation t_o=E[s|o]. Since the score of K†_p(i|o) under this tangent is s_i−t_o, direct expansion gives

    g_p(v,v) = g_q(w,w) + Σ_o q_o g_{K†_p(·|o)}(dK†_p(o), dK†_p(o)).
              = g_q(w,w) + Σ_{i,o} J(i,o)(s_i−t_o)².

Here dK†_p(i|o)=K†_p(i|o)(s_i−t_o). It is the total-variance decomposition of the *score*, proved by the joint algebra, not a numerical analogy. The joint score is s_i, so the left side is also the marked joint metric when only the prior changes. If a world-level score depends on extra marks, first cleave W→(H,O); this adds another nonnegative complementary term. For general varying likelihoods the joint score is not simply s_i; take the full joint score and its conditional expectation instead. Equality in the contraction occurs iff s is constant on each positive output fibre. Losing Fisher information externally is exactly exposing a complementary conditional geometry relative to that tangent, not physical emission or entropy production.

Sufficiency for grouping o↦c: equality of the posterior in each positive coarse fibre for one full-support prior is equivalent to proportional likelihood columns in that group. Indeed divide p_i K(o|i)/q_o by p_i; the proportionality factor q_o/q_{o'} is independent of i. Hence K(o|i)=K_c(c|i)r(o|c) for every row, and all full-support priors share this sufficient compression. Exactly null columns are harmless; one partial-support prior cannot establish universality on unpaid rows. This is a usable criterion for cheap substitute observations; target-specific sufficiency is weaker and must be re-established when target/context changes.

**Native carry eigengeometry.** FC's odd-radix complete uniform digit census is K_b=T_b⊗T_b on its two carry bits, with T_b diagonal (b+1)/(2b), off-diagonal (b−1)/(2b). The eigenbasis is the two-bit character basis, eigenvalues 1, b⁻¹,b⁻¹,b⁻². At the uniform stationary prior, Fisher metric is four times squared Euclidean tangent norm. Thus for single-bit tangent characters the surviving Fisher fraction is b⁻²; for the joint parity character it is b⁻⁴. Orthogonal score components split additively; after k complete independently uniform-digit layers replace b by b^k. For (1,−1,−1,1), g_in=16 and g_out=16/b⁴. The complementary fibre carries 16(1−b⁻⁴) exactly, not a lossless scalar output. This derives a native information-geometric rigidity for the *reference* carry channel. The selected BBP/RZ and PP tapes are different finite source laws; do not substitute the uniform channel for them.

### 5. The ideal local geodesic: three distinct geometries

For a strictly positive finite law, embed p↦2√p in the sphere of radius 2. Its induced metric is Fisher: d(2√p)_i=v_i/√p_i. The unrestricted Fisher–Rao shortest distance between two positive laws is 2 arccos(Σ_i √(p_i q_i)); the great-circle segment stays in the nonnegative orthant. Limits on a boundary require a change of support/chart. These are distances on distributions, not Lorentzian lengths.

For a fixed strictly positive observation likelihood L, tempered evidence p_t∝p_0 L^t is an exponential-connection geodesic (log odds affine in t), with natural-gradient velocity

    dp_i/dt = p_i(log L_i−E_p log L).

Indeed its Fisher inner product against any zero-sum tangent v equals Σ v_i log L_i, the differential of E_p log L. This is a lawful local Bayesian transport direction, not generally the Riemannian shortest geodesic. Exact counterexample: p=(1,4,4)/9, q=(4,4,1)/9 (L=(1,1/4,1/16)). At t=1/2 exponential midpoint is (1,2,1)/4, while Fisher sphere midpoint is (9,16,9)/34. Both obey their own geometry. Actual actions and costs restrict the accessible path even further.

A practical *causal decision geodesic* is a shortest/least-cost feasible policy under a declared task loss, available instruments and horizon. It is in general a branching policy, not a straight line. For squared prediction loss the expected gain is the quadratic posterior innovation (next section). The observer should not choose the prettiest Fisher direction if the available instrument cannot realize it or if a different action has greater decision value.

**Classical patch criterion.** A common finite positive joint law over the actual marked histories, compatible across their tested restrictions, with a lawful stochastic operational model, is sufficient for a commutative probability algebra of those histories. Conversely one common finite classical law has these marginal restrictions and disintegrations. If compatibility fails, we cannot use a single history-independent classical model for that family of cuts. Example: three binary pairs AB, BC, CA each perfectly anticorrelated, all individual marginals uniform; their gluing would require three pair inequalities simultaneously, impossible on two symbols. This tests the extension problem (not a claim every contextual experiment exhibits this example). A quantum instrument with classical recorded outcomes also admits ordinary probabilities on that particular history, as can a classical noncommuting state machine. Hence local Bayesian information geometry is a candidate *commutative observational chart*, neither a proof of classical microscopic dynamics nor a derivation of GR, causal metric signature, curvature, causal cone, Hawking temperature, or ER=EPR. The next physical discriminator is a declared family of interventions with common-source gluing/obstruction and a separately derived metric comparison. No identification with a physical spacetime metric has been made.

### 6. Finite expected innovation rigidity (IC-05)

Fix target H, prior π_0 and a lawful filtration, with the same model and source law throughout. The tower property gives E[π_t | F_{t−1}]=π_{t−1}. Thus D_t=π_t−π_{t−1} is a signed zero-sum martingale increment. For s<t, E⟨D_s,D_t⟩_G=0 for any fixed bilinear form G, since D_s is past-measurable. Exact finite expansion:

    Σ_{t≤N} E||D_t||² = E||π_N||²−||π_0||² ≤ 1−||π_0||².
    E[1−||π_{t−1}||²]−E[1−||π_t||²] = E||D_t||².

The unresolved pair mass is P(two independent posterior target draws disagree | history)=1−Σπ², not probability of mathematical falsity. Equivalently the conditional minimum Brier risk equals that pair mass (expand the one-hot squared error and minimize at π). The sum of expected squared innovations has a finite cap for *every finite horizon* under a fixed calibrated probability law; this also bounds the infinite sum of nonnegative expected terms if a consistent infinite process exists (no invocation of an actual infinite computation). 

**Native Green budget.** Keep a fixed, explicitly ordered target grid i/m, m≥2, with u_i=1/m; natural mark addresses and this Green metric grid are distinct charts. PE's `current_energy` on neutral charge is

    G(σ)=Σ_{i,j} σ_i σ_j B₂((i−j)/m)
        =(2/m) Σ_{k=0}^{m−1}(Σ_{i≤k}σ_i−mean partial sum)².

It is positive on the neutral subspace, and its bilinear polarization is native `green_pair`. G(δ_i−u)=capacity(m)=(m²−1)/(6m²) (cyclic shift and native PE evaluation). By convexity, G(π−u)≤capacity(m). Expand squared energy, use the martingale conditional mean to kill cross terms, and obtain

    Σ_{t≤N} E G(D_t)
      = E G(π_N−u)−G(π_0−u)
      ≤ capacity(m)−G(π_0−u).

All secondary cross terms are accounted for by conditional orthogonality, not deleted from the realized history. Each innovation has full J*0 raw/folded/ordered receipt; each node retains branch probabilities and compatible marks. This is a source-law expectation identity on a fixed chart, not pathwise pointwise expenditure, not fixed-integer Collatz dissipation, and not Talisman's fixed-source sublinear recharge closure. Counterexample: prior (1/2,1/2), repeatedly observe alternating likelihoods (3/4,1/4),(1/4,3/4). Along that positive-probability path π alternates between (1/2,1/2) and (3/4,1/4); each squared innovation is 1/8 and 16 steps consume 2, exceeding the expected cap 1/2. Increasing the repetition exceeds any finite path cap while the probability of that path decreases. Missing calibrated law or source-uniform control is a genuine boundary.

### 7. Native probes, not fitted proxies

The exact local module and probe recover the above identities with rational arithmetic. Native selected examples, each with a declared uniform law over its explicitly enumerated occurrence marks:

| source / target | marks | expected Brier innovation | unresolved pair mass |
|---|---:|---:|---:|
| actual accelerated odd Collatz 1..63, target divisible by 3 | 32 | 151/512 | 5/32 |
| actual RZ m=6, ell=4, target determinant positive | 48 | 1027/5760 | 67/240 |
| actual PP origin 27, 12 turns, depth 3, target edge ordinal parity | 12 | 1/3 | 1/6 |

Readouts: first two actual accelerated valuations and endpoint mod 9; first and third actual Smith carry and the source cut; incoming/outgoing actual lag-one ternary carry respectively. These are finite occurrence calibrations, not empirical long-run rates. The independent full marked final histogram computes terminal target collision separately from sequential conditioning. The full probe reconstructs the raw source tape (RZ denominator, scaled numerator, quotient/remainder, determinants, ports, unwrapped sums, source cuts; PP edge and carry; full Collatz word and endpoint), plus addresses/label dictionaries, complete operational branches, J*0 journals and Gamma. Canonical digest and compressed full carry are retained. For the uniform b=3,5,7 reference census the parity Fisher outputs are 16/81,16/625,16/2401 exactly. These are held apart from the selected histories.

### 8. Frontier

**Disclosed:** finite conditional dagger, fixed-channel Fisher cleavage, exact marked log-odds chronology, expectation budget, and sufficient-column criterion. **Observed:** the bounded authentic arithmetic calibrations and finite planner. **Conjectured:** a dynamic native source-derived likelihood chart that has predictive value across the evolving arithmetic horizon; the local-classical physics bridge; Nous acquiring reusable epistemic motion from calibrated multi-view evidence. **Refuted:** arbitrary marginals suffice; all Bayesian trajectories are shortest Fisher geodesics; pathwise budget from martingale expectation; one-step information-greedy policy always optimal.

Next: PRINCIPIA GEOMETRIAE INFERENTIAE — native adaptive likelihood identification under common marked histories, source-family holdouts and contextual gluing, including uncertainty of the kernel itself; build a lawful arithmetic likelihood from admissible source clocks rather than fitting one to the conclusion, then test conditional predictive innovation across honest future windows. In Nous, test the planner on source-family-separated PNEUMA continuations with independently checked proof and cost.
