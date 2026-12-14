# QUADRATURAE — compression rails, exclusion packing and entropy pressure

Research continuation of CAUSAL_LOGARITHMS.md CL-05/06 at 8ae55e9da84e1495971fd36e83c84336bb9316f0, draft PR #915. Author cue: compression resembles a spring/memory-metal; distinct information cannot occupy the same complete state without a hidden causal rail or loss of access as heat. Steelman: distinguish exact reversible storage of history labels, observer-relative entropy loss, and a separately specified physical thermal process. Work on actual positive integers and finite marked parity words. No physical Pauli law on numbers, heat constitutive law, universal Collatz, pi normality, RH, or Tao-scale theorem claimed.

Read-only donor: PRINCIPIA DAEMONIS #911 at c93b1ae97bf5c2b9ce8ee585e2401bd8435935fa, README.md DM-01/03/04 (conditional entropy, thermal ledger and sharp packing; already proved), QD-23/24/26 ordered carry minima and causal grade, CL-05 native-shell transfer, CD-04/05 finite inverse-port certificate and sparse sufficient set. AGENTS.md on the active branch read in the previous round. Classical physical scope: Pauli exclusion concerns identical fermions in the same full one-particle state (OpenStax College Physics 2e §30.9, https://openstax.org/books/college-physics-2e/pages/30-9-the-pauli-exclusion-principle, checked); information-capacity analogy below is a distinct statement. Landauer and correlations: Reeb and Wolf, New J. Phys. 16 (2014) 103011, DOI 10.1088/1367-2630/16/10/103011, https://arxiv.org/abs/1306.4352, publisher abstract and HTML discussion checked. No conversion from an arithmetic displacement square to physical heat. A particular deterministic known source has no ensemble Shannon uncertainty. No priority claim for classical entropy, Cauchy-Schwarz, conditional KL or rank identities.

## CR-01 — native reversible compression rail (PROVED LOCAL)

For shortened T, fix m,s with 0<=s<=m. Let W be the set of binary words of length m, weight s, N=binom(m,s). Put X=2^m,G=3^s, B_w the actual affine carry, r_w the unique binary source residue in [0,X), z_w=(G r_w+B_w)/X in [0,G). Every actual source in [X,2X) is X+r_w and has endpoint G+z_w; the word map is a bijection with residues before restricting weight. For s>0 z_w is a ternary unit: after the first odd step a ternary unit is produced, and even halvings preserve unit status. In the zero-reference replay the first odd step, if any, comes from a positive odd input. s=0 has one cell 0.

Write M(z)=#{w:z_w=z}, and for each nonempty fiber let B_max(z) be its largest carry. Define D_w=(B_max(z_w)-B_w)/G=r_w-r_min(z_w), an actual nonnegative integer. QD-23's minimum source projection changes X+r_w to X+r_min(z_w) with exactly the same endpoint and same odd count. From (z,D) recover r=r_min(z)+D and hence the marked word by literal replay. Thus W -> {(z_w,D_w)} is a bijection onto its image. If the goal is only common-future membership, the tag is not needed for that target; if exact source reconstruction is required, the tag or equivalent data must be retained.

Any exact reversible encoder with visible output z requires at least M(z) distinguishable auxiliary labels in that fiber, with common worst-case auxiliary alphabet >=max_z M(z), attained by the rank R of r_w in its fiber, starting from zero. A declared Hilbert-space isometry |w> -> |z_w> tensor |R_w> preserves all input orthogonality; for the same visible basis state auxiliary states must be orthogonal. This is a dimension/injectivity theorem, not physical fermionic antisymmetrization. Multiple histories can legitimately share the same integer endpoint; exclusion applies to the FULL reconstructive label. D carries actual ordered displacement while R is a compressed label; their costs differ. No assertion that storing or recovering a tag is an available physical operation at no cost.

## CR-02 — sharp exclusion packing and collision pressure (PROVED LOCAL)

Order the D-values in a fiber of size d as 0=D_0<D_1<...<D_(d-1). Integers give D_j>=j=R_j. With uniform law on W, C_k=sum_z M(z)^k, exact finite sums give
    E[R]=(C_2-N)/(2N),
    E[R²]=(2 C_3-3 C_2+N)/(6N).
Hence C_2<=N(1+2 E[D]); also C_3<=3N E[D²]+(3/2)C_2-N/2. The latter uses E[R²]<=E[D²]. The linear and quadratic packing sums are individually sharp for consecutive integer slots. An alternative centered energy obeys Var(D|z)>= (d²-1)/12 by the pairwise squared difference formula and D_j-D_i>=j-i; averaging gives E Var(D|Z)>=(C_3/N-1)/12. Any prescribed positive stiffness times these squares is a model energy, not a physical Hamiltonian derived from Collatz.

