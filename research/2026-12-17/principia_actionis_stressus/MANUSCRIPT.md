# PRINCIPIA ACTIONIS STRESSUS
## Conductor-relative historical Green kernel, strict endpoint-conditioned Hodge compensation, and the winding debt

2026-12-17. Additive child of TR #940, `61b9c4d2c82a6024544958625f8934e4deeae578`.

**Verdict.** We prove a strict historical action–stress inequality on the native common-null history fiber **after retaining the full endpoint winding**; exact orthogonal action sewing across cuts; an exponentially localized reverse-convolution Green kernel; and a winding-aware mixed P/Q Hodge compensation law with the seam and sewing terms explicitly retained. We also prove that the TR-06 fixed infinite hostile source has subextensive mean-square raw action and conductor action o(N^3), yet macroscopic selected stress. Consequently the corresponding unconditioned action→stress implication is false. The literal endpoint-word stress, not a further bound on local derivative energy, remains OPEN. No claim of physical action, RH or normality proof.

## AS-01 — Frodo and Samwise: exact action, chronological winding and arithmetic stiffness (PROVED LOCAL)

Use the source passport, LC-01–04, HNR and TR. Put b=16, g_n=lcm(3,2n−1), H_n=lcm(g_1,...,g_n), H_0=1. Let r_P,r_Q be the literal rational BBP forces with zero seeds. Compare two zero-root histories by adding the SAME e_n=j_n/g_n, j_n∈Z, to both forces. These variations preserve the entire unwrapped P−Q null, both local denominator envelopes and both chronological common anchors; they need not preserve the actual force passport. (An exact common null difference implies equality of the additive variations at each clock, and the intersection of the two support lattices is g_n⁻¹Z.) Let δ_n be the common unwrapped state difference, not merely its circle representative. Thus

    δ_0=0, δ_n=bδ_(n−1)+e_n, δ_n∈H_n⁻¹Z,
    δ_n=Σ_(t=1)^n b^(n−t)e_t;  ṽ_n^W={v_n^W+δ_n}, W=P,Q.

The conductor-priced positive alteration action on clocks (a,c] is

    A_(a,c)=Σ_(a<t≤c) g_t² e_t²=Σ j_t².

This normalization prices one quantum of the genuine instantaneous common lattice, not a hypothetical physical energy. From TR-05, if a≥3,

    ΔA^P_(a,c)=Σ g_t²[(r_P(t)+e_t)²−r_P(t)²] ≥ A_(a,c)/10.

The proof uses 2g_t r_P(t)<9/10 for t≥4. At t=3 the signed least-squares minimizer is not the original force, an inherited control; the original positivity interval still selects it. Germs on the actual small-force interval admit no nonzero common variation at n≥2. No arbitrary claim of least action on all force histories is made.

For any centered circle lift f_n∈[−1/2,1/2) of δ_n retain the integer m_n=δ_n−f_n. The exact local action is

    A_(a,c)=Σ g_t² |f_t−b f_(t−1)+m_t−b m_(t−1)|².

Dropping the winding innovation m_t−b m_(t−1) is **not** an admissible substitution. For example a common 1/5 injection at its birth followed by unaltered evolution has zero subsequent alteration cost while the radix evolution wraps the signed circle lift (the omitted winding innovation is nonzero). Conversely any integer addition changes unwrapped action but is invisible to every subsequent circle phase. The two ledgers are not interchangeable.

## AS-02 — Gandalf: exact forward Green and orthogonal endpoint sewing (PROVED LOCAL, real Hilbert relaxation)

For a<c define l_t=g_t e_t on (a,c], u_t=b^(c−t)/g_t, D=δ_c−b^(c−a)δ_a, G_(a,c)=Σ u_t². Then D=⟨u,l⟩, and the exact Pythagorean identity is

    A_(a,c) = D²/G_(a,c) + ||l−(D/G_(a,c))u||².        (AS-HODGE)

