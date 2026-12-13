# PRINCIPIA HOLOGRAPHIAE BBP — native redundant screens, coherence horizons and phase complexity

2026-12-12 (America/New_York). Author cue: "time to go full Susskind. BBP style. full blast on repo, proofs, insights, and theorems." Additive child of VACUI #917 at 84d729ca72460899bccf0680da9e198f5a826c5b, FR #916 at 65e66262f6e496cab727d37e60b60adb78efdd51; main observed at 4f36fefefd779962d8dd1f76a36e103bd8972408. No main, archived sources, canonical ledgers, sibling branches or workflows modified. No π-normality, RH, physical ER=EPR, quantum speedup or gravitational theorem claimed.

## Source and scope

Read AGENTS.md, docs/PI_NORMALITY_FRONTIER.md, docs/GEOMETRY_FRONTIER.md, research/2026-12-11/principia_circuitus/BBP.md CI-03–05, CHANNEL.md CI-08, research/2026-12-09/principia_holographiae/SCREEN.md HG-04–06 and APERTURE.md HG-07 onward, research/2026-11-06/holographic_triangle/THEOREMS.md, research/2026-12-11/principia_strepitus/FRONTIER.md. Inherit the literal BBP zero anchor, the four signed poles, its completion tail, and CI-04's square-prime activation and seven-prime existence proof. Existing HG screen fiber counts and CI-05 selection leverage remain in force. The new synthesis is a simultaneously redundant growing bank, exact local operator algebras and recovery fidelity, all-cut phase blindness, coherent phase stitching and an explicit restricted circuit support lower bound. No priority claim for the classical coding or quantum-information ingredients.

Physical motivation only: Maldacena and Susskind, Cool horizons for entangled black holes, https://arxiv.org/abs/1306.0533; Almheiri, Dong and Harlow, Bulk Locality and Quantum Error Correction in AdS/CFT, https://arxiv.org/abs/1411.7041 (author abstracts checked). Their physical constructions are not assumed to hold for BBP. Number-theoretic inputs: PNT and fixed-progression PNT, https://kskedlaya.org/ant/chap-primes-in-ap.html; the classical unconditional Siegel–Walfisz theorem, as stated at https://encyclopediaofmath.org/wiki/Brun-Titchmarsh_theorem (uniform for moduli bounded by fixed powers of log x). No GRH or nontrivial-zero input. The Siegel–Walfisz uniformity is used ONLY for the simultaneous gcd=1 property; the redundant bank and order bounds use ordinary PNT and elementary order counting.

## HB-01 — genuine prime-square boundary coordinates (PROVED LOCAL; inherited activation)

Use b=16, U_0=0, U_n=b U_(n-1)+r(n), with r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2). Its positive equivalent is 6/[a(a+3)]+4/[a(a+4)]+5/[a(a+5)], a=8n-7, so 0<r(n)<4. The genuine completed source z_n={b^n π/16}={U_n+T_n} with 0<T_n<(8n+1)^-2. For fixed nonzero integer h distinguish the raw phase v_n=exp(2π i h U_n) from the completed phase vbar_n=exp(2π i h z_n); |v_n-vbar_n|<=2π|h|/(8n+1)^2.

Fix 0<δ<1, N=2B-1, J=[ceil((1+δ)B),2B) intersect Z, s=|J|. Let X=sqrt(8B) and candidate primes satisfy

    8B<p²<=8(B+floor(δ B/2))-7.

For sufficiently large B, these are odd, p>5, p∤h, p³>16B. The prime square occurs once at t_p=(p²+7)/8 (odd prime squares are 1 mod 8) in the first pole. All denominators through N are <16B<2p², so no other denominator is a multiple of p². The p²-scaled forcing reduced modulo p is zero except at this birth, where it is 4. All terms are p-integral after this scaling. Induction gives

    α_p(n)= h p² U_n mod p = 4h b^(n-t_p) mod p  (n>=t_p),

and zero before birth. The p-primary exponent of the common force denominator through N is exactly 2 (the genuine birth cannot cancel). All selected primes are born before J. This is CI-04's actual source rail, not a random replacement of any integer label.

Let d_p=ord_p(b), and for a subset A of the candidate bank set L_A=lcm_(p∈A) d_p, L_empty=1. For n,m in J,

    α_A(n)=α_A(m) iff L_A divides n-m.

