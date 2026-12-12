# OM-G — The confined phase (a > 1): ultrametric Green kernel and an exact stratification joining the variance rail to the Mersenne rail

Setting: the pinned form of RECIPROCA RCX-03/04 with μ(x) = x^(-a), a > 1 (RCX fixed a = 2). R_x = Σ_{j<τ_x} (T^j x)^a is the path resistance to the vacuum {1,2} (τ_x = first entry time), G_a(x) = μ(x) R_x. Status: PROVED LOCAL (elementary, exact); OM-G1 is the standard tree-Green-kernel fact in this model, recorded because it upgrades RCX-04 from the diagonal to the full kernel.

## OM-G1 — The pinned Green kernel is the ultrametric kernel of the Collatz tree

Let S ⊂ {x ≥ 3} be finite and forward-closed (x ∈ S, T(x) ≥ 3 ⇒ T(x) ∈ S) with every point reaching the vacuum, and let A be the Gram matrix of E_S(f) = Σ_{x∈S} μ(x)|f(x) − f(Tx)|² (f = 0 on the vacuum). For x, y ∈ S let x∧y be the first common point of the two forward paths (the *meet*), and K(x,y) := Σ_{z ∈ path(x) ∩ path(y)} z^a = R_{x∧y} (0 if the paths only meet in the vacuum).

**Theorem.** A·K = I. Equivalently, in the normalized basis e_x = δ_x/μ(x)^(1/2),

    ⟨e_x, L_S⁻¹ e_y⟩ = (μ(x)μ(y))^(1/2) · R_{x∧y},

and K is ultrametric: K(x,y) ≥ min(K(x,w), K(w,y)) for all w.

*Proof.* Fix y and put f(x) = K(x,y). Then f(x) − f(Tx) = x^a·[x ∈ path(y)], so for any g, E_S(g,f) = Σ_{x∈path(y)} (g(x) − g(Tx)) = g(y) by telescoping to the vacuum. Ultrametricity: path(x) ∩ path(y) ⊇ path(x) ∩ path(w) ∩ path(y), and the three pairwise intersections are nested tails of one path, two of which coincide. ∎

For a > 1 the same formula gives the Green kernel of the infinite pinned operator on the root basin, by RCX-04's argument (the minimizer is constant on ancestor sets, which are admissible because μ is summable). Receipt: probe section E verifies A·K = I and the ultrametric inequality in exact rationals on the forward closure of {3,…,24}.

Consequence. All pointwise information in the confined phase is tree-metric information: two states interact exactly through the resistance of their common future. The reciprocal Hamiltonian in this phase is a hierarchical (ultrametric) model, with hierarchy depth R. This is an exact structural statement, not a bound.

## OM-G2 — Stratification by odd-step count: one formula from the variance rail to the Mersenne rail

For x reaching the vacuum let s(x) be the number of odd terms ≥ 3 on its path, and define

    Γ₁(a) = 1 + 3^a/(2^a − 1),      Γ_s(a) = 1 + (3/2)^a Γ_{s−1}(a),

so Γ_s(a) = (3/2)^(a(s−1)) Γ₁ + ((3/2)^(a(s−1)) − 1)/((3/2)^a − 1); for a = 2: Γ_s = (24/5)(9/4)^(s−1) − 4/5 (4, 10, 47/2, …).

**Theorem.** (i) For every x with s(x) = s ≥ 1,

    G_a(x) ≤ Γ_s(a) · ∏_{odd x_i ≥ 3 on the path} (1 + 1/(3x_i))^a ≤ Γ_s(a) · ∏_{j=1}^{s} (1 + 1/(6j+3))^a = Γ_s(a)·O(s^(a/6)).

(ii) Sharpness: lim sup_{x→∞, s(x)=s} G_a(x) = Γ_s(a). For s(x) = 0 (powers of two times nothing odd), G_a(x) < 2^a/(2^a − 1).