The minimum over real l at fixed endpoints is attained by l=(D/G)u. Among the integer source choices this may be inaccessible; the residual cannot be waived. The forward kernel is the genuine propagator Gram, not an empirical stochastic covariance:

    K^+_(n,m)=Σ_(a<t≤min(n,m)) b^(n+m−2t)/g_t².

For a<d<c let κ=b^(c−d), G1=G_(a,d), G2=G_(d,c), G=κ²G1+G2; D1=δ_d−b^(d−a)δ_a, D2=δ_c−b^(c−d)δ_d, D=κD1+D2. Direct completion of the square gives

    D1²/G1+D2²/G2=D²/G + G/(G1G2) (D1−κG1 D/G)².

Thus the total action is exactly the global endpoint price plus this nonnegative **sewing action** plus the two internal squared residuals. Equality in the sewing term iff the intermediate endpoint is the real least-action one. The procedure iterates on any nested marked partition; no path-price is double counted. This is the action-level strict compensation law, upgrading the finite weighted least-action instrument in [AC](../../2026-12-12/principia_actionis/README.md). It does not say that a low action endpoint has low circle energy. The endpoint price D²/G can be tiny relative to an exponentially amplified D; the whole unwrapped endpoint remains marked.

## AS-03 — Sméagol: the backward causal kernel and winding word (PROVED LOCAL)

Fix a terminal clock N and retain δ_N, not merely its phase. The exact reverse decomposition is

    δ_n=b^(n−N)δ_N+z_n, z_n=−Σ_(n<t≤N) b^(n−t)e_t.          (AS-REVERSE)

The first term is the entire propagated boundary word. The second is a stable sliding convolution over later injections. Consequently the conductor-relative backward Gram kernel for z_n is

    K^−_(n,m)=Σ_(max(n,m)<t≤N) b^(n+m−2t)/g_t².

It is positive semidefinite and, with M=max(n,m),

    0≤K^−_(n,m)≤ b^(−|n−m|)/[(b²−1)(2M+1)²].

Indeed g_t≥2t−1≥2M+1 and the geometric tail sums to 1/(b²−1). If a and N are fixed with D=δ_N−b^(N−a)δ_a, let L be the backward matrix W_(n,t)=1_(t>n)b^(n−t)/g_t, and u the endpoint vector in AS-02. On tangent source changes preserving both endpoints the exact Gram is

    K^−_fixed = L(I−uu^*/G)L^* = K^− −(Lu)(Lu)^*/G.

This removes the rank-one endpoint direction in the correct action metric; 0≤K^−_fixed≤K^− in quadratic form order, no entrywise sign claim for the projected matrix. No statistical independence assumption.

On B≤n<N=2B, convolution with the positive kernel b^(−j), j≥1, has ℓ² norm at most 1/(b−1), by the triangle inequality for shifts. With g_t≥2B+1 on B<t≤N,

    Σ_(B≤n<N) |z_n|² ≤ A_(B,N)/[(b−1)²(2B+1)²].          (AS-TAIL)

This uniform finite estimate requires no bound on δ_N. The same argument with weights g_n, using g_n/g_t≤3 for t>n, gives Σ g_n² |z_n|²≤9 A/(b−1)² on any interval. This is strict bulk coercivity on the compensated path, including exact finite seam handling below, not on the free endpoint mode.

**Winding capacity.** If δ_N=M+θ with M∈Z, θ∈[0,1), then {b^(n−N)δ_N} is determined on B≤n<N by M mod b^(N−B) and θ. For fixed θ the b^(N−B) possible residues give distinct phase reports already at n=B. A snapshot retaining only θ erases an aperture of exactly (N−B)log b nats on this unrestricted endpoint-word bank. This is a capacity, not a lower bound on the entropy of the unique selected history. Full HNR null chronology and force passport reconstruct the actual word; the terminal fractional cofactor alone does not. The integer word is different from the noninteger accumulated conductor H_N; see [source passport](../../../docs/principia/SOURCE_PASSPORT.md), the same-sign binary seam and retained integer winding.

## AS-04 — native strict Hodge compensation with all winding terms (PROVED LOCAL)