Thus clock label identification from A is equivalent to L_A>=s. The exact retained label count is min(s,L_A); all nonempty fibers have balanced sizes floor(s/L_A) or ceil(s/L_A), or singleton when L_A>=s. An implementation may invert by enumerating the finite order tables or a specified discrete-log and congruence decoder. This is not a claim of constant-time or unpriced decoding.

## HB-02 — a growing, redundant, high-order and phase-stitchable native bank (PROVED LOCAL)

Fix 0<η<1/42. For each sufficiently large B there exists a bank P of m=floor(B^η) distinct candidate primes satisfying all three:

    (i) every seven-element subset A⊂P has L_A>B;
    (ii) d_p>X^(1/3) for every p∈P;
    (iii) gcd_(p∈P) d_p=1.

Here B is sufficiently large that m>=14. All quantifiers are for fixed δ,η; no effective numerical onset is asserted. The candidate prime set has size asymptotic to a positive δ-dependent constant times X/log X by ordinary PNT, since its endpoints are X and (sqrt(1+δ/2)+o(1))X.

**Order estimates, inherited CI-04, with redundant union bound.** Primes with d_p<=X^(1/3) divide ∏_(j<=floor(X^(1/3)))(16^j-1), whose log is O(X^(2/3)); each candidate prime contributes at least log X. Their fraction is O_δ(X^-1/3). For each integer lag 1<=l<=B, a bad prime has d_p|l. Those above the small-order cutoff satisfy p=1 mod d_p, so for each divisor d of l above X^(1/3) there are O_δ(X^(2/3)) possible integer candidates p. The elementary bound τ(l)=B^o(1) uniformly l<=B (for every ε>0, τ(l)<=C_ε l^ε by factoring into prime powers) gives a bad fraction at most B^(-1/6+o(1)). Sample m candidates independently with replacement only as a probabilistic existence proof. The probability some seven sample positions share a bad lag is bounded by B*binom(m,7)*B^(-7/6+o(1))=B^(-1/6+7η+o(1))->0. This excludes L_A<=B for all seven-subsets. The probability of a small-order selected prime is O(m X^-1/3)=o(1); of a repeated prime is O(m² log X/X)=o(1).

**Gcd condition.** For every prime ℓ dividing any candidate order, ℓ<=Cδ X. For ℓ=2, primes p≡3 mod4 have odd order of 16, so the fraction with 2|d_p is <=1/2+o(1) by fixed PNT-AP (16 is a square, and its order divides (p-1)/2). For odd primes ℓ<=log² X, ℓ|d_p implies p≡1 mod ℓ. Siegel–Walfisz, uniformly over these moduli on the fixed proportional prime interval, bounds the fraction by (1+o(1))/(ℓ-1)<=1/2+o(1). For ℓ>log² X, the elementary integer count of that residue class is Oδ(X/ℓ+1), whose fraction among the candidates is Oδ(log X/ℓ+log X/X)=o(1). Thus uniformly for all possible ℓ the bad fraction is <=3/4 for all large B. The probability all m choices share any prime divisor of their orders is <=Cδ X*(3/4)^m=o(1). A bank with all conditions simultaneously exists. No randomness of the selected BBP phases was used. A deterministic finite search for such banks is possible without guaranteeing a polynomial running time. A cofinal δ_B->0 can be chosen by diagonalizing over fixed δ, with onset adjusted for all these conclusions, not an arbitrary prescribed rate.

Consequences: for any two different chronological labels their bank codewords differ in at least m-6 coordinates. Retaining any seven rails gives classical exact recovery even after erasing m-7. The selected finite Fourier/Galois realization is CI-04: choose on each selected p² the unit 1+p u_p, u_p mod p, and freeze all other CRT components at the true identity embedding. The original v_n is multiplied by χ_(α_n)(u)=exp(2π i Σ α_p(n)u_p/p). On the full bank, and separately on any seven rails, these label characters are orthogonal for distinct n. No selected identity evaluation has been averaged away.

## HB-03 — native boundary isometry, entropy on every cut (PROVED LOCAL model)

Take logical H_L=C^s with the clock basis |n>, and boundary H_P=⊗_(p∈P) C^p, using the orthonormal additive Fourier basis |α_p> (equivalent to the character basis in CI-04). Define

    V|n>=⊗_p |α_p(n)>.