For exceptional cell set E of size K, probability p under uniform words, Cauchy-Schwarz gives p²<=(K/N²) C_2 <=(K/N)(1+2 E[D]). If only the exceptional mass is considered, sum_(w:Z in E)D_w >= ((Np)²/K-Np)/2 for K>0, by the same packing inequality and Cauchy-Schwarz over E. Thus a large incoming mass at a small exceptional set necessarily costs rank capacity and stored displacement. A sufficient second-moment condition on a typical band is C_2/N²=O(G^(-eta-epsilon)); it bounds p on K=O(G^eta) by O(G^(-epsilon/2)). Equivalent sufficient rank budget E[R]+1=O(N G^(-eta-epsilon)) in the band. The unrestricted actual displacement may be much larger than the optimal rank; no intrinsic bound on its growth is proved. Abstract control: N histories may all have the same visible output and distinct auxiliary ranks 0..N-1. It obeys the exact exclusion constraint yet has maximal visible concentration. Capacity conservation alone does not rule this out.

## CR-03 — excess rail entropy and sparse-set transport (PROVED LOCAL)

All logs natural. Let U_s=2*3^(s-1) for s>0, U_0=1; let sigma be uniform on those admissible cells (all units modulo G, or {0}). Under uniform words p_z=M(z)/N. Define Delta_(m,s)=D_KL(p||sigma)=log U_s-H(Z). Since the conditional distribution of W in each fiber is uniform and D is injective there,
    H(D|Z)=sum_z p_z log M(z)=log N-H(Z)
            =log(N/U_s)+Delta_(m,s).
When N>=U_s, log(N/U_s) is the compulsory continuous capacity lower bound (exact equality requires uniform occupation, not always achievable by integer counts). For N<U_s the bound is negative and the nonnegative conditional entropy must be retained; the identity is still valid. For all N,U the minimal conditional entropy over assignments of N equiprobable distinguishable words to U cells is attained by balanced integer occupancies floor(N/U),ceil(N/U), by convexity of d log d and transferring a unit from a cell at least two larger. This is a finite packing theorem, not an asserted property of the actual Collatz occupancies.

For E a nonempty proper subset of admissible cells with size K and p=P(Z in E), relative entropy data processing through its indicator gives
    Delta >= p log(U_s/K)+(1-p)log(1/(1-K/U_s))-h(p)
          >= p log(U_s/K)-log 2.
Thus p <= min(1,(Delta+log2)/log(U_s/K)). For K=0 the mass is zero; no useful bound for K>=U_s. For any E with K<=C G^eta, eta<1, log(U_s/K)>=(1-eta)s log3+log(2/(3C)) at s>0. Consequently a uniform sublinear Delta=o(s) on a typical-weight band proves vanishing one-stage exceptional mass, and a bounded deficit gives O(1/s). This criterion is weaker than requiring uniformly small maximum multiplicities or exponential L2 control. It applies to CD-05's eta=H_2(log2/log3) and the finite port pullback in CL-05, with the same exponent and a changed constant. It must be applied with the actual chosen incoming word law; uniform first-shell control alone does not handle iterated conditional laws. Nothing here proves the sublinear bound at unbounded s.

If a classical device stores the tag and later erases it with the endpoint available as side information, in a standard logically irreversible reset model with initially independent thermal bath and the corresponding entropy accounting, the Landauer scale of the conditional entropy loss is k_B T H(D|Z). Reversible computation or accessible other records need not incur that erasure. DM-01's exact physical ledger has correlations and bath relative entropy; no physical temperature, energy or entropy production follows from integer algebra alone.

## CR-04 — native last-branch ambiguity law (PROVED LOCAL)

The multiplicity arrays M_(m,s) have an exact recurrence by the parity-cylinder extension. For a word with remainder z and weight s, its two extensions use old endpoint z+3^s b, b=0,1; exactly one is even, one odd. For fixed new count s, split the new multiplicities into nonnegative a_z from the even final event and b_z from the odd event:
    a_z = M_(m,s)(2z mod3^s),
    b_z = 1_(z=2 mod3) M_(m,s-1)(((2z-1)/3) mod3^(s-1)).
Invalid old counts contribute zero; s=0 has only the even branch. On valid unit inputs each branch map is injective onto its image: the even one is a permutation of its unit cells, the odd one is an injection from the smaller aperture into the larger. This follows from the exact residue formulas and the unique choice b. The new array is a+b. In particular
    C_2(m+1,s)=C_2(m,s)+C_2(m,s-1)+2 sum_z a_z b_z.
The extra collision load is exactly the overlap between the two branch populations, not an independent probabilistic source. This is an exact integer recurrence.

On a uniform weight-s word of length m+1, last bit E has probability pi=s/(m+1) of being odd. Given E=0, the prefix is uniform of weight s; given E=1, uniform of weight s-1. Branch injectivity gives H(Z|E)=(1-pi)H_(m,s)+pi H_(m,s-1), where H_(m,s)=H(Z) under uniform words at that aperture. By the entropy chain rule
    H_(m+1,s)=h(pi)+(1-pi)H_(m,s)+pi H_(m,s-1)-H(E|Z).
