# OM-S — Selected-orbit information theorems: window separation, the growth–complexity uncertainty relation, and shadowing bounds

Everything here is about **one actual integer trajectory**. No ensemble, no Haar average, no density. Status: OM-S1 is CLASSICAL (finite parity bijection: Terras 1976, Everett 1977; 2-adic form Bernstein–Lagarias 1996) in the difference form used below; OM-S2…OM-S5 are PROVED LOCAL, elementary consequences whose formulation as constraints on the *factor complexity* of a parity sequence was not found in a non-exhaustive literature search (no priority claim). OM-S6 states exactly why these cannot finish the problem.

Notation: T as in INVERSE_TREE.md, extended to all integers; x_j = T^j(x); u = u(x) = (x_j mod 2)_{j≥0} the parity sequence; s_j = number of odd steps among the first j; θ = log₂3; γ₀ = log₂(3/2) = 0.58496…; p_u(n) = number of distinct length-n factors (windows) of u.

## OM-S1 — LCE identity and exact difference transport (CLASSICAL chart)

For integers x ≠ y let λ = ν₂(x − y). Then the parity sequences of x and y agree for exactly the first λ steps, and for 0 ≤ j ≤ λ

    T^j(x) − T^j(y) = 3^(s_j) (x − y) / 2^j,

where s_j is the common number of odd steps. In particular T^λ(x) − T^λ(y) is odd.

*Proof.* If x ≡ y (mod 2) both take the same branch and T(x) − T(y) = 3^b(x − y)/2 with b the common parity; the valuation drops by exactly one. Induct; when the difference is odd the parities differ. ∎

The longest common extension of the windows at positions i, j of one orbit is therefore **LCE(i,j) = ν₂(x_i − x_j)**: the 2-adic place reads the future, exactly.

## OM-S2 — Chronological window separation (PROVED LOCAL)

**Theorem.** Let x_i ≠ x_j be two values on integer trajectories (the same or different, any signs) with |x_i − x_j| < 2^n. Then the length-n parity windows starting at x_i and at x_j are different. In particular all orbit values in an interval of length 2^n — e.g. all values in [0, 2^n) — carry pairwise distinct n-windows.

*Proof.* Equal n-windows force 2^n | x_i − x_j by OM-S1. ∎

This is the precise form of "the retained chronological information": an integer of height < 2^n is reconstructed by its next n parities, so the orbit cannot reuse a window before it has left the scale at which the window was written. It is where integrality and the Archimedean size of the *same* number meet; it is false for 2-adic integers at large (there is no size) and it degrades by the denominator for rationals.

## OM-S3 — Orbit counting is dominated by factor complexity (PROVED LOCAL)

Let x ≥ 1 have an unbounded trajectory. Its values are pairwise distinct (a repetition would make it periodic, hence bounded), so x_j → ∞. Put N_x(X) = #{j ≥ 0 : x_j < X}.

**Theorem.** For every n ≥ 1,

    p_u(n)  ≥  N_x(2^n)  ≥  ⌊ (n − log₂(x+1)) / γ₀ ⌋ + 1.

*Proof.* The first inequality is OM-S2. For the second, T(y) + 1 ≤ (3/2)(y + 1) for every y ≥ 0 (equality on odd y), so x_j + 1 ≤ (3/2)^j (x+1), and x_j < 2^n whenever j·γ₀ ≤ n − log₂(x+1). ∎

**Corollary OM-S3a (a class of exceptional trajectories excluded).** If the trajectory of a positive integer is unbounded, its parity sequence satisfies lim inf p_u(n)/n ≥ 1/γ₀ = 1.7095…. Hence **no divergent Collatz trajectory has a parity sequence that is Sturmian, quasi-Sturmian (p(n) ≤ n + C), or of any type with lim inf p(n)/n < 1.7095** — e.g. the period-doubling sequence (p(n) ≤ 5n/3), or any binary coding of an irrational rotation by one interval (p(n) = n + 1). Eventually periodic sequences are the classical case p bounded.

