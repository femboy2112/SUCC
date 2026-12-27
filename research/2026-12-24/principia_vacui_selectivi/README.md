# PRINCIPIA VACUI SELECTIVI
## Shadow calculus: the modular integration constant and signed Gamma branch transport

**Parent:** PRINCIPIA VACUI ARITHMETICI (VA), draft #1026, pinned head `25d068b4cda4249c4ced42927a02ed75d01e505a`.
**Scope:** canonical BBP poles 4,-2,-1,-1, b=16, A=pi/16 as in Duck/IR, critical upper-reference row of SC/VA. This is arithmetic, not a derived physical vacuum, EHHS equation or quantum model. Full normality remains OPEN.

**Load-bearing question.** Is the branch variance excess really the integration constant of the mixed phase debt? Yes, with cyclic sewing and normalization. Can that relation be extended to the actual odd-clock correction without replacing a selected source by uniform siblings? Yes: the mixed term has an exact forward integral into branch/carry lags; both the binary lift and the odd drift on the diagonal are driven by the *same* signed Gamma force. The limit of the resulting signed correlations is not established.

## VS-01 — Modular primitive rigidity

Write B2(x)=x²-x+1/6 on [0,1], extended periodically, and K(x)=B2({x})-b^-2 B2({bx}). For x=(a+t)/b modulo 1, 0<=a<b, 0<=t<1, let c_a=a-(b-1)/2 and sigma²=(b²-1)/12. In particular sigma²=255/12=(2^8-1)/(2²3).

On the open branch, differentiating the actual Aphex kernel gives

    ∂_t (b² K((a+t)/b)) = 2 c_a.

A primitive of this slope, centered in t, has the form c_a(2t-1)+C_a. It is not legitimate to choose a fresh integration constant for every branch. Continuity at a+1 (including the cyclic seam) requires

    C_(a+1)-C_a = c_a+c_(a+1).

For a<b-1 the right side equals c_(a+1)²-c_a²; at the cyclic seam both sides vanish. Thus C_a=c_a²+C, where ONE constant is left. The zero circle mean of K implies sum_a C_a=0, hence C=-sigma². Conversely these constants construct exactly the continuous zero-mean primitive on the circle of the stated branch derivative. This proves uniqueness with no distributional assumption on the observer. The exact result is

    b² K(x) = c_a²-sigma² + c_a(2t-1).

The branch variance excess is literally the modular integration constant of the centered mixed phase term. It is not generally the variance of a probability distribution: it is a centered *second-moment excess* before any averaging. Distributionally on the unit circle,

    K' = 2c_a/b on each open cell,
    K'' = (2/b) sum_(a=0)^(b-1) δ_(a/b) - 2δ_0.

The boundary charges sum to zero; dropping the seam would corrupt the derivative. This is the native sense of “shadow calculus,” not a new general integration theory.

A second exact integration by parts makes the withheld information explicit. Put F(a)=sum_(v=0)^(a-1) C_v, F(0)=F(b)=0. For any finite signed measure mu on the circle, use its half-open branch charts mu_a in t, masses p_a, CDF H_a(t)=mu_a([0,t]). Then

    sum_a p_a C_a = -sum_a F(a)(p_a-p_(a-1)),
    sum_a ∫ c_a(2t-1) dmu_a = sum_a c_a (p_a-2∫_0^1 H_a(t)dt).

The first follows by cyclic reindexing, the second by Fubini (also for finite signed measures by Jordan decomposition). Atoms at t=0 are retained. This is an exact cyclic occupancy divergence plus a continuous phase divergence; neither is forced to vanish by topology. Uniform virtual siblings annihilate both for fixed t, but that is not the actual chronological measure. Zero accrued CUCC is distinct from a path with every x=0, which has K(0)>0.

## VS-02 — Native 2-adic digit obstruction and CRT sewing

Let r_j=(120j²-89j+16)/[(2j-1)(4j-1)(8j-7)(8j-3)] for j>=1, A_J=sum_(j=1)^J b^-j r_j, delta_J=b^-J r_(J+1)/(b-1), B_J=A_J+delta_J. In VA notation V_J=b^J B_J. Define g_J=(r_(J+1)-r_(J+2))/(b-1), exactly b times the native Gamma mass divided by b-1. The four signed contributions are

    g_J = sum_(a,w in {(1,4),(4,-2),(5,-1),(6,-1)})
          w/(b-1) [1/(8J+a)-1/(8(J+1)+a)].

Each denominator is odd for the combined rational r_j (some individual pole denominators are even; do NOT reduce them separately in Z2). VA proved V_(J+1)=b V_J-g_J, both V and g are 2-adic units, with real g_J=O(J^-3).

