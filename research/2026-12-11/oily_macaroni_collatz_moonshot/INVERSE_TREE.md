# OM-T — The leaky phase of the reciprocal Collatz Hamiltonian: a certified Hardy inequality, uniform inverse-tree flux x^0.8875, and the critical exponent a = 1

Status of this file: theorems OM-T1…OM-T5 are **PROVED LOCAL (computer-assisted)**: complete proofs below, depending on finite exact-integer certificates that are regenerated and re-verified by the scripts in this directory. OM-T6 is PROVED LOCAL from OM-T4 and inherited RCX-05. OM-T7 is CONJECTURED. Nothing here proves Collatz, and §6 proves that nothing in this file *can*: every statement holds verbatim for 5x+1, where the analogous conjecture is false.

Provenance. The 3-adic inverse-tree inequalities are Krasikov's (1989) difference inequalities in multiplicative form; Applegate–Lagarias (Math. Comp. 64 (1995) 427–438) solved them by linear programming up to level k = 9 (exponent 0.81) and Krasikov–Lagarias (Acta Arith. 109 (2003) 237–258, arXiv:math/0205002) reached x^0.84 "for sufficiently large x" at level 11. What is new in this packet, to the best of a non-exhaustive search: (i) the reformulation as a positive *sub-eigenvector of a min-linear operator*, solved by power iteration and certified in exact integers through level 16 (43 046 721 residue classes); (ii) the flux form OM-T2, which is uniform in the base point and valid for **every** X ≥ y with an explicit constant; (iii) the Cheeger and Hardy theorems OM-T3/OM-T4 for the SUCC reciprocal Hamiltonian, and the resulting phase picture OM-T6. No academic priority is claimed. An unrefereed 2026 preprint (Mazur) reportedly claims x^0.90; it was not obtained or verified here and nothing below depends on it.

## 0. Setting

T(x) = x/2 (x even), (3x+1)/2 (x odd). Vacuum {1,2}; interior V = {x ≥ 3}. For a > 0 put μ_a(x) = x^(-a). The pinned Collatz graph has one edge x → T(x) for each x ∈ V, with conductance μ_a(x). The children of y ∈ V are

    ch(y) = {2y} ∪ {(2y−1)/3 : y ≡ 2 (mod 3), y ≥ 5},      w(c|y) := μ_a(c)/μ_a(y),
    w(2y|y) = 2^(-a),      w((2y−1)/3 | y) = ω_a(y) := (3y/(2y−1))^a ∈ ((3/2)^a, (5/3)^a].

(The preimage of 2 other than 4 is 1, which is vacuum; (2y−1)/3 ≥ 3 exactly when y ≥ 5.) The pinned Hilbert space is H_a = ℓ²(V, μ_a) with functions extended by 0 to the vacuum, Cf(x) = f(Tx), D = I − C, and

    E_a(f) = ⟨Df, Df⟩ = Σ_{x∈V} μ_a(x) |f(x) − f(Tx)|²,      L_D = D*D.

‖Cf‖² = Σ_y μ_a(y) m_a(y) |f(y)|² with m_a(y) = Σ_{c∈ch(y)} w(c|y) ≤ 2^(-a) + (5/3)^a, so C, D, L_D are bounded for **every** a > 0. For a > 1 this is exactly the operator of RECIPROCA RCX-03…05 (which fixed a = 2). The novelty is to take a ≤ 1 seriously.

**OM-T0 (3-adic child lemma; elementary).** If y ≡ ρ (mod 3^k), y ≡ 2 (mod 3), then n = (2y−1)/3 satisfies n ≡ n₀(ρ) := ((2ρ−1)/3) (mod 3^(k−1)), where ρ is taken in [0, 3^k). *Proof.* y = ρ + 3^k t gives 3n = (2ρ − 1) + 2·3^k t. ∎ Hence n mod 3^k is one of the three *lifts* n₀ + j·3^(k−1), j = 0,1,2; which one depends on y mod 3^(k+1). All three lifts share n₀ mod 3 (k ≥ 2), so "n is a multiple of 3" is decided by ρ: it happens exactly when ρ ≡ 5 (mod 9).

