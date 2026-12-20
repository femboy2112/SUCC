# PRINCIPIA ELLIPTICA SPECTRALIS IV — native lag-ladder rigidity and the two polynomial dephasing apertures

2026-12-19 · additive research donor, PR #976 parent f1c475bb75786b2eefbdf73b24d7f99cc4504e92; Main XXXI 58fc90ef and Main XXXII integration #975 bd8057da observed unchanged. Do not merge automatically. Continuation of [RADIAL_ANGULAR.md](RADIAL_ANGULAR.md), [SIGNED_SHEAR.md](SIGNED_SHEAR.md), [ELLIPTIC_SOLENOID.md](ELLIPTIC_SOLENOID.md). No edit to core, archives, global registry/ledger or Claude's consolidation branch.

**Verdict.** The actual lag-ladder has a stronger positive-definite short-to-long transfer law. This corrects a quantifier statement in Round III: normality DOES imply the particular growing *averaged* lag-ladder condition (though it need not provide uniform bounds on its individual moving modes). Separately the signed tails force a refractory interval between close recurrences of the same temporal lag. This proves genuine unweighted spectral mean-square cancellation on polynomial frequency ranges H/N²→∞ (selected sum) and H/N→∞ (contrast), with explicit bounds; no PNT, prime-denominator-period averaging or digit oracle is required. However the result is on the opposite side of the small-frequency transport aperture. New dyadic-seed counterfeits reproduce the entire angle, arbitrary prescribed endpoint jet order, positivity, literal zero seed, rational forcing and the strict native cone; one family also reproduces arbitrarily long exact initial forcing/state histories. They defeat any implication from finite probes or all finite-order endpoint asymptotics to a fixed-character theorem. The authentic fixed-character cancellation remains **OPEN**.

## 0. Source pin, candidate cut, and success predicate

Use unchanged original positive sign, r(n)=4/(8n−7)−2/(8n−4)−1/(8n−3)−1/(8n−2), U_0=0, U_n=16U_(n−1)+r(n). Keep both actual lanes and their sum and difference exactly as in Round III. Canonical source references are the pinned bbp_natural_carrier and succ_internal_matrix_walk and #309 atom compiler. No new novelty claim for Fourier positivity, Fejér kernels, block decomposition, rational polynomial approximation, or elementary beta integrals; the proofs below are direct applications to this specific source. They do not require an external theorem asserting normality or any external pi digits.

Cave: selected U_n character orbit; observable W_N^*(h)=N^−1∑_{N≤n<2N}e(hU_n); mechanism lag correlation with tail small in the native quadratic aperture; success W_N^*(h)→0 for every fixed nonzero integer h. Residual: the pure clock phase 16^n alpha retains all normality difficulty despite geometric/ensemble mixing. Closure wall: neither finite/full-period character averaging nor a local source-angle metric controls this fixed mode.

Dependency cuts and chosen probes (no hidden presupposition of fixed-h cancellation):
- **Principal:** separate near-recurrence spacings at fixed temporal displacement via the source's signed tail. Changes observable from global phase bias to recurrence-spacing and invariant from prime exact collisions to metric recurrence windows; yields a polynomial-aperture theorem even if normality fails.
- **Complement:** lag autocorrelation is a positive-definite sequence, so block-average its spectral measure rather than bounding each moving mode separately. This alters proof technology and repairs a mistaken implication in Round III.
- **Hostile:** construct positive rational polynomials in 1−x, with exact symbolic endpoint interpolation and linear forcing constraints, to test whether arbitrarily accurate local coupling is sufficient. Changes the model family and tests source identifiability versus selected phase. A dyadic-boundary seed supplies a decisive negative result.

Rivals: (A) authenticated pointwise slope plus accurate endpoint transport or finite source/phase tests force the desired ladder; (B) the global radial history, at unbounded resolution with a signed anti-concentration theorem, is still essential. A predicts these features exclude resonant dyadic-seed controls; B predicts such controls survive every finite matching order or finite horizon. The explicit controls settle this finite-invariant sufficiency claim in favor of B, not the underlying truth of pi normality. An actual signed bound inside the inverse-transport aperture is still the profound target.

## 1. LL-01 — the lag-ladder positivity correction and two-scale theorem

For a finite shell of N complex values z_n=e(h U_n), extend by zero outside the shell. With e(t)=exp(2πit), define

    C_j = N^−1 ∑_n z_(n+j) conjugate(z_n),
    μ_N(dt) = N^−1 |∑_n z_n e(−nt)|² dt on R/Z.