Full injectivity implies V†V=I. The genuine raw phase state is |ψ_v>=V s^-1/2 Σ v_n |n>. This is a mathematical isometry and a specified coherent state, not a demonstrated physical preparation. Also form its reference-labelled Choi-type vector

    |Ψ_v>=s^-1/2 Σ v_n |n>_R V|n>.

On any boundary region A let n_a be the fiber sizes of the label α_A on J, equivalently those of n mod L_A. Tracing reference R makes the region marginal diagonal with weights n_a/s, independent of v. Write H_A=-Σ_a(n_a/s)log(n_a/s). Then its von Neumann entropy is exactly H_A. With d=L_A, write s=kd+r, 0<=r<d (ignore zero-sized cells). Explicitly,

    H_A=log s-[(d-r)k log k+r(k+1)log(k+1)]/s,

with 0 log0=0. Min-entropy is log s-log ceil(s/d). For d<=s,

    0<=log d-H_A<=log(1+d/s)<=log 2,

because max marginal density relative to the d-point uniform is at most 1+d/s; for d>=s, H_A=log s. Thus the log-conductor entropy law has a bounded error, uniform in the aperture. In particular each seven-rail region saturates log s. Its alphabet cost Σ_(p∈A)log p is at most (7/2)log B+O_δ(1) for seven rails and necessarily at least log s for exact recovery. This is an explicit information capacity budget, not a physical area in Planck units. The full Choi reference has entropy log s; I(R:A)=log s+H_A-H_(P\A) by purity. All these marginals/entropies retain source marks but are insensitive to the selected phase vector.

A stronger phase-blindness statement does not need the external reference: in the pure boundary state |ψ_v>, if A is injective, its complement marginal is diagonal with the complement fiber weights, so entanglement entropy across A:complement is H_complement. Similarly when the complement is injective it is H_A. For a bank with m>=13, at least one side of every bipartition has >=7 rails, so EVERY pure-state bipartite entanglement entropy is phase-independent. All-aligned phases and phases exp(2π i(n-min J)/s), which have |mean| 1 and 0, give identical such entropies. These are phase controls, not alternative authentic BBP phases.

## HB-04 — exact erasure algebra and coherence horizon (PROVED LOCAL model)

Partition P=A⊔E (E erased), assume A injective (e.g. >=7 rails). Write a_n=α_A(n), e_n=α_E(n), distinct a_n. An operator on the logical space can be realized by a local operator on A preserving the code (both it and its adjoint intertwine V) if and only if its matrix elements vanish whenever e_n!=e_m. Necessity: a local operation cannot change the orthogonal erased basis label. Sufficiency: identify |a_n> with |n>, implement the block operator on these distinct retained labels; extend by zero or an appropriate identity on unused basis states. The exact reconstructable algebra is

    ⊕_(e) M_(n_e)(C),

where n_e is the erased label's fiber cardinality. The classical diagonal logical algebra survives every erasure leaving seven rails. If E also contains seven rails it is injective, so n_e=1 and this is ONLY the diagonal algebra; all off-diagonal coherence is inaccessible. This distinguishes classical redundant reconstruction from quantum error correction and avoids a no-cloning contradiction.

For the channel of arbitrary logical states through V and erasure of E, the largest exactly correctable quantum subspace has dimension max_e n_e=ceil(s/L_E) (one when L_E>=s). The subspace spanned by one largest erased fiber attains it, because the environment is then a fixed basis ket and A injective. Conversely exact quantum recovery on a subspace Q with projector P_Q requires the environment output to be input-independent: applying an isometric dilation of the recovery to any code vector gives the same pure logical vector tensor an auxiliary state, and linearity on superpositions forces the auxiliary state to be independent. Measuring the erased label then implies P_Q P_e P_Q=c_e P_Q for the projector onto its logical fiber, with c_e>=0 and Σ_e c_e=1. At least one c_e>0, so rank P_Q<=rank P_e<=max n_e. This proves the sharp upper bound even for non-basis subspaces. It assumes exact recovery of arbitrary states in the subspace, not preparation of one known deterministic state.