Fix N=2B, m_B real common prime births p in [2B−1,4B−3], t_p=(p+1)/2, B≥3, m_B>0. For either rail W separately define the **stitched reference**

    w_n^W={v_n^W+b^(n−N)δ_N},   f_n=centred(z_n),
    ṽ_n^W={w_n^W+f_n},   |f_n|≤|z_n|.

Here e_n is the actual difference of the two compared histories, including all winding choices. f_n has range <1; no seam-free lift assumption. On the suffix t≤n<N let L=N−t, J(X)=L⁻²Σ_(i,j) G_0(X_j−X_i), G_0(x)=B₂({x}), and E_t(X)=(L/B)²J(X), the precise TR inverse-Hamiltonian suffix energy. Set ρ_i^W=X_i−mean(X)+1/2−midrank_i/L for X=w^W. Reuse the exact IT-01–03 identities, derived also by expanding the Bernoulli polynomial. Put u_ij={w_j^W−w_i^W}, d_ij=f_j−f_i. Define the nonnegative seam work ℓ(u,d)=|d| if u=0 and 2max(0,−u−d,u+d−1) otherwise. Then exactly

    E_t(ṽ^W)−E_t(w^W)=(L/B)²[4 Cov(f,ρ^W)+2 Var(f)−𝓛_t^W],
    𝓛_t^W=2 L⁻² Σ_(i<j) ℓ(u_ij,d_ij).

No sorted rank correspondence has been assumed: labels are retained. The associated signed seam current is

    ω_ij=floor(u_ij+d_ij)−(1_{{u_ij+d_ij}=0}−1_{u_ij=0})/2,
    ρ̃_j−ρ_j=f_j−mean(f)−L⁻¹ Σ_i ω_ij.

This is IT-03, with half-windings for contacts and opposite sign under label reversal. The integer chronological winding in AS-01 is a distinct coordinate from this pairwise winding current. Both are paid.

IT-01 gives J(w)=2Var(ρ)+Σ_g c_g³/(6L³), where c_g are tie multiplicities, hence Var(ρ)≤[J(w)−1/(6L²)]/2. With Cauchy–Schwarz, the exact work identity thus proves the **one-sided strict compensation inequality**

    E_t(ṽ^W)−1/(6B²)+(L/B)²𝓛_t^W
      ≤ [sqrt(E_t(w^W)−1/(6B²)) + sqrt(2)(L/B) std(f)]².

The reverse inequality for the difference of the two square roots follows by swapping histories and applying the same argument (each has its own seam). Define the aggregate cut energy with the sharp finite-grid floor removed,

    X_B(X)=sqrt( (1/m_B) Σ_p [E_(t_p)(X)−1/(6B²)] ),
    L_B^W=(1/m_B)Σ_p ((N−t_p)/B)²𝓛_(t_p)^W.

Minkowski across the cuts, plus (L/B)std(f)≤(sqrt(L)/B)||z||₂≤||z||₂/sqrt(B), now gives the **historical action–stress theorem**

    sqrt(X_B(ṽ^W)²+L_B^W) ≤ X_B(w^W) + C_B sqrt(A_(B,N)),  (AS-STRESS)
    |X_B(ṽ^W)−X_B(w^W)| ≤ C_B sqrt(A_(B,N)),
    C_B= sqrt(2)/[(b−1)(2B+1)sqrt(B)].

In particular if the altered rank/Green stress amplitude exceeds that of its full endpoint-stitched reference by η>0, then

    A_(B,N)≥ (b−1)²(2B+1)² B η²/2,
    ΔA^P_(B,N)≥ (b−1)²(2B+1)² B η²/20.                 (AS-STRICT)

The latter uses TR-05, B≥3. This is a strict Ω(B³) source-action cost for a macroscopic **endpoint-compensated** stress change. If δ_N=0 exactly, the stitched reference is the original history. Congruence δ_N=0 mod 1 is not that condition. No lower bound for X_B(ṽ) itself is obtained from action alone. Both a growing endpoint word and winding currents may carry phase information across the aperture. The theorem holds even on hostile charts with ties and arbitrary signed injections. Relate X_B² to the selected TR stress only through the uniform reference R_B=O(B⁻¹/²) and the sharp floor; no sign transfer is made from an ensemble norm.