This is a probability measure and C_j=∫ e(jt)dμ_N(t). In particular C_0=1 and C_−j=conjugate(C_j). Put ν_N=μ_N * reflected μ_N; its Fourier coefficients are |C_j|². For any integer L≥1 define the positive kernel

    K_L(t)=|L^−1 ∑_{r=0}^{L−1} e(rt)|²,
    B_L=∫ K_L(t)dν_N(t)
       = L^−1 [1+2∑_{j=1}^{L−1}(1−j/L)|C_j|²].

These are exact algebraic identities by expanding squares and using Fourier orthogonality. B_L lies in [0,1]. For any positive integers k,L, divide L=qk+r, 0≤r<k. In L²(ν_N) each block of k consecutive exponentials has norm k sqrt(B_k), because multiplication by a character is isometric. The remainder norm is at most r. Triangle inequality therefore gives

    sqrt(B_L) ≤ (qk/L) sqrt(B_k)+r/L
               ≤ sqrt(B_k)+k/L.                        (1)

Moreover for J≥1, weights of j≤J in B_(2J) are ≥1/2, so

    J^−1 ∑_{j=1}^J |C_j|² ≤ 2 B_(2J)
                         ≤ 2(sqrt(B_k)+k/(2J))².       (2)

This is a scale-uniform finite short-to-long estimate, with no ergodicity assumption. Cauchy–Schwarz bounds the mean modulus by the square root of the RHS.

Now invoke only the true source lag identity RAD-06, not an unproved normality-invariance step. Set k_j=(16^j−1)h and J= floor((2−δ)log_16 N), 0<δ<2, N sufficiently large. From the genuine tail s_n,

    |C_j−W_N^*(k_j)| ≤ j/N + 2π|h|16^j/[(8N+1)(8N+2)].

The maximum error over j≤J tends to zero for fixed h, uniformly O(log N/N + |h|N^−δ). Thus the actual averaged ladder satisfies, for every k fixed or growing,

    (1/J) ∑_{j=1}^J |W_N^*(k_j)|
      ≤ sqrt(2)(sqrt(B_k)+k/(2J))
          + O(log N/N+|h|N^−δ).                        (3)

If for this particular h all the fixed modes k_j (j=1,2,...) cancel on shells, then C_j→0 for fixed j; B_k→1/k at each fixed k. Let N→∞ then k→∞ in (3). This proves the full explicit growing-log LADDER. In particular normality (all fixed nonzero modes cancel) implies LADDER for every fixed h; together with (13) of Round III and the shell-to-prefix argument, the family of LADDER conditions is **equivalent** to normality. It is not necessary to assume uniform moving-mode decay. Earlier Round III text claiming that this implication did not follow from ordinary normality overlooked positive-definite short-to-long transfer; the correction is explicit and the old Git parent remains immutable.

Important: (3) does not derive the fixed-mode cancellation it assumes. Estimating B_k for finitely many k may give finite upper bounds but yields no asymptotic normality without a source-specific input. For a single h, it is sufficient to show the fixed modes (16^j−1)h cancel or that lim_{k→∞}limsup_N B_k=0. These remain open for the authentic sequence. The equivalence is a precise proof-obligation compression, not a gain in normality status. Pure phase resonance in hostile controls yields C_j→1 (fixed j), B_k→1, and no decay. Observations of long-lag energy without the short-scale source authentication are not automatically evidential.

### LL-01b: the remaining signed zero-mode mass (a weaker sufficient target)

For a single fixed h use μ_N itself rather than ν_N. Put D_k(N,h)=∫K_k dμ_N. This is precisely N^−1 k^−2 times the sum over all (zero padded) consecutive k-blocks of the squared modulus of their sum. Cauchy–Schwarz over the N+k−1 possible nonzero blocks, using that their sums add to k∑z_n, gives

    |W_N^*(h)|² ≤ (1+(k−1)/N) D_k(N,h).             (4a)

Partitioning into k-blocks also gives the same short-to-long norm inequality as (1) for sqrt(D_k). For each weak subsequential limit μ of the temporal spectral measures μ_N, a corresponding subsequential shell bias b>0 forces μ({0})≥b²: apply (4a) with k fixed, pass to the weak limit (K_k continuous), then let k→∞ by dominated convergence, since 0≤K_k≤1 and K_k→1_{0}. The converse for a single h is NOT asserted (long locally coherent blocks can cancel in the total mean). Absence of a zero atom in every subsequential μ for each nonzero h is sufficient for normality; normality is also sufficient for this absence because every fixed lag C_j then tends to 0 and μ_N converges to Haar by trigonometric polynomial density. This gives a signed zero-mode target, avoiding the stronger requirement that all atoms of μ_N disappear for any single h.