**Definition (level-k subsolution).** Fix k ≥ 2 and a > 0. A function u : Z/3^k → [0,1] is an (a,k)-*subsolution* if u(ρ) = 0 for 3 | ρ, u(ρ) > 0 otherwise, and for every ρ

    u(ρ) ≤ F_{a,k}(u)(ρ) := 2^(-a) u(2ρ) + [ρ ≡ 2 mod 3]·(3/2)^a · min_{j=0,1,2} u(n₀(ρ) + j·3^(k−1)).

It has *margin* R ≥ 1 if R·u ≤ F_{a,k}(u). F is monotone, concave and positively homogeneous (a min-linear map); a positive subsolution exists iff its nonlinear Perron root is ≥ 1, which is how the scripts find candidates (damped power iteration). The search is float; **acceptance is exact**: u = U/2^36 with integer U, weights replaced by dyadic lower bounds W₂/2^25 ≤ 2^(-a), W₃/2^25 ≤ (3/2)^a that are themselves verified by big-integer powering (a = p/q: W₂^q·2^p ≤ 2^(25q), W₃^q·2^p ≤ 3^p·2^(25q)), and the 3^k inequalities checked in integer arithmetic with an explicit no-overflow bound (`om_core.verify_tree_certificate`, `inverse_tree_bigk.run`).

## 1. OM-T1 — Flux lemma

A *rooted tree* is a finite K ⊂ V with a point r ∈ K such that T(r) ∉ K and every x ∈ K reaches r by a forward orbit segment inside K. Put ∂⁺K = (T⁻¹(K) ∩ V) \ K.

**Theorem OM-T1.** Let u be an (a,k)-subsolution. For every rooted tree K with root r,

    Σ_{c ∈ ∂⁺K} μ_a(c)  ≥  u(r mod 3^k) · μ_a(r).

*Proof.* Induction on |K|. For each child c ∈ ch(r) ∩ K let K_c be the set of x ∈ K whose orbit segment to r passes through c. Because T(r) ∉ K, r is not a preimage of any point of K, so K \ {r} is the disjoint union of the K_c, each K_c is a rooted tree with root c (T(c) = r ∉ K_c), and ∂⁺K is the disjoint union of {c ∈ ch(r) : c ∉ K} and the ∂⁺K_c: a preimage p ∈ V of a point of K_c that lies in K has its orbit segment through c, hence lies in K_c. Therefore, using u ≤ 1 for children outside K and the induction hypothesis for children inside,

    Σ_{∂⁺K} μ ≥ Σ_{c∈ch(r)} u(c) μ(c) = μ(r) [ 2^(-a) u(2r) + [r ≡ 2 (3)] ω_a(r) u((2r−1)/3) ].

By OM-T0 the class of (2r−1)/3 is one of the three lifts, so its u-value is ≥ the minimum over lifts; and ω_a(r) ≥ (3/2)^a while u ≥ 0. The bracket is ≥ F_{a,k}(u)(r) ≥ u(r). The case |K| = 1 is the same computation with all children outside. ∎

Remark. This is max-flow/min-cut duality in disguise: u(r)μ(r) is a certified lower bound for every cut separating r from infinity inside its ancestor tree, with edge capacities μ_a.

## 2. OM-T2 — Uniform inverse-tree growth, for every X

For non-periodic y ≥ 3 and real X ≥ y let K_X(y) be the set of n such that some T^j(n) = y with 3 ≤ T^i(n) ≤ X for 0 ≤ i ≤ j (the ancestors of y reachable without leaving [3, X]).

**Theorem OM-T2.** Let u be an (a,k)-subsolution. For every non-periodic y ≥ 3 and every real X ≥ y,

    #{ n ∈ K_X(y) : X/2 < n ≤ X }  >  u(y mod 3^k) · (X/y)^a.

*Proof.* K_X(y) is a rooted tree with root y: T(y) ∈ K_X(y) would make y periodic. An odd child (2n−1)/3 of n ∈ K_X(y) is smaller than n and ≥ 3, hence in K_X(y); so ∂⁺K_X(y) ⊂ {2n : n ∈ K_X(y), n > X/2}. OM-T1 gives Σ_{n∈K, n>X/2} (2n)^(-a) ≥ u(y) y^(-a), and each term is < X^(-a). ∎

**Certified exponents** (exact receipts in `receipts/`; U is the integer certificate, SHA-256 of its little-endian int64 bytes recorded):