**Optimal full-space entanglement fidelity.** Use squared overlap with the normalized maximally entangled logical/reference vector for a uniformly entangled input. After erasure the reference-plus-A state is a sum over e of orthogonal reference-support blocks, each of weight n_e/s and a maximally entangled vector of Schmidt rank n_e within its block (include known phase marks if desired). No recovery on A changes the reference support of a block. The target projector restricted to that support has operator norm n_e/s, so any recovery has fidelity <=Σ_e(n_e/s)^2. The injection decoder |a_n>->|n> attains the bound (and undo a known encoding phase convention if needed). Thus

    F_opt = [(d-r)k²+r(k+1)²]/s² <= 1/d+1/s, d=L_E, s=kd+r.

For E empty, d=1 and F_opt=1. For E with >=7 rails, F_opt=1/s and coherent recovery of more than one logical dimension is impossible. Even a single erased p gives F_opt<=1/d_p+1/s=O(B^-1/6), using HB-02. Meanwhile classical label recovery from the other rails is exact. This is an explicit coherence horizon in a formal code, not a physical firewall theorem. The optimized fidelity concerns a channel on arbitrary logical states, not the cost of regenerating the one known BBP state.

The reference:A entanglement negativity is exactly (Σ n_e²-s)/(2s), by decomposing the partial transpose into within-block exchange matrices with eigenvalues ±1/s. This remains phase-independent; the reference blocks are orthogonal. In particular if both sides inject, it vanishes even though classical I(R:A)=log s. These facts do not make the actual BBP arithmetic dynamics a quantum process.

## HB-05 — phase complexity lower bound and distributed reconstruction (PROVED LOCAL)

Any operator O_A supported on a subset A of the physical rail factors has logical matrix entry

    <m|V† O_A V|n>= <a_m|O_A|a_n> <e_m|e_n>.

If n!=m, at least m_bank-6 coordinates differ (HB-02, with m_bank denoting number of rails). Thus every operator with nonzero logical off-diagonal entry must touch at least m_bank-6 rails. Any region of <=m_bank-7 rails is completely phase-blind: its marginal of |ψ_v> is identical for all unit-magnitude phase vectors because its complement distinguishes every label. Even the collection of all those small marginals cannot distinguish aligned phases from a zero-mean phase twist. A uniform estimator of |mean v|² using only such marginal data cannot have worst-case absolute error <1/2. In contrast a classical diagonal label can be read from seven rails.

This is a genuine restricted complexity lower bound. In a circuit model with gates acting on at most k>=2 subsystems and disjoint gates per depth layer, the backwards support of an observable on one output subsystem grows by at most k per layer, and by at most k-1 per gate that meets its support. An exact coherent logical decoder bringing off-diagonal observables to one output register therefore requires depth >=ceil(log_k(m_bank-6)) and at least ceil((m_bank-7)/(k-1)) gates in the backward cone (ancillas included as ordinary local subsystems). For larger output support start with its actual size. This is not unrestricted quantum circuit complexity of π or complexity=volume/action in gravity. It applies to exact decoding of arbitrary logical inputs in the declared tensor layout. No gate upper bound or physical gate calibration asserted.

**Stitching from large overlapping regions.** Erase only one p at a time; its complement is injective for a redundant bank. For the pure boundary state (no reference needed), in the retained distinct-label basis its marginal matrix entries are

    ρ_(A_p)[a_n,a_m]=v_n conjugate(v_m)/s  if n≡m mod d_p, else 0.

Hence the local coherence readout gives an exact relative phase along each pair with difference divisible by d_p, if the matrix entry can be measured (requires a declared coherent preparation/readout or exact algebraic calculation; entropy alone does not supply this). Define a graph on the s consecutive clocks with edges from such equal-residue pairs for all omitted p. With g=gcd_p d_p, its components are exactly the residue classes mod g whenever s>=a+max d_p, a=min d_p. Proof: within each class modulo a the complete clique is present. Contract those classes; for each residue i∈[0,a), and each other d, the indices i and i+d both occur in [0,s), linking i to i+d modulo a. The quotient is the Cayley graph of Z/a generated by the d, hence components mod g. No edge can connect different mod-g classes. In HB-02, d_p<=p-1=O(sqrt B), s≈(1-δ)B and g=1, so this graph is connected for all sufficiently large B.