New exact congruence: g_J=13 (mod16) if J even, 1 (mod16) if J odd. To verify symbolically let n(z)=120z²-89z+16 and D(z)=(2z-1)(4z-1)(8z-7)(8z-3). Clearing odd denominators gives g_J=P(J)/Q(J), where P=n(J+1)D(J+2)-n(J+2)D(J+1), Q=15D(J+1)D(J+2). Polynomial coefficient reduction mod16 yields P=8J²+8J+5=5 on integers, Q=12J²+9 (9 for even J, 5 for odd). Inverting gives the two residues. Moreover g_(J+h b^d) = g_J mod b^d for all J>=0,d>=1,h>=0 by polynomial congruence and invertible odd denominators.

Fix k>=1, m=b^k-1, s>=0, j>i>=0, q_ij=m(b^(s+j)-b^(s+i)) and J=D_j=max {J>=0 : m b^(s+j) delta_J>=1}. For mature J<=s+j and d=J-s-i>0, p_ij=q_ij B_J has exact dyadic order b^d and binary CRT numerator

    R_(i,j) = [-m V_J]_(b^d)
            = [m sum_(l=0)^(d-1) b^l g_(J-1-l)]_(b^d).

The second equality follows by iterating the recurrence, retaining the raw remainder -m b^d V_(J-d), which is zero ONLY modulo b^d. Its real and odd-place value is not discarded. The periodicity of g consequently gives V_(J+h b^d)=V_J mod b^d for J>=d. In particular -m=1 mod16, hence

    R_(i,j) mod16 = 3 if J odd, 15 if J even.

This is a constraint on the LEAST SIGNIFICANT digit of the dyadic address, not the leading observed branch. Even all mature row-address samples at fixed depth cannot be uniform over the primitive 2-power residues (the last digit has only two possible residues out of eight odd residues); it does not forbid ordinary circle equidistribution. Cannot use uniform dyadic residues as the proof of normality.

**CRT fold and twist.** Write p=n+u+o, with integer winding n, u=r2/2^v and o=ro/M, M odd, normalized in [0,1). Define bu=a2+t2, bo=ao+to, k0=floor(u+o), k1=floor(t2+to). Exact full branch and phase are

    a=a2+ao+k1-b k0,    t=t2+to-k1,    x={p}=(a+t)/b.

The combined integer winding is n+k0. The odd residue can change a, t and thus BOTH the modular constant and the mixed debt with unchanged binary numerator. The program retains signed raw CRT denominators and both carries. A wrong-source odd-only mutation B_J -> B_J+1/7 leaves the binary part of every q_ij B_J unchanged but can change the signed Aphex sum; it is a countermodel to a binary-only proof, not grammar-valid BBP. Local binary-address sparsity is compatible with global angular cancellation only if the actual odd historical coupling supports it (or the leading digit of the dyadic part alone is sufficiently distributed; no such theorem here).

## VS-03 — The same signed Gamma force drives both clocks

For fixed j and cut J, let T_j=m b^(s+j)B_J, omega_j=(b-1)T_j, gamma_j=omega_j mod1, p_i=T_j-m b^(s+i)B_J, x_i={p_i}. Include p_j=0, with its *specified* terminal phase, not an unobserved zero source. Then exactly

    p_(i+1)=b p_i-omega_j,
    x_(i+1)={b x_i-gamma_j}.

For mature J<=s+j, T_j and omega_j are odd-denominator rationals. The dyadic coordinate evolves by multiplication by b; the odd coordinate evolves by multiplication by b minus omega_j modulo 1. This follows from the unique CRT decomposition Q/Z into its primary parts and the fact omega has no 2-primary component. It involves the actual endpoint, not an independent fitted rotation.

Now J'=D_(j+1) and e=J'-J∈{0,1}. If e=0 the source cut stays, define G=0; if e=1 define G=g_J. Using b^J B_J=V_J and its exact recurrence gives

    T_(j+1)=b T_j-H_j,     H_j=m b^(s+j-J) G,
    omega_(j+1)=b omega_j-(b-1)H_j.