## AS-05 — CUCC: mixed-rail sewing preserves the null, not the whole energy (PROVED LOCAL)

For each suffix t let F_t^W=B⁻¹ Σ_(n≥t) Ψ(X_n^W), E_t^W=||F_t^W||² and M_t=Re⟨F_t^P,F_t^Q⟩, for each of the original, stitched, or altered pair of charts. Keep the exact sewing norm D_t=||F_t^P−F_t^Q||². Then

    2M_t = E_t^P+E_t^Q−D_t.

The authentic P/Q difference has circle size O(B⁻¹) (HNR-01/WBT-03c), including O(H_B⁻¹) cofactors; a common translation at each clock retains this pointwise difference exactly. Since ||Ψ(x)−Ψ(y)||²=2d(1−d) for circle distance d, Jensen gives D_t=O(B⁻¹), uniformly in the entire common shift history and suffix. In particular the difference of D_t between the stitched and altered pair is O(B⁻¹) even when the common word is highly biased. This improves the mixed-versus-symmetric average energy comparison: the mixed sewing defect is quadratic, not an unpriced linear difference.

Define over the same prime cuts

    Y(X)²=Avg_p[(E_t^P+E_t^Q)/2−1/(6B²)],
    D(X)=Avg_p D_t,  L=(L_B^P+L_B^Q)/2,  M(X)=Avg_p M_t.

The exact identity Y²=M+D/2−1/(6B²) holds for both paired clouds. Applying the AS-04 inequality across both cut and rail labels gives

    sqrt(Y(ṽ)²+L) ≤ Y(w)+C_B sqrt(A_(B,N)),
    |Y(ṽ)−Y(w)|≤C_B sqrt(A_(B,N)).                     (AS-CUCC)

Equivalently the squared LHS is M(ṽ)+D(ṽ)/2−1/(6B²)+L. This is the requested mixed Hodge compensation with the winding word, nonnegative seam work and null sewing mismatch separately identified. Its terms are exact in the stated source-relative model, not a physical stress tensor or a Weil form. The uniform mixed TR comparison changes M by only a vanishing transverse reference (Cauchy–Schwarz with TR-GREEN on both charts). The strict cost applies to the compensated common mode; it cannot eliminate the endpoint mode by identifying the two rails.

## AS-06 — source stiffness, finite action class and winding entropy (PROVED LOCAL)

The literal force has Σ_(n≥1) g_n² r_P(n)²<∞: after its finite first clock, r_P(n)=O(n⁻²) and g_n≤3(2n−1)=O(n). For envelope-compatible common alterations, finite relative action Σ j_n²<∞ iff there are finitely many edits (j_n integers). Finite absolute action of the altered P force is equivalent by the ℓ² triangle inequality. If the original small-force hypothesis is separately required, no later edits are possible at all.

A finite-edit history changes the completed initial angle α=π/16 by the rational q=Σ b^(−n)e_n; its raw/cofactor phase tail still tends to zero. Rational translation preserves base-b normality in both directions. Here is a short justification: the shifts {b^n q} are eventually periodic, period d. For a normal α, every residue class of clocks mod d is equidistributed: take simultaneous subsequential weak limits of the d class empirical laws, whose equally weighted sum is Haar. Each law is invariant under multiplication by b^d, by endpoints, and absolutely continuous since it is dominated by d times Haar. Its Fourier coefficients satisfy μhat(h)=μhat(b^(dk)h)→0 for h≠0 by Riemann–Lebesgue. All class limits are Haar. Translating each by its fixed rational phase and recombining proves the claim; apply it also to −q. Thus all finite-action histories share the same normality verdict as the original. This is not a proof of either verdict.

A finite action budget bounds the number of distinct available histories: for pure integer cost A≤K over N clocks, the count is at most

    inf_(λ>0) exp(λK) (Σ_(j∈Z) exp(−λj²))^N.

