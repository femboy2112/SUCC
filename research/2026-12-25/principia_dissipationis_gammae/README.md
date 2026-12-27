# PRINCIPIA DISSIPATIONIS GAMMAE
## Signed residual dissipation, common-history port rigidity and the selected angular Gram

**Scope.** Canonical BBP carrier A=π/16, radix b=16, e(x)=exp(2πix). Fixed start s₀≥0, k,r≥1, angular harmonic h∈Z\{0}. The actual source is the four signed BBP poles (4,−2,−1,−1), exact upper references B_J and Gamma increments of VA/DG/DA, not random draws from source intervals. Build on GC #1057, exact commit ef86a16cd33af2ef38854164ae42fe9308bcd4ed, and its IA/DA/CA imports. Sister FO #1050 is a separate pinned theorem input (see SOURCE_BLOBS). No physical heat dissipation, physical clock or Einstein equation is inferred from these operators.

**Steelman.** An arithmetic observer can lose resolution of a chronological distinction while its full SUCC × FUCC ~ CUCC history retains it. The missing quantity is not the dissipated energy of a single complement, but the *signed residual coupling* of the two marked histories. We derive exact signed transport and a positive angular interpretation after returning to the native chronological triangle. The distinction between chronological and angular Hilbert spaces is essential.

## DGm-01. Signed cross-dissipation is a polarized Dirichlet form

On each *actual* IA mixed-address temporal cell of length n, let α=e(u_p), β=e(v_p), z=αβ=e(x) (independent of p at each common row); normalized inner product conjugate-linear in first slot. Set q=b^(−Q), c=q/(1−q)^2, C_s=G_s*G_s, r_s(l)=[1+4c sin²(πl/n)]^(−s) as in GC-05. The symmetric law w_j (folded modulo n) is the law of the difference of two Gamma ages **as a diagnostic**, not a physical factorization of the native common-history tensor. Put D_s=I−C_s and

    R_p=<conj α,D_s β>,  L_p=<conj α,C_s β>.
    L_p+R_p=mean z.

Then, exactly,

    R_p = Σ_l (1−r_s(l)) A_l B_(−l)
        = (1/(2n)) Σ_(t,j) w_j (α_(t+j)−α_t)(β_(t+j)−β_t).

Proof: Fourier diagonalization with opposite, not same, Fourier index; expand the product of differences, use symmetry and invariance of counting measure. The second expression retains both signs and both phases. Its absolute value is ≤ sqrt(D_s[α] D_s[β]), where D_s[f]=<f,D_s f>≥0. Neither its real nor imaginary part is inherently positive per cell; the latter is not noise or discardable carry. For nonwrapped t,j, β_(t+j)−β_t is computed from the full exact winding recurrence GC-04. Cyclic seam is only a finite representation. Replacing crossing comparisons by an arbitrary bounded continuation costs at most 4 b_s(n) in the polarized edge formula (each term magnitude ≤2 after the factor 1/2, comparing two costs ≤4); alternatively ≤2 b_s(n) in the row-correlation formula below on a fixed window. b_s(n)≤min(1,sqrt(2sc)/n). No periodic source assumption.

The generator is A_c=−log C_1, and

    R_p(s)=∫_0^s <A_c^(1/2) conj α,C_v A_c^(1/2) β> dv.

This is an exact finite-dimensional fundamental theorem of calculus, including s=0; cross-power may change sign. The separate real auto-energy has monotone completely monotone retention; no such monotonicity for the signed cross-response. In the temporal continuum normalization sc/n²→t, the multiplier is 1−exp(−4π²t l²), with fixed-mode Hamiltonian H_temp=−(1/2)∂². This has the same normalized Laplacian symbol family as the SUCC angular Hamiltonian but is not an identification of coordinates. The original angular H enters DGm-04.

## DGm-02. Exact port factorization and rank-one residual rigidity

Define the complex response mark

    d_(p,t)=1−conj(α_t)(C_s α)_t.

By symmetry of C_s,

    R_p = mean_t z_t d_(p,t).
    Re d_(p,t)≥0, |d_(p,t)|≤2,
    mean d_p=1−<α,C_s α>,
    ||d_p−1||_2²=<α,C_s² α>≤<α,C_s α>=a_p^s.