Retain signed winding w_j=floor(b gamma_j-(b-1)H_j). Then gamma_(j+1)=b gamma_j-(b-1)H_j-w_j, and floor(omega_(j+1))=b floor(omega_j)+w_j. On the mature common row i, d>0, d'=d+e, the binary address evolves by

    R' = [b^e R + [mG]_(b^d')]_(b^d').

For e=1 the unknown integer carry in R disappears only after multiplication by b and reduction mod b^(d+1); for e=0 it is the same retained coordinate. The lift carries are recorded. Unlike an independently prescribed redshift phase, the *exact same* four-pole Gamma increment G drives the binary address lift and the odd historical phase. At a plateau both kicks vanish, not the existing phase. This is an exact same-source coupling at adjacent critical rows, not a proof of cross-row cancellation.

## VS-04 — Signed branch-moment shadow integral

For each row set a_i=floor(bx_i), t_i=bx_i-a_i, c_i=a_i-(b-1)/2, w_i=x_i-1/2. Define the unsuppressed modular wrap ell_i=1[t_i<gamma_j] and corrected digit d_i=c_i+gamma_j-ell_i. Then

    t_i=x_(i+1)+gamma_j-ell_i,
    b w_i=d_i+w_(i+1),   w_j=-1/2.

The complete integer step is floor(bx_i-gamma_j)=a_i-ell_i. No independent or approximate debt variable has been introduced. Iterate forward from i+1 through R≤j-i-1 to get the exact integral

    w_(i+1) = sum_(l=1)^R b^-l d_(i+l) + b^-R w_(i+R+1).

Inserting into VS-01 yields

    b²K(p_i) =
        c_i²-sigma²
        + 2 c_i (gamma_j-ell_i)
        + 2 sum_(l=1)^R b^-l c_i c_(i+l)
        + 2 sum_(l=1)^R b^-l c_i (gamma_j-ell_(i+l))
        + 2 b^-R c_i w_(i+R+1).

Thus the mixed phase debt is an exact weighted branch autocorrelation plus branch/odd-drift/wrap correlation, with a finite terminal rail. “Autocorrelation” here is a raw signed moment, not a centered statistical covariance. Even taking R=j-i-1 does not erase the terminal term! The modular integration constant is coupled to the same branch and drift history as the slope. The equation retains the full exact phase; local branch digits alone do not reconstruct the mixed term without the wrapped odd-clock digits and terminal boundary.

**Quantitative reduction.** For an N-point chronological window, use R_i=min(R,j-i-1). Sum over all i<j<N with factor f=2/(b²N²). Let L_N(R) be the signed sum of the first four terms (including all eligible lags, even for short rows). Let T_N(R) be the signed sum of the final term, which has the exact bound |2 c_i b^-R_i w_(i+R_i+1)|≤(b-1)/(2b^R_i). Long rows contain at most N²/2 pairs; short rows at most RN pairs. Consequently

    |T_N(R)| ≤ (b-1)/(2b^(R+2)) + (b-1) R/(b²N).
    E_N^(0) = K(0)/N + L_N(R) + T_N(R),
    |E_N - E_N^(0)| ≤ 128/N.

The second equality is exact on the authentic rational upper reference; the third is VA's selected-source bound, not an estimate of L_N. For R=ceil(log_b N), fixed k>=1 and s=0, R/N→0 and E_N-L_N(R)→0 with an explicit O(log N/N) bound. By VA-03/SA-04:

    pi is base-16 normal  <=>  L_N(ceil(log_b N)) → 0.

This requires the **sum** of variance excess, immediate odd-wrap term and two signed lag ladders to vanish. Independent vanishing is sufficient, not necessary. A further useful formulation uses fixed R: pi normal iff lim_(R→∞) limsup_(N→∞) |L_N(R)|=0, from the same tail estimate and equivalence. No limit exchange assumed. Finite fixed R lets one target consecutive local mixed moments rather than an unconstrained infinite response operator. One could improve the truncation error by retaining near derivatives exactly, but no truncation is used as a source-selection hypothesis.

## VS-05 — What the unknown-unknown carry actually is

The packet carries, without identifying unknown terms with zero:
- all four pole signs, exact combined Gamma recurrence, real rational source remainder in the binary expansion, and modular term carries;
- raw dyadic/odd CRT addresses, original winding and two CRT seam carries;
- exact source-cut staircase, both row drift and its diagonal kick and winding, the in-row wraps;
- finite terminal coordinate, exact signed truncated-tail term, and its conservative explicit bound;
- common BBP completion interval at the certified cut, signed lane refinement (one additional cut), upper-reference Lipschitz uncertainty. These are coupled by the same source, not independent lane draws.
The term “unknown-unknown” is a ledger label rather than a mathematical promise to encode unspecified information. The open selected moment limit is neither set to zero nor inferred from its finite diagnostics.

**Integration map.** IR null/hypothesized CUCC -> canonical BBP four-pole history -> CR marked CRT split and fold -> SA actual Gamma-Aphex response and chronological energy -> SC critical diagonal -> VA selected relative vacuum and primitive binary rail -> this exact modular primitive and joint branch/odd-lag functional. CT's observer agreement can certify matching rational witnesses and shared interval; it cannot choose normality. Earlier NG/IG/RG Gamma/Aphex dynamical constructions motivate the moving-frame language, but no physical dynamical identification is imported.

**Next falsifiable target:** use the same-force relation in VS-03 to derive quantitative cross-row cancellation of the VS-04 local signed moments at fixed R; then pay the R-tail and source error. A candidate that works for any odd rotation, merely uses high binary order, substitutes uniform virtual siblings or silently erases the terminal coordinate fails the controls. Compare actual staircase steps and plateaus against odd-only mutation at fixed binary address; isolate the contribution of historical Gamma increments to the drift/carry correlation. The decisive deliverable is an asymptotic native estimate of L_N, not a fit or approximate normal-looking histogram.

Reproduction: `python research/2026-12-24/principia_vacui_selectivi/probe.py` writes the exact JSON receipt to stdout; `gzip -dc research/2026-12-24/principia_vacui_selectivi/receipt.json.gz` reads the archived raw receipt. See CLAIMS and VALIDATION.