| level k | classes 3^k | exponent a | min live U / 2^36 | u at class 4 | verified |
|---|---|---|---|---|---|
| 11 | 177 147 | 21/25 = 0.84 | 5.74·10⁻³ | 2.64·10⁻² | exact int64 |
| 13 | 1 594 323 | 43/50 = 0.86 | 2.52·10⁻³ | see receipt | exact int64 |
| 14 | 4 782 969 | 87/100 = 0.87 | 1.64·10⁻³ | see receipt | exact int64 |
| 15 | 14 348 907 | 22/25 = 0.88 | 1.06·10⁻³ | 5.88·10⁻³ | exact int64 |
| 16 | 43 046 721 | 71/80 = 0.8875 | 6.92·10⁻⁴ | 3.88·10⁻³ | exact int64 |

**Corollary OM-T2′ (explicit, all X).** For every non-periodic y ≥ 3 with 3 ∤ y and every real X ≥ y,

    #{ n ≤ X : the orbit of n contains y }  >  6.92·10⁻⁴ · (X/y)^0.8875.

Every n ≥ 3 whose orbit reaches the vacuum passes through 4, so for every X ≥ 4

    #{ n ≤ X : n reaches 1 }  >  (266669174 / 2^36) · (X/4)^0.8875  >  3.88·10⁻³ · (X/4)^0.8875.

The level-11 row reproduces the Krasikov–Lagarias exponent 0.84 with a certificate that verifies in under a second; rows 13–16 are beyond the refereed record known to this packet, with the caveats stated in the provenance paragraph. The y-dependence is explicit and the bound has no "sufficiently large X". For 3 | y the tree is a single doubling ray and no power growth is possible.

OBSERVED (float, search output only — infeasibility above these values is **not** certified): the largest exponent at which the level-k power iteration finds a subsolution is 0.4366, 0.6113, 0.6891, 0.7336, 0.7608, 0.7826, 0.8032, 0.8168, 0.8295, 0.8418, 0.8531, 0.8630, 0.8725 for k = 2,…,14, lies in (0.8802, 0.8822) for k = 15, and is ≥ 0.8875 for k = 16 (certified side only). The increments (…, 0.0114, 0.0099, 0.0094, ≈0.009) decay slowly; whether the limit is 1 is Krasikov's conjecture (OM-T7). The k = 9 value 0.8168 exceeds Applegate–Lagarias' 0.8105 because they could only solve a truncated ("splitting") program at that level; the k = 11 value matches Krasikov–Lagarias' 0.84.

## 3. OM-T3 — A strong isoperimetric inequality on the Collatz graph

For finite S ⊂ V let c(∂S) = Σ_{x∈S, Tx∉S} μ_a(x) + Σ_{x∈V\S, Tx∈S} μ_a(x) (edges to the vacuum count), μ_a(S) = Σ_S μ_a.

**Lemma (signed subsolution ⇒ Cheeger).** Suppose U : V → [−1, 1] and h > 0 satisfy

    (★)   U(r) ≤ −h + Σ_{c∈ch(r)} w(c|r) U(c)      for every r ∈ V.

Then c(∂S) ≥ h·μ_a(S) for every finite nonempty S ⊂ V.

*Proof.* Split S into the connected components K of the induced graph; no edge joins two components, so c(∂S) = Σ_K c(∂K). In a functional graph a simple undirected path is a forward run followed by a backward run; hence a component contains at most one *exit* (a point r with T(r) ∉ S), and if it has one then every point of K reaches it inside K: K is a rooted tree and c(∂K) = μ(r) + μ(∂⁺K).

(i) Rooted tree. Claim: μ(∂⁺K) − hμ(K) ≥ U(r)μ(r). Induction on |K| with the decomposition of OM-T1:
μ(∂⁺K) − hμ(K) = −hμ(r) + Σ_{c∈ch(r)} [μ(c) if c ∉ K; μ(∂⁺K_c) − hμ(K_c) if c ∈ K] ≥ −hμ(r) + Σ_c μ(c)U(c) ≥ μ(r)U(r), using U ≤ 1, the induction hypothesis, and (★). Hence c(∂K) − hμ(K) ≥ μ(r)(1 + U(r)) ≥ 0.

(ii) No exit. Then T(K) ⊂ K, so K consists of a cycle Z (which would be a nontrivial Collatz cycle) and rooted trees K_c hanging from non-cycle children c of cycle points. With c*(z) ∈ Z the cycle-predecessor of z,
μ(∂⁺K) − hμ(K) ≥ Σ_{z∈Z} [ −hμ(z) + Σ_{c∈ch(z), c≠c*(z)} μ(c)U(c) ] ≥ Σ_{z∈Z} [ μ(z)U(z) − μ(c*(z))U(c*(z)) ] = 0,
by (i) for the hanging trees, (★) at each z, and the fact that c* permutes Z. ∎