Consequently the exact deficit evolution is
    Delta_(m+1,s)=(1-pi)Delta_(m,s)+pi Delta_(m,s-1)
        +pi log(U_s/U_(s-1))-h(pi)+H(E|Z).
Terms with zero weights are omitted; s=0 has zero deficit. For s>=2 the log capacity step is log3; for s=1 it is log2. Here H(E|Z)=sum_z (a_z+b_z)/N_new * h(b_z/(a_z+b_z)) with h the binary entropy, and is zero if the two supports are disjoint. On a central-count step pi=1/2 and s>=2, the declared baseline increment is (1/2)log3-log2<0; the actual ambiguity term decides whether that advantage is offset. Iterating this identity along the backward Pascal count chain, with last-bit probabilities s/(m+1), expresses Delta_(m,s) as the expected sum of these signed increments from the zero origin. A bound on accumulated excess branch ambiguity is an explicit next proof target. The last-bit ambiguity is not independent of the endpoint, and the finite data below do not justify a uniform bound.

## CR-05 — exact reference-pressure / hidden-rail balance for repeated compression (PROVED LOCAL)

Use any finite deterministic source map F:X->Y (e.g. marked native-shell or source-selected CUCC port). Let P be the actual incoming law and U a source reference with positive weights on X. Let P'=F_*P and V=F_*U. Choose a target reference Q positive on the realized output support. Relative entropy chain rule and change of reference give
    D(P'||Q)-D(P||U)
      = E_(P') log(V(y)/Q(y))
        - E_(P') D(P(.|y)||U(.|y)).
For y with P'(y)>0 both conditional laws are well-defined; terms of zero mass omitted. Derivation: expand D(P||U) using the common fibers, subtract D(P'||V), and add the log density ratio V/Q. With uniform source words and the uniform admissible-cell target, V(z)=M(z)/N, so the pressure log(V/Q)=log(U_s M(z)/N) on occupied cells. The subtracted conditional relative entropy is exactly the distinguishability between the actual and reference rail distributions that is lost to the visible report, not the Shannon entropy of the rail or physical heat. For P=U the subtracted term vanishes and the gain is Delta. For nonuniform P the pressure is sampled under P', not V, and can be much larger. On successive actual apertures with compatible references, the displayed differences telescope. This is a precise accounting identity for concentration transport, not a contraction theorem. A sufficient transport estimate would control the cumulative net pressure (and conditioning/scale errors) uniformly on the source-selected stopped laws; bounded or sublinear deficits on the first uniform shell do not imply it. For a sparse target at a later conditional stage the CR-03 rare-set inequality applies with its actual D(P'||Q). Need the appropriate reference support and counting bound. No independent Tao-scale result is established.

## CR-06 — executed validation and falsifiers

Actual JS probe compression_rail_probe.mjs executed in the connector isolate and committed. Literal shortened forward replay on all words at even lengths 2..12, central count at lengths14,16,18,20: 255138 word/rank checks, 46910 occupied fibers, 93820 per-fiber integer packing and moment comparisons, 2154 independent direct convolution/multiplicity comparisons. All passed. Independent aggregate recurrence compression_rail_recurrence.mjs executed and committed: 205149 branch map/injectivity/count checks, 175 exact collision recurrences through length20 with counts <=10, 175 floating-point entropy-identity checks at tolerance 1e-9. All ten central-count profiles agree with direct source enumeration. Different methods, same authoring model; no independent human review. Integer arithmetic in the aggregate recurrence and binomial count range exactly representable (counts <=2^20, sum of squares <=2^40); entropy numbers are ordinary floating diagnostics, not rigorous intervals.

Central-count observations (m=2s):
m | N | occupied | maximum M | C2 | deficit (nats, approx)
8 | 70 | 34 | 4 | 178 | 0.58013
12 | 924 | 324 | 8 | 3660 | 0.59106
16 | 12870 | 3157 | 18 | 85584 | 0.60302
20 | 184756 | 30732 | 38 | 2095560 | 0.61115
At m=20, U_s=39366, U_s C2/N²=2.41670859, mean rank 5.17115547, mean actual displacement 19.95776051, last-bit conditional entropy 0.11005110 nats. No extrapolation to a bounded-deficit theorem, concentration exponent or mixing rate. The finite occupancy law permits extreme compression despite exact exclusion. Literal 5x+1 cycles and the inherited high-weight W_m residue spike are controls against inferring global termination from information bookkeeping. Next proof probe: estimate last-branch overlap and entropy along unbounded typical-weight paths, then control the reference-pressure term of CR-05 under iterated source-selected CUCC transport; alternatively exhibit lawful distributions where a proposed uniform bound fails. This is the missing instrument, not proof that hidden information is physically dissipated.

No local Python replay, full checkout/root/provenance/observer/ordinal/Lean suite or completed hosted CI claimed. New files only on existing draft; no main, core, archived or canonical ledger edits, merge, release or manual workflow dispatch.
