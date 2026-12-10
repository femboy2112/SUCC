# TS-04–06. Source authentication and robust passage

## TS-04. A source-local phase transducer and a pinned history verifier (PROVED PAPER)

Fix horizon N=2B, L=N+1, finite G_N from HISTORY_APERTURE. No future digit, Weyl mean, or conjecture truth value is a gate input. On the work space T tensor ell^2(G_N), define

    U_n|x>=|x+delta_n>, delta_n=g(n)/b^n,
    M_n|a,x>=e(a h b^n x)|a,x>, a in {0,1},
    V_n=M_n (I_T tensor U_n) M_(n-1)^*.

All gates are defined by the native local increment and the actual input coordinate; b^n x is a well-defined circle argument because b^n is an integer. They are unitaries on the full common ambient, and on the correct history the displacement delta_n is in G_n. The controlled phase update is e(a h [b^n(x+delta_n)-b^(n-1)x]); no precomputed selected terminal phase. Along the literal zero seed,

    V_n ... V_1 |+,0> = |v_n,alpha_n>.

This follows by telescoping M factors and the exact translation recurrence, inheriting the native ambient representation NU-02. The qubit response is dynamical while the arithmetic gate specification stays fixed; the gate can be reversed on the larger quantum work space. The history superposition itself is an explicitly imposed coherent preparation, not derived from a physical SUCC field action. Arithmetic-register gates can act on many bits, so clock locality is not a claim of bounded physical locality or computational speedup.

On the clock 0,...,N define the positive Hamiltonian (quadratic form)
    <f,H_prop f>=sum_(n=1)^N ||f_n-V_n f_(n-1)||^2,
    H_init=|0><0|_clock tensor (I-|+,0><+,0|).
Here f_n is the work-space component at clock n. The unique zero-energy history of H=H_prop+H_init is
    |Xi>=L^-1/2 sum_(n=0)^N |n> tensor V_n...V_1|+,0>.
The common gauge W=direct sum of products V_n...V_1 conjugates H to the ordinary path difference Laplacian on the clock plus the pinned input penalty. This is a Feynman–Kitaev type construction, with explicit arithmetic gates; the general history-state method is classical prior art in quantum computation. See Aharonov et al., Adiabatic Quantum Computation Is Equivalent to Standard Quantum Computation, SIAM Review 50 (2008), doi:10.1137/080734479.

For this UNNORMALIZED edge-sum convention the spectral gap is at least L^-2, independent of |G_N|. Proof in the gauge: decompose the work space along the desired input vector and its orthogonal complement. Along the former, the orthogonal-to-ground clock sequence has zero mean. For any mean-zero vector sequence g_i, sum ||g_i||^2=(1/(2L)) sum_(i,j)||g_i-g_j||^2 <= L^2 sum ||g_(i+1)-g_i||^2 by telescoping and Cauchy–Schwarz. In the orthogonal work sector, use ||g_i||^2<= (i+1)(||g_0||^2+sum_(r<=i)||g_r-g_(r-1)||^2), and sum to get <=L^2 times the pinned quadratic form. This proves the uniform gap. If testing the average of all terms instead of their sum, the normalization factor must be paid.

Add the diagonal native admission penalty
    H_adm=sum_(n=0)^N |n><n| tensor I_T tensor (I-P_(G_n)).
It annihilates the intended history, and cannot reduce the gap. Define H_src=H+H_adm. For any alternate seed s in G_N, take the uniform coherent history of positions alpha_n+s, with the calibrated qubit phase e(h b^n(alpha_n+s)). It has zero propagation energy, but if s!=0 its input energy is 1/L. Its admission energy is EXACTLY tau(s)/L, where tau is the first j with s in G_j (VI-03). Native admission is independent of h. This quantifies the pre-onset rejection of the old-charge screen-preserving aliases in APX-04 and separates origin from propagation. Starting the check after onset can make a wrong seed indistinguishable to this admission test. Nonuniform wrong-seed histories could avoid early penalties by localizing late, but then propagation plus the pinned input gap still applies; do not use the uniform-state energy formula for an arbitrary candidate state.

Hostile controls: arbitrary maximally entangled clock/qubit states may have ideal purity score without the authentic gates or seed. A completely chronologically dephased mixture of the correct work states has every correct local position and qubit marginal conditioned on n, but is separable and has propagation energy 2(N/L). A screen-only lock can share the terminal reduced denominator, primary charges and binary residue yet violates the early admission test. The origin is independently fixed, not selected to produce a passing echo. The verifier checks coherence of consecutive steps, not merely classical consistency of records.

## TS-05. Robust passage and its exact remaining proof obligation (PROVED PAPER)

Let rho be any fixed candidate density matrix on the full specified clock/work space, with energy Tr(H_src rho)<=epsilon. The gap implies fidelity weight <Xi|rho|Xi>>=1-L^2 epsilon, hence trace distance D(rho,Xi)<=L sqrt(epsilon), using the standard pure-state trace-distance/fidelity inequality. Use min(1,...) if needed. Define p0=B/L (>=1/3). Condition both states on the same local shell-clock projector. If D<p0, the candidate has nonzero shell probability p. The trace norm between normalized shell states is <=3D/p0: the unnormalized difference is <=2D and the probability difference <=D, and write A/p-B/p0=(A-B)/p0+A(1/p-1/p0). This explicitly pays conditioning.

