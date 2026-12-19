# B2 — independent second examination (Bibliotheca Alexandrina)

Universe: main `58fc90ef`, Principia tip `c5085e61` (#973). Packet commits: CO #970 `f7020038`, RP #971 `377ae4dc`, LR #972 `29c653a0`, MR #973 `c5085e61`.
Receipts: `receipts/s1…s8_*.py` with `.out` outputs (python3 stdlib, `fractions`, exact integers; the only float use is the labelled sanity check `s8(d)`). Line numbers refer to the MANUSCRIPT.md of each packet unless stated.

Verdict key: CONFIRMED / CONFIRMED WITH CORRECTION / GAP / REFUTED / COULD NOT CHECK.

## 1. Frontier anchors (#970–#973)

### #970 Cohaerentiae (CO)
| Claim | Verdict | Receipt / notes |
|---|---|---|
| C1 dipole and four-leg lag identity, C₀ = 2 − 2 Re Φ(−v,v) (l.57–68) | CONFIRMED | Expansion re-derived by hand. |
| C2 two-rate transport defect (l.94–110) | CONFIRMED (raw lifts) | Constant 14 = 2 legs × 7, with \|R\| ≤ (16^{Dh}+1)/(40n²) because S_n = T_n < (8n+1)⁻². I did not recheck the folded-lift case (it uses the AF/RW anchor correction). |
| Weak T-invariance of limits; no continuous coboundary (l.120–132, 177–183) | CONFIRMED | (0, 1/(16^C−1)) is T-fixed with d ≠ 0. |
| C3 Fejér/Cauchy–Schwarz bound and the ε²L_B/4 lag count (l.136–175) | CONFIRMED | `s4`: exact Fejér identity and CS bound on 60 random Gaussian-rational clouds. I re-derived the count. The repo's RP-06 period-5 control shows that the positive-part gate is not necessary. |
| C4 finite hostile corridor (l.232–270) | CONFIRMED | `s6`: every constant was checked exactly (a ∈ (½, ½+10⁻⁸); other residues < 1/31; P-gap 1.5625 > 3/2; ⌊B/2⌋/B ≥ 7/16; 0.564 > ½; 0.4218 > 2/5). Note that ξ_δ = π + rational has the same normality verdict as π, so C4 excludes only a B₀ that is uniform in local or prefix data. |

**Strongest defensible conclusion.** For persistent signed bias to occur, the selected four-term mixed ladder must be positive on a fixed density of logarithmic lags. Local marks and finite prefixes cannot give an effective B₀.

### #971 Riesz–Pascalis (RP)
| Claim | Verdict | Receipt / notes |
|---|---|---|
| RP-01 bank lower bound B^{ε²/(16 log R)−o(1)} (l.59–122) | CONFIRMED | I re-derived each step: chord bound, Jensen, telescoping, the paired-arm CS (½ a^{j/2} √E*), and 2g − log a ≥ 29η²/48. `s6`: \|Γ_L\| = 5^{L−1} and exact distinctness of Riesz-product frequencies with the true 16³², 16¹². |
| RP-02 kernel, CRT null readout, cofactor recurrence (l.124–169) | CONFIRMED | `s1`: the CRT anchor gives r_P(n) for 2 ≤ n ≤ 150; g_n = lcm(3, 2n−1); the n ≡ 8 (mod 9) exception holds; the recurrence holds for n ≤ 60. The CRT selection argument also holds analytically for all n ≥ 2. The gcd identity is checked only finitely. |
| RP-03 transverse average O(B^{δ−1/2}) (l.171–241) | CONFIRMED | Proof re-derived. It is an averaged bound, not a selected one, and the repo says so. |
| RP-04 first-cut Mahler exclusion (l.243–283) | CONFIRMED, CONDITIONAL on MH-01 | `s5`: no counterexample to MH-01 or the TF signature in exact tests. The equal-valuation edge case (j = Q_m/2) still fails the signature, because the valuation rises. |
| RP-05 near/far split; OPEN S_far ≤ B^{o(1)} (l.285–345) | CONFIRMED | S_far = E(0) + o(1), so the open arrow is the RP-01 sufficient bound restated. |
| RP-06 seam identity, ΔJ formula, period-5 control (l.347–387) | CONFIRMED | `s8(b,c)` exact. |

### #972 Lorentz–Radialis (LR)
| Claim | Verdict | Receipt / notes |
|---|---|---|
| LR-01/02 O(2,2) clock; prime-bin projections, K_ℓ = p²P₀ − pP_ℓ, signature (1, p−1) (l.26–113) | CONFIRMED (classical linear algebra) | `s4`: p = 3, 5 exact. The "Lorentz" name is a relabelling. |
| LR-03 uniform angular budget τ_B (l.115–170) | CONFIRMED | Re-derived. It holds for every phase cloud, so it cannot select the origin. |
| LR-04 overlap identity and second difference; LR-05 parallelogram telescoping (l.172–248) | CONFIRMED | `s4` exact. The open arrow equals E^raw(0) + o(1). |
| LR-06 period-4 comparator (l.250–270) | CONFIRMED | `s6`: x_N = 256/65535 and x_M = 1/65535 exactly on N ≡ 23 (mod 32), M = 3(N+1)/8. |

### #973 Mahler–Radialis (MR)
| Claim | Verdict | Receipt / notes |
|---|---|---|
| MR-01 binary isometry v₂(Z(i)−Z(j)) = v₂(i−j); resonance only at multiples of d₀ (l.30–128) | CONFIRMED, CONDITIONAL on MH-01 | I re-derived the arm valuations and the resonance condition mh = 4kCj. `s5`: MH-01 has no exceptions in about 1,100 exact cases, including negative steps. |
| MR-02 joint binary–prime bound and E(1/d_p) = O(B^{−1/3}(log B)^{2/3}) (l.130–185) | CONFIRMED | Optimisation Y³ = B log B/x² re-derived. Typo: ",," inside the boxed min. |
| MR-03 occupancy bound (l.187–227) | CONFIRMED | Uses MR-01 for the 2⌈B/2^q⌉ bin cap. |
| MR-04 rectangle identity and telescoping (l.229–283) | CONFIRMED | `s4`: exact on 25 random configurations. The terminal readout satisfies 2U(2r,0) − U(r,0) = \|S\|²/B² for r ≥ D_B, and the corners match l.264–267. |
| MR-05 decoupled observer (l.285–300) | CONFIRMED | Replicated in `s7`. |

**Common finding for #971–#973.** The OPEN arrows of RP-05 (S_far), LR-05 (Σ coherent deficits) and MR-04 (weighted Σ M) are exactly equal to the bank energy E_{B,L}, up to O(B^{δ−11/40} + B^{δ−1/2}). They are equivalent restatements of the single RP-01 sufficient condition E ≤ B^{o(1)}. None is a reduction. The packets label them OPEN and say they are not selected bounds, so I found no overclaim. Success would give only relative fixed-harmonic decay F_v → 0, which is weaker than π normality (the packets say this too).

## 2. Mixed curvature M(r,q)

**Origin of U.** In MR-03, U(r,q) = (rB²)⁻¹ Σ_{a∈ℤ, γ, β} \|C_{a,r,q,γ,β}\|². Here C sums s_α e(ω_{i,α}) over edges whose prime-birth block lies in [a, a+r) and over arms whose MR-01 binary label is β mod 2^q. The phases ω are full rational lifts a·U_{N_i} + b·U_{M_i} of the main BBP state U_n (PROOF_SPINE §1, zero seed). At q = 0 this is LR-03's U(r), computed on raw phases instead of cofactor phases. LR's version is RP's bank D_B(γ) windowed by block. The bank is the spacing-k bank Γ_L^{(k)}. Notation hazard: U, M, C and L each denote several different objects.

**Proved (exact):**
- U(2r) − U(r) is the adjacent-window cross term.
- M(r,q) is the sibling-bin cross term across adjacent radial windows.
- E_B = Σ_{q<q*}[Σ_{j<J} M(r_j,q) + 2M(r_J,q)] + corners, with corners = O(B^{δ−11/40} + B^{δ−1}).

**Proved (bounds):** occupancy 0 ≤ U ≤ 4\|Γ\| min(rM_B/B, 2^{−q} + 1/B); transverse and angular averages O(B^{δ−1/2}); the joint reference bound of MR-02.

**Open:** any selected upper bound.

**What a selected coherent work bound must prove.** For fixed word, v ≠ 0, spacing k and nonresonant m, along every expanding native window of the literal zero-seeded raw history, the weighted signed sum must satisfy Σ_q [Σ_j M(r_j,q) + 2M(r_J,q)] ≤ B^{o(1)}. This is one-sided, and it is equivalent to E^{(k)}_{B,L} ≤ B^{o(1)}. Any proof must do three things:
1. Use the registration of phases to the authentic origin. Otherwise LR-06 and MR-05 satisfy every label, occupancy, transverse and angular hypothesis while E ≍ B^δ.
2. Allow B₀ to depend on the whole source, by CO-C4.
3. Not rely on averaged cancellation over p, j, rows or scales.

**Shortcut obstructions (`s7`, genuine prime-birth blocks, MR-01-type labels).**
- *Averaged ⇒ selected fails.* With the decoupled amplitudes, E = \|S\|²/B² = 1 per γ, although every averaged and transverse quantity is controlled by occupancy alone.
- *Per-cell is not necessary.* With parity-alternating amplitudes, E = 0 exactly, yet individual cells reach +0.062. That is half the decoupled maximum of 0.125. Multiplied over the bank, such cells are about B^δ. So "uniform B^{o(1)} per cell" (MR-04 l.275) is sufficient but strictly stronger than needed. It could fail even when the true target holds.
- *Necessity unproved.* The target is not known to follow from π normality, because the bank uses frequencies up to about √B and normality controls only fixed frequencies. This is a GAP in the motivation, not an error, since the repo never claims necessity.

I found no counterexample for the literal source. I found no counterexample to any stated identity.

## 3. Top-of-spine equivalences (main)

| Claim | Verdict | Notes |
|---|---|---|
| TARGET PS ⇔ π normal in base 16 (PROOF_SPINE l.96–98) | CONFIRMED | Both directions re-derived. The algebraic links are exact in `s1`: v_n = ⌊H_n x_n⌋/H_n, R_{n,l}/H_l = (v_l − v_n) mod 1, and B²L_B(1) = 16G_B − \|S_B\|. Imports: BHP prime gaps (or the PNT at fixed width), Weyl's criterion, and normality ⇔ u.d. of {16ⁿx}. Quantifiers: "every integer B ≥ B₀" is used correctly; the dyadic variant (l.100) was not examined. The result is a positive-kernel restatement of Weyl's criterion, not a reduction of the problem. |
| PA-05 Δ_m ≥ 0 ⇔ RH (acuum THEOREMS l.89–117) | CONFIRMED WITH CORRECTION | The correct statement is: for all m, b_m ∈ ran K_m and Δ_m ≥ 0. "Δ_m ≥ 0" alone is insufficient in general; [[0,1],[1,0]] has Δ = 0 and is not PSD. The repo includes the range clause, so the correction applies only to the shorthand. Under RH, Q is positive definite on independent pins (an entire function of exponential type cannot vanish at every zeta zero), so the range clause is automatic in that direction. The off-line-zero ⇒ negativity direction is imported from Weil/Bombieri and I did not re-derive it. `s3`: incremental test vs. principal minors 400/400; reflected pair 5/2, eigenvalues 9/2 and −1/2, innovation −9/8. |
| Collatz A.1 ⇔ Collatz (main_xxxi/FRONTIER l.39–46; SX-01) | CONFIRMED (trivially) | Forward: strong induction. Converse: from n > 2 the sole route to 1 is 8 → 4 → 2 → 1, so exact capture holds; for n ≠ 4, SX also fires at u = 8, since T²(8) = 2 < n. `s2` covers n ≤ 2·10⁵ and `s8` covers n ≤ 10⁵. The criterion is therefore a tautological restatement and carries no reductive content. SX-01's closed form is exact for u ≤ 20,000. |

## 4. Five further PROVED spine claims

| Claim | Verdict |
|---|---|
| Step 1: BBP identity, positive split, 0 < T_n < r_P(n+1)/15 ≤ (8n+1)⁻² | CONFIRMED (`s1`; analytic). |
| Step 2: LC-01–03 gcd/CRT selection, γ₁ = 2/15 | CONFIRMED for the CRT argument. The gcd identities are finite-checked to n ≤ 150, with only a partial analytic argument. |
| Step 2: LC-04 cofactor recurrence and R_{n,l} identity | CONFIRMED (`s1`; analytic). |
| Step 3: K_q spectrum sinc²(πh/(16q)) on 16∤h, positivity, \|K_q\| ≤ 15q | CONFIRMED (classical; the float check in `s8(d)` is a sanity check only). |
| Step 4: transport and near-pair bound | CONFIRMED (constants re-derived; BHP imported). |
| Extra: MH-01 / TF-01 2-adic law (load-bearing for RP-04 and MR-01) | COULD NOT CHECK the general proof. No exceptions in the exact finite tests. |