Proof: move C_s to α in the bilinear pairing, substitute β=z conj α; |C_s α|≤1 follows from the positive normalized kernel; C_s²≤C_s by its spectrum. The last inequality is not an independence claim. Let η_p be the actual normalized surviving prime weights within the common cell. In weighted product space over p,t,

    Σ_p η_p ||z d_p−z||² ≤ Σ_p η_p a_p^s,
    Σ_p η_p ||z d_p−z dbar||² ≤ Σ_p η_p a_p^s,
    Σ_(p,p') η_p η_p' ||z d_p−z d_p'||² ≤ 2 Σ_p η_p a_p^s,

where dbar=Ση_p d_p. The second and third identities/bounds are the weighted variance decomposition. Hence the residual ports become rank one in the prime coordinate in normalized Hilbert norm once primary retention vanishes, not independent samplers of absolute origin. This survives summing cells, with length weights and the actual surviving packet normalization. All complementary marks (other primes, dyadic, ternary, integer wraps) remain in z; changing a p split is not a new source selection.

On GC clock-normalized shape sc=(n/K)^2, retention ≤(1+K) a_(p,cell) by GC-06. IA-03, using its stated classical subgroup estimate and Q=O(H^η), η<1/2, gives weighted a_bar_H→0 on large mature shells. Choose K=K(H)→∞ slowly with K a_bar_H→0; if using upward integer shape retain the additional c/n² in the boundary envelope. Then local residual ports coalesce in weighted L² to the same z; averaged low response is bounded by sqrt((1+K)a_bar_H). This result proves that **prime-port agreement itself cannot certify vacuum**: perfect agreement can simply measure the same nonzero absolute harmonic. It also gives a direct error bound on port inconsistency before taking any limit. Short cells, empty packets and missing source rows are charged by IA and not silently normalized away.

## DGm-03. Native triangular Gram closure (one fixed lag suffices)

Let N be the original chronological horizon, j=0,...,N−1, and x_j=b^(s₀+j)A mod 1. Let m=b^k−1 and c₀=m(b^r−1). On the CA first-representative triangle at fixed depth d=J−s₀−i>0 with j=first_j(J), take j'=first_j(J+r), i'=i+r. Exclude plateau crossings (j'−j≠r), ends j'≥N, immature/depth-invalid rows and duplicated visits, and any other DA/IA exclusions explicitly. For retained rows

    q=m(b^(s₀+j)−b^(s₀+i)), q'=b^r q,
    x=h(q' B_(J+r)−q B_J), a=h(q'−q),
    e(a A)=e(h c₀ x_j) conj(e(h c₀ x_i)).

The last equality is exact, no probabilistic CRT transport. VA's critical upper reference is within O(1/J) in scaled phase uniformly on these rows: q,q' ≤ m b^(s₀+j+r), cut maturity and q_j δ_J=O(1), and VA-01's 1−ξ_J=O(1/J) at each endpoint. Thus |e(x)−e(aA)|≤min(2,7|x−aA|)=O_(h,r)(1/J), with per-row interval certificate from DA. Any finite prefix costs O(N) using unit bound. Total reference correction O_(h,r)(N log N) (at most O(J+log J) earlier i per cut). CA-06's staircase J=j−O(log j), increments 0 or 1, loses O(N log N) pairs with repeated visits, fixed-lag plateau crossing, or maturity/endpoint clipping. If high-depth cutoff grows o(N) charge O(N cutoff); IA's block/prime exclusions have o(N²) weight as specified in its shell estimates. For full horizon, tile the positive cuts into geometric shells/partial blocks, with finite early cuts paid in full. Uniform shell errors tending to zero imply total o(N²) by the usual split at a fixed large cut: finite early shells cost o(N²), later total error ≤ε times total triangle weight. Partial truncations require the same short-cell charge (at most Q times the short-length threshold per block), not discarding a terminal macroscopic partition.

Define R_N(h,r,k) as SUM, not average, of the signed per-block residuals: multiply each cell/prime R_p by cell length and normalized surviving prime weight, then sum across all retained blocks/depths. L_N similarly. Empty packets and other row exclusions count in E_N. Let ε_N=sum retained reference-to-selected unit-phasor error caps. Exact finite estimate:

    | (2/N²) Re R_N − |W_N(h c₀)|² |
      ≤ 1/N + (2/N²)(E_N + ε_N + |L_N|),

    W_N(a)=N^(-1) Σ_(j=0)^(N−1) e(a x_j).

Proof: on the full chronological triangle expand N² |W|²=N+2 Re Σ_(i<j)e(h c₀(x_j−x_i)). Replace retained pairs by reference phasors with cost ε_N, missing pairs with E_N. The weighted prime/cell sum of reference phasors equals R_N+L_N exactly because z is the same on every port. Apply triangle inequality only to the *correction*, not to R_N. Explicit bound |L_N|≤Σ_blocks L sqrt(weighted primary retention) from GC and Jensen. If using physical nonwrapped edge diagnostic also add its boundary envelope; the exact identity above uses cyclic algebra. For full source chronology E_N+ε_N=o(N²), and GC/IA imply L_N=o(N²) at slow growing K. Consequently

    (2/N²) Re R_N = |W_N(h c₀)|² + o(1).                (DGm-3)

**Important:** the global real signed dissipation is asymptotically nonnegative even though each local contribution is signed. No negative reservoir can remove the macroscopic energy without also removing actual coherent mean. In particular this strengthens CA-06/GC-06's sufficient van der Corput gate into an equivalent one-fixed-lag positive Gram criterion (the earlier VA-05 one-lag criterion is credited; new bridge is the signed port residual). There is no claim of cancellation merely from deriving positivity.

**Rigidity:** for one fixed k,r≥1 and start s₀ the following are equivalent:
1. π is base-16 normal.
2. Re R_N(h,r,k)/N²→0 for all fixed h≥1.
3. limsup Re R_N(h,r,k)/N²≤0 for all fixed h≥1.
It suffices to test h not divisible by b. Proof: DGm-3 identifies the limit with squared orbit Fourier coefficient. For a=b^j a₀, |W_N(a)−W_N(a₀)|≤2j/N by exact radix transport. Every weak subsequential limit μ of empirical x_j is T_b invariant (telescoping against continuous tests). If W_N(h c₀)→0 for all h, the integer multiplication map M_c₀ pushes μ to Haar by Weyl. For any interval I with length <1/c₀, M_c₀ injective there and μ(I)≤Haar(M_c₀ I)=c₀|I|; intervals generate Borel sets, giving μ absolutely continuous with bounded density. T_b invariance gives μ̂(h)=μ̂(b^j h); Riemann–Lebesgue implies μ̂(h)=0 for all h≠0. Thus μ=Haar, all subsequences agree. This uses no illicit inverse of integer multiplication. Conversely Haar gives vanishing W for fixed h c₀. Multiplication by b or the fixed rational scaling A=π/16 does not change normality.

## DGm-04. Original SUCC Hamiltonian and the primitive Green dissipation

The angular operator is H_ang=−(1/2)∂² on L²(T), modes e(hx), h≠0 eigenvalue 2π²h². For the pushforward ν_N=(M_c₀)_* μ_N, normalized inverse kinetic energy of signed empirical measure is

    E_N^ang = ||H_ang^(-1/2)(ν_N−Haar)||²
            = (1/π²) Σ_(h≥1) |W_N(h c₀)|²/h².

This is finite even for atomic ν_N because Σ h^-2<∞. The primitive Green operator after removing b-divisible modes uses Fourier multiplier (2π²h²)^−1 1_(b∤h). It is the radix Green kernel B₂(x)−b^−2 B₂(bx) of IA-01 (including the normalization); it does not erase those modes physically. The primitive energy is equivalent to the full limiting energy by radix invariance and dominated convergence. Define

    D_N^ang=(2/(π² N²)) Σ_(h≥1,b∤h) Re R_N(h,r,k)/h².

Since ||D_s||≤1, |R_N|≤N(N−1)/2 for all h, and |W_N|≤1, truncating either weighted expression after H costs ≤1/(π² H). For each finite H use DGm-3 with all h fixed and only afterward H→∞. Thus D_N^ang−E_N^primitive→0. In particular a single scalar limsup D_N^ang≤0 is equivalent to normality, and its liminf is nonnegative. No interchange of uniform convergence with growing h, no proof that D_N^ang→0. This is the precise angular inverse-kinetic observable induced by signed temporal dissipation, not an assignment of temperature.

## DGm-05. Gamma-weighted scattering of the authentic off-diagonal birth-age sector

A different but source-faithful positive result follows from sister FO-02/04/05 (pinned #1050). Use FO's native BBP tail T_n, age bank J_X=[a_X,a_X+M−1] (M growing sublogarithmically, e.g. floor((log_b X)^(2/3))), fixed nonzero polynomial P with degree at most the fixed FO bank order, and v_t(n)=e(b^t P(E)T_(n−t)), n∈[X,2X). FO proves max off-diagonal normalized Gram modulus ε_X→0, uniformly on this bank, with its precise derivative hypotheses. For any endpoint test w(n) (even depending on the observed carrier, but common across all ages), ||w||_2≤1, and nonnegative age kernel K_t of total mass ≤1,

    | X^(-1) Σ_n w(n) Σ_t K_t v_t(n) |
        ≤ sqrt(Σ_t K_t² + ε_X (Σ_t K_t)²).

Proof: apply Cauchy–Schwarz once in endpoint space, expand the Gram form with its diagonal retained. More generally the RMS endpoint norm of the age scattering response satisfies the same bound. Use the actual radix q=1/b, a shifted computational Gamma law K_(a_X+j)=k_s(j), j≥0, s=round((M−1)(1−q)/(2q)), retain j<M, account for j≥M with exact mass τ. Its mean is sq/(1−q)=(M−1)/2+O(1), variance sq/(1−q)²=O(M); Chebyshev gives τ=O(1/M). For fixed q, Parseval and the characteristic multiplier give

    Σ_(j≥0) k_s(j)^2 = (1/(2π))∫_(−π)^π(1+4c sin²(θ/2))^(−s)dθ
                      = O_q(s^(−1/2)).

Indeed sin(|θ|/2)≥|θ|/π and log(1+4c sin²)≥C_q θ² on this compact interval, then bound the Gaussian integral. Hence the normalized full age-weighted response, with all out-of-bank ages charged by τ, is O(M^(−1/4)+sqrt(ε_X)+τ). No uniform distribution over ages assumed, no independent history sampling. Kernel applies to the common endpoint age observable; not the temporal C_s diagnostic of DGm-01. This is unconditional cancellation for nonzero FO polynomial characters under FO's hypotheses.

FO-04 includes actual complementary anchor/innovation via F(z)=−h+(b−z)Q(z), and persistent packet changes cost ≤2δ_X uniformly per age. The same bound plus 2δ_X applies to that actual observable and bounded common packet test. FO-05's enlarged character F_k(z)=(k−h)+(b−z)Q(z) vanishes precisely when k=h and Q=0 (evaluate z=b). This resonant sector is e(h(G_n−P)); after including primary it's e(hG_n), independent of age. Every normalized age kernel leaves it exactly unchanged, including its tail. Thus chronological Gamma propagation scatters actual *transverse birth-age differences* while preserving the selected absolute diagonal. This yields new weighted cancellation in a nonresonant source sector, not an age average substituted for the actual fixed selected clock. FO's independent-age adversary remains a valid negative control; independent weights chosen as conj(v_t) violate the hypothesis.

## DGm-06. Common rational seed mutation and the missing rigidity

A stronger adversary than independently aligning each odd CRT port: replace only the common upper-reference origin by B'_J=B_J+δ, so raw V'_J=V_J+b^J δ. The same exact Gamma increments remain, including all four signed force lanes. On any fixed finite bank take a single rational δ≈−A with denominator coprime to all monitored packet primes and 2,3, e.g. D=1+M L for M=6 product of monitored primes, δ=round(−D A_mid)/D. Then x'_J=x_J+a_J δ, every monitored primary unchanged since the added rational has denominator prime to p; dyadic/ternary likewise. On persistent cells a_(J+Q)=b^Q a_J and hence the full signed rational kick x'_(J+Q)−b^Q x'_J is EXACTLY preserved. All new wraps are determined by the shifted rational phase; they are not falsely asserted identical to native wraps.

Choose D and the common source enclosure deep enough that max|a_J||A+δ|<ε. All selected mutant phases are within ε turns of 0, irrespective of p. Native upper-reference error stays unchanged. Therefore any finite-packet certificate depending only on local force, monitored projections, spectral flatness of primary and recurrence (not authenticated absolute origin) can be satisfied by a common mutation with coherent selected source. This is a finite bank countermodel, δ depends on bank, not an alternative global rational BBP seed and certainly not authentic. For infinite all-prime agreement the fixed rational perturbation need not survive; no uniform-global no-go claimed. Origin authentication (raw zero accrued seed plus exact tail correction) excludes δ≠0. The mutation tests whether an inequality truly uses global selection, not whether BBP has a different legitimate origin.

## DGm-07. Uniform moving-order Gamma dissipation of native sparse birth innovations

There is a second actual cancellation theorem, not merely a counterexample. CP-15 (#1056) defines the two authentic signed complementary anchor innovations I_n^P,I_n^Q from the actual arithmetic force, supported on sparse structural events; it proves the sparse-normalized cross correlation at every fixed lag (including 0) tends to zero, and the two diagonal nonzero fixed lags tend to zero. Explicitly use its Fourier polynomials F_N^W(t)=Σ_(n≤N) I_n^W e(nt) and measures

    dν_N^(WV)=(log N)/N F_N^W conj(F_N^V) dt.

CP-15 shows their total variations uniformly bounded, ν_N^(PQ) weakly→0, and along subsequences where ν_N^(WW)(T)→ℓ_W, ν_N^(WW) weakly→ℓ_W dt for W=P,Q. These statements concern actual sparse-event normalized innovations, not the full selected endpoint character. Use the whole-line Gamma difference kernel on these zero-padded finite traces (Parseval, no cyclic identification). Set r_(q,s)(t)=[1+4 c(q) sin²(πt)]^(−s), c(q)=q/(1−q)^2. Then

    sup_(0<q≤1/16, s≥0) |∫ (1−r_(q,s)) dν_N^(PQ)| →0.       (DGm-7)

In particular at the native q_N=16^(−Q_N) and arbitrarily large normalized order s_N this is genuine signed cross-innovation dissipation cancellation, including the nonvanishing sparse-event scale. No quantitative convergence rate asserted.

**Proof:** Suppose a rival sequence of q_N,s_N violates the supremum limit. Pass to a subsequence q_N→q_*∈[0,1/16] and λ_N=s_N c(q_N)→λ_*∈[0,∞] (compactified), and diagonal masses converge (bounded). If λ_* finite, log(1+4c sin²)/c extends continuously at c=0 with value 4sin². Thus r_(q_N,s_N) converges uniformly to a continuous function and the cross-measure weak limit gives zero, with bounded TV controlling the approximation. If λ_N→∞, log(1+4c sin²)≥2c sin² for the stated q, so r_N→0 uniformly outside any fixed open arc U of 0. For W=P,Q,

    ∫ r_N dν_N^(WW) ≤ ν_N^(WW)(closure U) +
                         sup_(t outside U) r_N(t) · ν_N^(WW)(T).

By positive weak convergence to ℓ_W dt, the limsup is ≤ℓ_W |closure U|; shrink U to zero. Cauchy–Schwarz with the density factorization gives |∫ r_N dν_N^(PQ)| ≤ sqrt(∫r_N dν_N^(PP) ∫r_N dν_N^(QQ))→0. The unfiltered cross mass tends to zero by CP-15, proving DGm-7 in the remaining case. Every subsequential rival contradicts one of these two cases. The same proof applies to retention ∫r_N dν_N^(PQ). For λ_N→∞ the individual dissipated masses instead approach their original (possibly positive) diagonal masses: cross dissipation can vanish even with large auto-dissipation. This strengthens the fixed-frequency weak convergence to a moving-order family by tight control of the narrowing zero-frequency window, not by assuming uniform weak convergence over arbitrary test functions.

**Relation to absolute-origin obstruction:** CP compares genuinely different sparse birth streams, whereas DGm-02 compares residual ports of the SAME selected product. Their spectral ranks need not agree. The former has vanishing cross-dissipation by actual prime-event separation; the latter becomes common rank one by primary spectral escape. ER-04 independently shows an actual persistent absolute bias must be matched by every protected prime's complement, compatible with DGm-02. ER's mesoscopic block-constant approximation condition is sufficient, not established for the absolute complement. GI/CG's geometric comparison does not identify these two classes of temporal/absolute observables. A transfer from CP-15 to DGm-03 therefore needs a new source-specific estimate on integrating the complete signed birth impulses into the absolute carrier while preserving the floor and winding. The primitive Green criterion is the target for this transfer; its proof does not follow just from the impulse cross-innovation theorem.

## Verdict and next lamp

**DISCLOSED:** polarized signed residual law; pointwise factor and weighted rank-one prime residual rigidity; finite triangular transfer plus conditional-asymptotic equivalence using previously proved IA/GC flatness and coverage; primitive original Hamiltonian Green criterion; Gamma-weighted actual nonresonant FO scattering; uniform moving-order CP sparse cross-innovation dissipation; finite common-source mutation counterexample. **OPEN:** the actual selected normalized residual does not follow from these identities or transverse scattering. Need quantitative upper bound on *absolute-origin* resonance, with all prime-birth constraints and actual zero-origin selection, distinguishing the common rational mutation. A finite explicit residual interval is not an asymptotic bound. No proof of π normality, RH, Collatz, or physical dissipation. The next lamp is a genuinely source-sensitive constraint on e(hG_n) and DGm-3, not more averaging the same port.

**Carry ledger:** exact signed Gamma lanes, raw vs upper-reference anchor, rational winding, reciprocal strobe residues inherited from GC, common tensor vs symmetric diagnostic, both signed cross quadratures, temporal seam envelope, finite source interval, excluded pairs and prime packets/short cells, no renormalization of missing chronological ages, signed complementary branch and protected CRT labels, absolute origin resonance. Unknown-unknown means admitted unresolved carry, not proof of its contents.

Replay: python research/2026-12-25/principia_dissipationis_gammae/probe.py [--full]. See CLAIMS.md, VALIDATION.md, SOURCE_BLOBS.txt.