For any two normalized shell states sigma,tau, define J_j by the coset instrument of TS-03. It is Lipschitz with
    |J_j(sigma)-J_j(tau)|<=18 ||sigma-tau||_1.
Indeed |J|<=2 and |J(sigma_r)-J(tau_r)|<=8||sigma_r-tau_r||_1 by the identity for differences of purities, triangle inequality and trace norm contraction under partial trace. For unnormalized sector blocks p sigma_r and q tau_r, the norm difference bounds |p-q| and also min(p,q)||sigma_r-tau_r||_1/2. Combining gives 18 times the block norm; sum and use the trace norm contraction of the local sector instrument. Zero-weight sectors cause no problem.

The passage contract uses two independent criteria:
    (a) Tr(H_src rho)<=epsilon;
    (b) J_j(rho conditioned on shell)>=1-eta, 0<=eta<1.
Here (a) is a trusted full-history preparation/authentication check; (b) is the limited-aperture observer's local-flagged witness. Do NOT assume the early observer can perform the full-history check or transfer information from its global verifier for free. An actual implementation needs the source gates and certified independent identical copies, calibrated measurements and the paid shell/sector filtering. A separable candidate cannot satisfy (b), regardless of (a). Merely a maximally mixed talisman marginal is not a pass.

Set Delta=54 L sqrt(epsilon)/p0. If L sqrt(epsilon)<p0 and the contract passes, the ideal chronological score is >=1-eta-Delta. TS-VAR and TS-PASS then give
    |W_B(h; raw)|^2 <= eta+Delta,
    ell/B >= 1-eta-Delta-4a_j/B.
This supplies an explicit soundness statement tying the candidate's entanglement to the original arithmetic source, with no answer-dependent rephasing. At full j=2B, the exact zero-energy state always exists, and its score is exactly 1-|W_B(h;raw)|^2. At early j<=B the ideal score is <=2a_j/B and no high score is possible with sufficiently tight authentication.

If for every fixed nonzero h on all dyadic shells there exist passing states with eta->0 and L sqrt(epsilon)->0, then the selected Weyl means tend to zero and pi is normal in base 16 (the inherited multiplication-by-15 invariant-law argument and tail transport apply). Conversely if pi is normal, the exact ground histories pass at the full aperture with eta=|W_B(h;raw)|^2->0. This is a rigorous NECESSARY/SUFFICIENT VERIFIER REFORMULATION, with robust soundness and explicit causal obstruction; the desired asymptotic existence of passing states (or score convergence of Xi) remains OPEN. Choosing the true history as ground state does not force its qubit to be maximally entangled. No promise that the witness or energy can be estimated efficiently or by a single shot. Quantum entanglement cannot transmit an unknown proposition without a permitted interaction/communication channel; no physical tunneling proof or violation of causality.

## TS-06. A tail-continuity authentication test (inherited input, new scoped application)

The original November BC-0/1/2/4, pinned in HISTORY_APERTURE, establishes the unique backward continuation G(x)=sum_(r>=0)b^r g(x-r) on Z_2, G(0)=0 via a root-of-unity 2-adic logarithm identity, and its isometry. Thus G(n)=R_n. These are EXISTING source theorems, not a new origin discovery. The October primal recursion and December binary-parameter classification likewise already establish binary continuity as a selection constraint. We use them in a specific wrong-seed echo falsifier.

For any fixed nonzero s in Q_2, the sequence R_n(s)=R_n+b^n s on any tail n>=M0 cannot extend continuously to Z_2. Choose a fixed n0>=M0 and n=n0+2^k. Then n tends 2-adically to n0, G(n) tends to G(n0), but b^n s tends to zero. The wrong-seed value at n0 differs by b^n0 s !=0. For k>4n0+v_2(s), isometry also gives the exact finite defect
    v_2(R_(n0+2^k)(s)-R_n0(s))=4n0+v_2(s)<k.
For v_2(s)>=0, this is a direct congruence violation mod 2^k. More generally, equality cases require separate care and the displayed strict regime suffices. It detects a fixed seed even if the observer cannot see clock zero, provided the full unscaled rational register and the distant time/precision are available. Shell-dependent aliases may postpone the detection; this is not a bounded-cost proof from a coarse screen. Exact low-register permutations and origin authentication remain seed/phase constraints, not a selected real Weyl estimate.

## Next discriminating proof

The required new theorem is a source-specific upper bound on the BETWEEN-sector coherent phase mean in TS-VAR and on the residual signed interaction (HO-BIRTHFREE/TR-07/VI-07). At full aperture the challenge is exactly |W_B|=o(1), not hidden by the verifier. Use zero-boundary authentication to keep all arithmetic histories honest and test a further source-selected mixing or approximate-decoupling mechanism against same-forcing locks. Do not add a gate which directly evaluates the desired limiting truth, force a measurement result by postselection, or count proof of local consistency as asymptotic completeness. 