Proof by summing the exponential weights; the endpoint word is a function of the complete history, so its count cannot exceed this. In particular K=o(N) prices log count=o(N) (K=0 is singleton; otherwise choose λ=log(N/K) eventually and use Gaussian sum 1+O(exp(−λ))). It cannot cover all radix words of length cN for fixed c>0; this resource bound concerns a uniform full-word bank, not the probability or complexity of the one actual word. The Gibbs action is a counting device, not a physical measure or a proof that the actual orbit is typical.

## AS-06b — exact discrete least action on a prime-birth coset (PROVED LOCAL)

Fix B and a bank of distinct actual common prime births p≥5 at t_p=(p+1)/2≤B, with all other edits frozen. Put M=∏p. Permit e_(t_p)=a_p/p, a_p∈Z. The target common phase correction j/M at B fixes exactly one residue per birth:

    a_p ≡ j [b^(B−t_p)(M/p)]^(-1) (mod p).

CRT and b a unit modulo p give a bijection from the product of the residue banks to the M possible phase corrections. Let a_p^*(j) be the unique centered integer residue, |a_p^*|≤(p−1)/2. Since g_(t_p)=3p, the exact minimum conductor action in that endpoint *phase* coset is

    A_min(j)=9 Σ_p (a_p^*(j))².

This minimizes over all integer lifts at those births, not over all other common injection histories. Any lift a_p^*+p h_p, h_p∈Z, leaves the endpoint phase unchanged but changes the unwrapped integer endpoint by Σ b^(B−t_p)h_p. It incurs strictly additional action

    A−A_min=9Σ_p[p²h_p²+2p a_p^*h_p]≥9Σ_p p|h_p|.

The inequality uses 2|a_p^*|≤p−1 and |h|≥1 for nonzero h. The endpoint-phase minimum is orthogonal only in the residue-bank sense, whereas AS-02 is a real Hilbert relaxation with *full* endpoints. Minimization in the phase coset does not preserve the winding; the latter price is additional. For the full uniform phase bank, the exact average minimum price is (3/4)Σ_p(p²−1), because each centered residue occurs equally and its second moment is (p²−1)/12. For all new primes through 2B−1 from a fixed previous horizon, the PNT and summation by parts give ~2B³/log B. This supplies a true arithmetic energy/volume calibration of the TR-06 construction. It says nothing about the cost of the native selected word as though it were drawn from that uniform bank.

## AS-07 — Gollum: subextensive-action phase-lock mutant (PROVED LOCAL; shortcut REFUTED)

Replay TR-06's **single fixed infinite** mutation with common edits only at fresh prime births t=(p+1)/2, p≥5, e_t=a_p/p, balanced |a_p|≤(p−1)/2. It retains any chosen finite authentic prefix, exact null and envelopes. Here g_t=3p and j_t=3a_p. For every N, irrespective of the chosen residues,

    A_(0,N) ≤ (9/4) Σ_(p≤2N−1) p² = O(N³/log N) = o(N³),
    Σ_(n≤N) |e_n|² ≤ (1/4)π_count(2N−1) = O(N/log N)=o(N).

The PNT suffices; the first bound also prices absolute P action at O(1+A) by triangle inequality. Every stage in TR-06 has no edits after B up to N=2B, hence A_(B,N)=0 and z_n=0 on the entire tested shell. Exactly ṽ_n^W=w_n^W there. The macroscopic bias is in the boundary word, not in the local action remainder. The recurrence never forgot earlier edits. Thus an implication from even **vanishing normalized cumulative action** A_(0,N)/N³ or vanishing raw average edit energy to unconditioned Green or rank decay is false on this genuine local-envelope comparison class. The TR-06 limsup first-harmonic bias ≥4/log 16−1 persists, and TR-04's lower bound implies macroscopic selected stress on its witnessing shells. The finite positive Gaussian cost of each nonzero edit is not a proof of the desired statistical bound. The mutant's literal force passport fails and its relative total action is infinite; neither this result nor the earlier TR-06 counterexample refutes the convergence claim on the authentic source. This is the decisive winding control of AS-STRESS.