Quantitative sufficient lamp: suppose the *actual temporal spectral measure at fixed h* satisfies μ_N({||t||≤η})≤C_h η^γ+b_N for all 0<η≤1/2 in the relevant range, γ>0 and b_N→0. Since K_k≤min(1,1/(4k²||t||²)), (4a) implies

    |W_N^*(h)|² ≤ (1+(k−1)/N)
        [C_h η^γ+b_N+1/(4k²η²)].                     (4b)

Choose k=floor((2−δ)log_16 N) and η=k^(-2/(γ+2)). It gives conditional shell decay |W_N^*(h)|=O(k^(-γ/(γ+2))+sqrt(b_N)) for fixed h. This bound is NOT about the frequency-averaged W of §3: μ_N is the temporal lag spectrum of one actual character. One needs an authenticated anti-concentration law for that measure; no such estimate has been proved here. The dyadic counterfeits force μ_N→δ_0 (all fixed lag coefficients→1), so they explicitly fail this next lamp.

## 2. LL-02 — native two-channel refractory intervals

Write x∈[0,1], H(x)=1/[(2−x²)(x²−2x+2)], g(x)=1−x²+x³/2, S=(1−x)H, D=gH. Retain authentic s_n=∫x^(8n)S, d_n=∫x^(8n)D. For selected sum r=2 take T_n=s_n, V_n=U_n; for contrast r=1 take T_n=d_n, V_n=U_atomD−U_C. In either channel the exact lift is V_n=16^n beta−T_n with beta corresponding to the actual source integral. The result also holds for an arbitrary **real fixed** beta (control); the proof uses the lifted lag equation, not a random seed.

For two arithmetic times n<m on [N,2N) put d=m−n, E=T_n−T_m>0, E_j=T_(n+j)−T_(m+j). The integral with nonnegative weight immediately gives 0<E_j≤E for j≥0. Define the exact positive thresholds (P=16N+10)

    ε_d = d/P³               (r=2),
    ε_d = d/(4P²)            (r=1).                     (4)

We have E≥4 ε_d in each case. Indeed H≥1/4, g≥1/2 on [0,1] and 1−x^8≥8x^7(1−x). For k≤2N−2,

    s_k−s_(k+1) ≥ 2∫ x^(8k+7)(1−x)² dx
               = 4/[(8k+8)(8k+9)(8k+10)] ≥4/P³,
    d_k−d_(k+1) ≥ ∫ x^(8k+7)(1−x) dx
               = 1/[(8k+8)(8k+9)] ≥1/P².

Sum from k=n to m−1. Equivalently, s_n−s_m=d_n(A_n−A_m)+(d_n−d_m)A_m is the joint angular/radial signed difference, both terms positive by RAD-01. The integral estimates quantify this joint difference; they do not use an arbitrary new carrier. Also E≤T_n≤1/(64N²) for r=2 and E≤1/(8N) for r=1 from S≤1−x and D≤1. All comparison constants hold globally on the given shell.

Suppose ||V_m−V_n||≤ε_d, ||t|| distance to nearest integer. Write V_m−V_n=integer+a, |a|≤ε_d. With J_r=floor(log_16(N^r)), for 1≤j≤J_r,

    V_(m+j)−V_(n+j) mod 1 = 16^j a − 16^j E + E_j mod 1.

The representative on the right is strictly negative, because E_j≤E and |a|≤E/4 give an upper bound −(3/4)16^j E+E ≤−11E. Its magnitude is bounded by (5/4)16^j E ≤5/256 (r=2) or 5/32 (r=1). Both are below 1/2, so no circular alias hides the displacement. Hence

    ||V_(m+j)−V_(n+j)|| > ε_d             (1≤j≤J_r).   (5)

This is a true deterministic refractory interval for close recurrences **at the same temporal displacement d**. Repeating near-collision starting indices for each fixed d are separated by at least J_r+1 while the two pairs remain in the shell. The proof even holds with the endpoint shifted beyond the shell in (5); only the initial E bounds refer to the original pair. It does not say all distinct pairs are separated by a fixed distance simultaneously.