*Proof.* (i) Let x be odd with next odd iterate y = (3x+1)/2^k (k ≥ 1). The path from x is x, then (3x+1)/2^i for 1 ≤ i < k, then the path of y; if y = 1 the halvings stop at 4, i.e. i ≤ k − 2. Hence

    G_a(x) = 1 + (3 + 1/x)^a c + ((3 + 1/x)/2^k)^a G_a(y),   c = Σ_{i=1}^{k−1} 2^(-ia)  (or Σ_{i=1}^{k−2} if y = 1, with G_a(1) := 0).

Pull out (1 + 1/(3x))^a ≥ 1: G_a(x) ≤ (1 + 1/(3x))^a [1 + 3^a c + (3/2^k)^a G_a(y)]. For s = 1 the bracket is < 1 + 3^a/(2^a − 1) = Γ₁. For s ≥ 2, by induction G_a(y) ≤ Π(y)Γ_{s−1} with Π(y) ≥ 1 the product for y, and

    1 + 3^a c + (3/2^k)^a Γ_{s−1} = Γ₁ + 3^a 2^(-ka) (Γ_{s−1} − 2^a/(2^a − 1)) ≤ 1 + (3/2)^a Γ_{s−1} = Γ_s,

because Γ_{s−1} ≥ Γ₁ > 2^a/(2^a−1) makes the left side decreasing in k, with value Γ_s at k = 1. For even x = 2^j·o, G_a(x) is a convex combination-type average of 2^a/(2^a − 1) and G_a(o) and the bound persists. The second inequality in (i): the odd x_i are distinct odd integers ≥ 3.
(ii) Take j = 3^(s−1)·(odd), u = (2^j + 1)/3^s (an integer by LTE: ν₃(2^j + 1) = 1 + ν₃(j)) and x = 2^s u − 1. Then T^i(x) = 3^i 2^(s−i) u − 1 is odd for i < s and T^s(x) = 3^s u − 1 = 2^j: exactly s odd steps, all with k = 1 except the last, which lands on a power of two. All corrections are O(1/x), so G_a(x) → Γ_s. ∎

Reading. s = 1 is the variance rail V_n = (4^n − 1)/3 of CONVOLUTIONIS/RECIPROCA (G₂ → 4 = Γ₁(2)). The extremal family for general s is a Mersenne rise of length s − 1 glued onto the variance rail. So **the low-susceptibility rail and the hostile rail of the campaign brief are the two ends of one exact stratification**, and the susceptibility is controlled by a single arithmetic quantity:

    G_a(x) ≤ C_a · s(x)^(a/6) · (3/2)^(a·s(x)).

This is a pointwise, non-uniform coercivity statement of the kind RCX-05 asked for; it is conditional on reaching the vacuum only through the definition of s(x) (for a non-terminating x both sides are infinite). It is **not** progress toward finiteness: s(x) < ∞ is the conjecture. Its use is as a calibration — any proposed supersolution F(x) ≥ x^a + F(Tx) must grow at least like x^a Γ_{s(x)}(a) along the extremal family (ii), i.e. like x^a (3/2)^(a s(x)).

Receipts: probe section E checks (i) in exact rationals for a = 1, 2, 3 and all 3 ≤ x ≤ 20000, the closed form, and the family (ii) for s ≤ 5 (x·(G/Γ_s − 1) stays bounded: 0.5, 0.9, 1.21, 1.45, 1.62).

## OM-G3 — Remark: two mechanisms, two diagnostics (elementary)

The *unpinned* path sum Ĝ_a(x) = Σ_{j≥0} (x_j/x)^a ∈ (0, ∞] is infinite for every positive integer (a bounded orbit is eventually periodic and revisits its cycle forever; a divergent one has x_j → ∞). The *multiplier* series Σ_j (3^(s_j)/2^j)^a, a functional of the parity word alone, converges for any orbit ending in a positive cycle — trivial or not — because a positive cycle has 3^s < 2^l, and diverges along a divergent orbit (there 3^(s_j)/2^j ≥ x_j/(x·O(j^(1/6))) by the residue product, and fewer than J^(1/6) of the first J distinct values lie below J^(1/6)). Pinned finiteness therefore tests "reaches {1,2}", multiplier summability tests "does not diverge". The two exceptional doors of the campaign brief (nontrivial cycles; divergence) are separated by which of these two finite/infinite diagnostics fails, and neither diagnostic is estimable without the selected orbit.