Scope. Low complexity is a genuine restriction only because γ₀ < 1: aperiodicity alone gives p(n) ≥ n + 1 (Morse–Hedlund). The theorem says a divergent 3x+1 orbit must display at least 71% more windows than the minimum, at every scale, forever.

## OM-S4 — The growth–complexity uncertainty relation (PROVED LOCAL)

For an unbounded trajectory let γ̄ = lim sup_j (log₂ x_j)/j (growth, bits per step) and κ = lim inf_n p_u(n)/n (complexity rate, windows per bit); let d̄ = lim sup s_j/j be the upper density of odd steps.

**Theorem.** (i) γ̄ · κ ≥ 1, with the convention that γ̄ = 0 forces κ = ∞ (p_u(n)/n → ∞).
(ii) γ̄ ≤ θ d̄ − 1 ≤ γ₀, hence κ ≥ 1/(θ d̄ − 1).
(iii) h_top(u) := lim (log₂ p_u(n))/n ≥ lim sup_n (log₂ N_x(2^n))/n: an orbit that climbs so slowly that it has ≥ X^ε values below X needs a parity sequence of positive topological entropy ≥ ε.

*Proof.* (i) Given ε > 0 choose j₀ with x_j ≤ 2^((γ̄+ε)j) for j ≥ j₀. All j with j₀ ≤ j < n/(γ̄+ε) have x_j < 2^n, so p_u(n) ≥ N_x(2^n) ≥ n/(γ̄+ε) − j₀ − 1. (ii) x_j = 3^(s_j) 2^(−j) x ∏ (1 + 1/(3x_i)), the product over odd x_i with i < j (classical: each odd step multiplies by (3 + 1/x_i)/2). The odd x_i are distinct positive odd integers, so the product is at most ∏_{l≤s_j}(1 + 1/(3(2l−1))) = O(s_j^(1/6)), and log₂x_j ≤ θs_j − j + log₂x + O(log j). (iii) is OM-S3 again. ∎

Reading. Divergence needs d̄ ≥ 1/θ = log₃2. A trajectory diverging at the *critical* density (sub-exponential growth) must have super-linear factor complexity; a linearly complex one (p(n) ≤ Cn) must have d̄ ≥ (1 + 1/C)/θ, e.g. C = 2 forces d̄ ≥ 0.946 and C = 3 forces d̄ ≥ 0.841. "Slow escape is expensive in windows; cheap windows force fast escape." Meanwhile the prefix u[0,n) has Kolmogorov complexity ≤ log₂x + O(log n), since it is computed from x. So a divergent trajectory would be an algorithmically trivial sequence that is combinatorially rich and biased — the arithmetic version of the oily-macaroni picture (information separated, not destroyed), now with a proved inequality attached. It is an obligation on a hypothetical counterexample, not a contradiction.

## OM-S5 — Universal cylinder transport and the shadowing bound (PROVED LOCAL; classical in substance)

**Cylinder transport.** For any integer z₀, m ≥ 0 and integer t: T^m(z₀ + 2^m t) = T^m(z₀) + 3^(s_m(z₀)) t. (OM-S1 with y = z₀.) The prompt's alternating capture is z₀ = 1 (T^(2n)(1 + 4^n t) = 1 + 3^n t); the Mersenne rail is z₀ = −1, m = n, t = 1.

**Shadowing bound.** Let w be a word of length l with s ones, a = 2^l, g = 3^s, c = P_w(3), and x_* = c/(a − g) its periodic 2-adic realizer (CONVOLUTIONIS CN-05). If an integer x follows w^r (its first lr parities are r copies of w) then

    (a − g)·x − c ≡ 0  (mod 2^(lr)),

so either x = x_* is an integer periodic point, or 2^(lr) ≤ |(a − g)x − c| < 3^l(|x| + 1), i.e.

    lr < l·θ + log₂(|x| + 1).