Along a spanning tree relative phases reconstruct every v_n up to one common global phase. For arbitrary unknown unit phases the sharp minimal number of pair-phase queries is s-1 for a connected graph, because fewer edges leave independent component rotations; this is a query count, not an algorithmic lower bound for the computable number π. For g components, s-g suffice and are necessary for reconstruction up to independent component gauges. If local phase ratios are available within error ε in complex norm (unit modulus estimates), one may propagate on shortest paths, with error at most path length times ε by telescoping. Graph diameter within a component is at most 2a: use one edge to each residue representative and a shortest path of at most a-1 quotient edges, each lifted by at most two edges. This gives a concrete error cost, not free simultaneous access to incompatible observations.

More generally, relative phases in each component fix its resultant S_j=Σ_(n in component j) v_n up to rotation. The possible global modulus |Σ v_n| ranges exactly from max(0,2 max_j |S_j|-Σ_j|S_j|) to Σ_j|S_j| by the elementary polygon inequality and achievable rotations. Thus the missing gauge has a precise selected-average ambiguity. At g=1 the modulus is uniquely recoverable. Reconstructing phases from multiple marginal tomographies does not transfer an arbitrary unknown quantum state from any one region and does not violate no-cloning. Finite code phase and entropy data are different resources.

## HB-06 — a selected BBP coherence observable and its testable normality target (PROVED LOCAL criterion; decay OPEN)

For the raw phase state, define the uniform logical test |+>=s^-1/2 Σ |n>. Its encoded projector has expectation

    |<+|V†ψ_v>|²=|s^-1 Σ_(n∈J) v_n|².

By HB-05, a single exact observable that implements this test for arbitrary logical states is necessarily nonlocal in the rail factors. Its target is the actual identity embedding, not a Galois mean. For a one-rail erased partition of period d, define conditional coherent energy

    D_d(v)= (1/s) Σ_(r mod d, n_r>0) |Σ_(n∈J:n=r mod d) v_n|²/n_r.

This is ||E(v_N|N mod d)||² under uniform clock N∈J. It is an expectation of the projector onto the normalized all-ones ket in each decoded block of the retained density matrix, with A injective. It is computable directly from actual arithmetic phases even in small banks lacking A injectivity; that case is a classical diagnostic, not a claimed physical/local coherent recovery. Jensen gives |mean v|²<=D_d(v)<=1. With \bar v the completed phases, norm contraction and the source tail give |sqrt D_d(v)-sqrt D_d(\bar v)|<=2π|h|/(8B+1)^2, uniform in d. On the genuine cofinal δ_B->0 family, a bound min_p D_(d_p)(v)->0 for every fixed h!=0 suffices for normality: the excluded initial fraction of the full shell [B,2B) is O(δ_B+1/B), and the raw-completed phase cost vanishes. All integer starts B are required. This is a sufficient target, not asserted necessary for growing periods. A fixed finite h must be kept fixed in the limit.

Under the complete CI-04 additive Galois comparison u (with all other coordinates frozen), the exact expected D_d(v(u)) is min(d,s)/s, since cross-clock character products average to zero and each block gives n_r/n_r. This holds for any fixed clock partition independent of u. It is not a bound at the selected u=0; CI-05's selection debt still applies. An all-aligned phase control has D_d=1 for every d. No entropy or code-distance bound alone can select the desired phase.

**Hostile same-forcing, same-rail but wrong-anchor control.** For each finite shell and selected prime bank, choose a rational c with denominator Q coprime to every selected p and sufficiently large, approximating 1/15-π/16 within 1/Q (e.g. Q=1+2K∏p for large integer K, then round). The changed recurrence U'_n=U_n+16^n c has the identical r(n), and all selected p² U'_n modp equal the original because p² c is zero modp. Its completed phases differ from the constant fixed circle orbit 1/15 by at most 16^N/Q in circular distance through clock N; the raw phases also pay the usual completion tail. Thus all selected rail labels, all Choi entropies, and (for m>=13) all pure boundary bipartition entropies are unchanged, while D_d and |mean| can be made near one on late shells. This is a finite shell-dependent rational wrong-seed construction, not the original U_0=0, not a fixed competing infinite orbit and not a same-common-denominator claim. It strengthens the phase-agnostic control by retaining literal forcing and selected arithmetic labels. The true source anchor and a source-sensitive off-diagonal measurement remain indispensable.

