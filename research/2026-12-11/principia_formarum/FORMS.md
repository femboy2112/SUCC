# FM-01–03 — Virtual-field forms and reciprocal path selection

## FM-01. Marked paths and their off-diagonal geometry

In a finite path family let K_alpha be specified linear history maps from a prepared input psi to a common output (including any environment) and P_B a receiver projection/effect, 0<=P_B<=I. The common-basis mark includes time, phase, endpoint and retained history. For complex path weights c let

    F_B c = sum_alpha c_alpha sqrt(P_B) K_alpha psi,
    (Q_B)_alpha,gamma=<K_alpha psi|P_B|K_gamma psi>,
    <c|Q_B|c>=||F_B c||²>=0.

This is a positive Gram form, not a separate probability distribution on the individual histories. A general coherent sum of class operators need not be normalized for arbitrary c. To interpret every normalized c as a physical path preparation, require the joint map V:c->sum c_alpha K_alpha psi to be an isometry, or supply a trace-nonincreasing instrument with its missing outcomes. In the isometric case Q_B=V†P_B V, Q_E=V†(I-P_B)V=I-Q_B. Maximal receiver probability is lambda_max(Q_B); it equals 1 iff ker Q_E nonzero. On a whole code C, uniform leakage <=epsilon iff the compression of Q_E to C has operator norm <=epsilon. This is a transmission condition, not a statement of full code fidelity (receiver may implement an unwanted logical transformation; check FL-04's code-transfer contract). A bright eigenvector may be a coherent superposition of many paths rather than one geometric path.

For a fixed actual c, sum over a subset S has norm squared sum_(alpha in S)|c_alpha|² Q_aa plus 2 Re sum_(alpha<gamma in S) conj(c_alpha)c_gamma Q_ag. Additive branch probabilities for every subset in this preparation iff each such real pair term vanishes; medium decoherence (complex cross terms zero) is stronger. Additivity for all arbitrary phases requires Q_ag=0 for a,g active. This is standard decoherent-histories structure, see Gell-Mann and Hartle, Strong Decoherence, https://arxiv.org/abs/gr-qc/9509054 (distinct from this particular path-input instrument). Two orthogonal arms followed by a balanced recombiner illustrate the ambiguity: prepare (|L>+exp(i theta)|R>)/sqrt(2); bright probability (1+cos theta)/2, and both arm contributions are 1/4 for every theta. Orthogonal retained arm records remove cross terms and give bright probability 1/2. Phase-blind branching data cannot infer the coupled response.

Under a common invertible relabeling T of amplitudes and metric, quadratic forms transport by congruence, Q_new=T^-dagger Q_old T^-1 if c_new=T c_old. Raw eigenvalues in an uncalibrated metric are not probabilities; use the correspondingly transported norm. Common scalar stretching without a change of normalized form cannot generate selection. This is the field analogue of FL-06's preserved comoving statistics.

## FM-02. Reciprocal carrier quadratic form and thermal elimination

Let A be a real symmetric positive definite r x r stiffness matrix, Q_a Hermitian path observables, H0 Hermitian, and c normalized. Define real b_a(c)=<c|Q_a|c>. Independent coupled potential

    E(chi,c)=chi^T A chi/2 + <c|H0|c> - chi^T b(c).

The carrier force is -A chi+b; the path Hamiltonian is H0-sum chi_a Q_a. Eliminating chi by minimization gives chi*=A^-1 b and exactly

    E_eff(c)=<c|H0|c> - b(c)^T A^-1 b(c)/2.

Proof: complete the square in chi. Eliminated virtual coordinates produce a quartic effective potential on path amplitudes; they cannot be replaced by independent fixed probabilities in general. The sign is negative for the relaxed carrier. Finite dynamic elimination is not instantaneous minimization: a kinetic chi has its own propagation and initial memory. For a hidden harmonic field operator with appropriate invertible positive form, the formal extension is the same Schur identity on its controlled form domain; no infinite-dimensional domain/retarded kernel theorem asserted here.

At prescribed inverse temperature beta_T>0, integrating classical chi with Lebesgue measure exactly gives

    int exp(-beta_T E(chi,c)) dchi
      =(2pi/beta_T)^(r/2) det(A)^(-1/2) exp(-beta_T E_eff(c)).

Conditional chi is Gaussian with mean A^-1 b(c), covariance beta_T^-1 A^-1. This is a finite statistical field model: even centered thermal fluctuations around the reaction mean mediate a path-dependent free energy. If A also depends on c, positive uniformly in the chosen domain, the free energy additionally contains (log det A(c))/(2 beta_T). Neither a Gibbs ensemble nor the physical temperature is derived from SUCC expansion. No identification of classical activation fluctuations with quantum measurement noise.

For N paths, take Q_a=|a><a|, H0=0 and A=k I (k>0). Then E_eff=-(1/(2k)) sum p_a² where p_a=|c_a|². Its minima have exactly one p_a=1 since sum p_a²<=1, equality iff all cross products vanish. All N coordinate minima are degenerate; no selection of an actual route or dynamical convergence follows merely from this static fact. Quantum coherent mixing and carrier damping must be considered. FM-03–05 give an exactly soluble two-branch case.

## FM-03. Two paths, exact symmetry breaking threshold

Use Pauli matrices in the ordered L,R basis; c normalized, m=<sigma_z>, x=<sigma_x>, y=<sigma_y>, x²+y²+m²=1 for pure c. Positive k,g, mixing J>=0; set A0=g²/k (scalar, distinct from matrix A above). Take

    H(chi)=-J sigma_x-g chi sigma_z,
    V(chi,c)= k chi²/2 -g chi m-J x+C.

Eliminate chi. For J>0, at fixed m energy is minimal at y=0,x=sqrt(1-m²)>=0. In terms of x in [0,1] minimize -A0/2 + A0 x²/2 -J x. Thus x*=min(J/A0,1) and

    m*=0 if J>=A0;
    m*= +/- sqrt(1-(J/A0)²) if 0<=J<A0.
    chi*=g m*/k.

J=0 minima are the two pure path poles directly, independent of global phase. J=A0 has one marginal quartic minimum; J>A0 one balanced minimum. The potential is invariant under path interchange (m->-m) together with chi->-chi. No particular branch is privileged. In the real angle chart c=(cos(theta/2),sin(theta/2)), m=cos theta,x=sin theta. For 0<=J<=A0 choose C=(A0+J²/A0)/2. Completing the square yields exact nonnegative potential

    V= k(chi-g cos(theta)/k)²/2
         + A0(sin(theta)-J/A0)²/2.

For J>=A0 choose C=J; completing gives V=k(chi-g cos(theta)/k)²/2 +(1-sin theta)[J-A0(1+sin theta)/2]>=0. On the full Bloch sphere the additional term A0 y²/2 is nonnegative in the first completion; minima as above. C is a chosen vacuum-energy calibration, not native arithmetic. Barrier at m=0 for J<A0 is C-J=(A0-J)²/(2A0)>0. Sub-barrier continuous trajectories cannot cross m=0.

In broken minima the smaller occupation p_side=(1-sqrt(1-(J/A0)²))/2=(J/A0)²/[2(1+sqrt(1-(J/A0)²))]. Hence p_side~J²/(4A0²); exact isolation occurs only at J=0. These probabilities describe a selected path state, not the actual BBP cylinder statistics and not independently a geometric rail. Mapping them to the power fractions of a matched star requires the specific coupling in DYNAMICS.md. A large coherent coupling can keep both paths available even though the underlying carrier feedback is nonzero.