So the inequality is unconditional: it does not assume the absence of cycles or divergent components.

**Theorem OM-T3.** Let u be an (a,k)-subsolution with additive slack c₀ ∈ (0,1): F_{a,k}(u)(ρ) ≥ u(ρ) + c₀ for every ρ with 3 ∤ ρ (for instance c₀ = (R₂ − 1)·min{u(ρ) : 3 ∤ ρ} when u has margin R₂ > 1). Then for every finite nonempty S ⊂ V

    c(∂S) ≥ h_a · μ_a(S),      h_a := c₀ · (1 − 2^(-a)) / (1 − 2^(-a) + (5/3)^a).

*Proof.* Put κ = h_a/(1 − 2^(-a)) = c₀/(1 − 2^(-a) + (5/3)^a) ≤ 1 and U(r) = u(r mod 3^k) if 3 ∤ r, U(r) = −κ if 3 | r. Check (★). If 3 | r the only child is 2r, also a multiple of 3: −κ = −h_a − 2^(-a)κ. If 3 ∤ r and r ≢ 5 (mod 9), all children are non-multiples of 3 and, as in OM-T1, Σ_c w(c|r)U(c) ≥ F_{a,k}(u)(r) ≥ u(r) + c₀ ≥ U(r) + h_a. If r ≡ 5 (mod 9), the odd child is a multiple of 3 (OM-T0) and contributes ω_a(r)(−κ) ≥ −(5/3)^a κ, while F_{a,k}(u)(r) = 2^(-a)u(2r) because all three lifts are dead; so Σ_c w U(c) ≥ u(r) + c₀ − (5/3)^aκ = U(r) + h_a, since c₀ = κ(1 − 2^(-a) + (5/3)^a). Apply the Lemma. ∎

Exact instances (`om_core.hardy_constants`, rational arithmetic, dyadic upper bounds for 2^(-a), (5/3)^a): a = 1/4 (k = 3): h ≥ 8.56·10⁻³; a = 1/2 (k = 4): h ≥ 3.40·10⁻³; a = 3/4 (k = 7): h ≥ 1.25·10⁻⁴. The dead-end doubling rays above multiples of 3 show h_a ≤ 1 − 2^(-a) for every a, so h_a → 0 linearly as a → 0 is unavoidable.

## 4. OM-T4 — Hardy inequality: the pinned Hamiltonian has a spectral gap for every 0 < a ≤ 0.84 (and at 0.86, 0.87, 0.88, 0.8875)

**Theorem OM-T4 (Cheeger ⇒ Hardy).** If c(∂S) ≥ hμ_a(S) for all finite S ⊂ V, then for every f ∈ H_a

    E_a(f) ≥ λ ‖f‖²,      λ = h² / (2Δ_a),      Δ_a = 1 + 2^(-a) + (5/3)^a.

Equivalently spec(L_D) ⊂ [λ, ∞) on the pinned space.

*Proof.* It suffices to treat real finitely supported f (density and boundedness of L_D; E and the norm split over real and imaginary parts). Put g = f². By the co-area formula over edges e = (x, Tx), x ∈ V, with f = 0 on the vacuum,
Σ_e c_e |g(x) − g(Tx)| = ∫₀^∞ c(∂{g > t}) dt ≥ h ∫₀^∞ μ_a({g > t}) dt = h‖f‖².
By Cauchy–Schwarz, Σ_e c_e |f(x)² − f(Tx)²| ≤ E_a(f)^(1/2) · (2 Σ_e c_e (f(x)² + f(Tx)²))^(1/2), and Σ_e c_e(f(x)² + f(Tx)²) = Σ_{x∈V} deg(x) f(x)² with deg(x) = μ_a(x)(1 + m_a(x)) ≤ Δ_a μ_a(x). Hence h‖f‖² ≤ (2Δ_a E_a(f))^(1/2)‖f‖. ∎ (This is the Dodziuk–Kendall argument; the content is OM-T3.)