## AS-08 — the literal source boundary equation and the unpaid strict arrow (PROVED identity / OPEN estimate)

For the original P cofactor, retain its unwrapped lift C_n=V_n−a_n where V_n is LC-04's zero-root null-derived force chronology. It obeys C_n=bC_(n−1)+q_n, q_n=γ_n+b a_(n−1)−a_n, v_n={C_n}; for n≥2 q_n=O(n⁻²) since the anchor error is exponentially small in the native conductor. The actual source tail cost on (B,2B] is Σ g_n² q_n²=O(B⁻¹). Apply AS-03 directly to C_n with the zero cloud as formal reference (this is an absolute history identity, not an alternative common-null P/Q source). It gives the exact boundary-word cloud

    W_n={b^(n−2B)C_(2B)},   v_n={W_n−Σ_(n<t≤2B) b^(n−t)q_t},
    |X_B(v)−X_B(W)|=O(B⁻²).

This rate follows from the single-rail AS-04 analytic inequality, which holds for any phase cloud and real shifts, with A=O(B⁻¹). C_(2B) contains the chronological integer winding; reducing it to k_(2B)/H_(2B) would change the word. TR-GREEN plus TR-04 yields the explicit equivalent gate

    TARGET AS: X_B(W)→0 for every integer B→∞.

**Integer winding screen.** Let A_N=H_N C_N=⌊H_N V_N⌋∈Z, k_N=[A_N]_(H_N), m_N=(A_N−k_N)/H_N=⌊C_N⌋. For N=2B and r=N−n∈[1,B], the exact boundary word is

    W_(N−r)= ( [m_N]_(b^r) + k_N/H_N )/b^r.

Only m_N mod b^B and the fractional cofactor are needed. Since H_N is odd, the selected winding can be recovered from a joint terminal binary and odd report:

    m_N mod b^B = [(A_N mod b^B − k_N) H_N^(-1)]_(b^B).

In fact the pair (A_N mod b^B,k_N) and (m_N mod b^B,k_N) are mutually invertible over the full residue space Z/(b^B H_N)Z. This explicitly marks the binary channel that cannot be reconstructed from the terminal odd cofactor alone without full history/source access. The endpoint observation is not a free independent draw. The earlier binary passport remains load-bearing.

Even k_N/H_N can be dropped *after* recovering m_N: put W^0_(N−r)=[m_N]_(b^r)/b^r. The circle difference is ≤b^(−r), so the Hilbert feature metric of AS-05 gives ||Ψ(W)−Ψ(W^0)||≤sqrt(2)b^(−r/2) pointwise. For every suffix the difference of the normalized feature sums is O(1/B) by geometric summation; averaging across cuts preserves that bound. Removing the common sharp floor changes the square-root energy by at most 1/(sqrt(6)B). Therefore |X_B(W)−X_B(W^0)|=O(B⁻¹). The owed selected stress is entirely in the native integer endpoint word, up to a proved vanishing error. This is a new exact screen formula and quantitative transport, not a digit distribution theorem.

This is an authenticated endpoint-word criterion for π base-16 normality, not an improvement merely by rewriting BBP digits. The genuinely new coercivity theorem tells us that the local historical action cannot pay this term for us: its contribution to the stress amplitude already vanishes. The remainder is the selected boundary winding field, and full null chronology is required to construct it. Strict global Hodge dissipation would need a literal numerator-/carry-sensitive estimate proving cancellation in this word (or equivalently in TR-RANK); an upper bound on deformation action, rank-neutral compensation, or energy/entropy on altered histories alone does not close it. No SUCC-native RH or π normality proof. The original source formula, not zero locations or a fitted distribution, defines every authenticated operand.

See [validation](VALIDATION.md) and [archive recovery](ARCHIVE_UPGRADE.md). The finite receipts verify the real-action algebra, endpoint lift and winding, compensated Green/rank work including seams, mixed sewing and hostile extension. They do not certify the asymptotic target.