Let M_d be the number of n with both n,n+d in [N,2N) and distance ≤ε_d. Then

    M_d ≤ 1+floor((N−d−1)/(J_r+1)).

Including diagonal pairs, ordered near-collision count is ≤ 3N + N(N−1)/(J_r+1). This bound does not use prime survival, normality, irrationality strength, or averaging over a period. It would be false for an exactly resonant pure shift with T_n=0 (our calibrated negative control). A rational change of the zero seed making an exact collision at a chosen pair is a calibrated positive control, because the same actual forcing expels it over its refractory interval.

## 3. LL-03 — polynomial-period-free mean-square spectral dephasing

Let W_{r,N}(h)=N^−1∑_{n=N}^{2N−1} e(h V_n) and define the *unweighted* spectral mean square across the first H frequencies (integer H≥1),

    F_{r,N,H} = (1/H)∑_{h=1}^H |W_{r,N}(h)|².

Do not confuse H here (frequency count) with the source kernel H(x). Use K_L from §1. Its Fourier expansion gives

    B = N^−2∑_{n,m} K_(2H)(V_n−V_m)
      = (2H)^−1∑_{|h|<2H}(1−|h|/(2H)) |W_{r,N}(h)|²
      ≥ F_{r,N,H}/2.

Both signs have equal squared modulus; for 1≤h≤H the weights are ≥1/2, proving the bound. This is not replacing unweighted with weighted cancellation; positivity explicitly bounds the requested unweighted trace. Geometric-series summation and |sin πt|≥2||t|| show K_(2H)(t)≤min(1,1/(16 H²||t||²)) off the integer point. On near pairs its contribution is ≤1. On remaining pairs at displacement d the kernel is ≤min(1,(a/d)²), where

    a=P³/(4H) for r=2, and a=P²/H for r=1.

Since the summand is decreasing in d,
    ∑_{d=1}^∞ min(1,(a/d)²) ≤ ∫_0^∞ min(1,(a/t)²)dt=2a.

For each positive d there are N−d unordered pairs. Thus the far-pair contribution to B is ≤4a/N. Combining with the near-pair count and doubling gives the explicit, entirely deterministic bounds

    F_{2,N,H} ≤ min(1, 6/N + 2/(J_2+1) + 2P³/(HN)),
    F_{1,N,H} ≤ min(1, 6/N + 2/(J_1+1) + 8P²/(HN)).     (6)

In particular for N→∞,

    F_{2,N,H} = O(1/log N + N²/H),
    F_{1,N,H} = O(1/log N + N/H).                         (7)

The constants are effective (not optimized); H≥N² log N for the selected sum or H≥N log N for contrast yields O(1/log N). Markov gives the same exception-budget bound divided by η² for the proportion of frequencies with modulus >η. The bound applies to actual signed source lanes (and to altered boundary seeds with the same tails) and is **absolute** mean-square dephasing, not mere discrepancy of two representations. It improves the exponential full-period scale of RAD-05 to a polynomial count with independent proof. No p-adic prime denominator theorem is involved.

Comparison with SS-04 is exact: the frequencies *below* N² (sum) and N (contrast) are those at which source-tail removal gives uniformly small transport; the frequencies *above* those scales are where (7) guarantees averaged dephasing. Neither assertion is a pointwise fixed h bound. Markov exception counts on H≫N² can easily contain an entire O(log N) sparse ladder inside o(N²); no restriction of (7) to that ladder is legitimate. Even a polynomial, rather than exponential, frequency aperture is not the desired fixed-character theorem.

**Sharp order barrier in the family.** In M=1, S_1=1−x, alpha_1=1/2, U^1_n=16^n/2−1/[(8n+1)(8n+2)]. For h=o(N²) every phase in the shell tends uniformly to 1. For H/N²→λ∈(0,∞) uniform Riemann-sum convergence at scaled frequencies u=h/N² on bounded intervals gives

    F^1_{2,N,H} → (1/λ)∫_0^λ |∫_1^2 e(−u/(64t²))dt|² du >0.

The limit is positive by continuity and value 1 at u=0. For H/N²→0 it is 1. The same argument for the M=1 contrast tail d^1_n~1/(16n) and rational seed yields an obstruction on the contrast scale at subcritical frequencies: in this case d^1_0=19/24, so take the subsequence of frequencies h divisible by 3 after n≥1, which kills the periodic rational seed; their fraction is 1/3. (The seed is ∫g dx=19/24.) As H→∞ with H/N bounded, a positive fraction of the h≡0 mod 3 terms contribute, by the same Riemann integral with denominator 16t. Thus the necessary scale orders for this source-independent dephasing theorem cannot be universally lowered to the inverse-transport side. The precise authentic low-frequency problem survives.