**Theorem OM-T4′ (the exponent chain).** For every real a ∈ (0, 21/25] there is a level-k subsolution with margin, with c₀ ≥ c_min = 1.03·10⁻⁶ (exact rational in `receipts/inverse_tree_chain.json`). Consequently, for every real 0 < a ≤ 0.84 and every f ∈ ℓ²(V, x^(-a)),

    Σ_{x≥3} x^(-a) |f(x) − f(Tx)|²  ≥  λ(a) Σ_{x≥3} x^(-a) |f(x)|²,
    λ(a) = h(a)²/(2Δ_a),      h(a) = c_min (1 − 2^(-a)) / (1 − 2^(-a) + (5/3)^a).

*Proof.* A certificate (k, a₀, u) verified with total margin R = R₁R₂ for the dyadic weights at a₀ remains a subsolution with margin R₂ for every real a′ with 2^(-a′) ≥ W₂/(2^25 R₁) and (3/2)^(a′) ≥ W₃/(2^25 R₁): both weights at a′ are then at least R₁⁻¹ times the certified ones and F is linear in the weights. This set is an interval [P_lo/2000, P_hi/2000] ∩ (0, ∞) computed by exact integer comparisons (`om_core.validity_interval`). `inverse_tree_chain.py` builds 16 nodes (levels 4–11) whose intervals overlap consecutively, start at P_lo ≤ 0 and end at 1680/2000; each node is verified by the stdlib routine `verify_tree_certificate_margin`. Apply OM-T3 and OM-T4 with c₀ = (R₂ − 1)·min u ≥ c_min. ∎

The single certificates at a = 0.86, 0.87, 0.88, 0.8875 (levels 13–16) have positive exact slack (receipts: `min_slack`), so OM-T3/OM-T4 also hold at those four exponents (with smaller constants); the chain was not extended beyond 0.84 only for cost reasons.

Two-sided remark (rigorous upper bound). Testing E_a on functions supported on a dead-end doubling ray {3·2^j} gives inf spec(L_D) ≤ (1 − 2^(-a/2))² for every a > 0. So in the certified range λ(a) ≤ inf spec ≤ (1 − 2^(-a/2))²; the certified constants are far from sharp (finite-aperture floats in `receipts/spectral_bottom_observed.json`, OBSERVED, sit between the two and are not evidence of a sharp transition at accessible sizes).

## 5. OM-T5 — What the gap means: uniform Green bound and loss of Collatz information

Let e_x = δ_x/μ_a(x)^(1/2). For a in the certified range (0 < a ≤ 0.84, or a ∈ {0.86, 0.87, 0.88, 0.8875}):

1. **Uniform pointwise resolvent bound.** ⟨e_x, L_D⁻¹ e_x⟩ ≤ 1/λ(a) for *every* x ≥ 3 — with no hypothesis on the orbit of x. Equivalently cap_a(x) := inf{E_a(f) : f(x) = 1} ≥ λ(a) μ_a(x) > 0.
2. **The Green criterion is specific to a > 1.** RCX-04's identity G_a(x) = x^(-a) Σ_{j<τ_x} (T^j x)^a, and "Collatz ⇔ G_a finite everywhere", are theorems for a > 1 (they use summability of μ_a to make ancestor indicators admissible). In the certified range the true Green function is bounded by 1/λ(a) even at a hypothetical x that never reaches the vacuum: the path sum is only an upper bound, because current also escapes through the ancestor tree to infinity. A finite Green function at such a carries no information about termination.
3. **No vacuum degeneracy to count.** ker L_D = 0 and no weak component has finite μ_a-mass: a component Q ≠ the root component with μ_a(Q) < ∞ would give 1_Q ∈ H_a with E_a(1_Q) = 0. (Independently, OM-T2 shows Σ_{n∈K_X(y)} n^(-a) → ∞ for every non-periodic y with 3 ∤ y.) RCX-03's "dim ker = number of components" cannot be transported into the certified range (conjecturally: below a = 1).

## 6. OM-T6 — Phase structure, and why this file cannot prove Collatz

