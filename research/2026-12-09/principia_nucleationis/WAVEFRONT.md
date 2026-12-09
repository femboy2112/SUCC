# NU-01–04 — the prepared arithmetic vacuum and its activation front

Additive child of #787 pinned 734fc24fc381b6e001849a1c66b7f5dbc97e9f6b. Read-only historical donors: 2026-11-14 operational_gr_source_action/APRIORI_INFLATION_CATEGORICAL_DEFECT.md (PI-0 distinguishes preparation from operation); 2026-10-28 WAVEFRONT_PRIOR_INFLATION_THEOREMS.md, PRIOR_FIELD_CAUSAL_INFLATION_AND_BBP_FIREWALL.md and CAUSAL_WAVEFRONT_GAMMA_INFORMATION_DEFECT.md; 2026-11-20 prime_square_wavefront/WAVEFRONT_THEOREMS.md; 2026-11-04 frobenius_prime_saturation/PROOFS.md PF-05; #783 HO-05/06; #787 HG-01/04. Original source and zero seed unchanged.

The author proposes a deeper causal vacuum containing the nucleation and activation of the operational carrier. Treat this as a candidate model, not an assertion about physical cosmology. The previously prepared structure does not by itself supply a dynamics, a probability of nucleation, spatial locality, physical energy, a preferred proper time, or Einstein equations. The exact native ordering below is the declared arithmetic clock.

## NU-01. Cofinality of the authentic prepared carrier

Use b=16, R_n=15 U_n, R_0=0, g(n)=15r(n), with r(n) the literal signed four-pole BBP forcing. Let D_0=1, D_n=lcm_(j<=n) den g(j), K_n=b^n D_n. All D_n are odd (combine the even-address lanes first). The source-scaled phase is alpha_n=R_n/b^n mod 1, and its update is
    alpha_n=alpha_(n-1)+delta_n, delta_n=g(n)/b^n mod1.
Define G_n=(1/K_n)Z/Z. Each delta_n is in G_n and G_(n-1) is a subgroup of G_n.

THEOREM. The union of the authentic G_n is all Q/Z, not merely a proper dense subgroup.
Proof: the binary depth of K_n is 4n. For every odd prime p and integer k>=1 use n=(p^(2k)+7)/8 (an integer since p^2=1 mod8). The first signed lane has address p^(2k); the other three have addresses p^(2k)+3,+4,+5. Their p-valuations are at most one, with coefficient divisible by p when p=3 or 5. The term 60/p^(2k) is the unique deepest term in g(n), so
    v_p(g(n))=v_p(60)-2k.
This tends to minus infinity for every odd p. Thus each fixed positive modulus divides some K_n, by monotonicity and its finite prime factorization. This proves the claim. It does not say every prime power is already present at a fixed clock or that the terminal reduced denominator equals D_n.

## NU-02. Activation as a restriction of fixed-space unitary evolution

Take prepared Hilbert space H=ell^2(Q/Z) with its discrete counting-measure basis. At clock n the operational subspace is H_n=ell^2(G_n), inclusion J_n and orthogonal projector P_n. Ambient translation U_n|x>=|x+delta_n> is unitary, and U_n J_(n-1) maps into J_n H_n. Thus
    V_n=J_n^* U_n J_(n-1)
is exactly the HO-05 isometry. In integer coordinates x_n=[D_n R_n]_(K_n), ell_n=K_n/K_(n-1), c_n=D_n g(n), this map is x_n=[ell_n x_(n-1)+c_n]_(K_n). There is no creation of a Hilbert space from nothing: the nested subspace is activated inside the prepared space. This construction does not identify an arithmetic dimension with physical spatial volume.

For any fixed finite horizon N all prior states can be embedded into the SINGLE grid Z/K_N by x_n -> (K_N/K_n)x_n mod K_N. Each step is now an ordinary permutation, adding c_n K_N/K_n. These shifts telescope to the original terminal state. Under the classical Pontryagin Fourier transform, the prepared dual is the profinite integers Zhat; H_n corresponds to functions measurable with respect to k mod K_n. This is the cofinal inverse limit of the finite duals. Conditional expectations implement nested screen projections.