## 4. LL-04 — arbitrary finite endpoint-order match, dyadic seed, strict monotone radial defect

Round III's inherited M controls had mismatching endpoint derivatives; one might hope that ever higher radial jet constraints eliminate the resonance. We construct a new rational-polynomial family with exactly the same pointwise angular field, endpoint normalization, arbitrarily prescribed finite jet agreement, arbitrarily small positive monotone resize, rational forcing and literal zero seed, yet **every fixed integer frequency resonates**.

Use w=1−x and B(w)=(1+2w−w²)(1+w²)=1+2w+2w³−w⁴. Then 1≤B≤4, 0≤t=1−B/4≤3/4 and |t'|≤1; these follow from B' = 2+6w²−4w³ in [2,4]. H(1−w)=1/B(w). For integer L≥1 let P be the degree <L Taylor polynomial of 1/B at 0 with rational coefficients. There is a rational polynomial C satisfying 1−BP=w^L C. For K≥1 let H_K=(1/4)∑_{j=0}^{K−1} t^j, so BH_K=1−t^K. For any small rational δ>0 define

    h=P+w^L(C+δ)H_K,
    B h=1+w^L [δ−(C+δ)t^K]=: k(w).                 (8)

This is a rational polynomial h, and k is its relative density compared with the genuine H. Fix rational δ0>0 and consider δ∈[δ0,2δ0]. For all such δ choose K sufficiently large that

    ||C+δ||∞ (3/4)^K ≤δ0/4,
    ||C'||∞ (3/4)^K + ||C+δ||∞ K(3/4)^(K−1) ≤ Lδ0/4.

Coefficient ℓ¹ norms bound the sup norms, so this is an effective integer search. Then the bracket f(w)=δ−(C+δ)t^K satisfies f≥3δ0/4, |f'|≤Lδ0/4, f≤(9/4)δ0. Thus k≥1, k(0)=1, k'>0 for w>0 since k'=w^(L−1)(L f+w f')≥(Lδ0/2)w^(L−1). In x it is strictly decreasing. Also ||k−1||∞≤(9/4)δ0; the first L−1 derivatives of k−1 vanish at the actual endpoint (as does its value), and h matches H to that order. All fixed finite order agreements can be prescribed before choosing K; no assertion of matching the full analytic germ of one counterfeit.

For each fixed K, alpha(δ)=∫w h(w)dw is affine in δ with strictly positive slope ∫w^(L+1)H_K dw, rational intercept and slope. A positive-length interval of alpha-values contains a dyadic rational a/2^b. Choose δ rational accordingly within [δ0,2δ0]. Set S_*=w h, D_*=g(1−w)h. Both kernels are rational polynomials, forcing sequences rational by integration; the selected plus recurrence starts at zero and U^*_n=16^n alpha_*−s^*_n. For n≥ceil(b/4), 16^n alpha_* is an integer. Therefore W_N^*(h)→1 for every fixed integer h, and uniformly for |h|=o(N²) on shells because s^*_n=O(n^−2). The zero seed is preserved; what is changed is the globally integrated source boundary.

RAD-01 and the strict monotone likelihood-ratio cone (3)–(4) apply unchanged in form. The relative weight differs by O(w^L), so by beta integration s^*_n−s_n=O(n^−L−2), d^*_n−d_n=O(n^−L−1). For A,Q the tilted covariance formulas give A^*_n−A_n=O(n^−L−1) and Q^*_n−Q_n=O(n^−L−1): use a≤2w, 1−x^8≤8w, |k−1|≤C_L w^L and E_n[w^j]=O(n^−j). These are controlled signed defects vanishing to arbitrarily high finite algebraic order. The constants may depend on the chosen L and δ0. The proof does not match exact true moment ratios at all times; doing so with endpoint anchor is RAD-03 injectivity, and would identify the source.

## 5. LL-05 — exact finite source-history impersonation without a digit oracle