*Proof.* T^(l)(x) = (g x + c)/a on the cylinder of w; iterating, a^r T^(lr)(x) = g^r x + c(a^r − g^r)/(a − g), so (a − g)x − c ≡ 0 mod a^r because g is odd. For the size, |a − g| ≤ 3^l and 0 ≤ c ≤ 3^l − 2^l. ∎

So a positive integer can shadow *any* periodic itinerary — the rising run 1^∞ (realizer −1), the negative cycles (110)^∞ ↔ −5 and the length-11 cycle through −17, any non-integral rational cycle — for at most log₂(x+1) + O(l) steps. The bound is sharp: x = 2^n − 1 follows 1^n and x = 8^n − 5 follows (110)^n and not (110)^(n+1) (probe section C). Applied along an orbit at time j it reads lr < lθ + log₂(x_j + 1): **every expanding pattern must be re-bought with fresh height.** The capture criterion of CONVOLUTIONIS CN-03 (x < 1 + 4^n and (10)^n ⇒ x = 1) is the case w = 10; the general statement answers the prompt's question — every periodic word admits the analogous capture/compression certificate, and none of them is specific to the trivial cycle.

## OM-S6 — Hostile controls and the exact residual (BOUNDARY)

- **Negative integers / 3x−1.** OM-S1…S5 hold with |x|. The three known negative cycles are periodic, so OM-S3 is silent, as it must be.
- **5x+1.** OM-S1, OM-S2 and p_u(n) ≥ N_x(2^n) hold verbatim (probe section B checks them on the orbits of 7 and 9, which appear to diverge). The rate becomes 1/log₂(5/2) = 0.756 < 1, weaker than aperiodicity: for 5x+1 the complexity bound is vacuous. The content of OM-S3 for 3x+1 comes exactly from 3/2 < 2 — each step reads one binary digit while height grows by at most 0.585 bits.
- **2-adic non-integers.** No Archimedean size, no statement. A Sturmian word has a perfectly good 2-adic realizer; the probe exhibits one whose least residues mod 2^m have full bit-length at m = 50…400 (OBSERVED), as OM-S3 demands.

**Residual problem (named, OPEN).** OM-S3/OM-S4 are *lower* bounds on symbolic complexity forced by divergence. A contradiction needs an *upper* bound on the factor complexity of the parity sequence of a positive integer — some rigidity saying an integer cannot keep producing new windows at linear rate ≥ 1.71. Generic expectation is the opposite (parity sequences of integers look complex until they hit the vacuum), and 5x+1 shows no such bound can come from the affine/2-adic structure alone. Any proposed entropy or information law for Collatz should be tested against this: if it is compatible with p(n) ≥ 1.71n and bias ≥ log₃2 it does not exclude divergence.

**Discriminating probe, executed (OBSERVED; `tightness_probe.py`, receipt `receipts/tightness_probe.json`).** For the 229 odd x < 2^20 with shortened stopping time ≥ 100, at the mid scale n* = ⌈log₂τ⌉ + 2 (τ = path length): the window richness p(n*)/τ has median 0.91 and minimum 0.82 (near the maximum possible), only a median 19% (maximum 33%) of the path lies below 2^(n*), and p/N has minimum 2.64 and median 5.0. So on real long survivors OM-S3 is never close to equality: actual trajectories are window-rich far beyond what separation forces. **Verdict (PRODUCTIVE FAILURE):** the complexity relation gives no leverage against random-looking survivors and is retired as a route to a contradiction; it stands as a proved exclusion filter for *structured* divergence mechanisms (Sturmian, low-complexity substitutive, slow-growth zero-entropy), which is the class OM-S3a/OM-S4 actually removes.

Next falsification opportunity: a claimed divergent mechanism or symbolic model whose parity language has lim inf p(n)/n < 1/(θd̄ − 1) is refuted by OM-S4 without further analysis.