## HB-07 — actual-source validation and next discriminator

Exact local Python screen_probe.py was executed in the working container; committed blob SHA 70bba4c9398eb10cf3e53b73a9470d3d750a8f64 matches the executed file. It computes all four pole denominators on five shells B=8192,16384,65536,131072,262144 and replays 10,026,972 p²-scaled residue transitions; checks orders, lag multiplicities and graph components. Candidate banks at these finite shells have 4,4,7,8,13 rails, respectively; worst common-lag multiplicity is 2 in each, and all gcds are 1. Thus in these tested banks any THREE rails already distinguish the late-shell label (when there are at least three); that is an observed finite strengthening, not the asymptotic theorem. Seven-subset comparisons: 0,0,1,8,1716 (the first two are vacuous, not seven-rail tests). The s values are 6144,12288,49152,98304,196608. 589 finite channel-size cases, 12,493 labels and 301,661 exact support-mask checks verify the combinatorial fidelity/negativity formulas.

Actual selected completed phases: for P=2B+8+12 compute L=Σ_(n=1)^P floor(16^(P-n)r(n)) by exact rational positive four-pole rewriting. Since 0<r(n)<4, L<=16^P π/16<L+P+1. Extract an 8-hex-digit cell at every selected n by shifting both interval endpoints, requiring equality before accepting. This certified 70,656 cells across B=4096,8192,16384,65536 at δ=1/4 (s=3072,6144,12288,49152). No external π digits or numerical library used to certify the cells. Character means and D_d on those cells are subsequent floating smoke evaluations for h=1,2,3,5; cell phase error <=2π|h|/16^8, so the exact cell-based sqrt D and mean modulus differ from the actual by at most this amount. Float evaluation itself is not interval-certified. At B=65536 the observed h=1 |mean|²≈0.00000836714, min D_d≈0.00136383, max≈0.00790080. Preserve all four shell/frequency observations in RECEIPT.json. No trend extrapolation; the tested δ is fixed and the finite smaller banks do not all provide a seven-rail erasure decoder. The initial local attempt included B=1024, which has no candidate square-prime rail, so min conditional D was undefined; the corrected run used the four stated nonempty banks. The independent JS explicitly retains B=1024 as a negative control.

Exact JS stitch_probe.mjs was executed in the tool isolate: exact first 100 raw BBP fractional phases, then 80 finite synthetic order graphs (not claimed native prime banks), 344 retained-injective cuts, 169,308 mask checks, 25,913 relative-phase edges and 2,453 exact reconstructed rational angles; including gcd>1 controls. The independently enumerated actual candidate-bank orders/lag counts agree with Python. The genuine large native graph connectivity is tested separately by Python. The analytic proofs do not rely on sampled graphs or phase estimates. No prior receipt claimed newly rerun. Different implementations by the same researcher, not a blind witness.

Next: bound D_d for the authentic selected phases with a legal same-source interval and a cofinal δ_B->0, or find a sharper coherent observable whose analytic control pays the identity-embedding selection cost. Need actual signed forcing and marked chronological correlations; the Galois trace average and classical capacity are not that bound. Investigate whether a native phase-stitching cost can be paid by the existing split 3/5 aperture and the remaining complement in HG-08 without assuming independent source phases. Exact query counts and light-cone costs here are resource diagnostics, not physical entropy/energy or a universal complexity law.

Fellowship: Frodo follows actual BBP births and original zero seed; Sam preserves raw phases, source and order labels, completion tail, cut and resource ledger; Smeagol proposes decoders/stitching; Gandalf checks exact erasure algebra and origin, plus selected-vs-averaged phase contrasts. Gollum is an all-aligned or wrong-anchor state that retains entropy/capacity and passes local phase-blind tests. CUCC must retain the marked off-diagonal relation. HB-01 inherited local source proof; HB-02–05 proved local under the stated analytic inputs and code; HB-06 proved criterion and countermodel, selected decay OPEN; HB-07 finite validation. No physical AdS/CFT, ER=EPR, complexity=volume/action, universal BBP or Collatz conclusion. Full project/provenance/observer/ordinal/Lean and hosted CI not certified in this round. Run python screen_probe.py (NumPy); node stitch_probe.mjs.