The second hostile family is stronger in a different direction. For any integers T,L≥1 and any requested uniform error tolerance ε>0, one can find a positive rational polynomial h whose pointwise angle is exact, endpoint jet matches through L−1, whose two *actual signed forcing lanes* coincide exactly with the original through T, and whose selected seed is dyadic. Consequently its literal-zero recurrence follows the actual unwrapped rational two-lane state through T exactly, including every finite observed phase at these times, yet the selected fixed-character average tends to 1. This family need NOT be monotone as a relative radial resize: exact matching of positive forcing moments would contradict a nonconstant monotone resize anchored at the endpoint. The global cone within each source (RAD-01) still holds by positivity.

In variable w=1−x, define the 2T+1 rational polynomial test weights p_i:
- for j=1,...,T, p_{+,j}=(1−w)^(8(j−1)) [16−(1−w)^8] w;
- p_{−,j} replaces w at the end by g(1−w);
- p_0=w, for the selected seed.

These have pairwise distinct degrees 8j+1, 8j+3 and 1; hence linearly independent. Their moment constraints ∫h p_{±,j} = original r_±(j) have exact rational targets (literal source atom compiler, not fitted digits). For p_0 choose a dyadic target arbitrarily close to alpha. Let h0=P+w^L C H_K, i.e. (8) with δ=0. As K→∞ it converges uniformly to H(1−w) while preserving endpoint jets (error ≤||C||∞(3/4)^K). Define rational Gram

    G_ij = ∫ w^L p_i p_j dw.

For any nonzero real vector v, v^T G v=∫w^L(∑v_i p_i)²>0 because the p_i are independent. Therefore G is invertible over Q. Set residual vector b_i = desired target_i −∫ h0 p_i, and c=G^−1 b. All entries rational. Define

    h=h0+w^L ∑ c_i p_i.

This satisfies every specified moment exactly, preserves jets, and as approximation/target errors tend to zero its sup correction tends to zero (fixed T,L; finite operator norm G^−1 and polynomial norms). Choose small enough errors to obtain ||h−H||∞<min(ε,1/8). Since H≥1/4 on [0,1], h remains positive. The construction is effective using certified original moment enclosures (e.g. the four-pole tail enclosure of radial_probe.py) to choose the dyadic target; no pi digits as an oracle. The signed contrast and selected sum force matching implies original two atom forces match by invertible linear recombination. Starting at zero, the actual unwrapped U_C,U_atomD coordinates and every solenoid lift and projection agree up to time T. After T the counterfeit is not constrained to follow the source; its selected boundary is dyadic, so it eventually resonates at every fixed h.

This theorem is a strong finite-observer no-go: even perfectly verified finite histories and arbitrary finite-order endpoint conditions do not prove a universal fixed-character property across the source class. It does **not** imply the original infinite source and its exact radial history can be replaced by such a counterfeit. They are different rational kernels, distinguishable by source provenance or sufficiently late/high-resolution probes. Exact equality of the complete forcing history would force equality of the source by Hausdorff uniqueness applied to the positive factor 16−x^8, so the counterexamples must ultimately diverge.

## 6. Finite calibration and remaining proof target

[lag_probe.py](lag_probe.py) and [LAG_RECEIPT.json](LAG_RECEIPT.json) record exact rational calculations, fresh forced-collision injections, both shell kernel upper-bound probes, monotone dyadic arbitrary-jet controls, exact finite-prefix controls, and rigorous finite estimates of actual selected h=1,3 and their lag ladder for separate shells. Trig values are enclosed by an existing independent Machin pi enclosure and rational Taylor remainder, only to evaluate already authenticated rational states; no pi digits enter state construction. Numerical enclosures are finite data, not proofs of asymptotic cancellation.

No fixed-character normality proof is claimed. A genuine next lamp must bound a **signed, source-authenticated short-lag spectral measure** in the *subcritical* channel (or otherwise prove the fixed-frequency limit) and distinguish exact global radial history from both families in §§4–5; it cannot be a statement based solely on endpoint derivatives, positive cone, rational forcing, collision freedom, or finitely many initial trajectories. Positive definiteness (1)–(3) means *uniform* estimates at every moving ladder frequency are unnecessary: one may instead prove the short-scale spectral dispersion B_k→0 as k→∞ in the iterated N limit, or find a bound directly on the invariant mass at zero for the selected correlation spectral measures. That is a precise spectral target, but no estimate of it follows from (6) or finite endpoint controls. The arithmetic carrier and exact boundary remain unchanged; the result is an improved dependency cut with a calibrated truth boundary.

For consolidation: local LL ledger and receipts are independent donor records after RAD; keep SS-00 sign correction and LL-01 quantifier erratum, and do not promote RAD-X2/LL-X to proved fixed-character decay.