**Theorem OM-T6.**
(a) *Confined phase, a > 1* (inherited: RECIPROCA RCX-03/04/05, proved there for general a > 1): μ_a is finite; dim ker L = number of weak components; G_a(x) < ∞ ⇔ x reaches the vacuum; inf spec(L_D) = 0 unconditionally (no gap), because of the Mersenne rail 2^m − 1 → 3^m − 1.
(b) *Leaky phase, 0 < a ≤ 0.84 and a ∈ {0.86, 0.87, 0.88, 0.8875}* (OM-T4): spectral gap, uniformly bounded Green function, every component of infinite mass, no Collatz information in kernel or Green function.
(c) *No level-k margin subsolution exists for any a > 1.* It would give a gap by OM-T3/OM-T4, contradicting (a). (Also immediate from OM-T2 and the trivial count ≤ X.)
(d) *Detection and coercivity are complementary:* no power weight x^(-a) in the certified ranges is simultaneously able to detect connected components (needs a > 1) and coercive (proved for a ≤ 0.84). ∎

The exponent a = 1 is singled out three ways, all exact identities:
- Σ_{x≤X} x^(-a) converges iff a > 1 (normalizable vacuum);
- forward annealed multiplier: over a complete residue system mod 2^m the mean of (3^s/2^m)^a is ((1+3^a)/2^(1+a))^m, which is < 1 iff 0 < a < 1, = 1 at a = 1;
- backward mean weight: averaging m_a(y) over y mod 3 at infinity gives 2^(-a) + (1/3)(3/2)^a, which is ≥ 1 iff a ≤ 1 (or a ≥ 2), = 1 at a = 1.
The last two are the same statement as 3 + 1 = 2² (BOUNDARIES.md OM-B3): first-moment criticality of 3x+1, i.e. the variance rail.

**Hostile control (decisive).** Every definition and proof in §§0–5 is valid for T₅(x) = (5x+1)/2 on odd x with 3 replaced by 5 (children: 2y, and (2y−1)/5 when y ≡ 3 mod 5; weights 2^(-a) and ≥ (5/2)^a; dead classes 5 | y). `probe.py` section G certifies exact subsolutions for 5x+1 at levels 2–4 (exponents 0.25, 0.29, 0.33; OBSERVED thresholds 0.258, 0.298, 0.333). So 5x+1 also has a leaky phase with a Hardy inequality — while 5x+1 has at least three positive cycles (verified in the same section) and, conjecturally, divergent orbits. **Therefore no argument that uses only OM-T1…OM-T6 can prove Collatz.** These theorems are about the backward tree, which is supercritical for every multiplier; Collatz is about the forward orbit.

## 7. OM-T7 — Conjecture and next falsification opportunities

**CONJECTURED here (gap transition).** inf spec(L_D^(a)) > 0 for every 0 < a < 1. *Update:* the sibling draft #883 (FLUX.md Z1–Z6, round 2) states a proof of exactly this for the unpinned operator, with gap ≥ c(1−b)^9, using Tao's Proposition 1.14; that proof was not audited in this packet, so the status here stays CONJECTURED pending that audit, and the certified range above stands independently of it. By (c) this is sharp. It implies Krasikov's conjecture that the level-k exponents tend to 1 is *consistent*, and is implied by it via OM-T3/OM-T4 together with a chain. Falsification: an exact finite S with c(∂S)/μ_a(S) below any proposed h, or an a < 1 at which the min-linear Perron root stays < 1 for all k (not decidable by finite computation; the observed increments through k = 16 neither stall nor accelerate).

**OPEN.** Whether the true bottom of the spectrum is continuous at a = 1, and the nature of the spectrum at a = 1 itself.

**What would change the verdict for Collatz.** Not a better exponent. One needs a statement in the confined phase (a > 1), where the Mersenne rail forbids coercivity and only pointwise information survives; SELECTED_ORBIT.md and GREEN.md are aimed there.

## 8. Reproduction

    python probe.py                       # stdlib; small-level certificates, OM-T1 replay on actual integers, Hardy constants
    python inverse_tree_bigk.py 15 22 25  # numpy; ~2 min, ~1.5 GB; writes receipts/inverse_tree_k15_a22_25.json
    python inverse_tree_bigk.py 16 71 80  # numpy; ~9 min, ~2.5 GB; writes receipts/inverse_tree_k16_a71_80.json
    python inverse_tree_chain.py          # numpy proposes, stdlib verifies; ~1.5 min; writes receipts/inverse_tree_chain.json

The vectors for k ≥ 10 are not committed (up to 344 MB); the runs are deterministic and the receipts hold their SHA-256. A sceptical reader should re-derive OM-T0 and the two-line verification loop independently rather than trust these scripts; `probe.py` additionally checks OM-T2 against brute-force ancestor counts for 24 base points and 5 heights each.