The selected history is unique with the actual initial condition alpha_0=0 and literal forcing. Operator identities and capacity counts themselves contain no new signed equidistribution estimate. Other initial states need not obey G_n membership at early clocks. The old-charge controls in SELECTION.md explicitly say from which clock they belong to the native activated grids.

## NU-03. Exact rate and scale of the activation wavefront

By PF-05, log lcm_(j<=n) den r(j)=(6+o(1))n. Multiplication by 15 removes at most the factor 15 from this lcm. Therefore
    log D_n=(6+o(1))n,
    log K_n=(6+log b+o(1))n.
The log dimension growth, in nats, is a reference state-space CAPACITY, not entropy growth of the selected pure basis state or measured physical energy. Its successive increments split EXACTLY:
    log ell_n=log b+log(D_n/D_(n-1)).
The odd birth clocks D_n>D_(n-1) up to N number O(N/log N), since each can be charged to a distinct newly entered prime power <=8N. Every increment is O(log N) (the four source addresses are <=8N and their reduced forcing denominator divides their lcm). Their total is (6+o(1))N, so there are Theta(N/log N) odd birth clocks and their mean nonzero capacity increment is Theta(log N). Sparse impulses carry extensive accumulated capacity. The exact binary contribution is N log b. This refines the birth-free observation in HO-12; no implication that selected correlations are created solely at the recent births.

Define the normalized positive measures of capacity deposition
    nu_N=(log K_N)^-1 sum_(n<=N) log ell_n delta_(n/N),
    nu_N^odd=(log D_N)^-1 sum_(n<=N) log(D_n/D_(n-1)) delta_(n/N).
For any fixed u in (0,1], their CDFs are respectively log K_floor(uN)/log K_N and log D_floor(uN)/log D_N, both tending to u. Both converge weakly to Lebesgue on [0,1]. This is a native capacity-weighted activation profile in the macroscopic clock, distinct from the historical prime-square count profile (which has density 1/(2sqrt u)). It gives no microscopic selected Weyl bound. Clock n is an ordered causal accounting parameter; taking a physical scale factor a(n)=K_n^(1/d) is an OPTIONAL volume interpretation requiring independent metric dynamics.

## NU-04. The two legitimate limiting observers do not see the same convergence

The unwrapped alpha_n converges to beta=15pi/16 by the authentic BBP identity, with beta-alpha_n=15 T_n/b^n, T_n=O(n^-2). In the prepared counting-measure representation, |alpha_n mod1> is eventually a sequence of distinct basis vectors: g(n)>0, alpha_n increases to an irrational beta, and after some n lies in a single unit interval. These kets converge weakly to zero and have norm one, so have NO strong limit. Indeed T_(alpha_n) converges weakly as an operator to zero: matrix coefficients between finitely supported vectors eventually vanish, and density plus unit norm extends this to all vectors. The same holds for the cumulative translation from the selected seed. There is no loss of norm of an actual finite state.

In the different, real-circle representation on L^2(R/Z), translations by alpha_n converge strongly to translation by beta, first on trigonometric polynomials and then by density. This representation is not the counting-measure representation above. A real observer sees an analytic completion where the fully resolved arithmetic observer has no limiting basis state. At the actual moving harmonic h b^n, the error is paid:
    |e(h b^n alpha_n)-e(h b^n beta)| <= 2pi |h| 15 T_n=O_h(n^-2).
Thus the same causal path yields both the arithmetic wavefront and the familiar real completion, without conflating their topologies or turning convergence into normality. The literal selected harmonic average remains open.

The deeper vacuum model is a prepared ambient structure plus an explicitly declared activation sequence. It neither proves that a physical deeper vacuum exists nor explains why the literal source/seed is selected. Classical physical analogy (not evidence): Coleman and De Luccia, Gravitational effects on and of vacuum decay, Phys. Rev. D 21 (1980), 3305, DOI 10.1103/PhysRevD.21.3305. A false-vacuum bubble model assumes its own action and initial state; it cannot be imported as an arithmetic proof.
