# OM-B — Boundaries: what cannot work, what is special about 3, and where the conjecture actually lives

These are BOUNDARY results in the sense of the campaign doctrine: proved impossibility statements, each with a receipt, each closing a family of proof strategies and naming the replacement. Status: PROVED LOCAL (elementary) unless marked.

Family notation: for odd z ≥ 1, T_z(x) = x/2 (x even), (zx+1)/2 (x odd); T = T₃. For a parity word w, P_w(z) is the CONVOLUTIONIS polynomial, 2^m T_z^m(x) = z^s x + P_w(z).

## OM-B1 — No finite-place monotone Lyapunov function; descent certificates are full-depth

**Theorem.** Let M ≥ 1 and F : ℕ → ℝ be of the form F(x) = Φ(x mod M, x) where, for each residue class, Φ(ρ, ·) is strictly monotone in its second argument (all increasing, or all decreasing; e.g. F(x) = φ(x mod M)·x^q with φ > 0 and q ≠ 0, or any weight depending on finitely many 2-adic and 3-adic digits times a monotone function of size). Then for every K ≥ 1 there are infinitely many x with

    F(T^j(x)) > F(x)   for all 1 ≤ j ≤ K.

In particular F is not non-increasing along T, nor along T^K, nor along any stopping rule that stops within a bounded number of steps.

*Proof.* Write M = 2^e M′ with M′ odd. Increasing case: x = 2^m u − 1 with m = K + e and M′ | u. Then T^j(x) = 3^j 2^(m−j) u − 1 for j ≤ m, so T^j(x) ≡ −1 (mod M) for 0 ≤ j ≤ K, and T^j(x) > x; F compares two points of the same class with larger size. Decreasing case: x = 2^m M′, T^j(x) = 2^(m−j) M′ ≡ 0 (mod M) and smaller. Infinitely many u. ∎

**Corollary (full-depth principle).** If F reads only the lowest e(x) binary digits of x, a fixed odd modulus M′, and size monotonically, then F fails on x = 2^m u − 1 whenever e(x) ≤ m − K. Any certificate of descent that works for all x must therefore read at least log₂(x) − O(1) binary digits of infinitely many x: **there is no bounded-precision, place-local, or "coarse arithmetic observation" Lyapunov function, at any finite 2-adic × 3-adic resolution.** This sharpens RECIPROCA RCX-05 (which excluded pure powers x^q) and is the exact reason the stopping time is the only known descent certificate: it reads all the bits.

Receipt: probe section D (moduli up to 2^10·3^5·5·7, horizons 5 and 40; same construction for 5x+1 through the fixed point −1/3). Replacement: certificates must be adaptive in depth ≥ log₂x — which is precisely the regime where the short-box problem (SUPERSTITUM ST-05/ST-08) lives.

## OM-B2 — The z-blindness ledger

A proof of Collatz must use something that is false for 5x+1 (three positive cycles: {1,3,8,4,2}, {13,…}, {17,…}; conjecturally divergent orbits) and false for 3x+1 on negative integers (cycles through −1, −5, −17). Audit of the present apparatus:

| structure | holds for 5x+1? | holds on negative integers? | source |
|---|---|---|---|
| affine word identity, parity bijection mod 2^m, 2-adic conjugacy | yes | yes | classical; CN-01 |
| marked adelic unitary, product formula ∣A′∣_∞∣A′∣₂∣A′∣_z = 1 | yes (place z) | yes | RCX-01 |
| history shift unitary, U*NU = T(N) | yes | yes | RCX-02 |
| vacuum theorem dim ker L = #components (a > 1) | yes — and the answer is ≥ 3 | yes — and the answer is ≥ 3 | RCX-03 |
| Green identity G = x^(-a) Σ path (a > 1) | yes | yes | RCX-04 |
| no uniform gap (a > 1), rising rail | yes (rail through −1/3) | yes | RCX-05, OM-B1 |
| survivor pressure / stopping-density exponent | analogue with z-dependent constants | sign-blind (word statistics) | ST-01…03; classical Terras–Everett–Lagarias |
| window separation, p_u(n) ≥ N_x(2^n) | yes (rate 0.756, vacuous) | yes | OM-S2/S3 |
| inverse-tree subsolutions, Cheeger, Hardy (a < 1) | **yes — certified** | n/a (backward tree of positives) | OM-T, probe G |
| pair-sum conservation, block-sum rule with 4^m | **no** | yes | OM-B3 |
| trivial cycle at 1, variance rail = inverse rail | only z = 2^k − 1; rail identity only z = 3 | — | CN-03, OM-B3 |
| rate γ₀ = log₂(z/2) < 1 (one bit read per step exceeds growth) | **no** | yes | OM-S3 |
| log-drift ½log₂z − 1 < 0 | **no** | yes | classical |

**Verdict (PROVED by the receipts in probe sections B, D, G).** Every operator-theoretic statement so far in the SUCC × FUCC Collatz thread (#879–#881 and OM-T) is z-blind or sign-blind. The z = 3-specific facts are exactly three, and all are *first-moment* facts: 3 + 1 = 2², 3 < 4, 3/2 < 2. None of them is positivity-specific. **No currently formulated instrument in the repository distinguishes the positive integers from the negative integers.** That is the precise location of the missing constraint asked for in §VI of the campaign brief; OM-B4 records the one place where sign enters.

## OM-B3 — First-moment criticality: the variance rail is the statement 3 + 1 = 2²

**Theorem.** For odd z ≥ 1 and m ≥ 0:
1. Σ_{w∈{0,1}^m} z^(s(w)) = (1 + z)^m. Hence the mean of the multiplier z^s/2^m over a complete residue system mod 2^m is ((1+z)/4)^m: it equals 1 for all m **iff z = 3**.
2. T_z(2k−1) + T_z(2k) − ((2k−1) + 2k) = (z − 3)(2k − 1)/2. So T conserves the sum on every pair {2k−1, 2k} iff z = 3; equivalently T(x) = x − (−1)^x ⌈x/2⌉, i.e. T = T₁ + x·[x odd] where T₁(x) = ⌈x/2⌉ is the pure-signal unwrap of CN-01.
3. (Block-sum rule, z = 3.) For every t, Σ_{r=0}^{2^m−1} T^m(r + 2^m t) = M_m + 4^m t, M_m := Σ_{r<2^m} T^m(r). The coefficient 4^m = Σ_w 3^(s(w)) is the partition function of item 1 and 3V_m + 1 for the variance rail V_m = (4^m − 1)/3.
4. The binary second-moment recursion V ↦ 4V + 1 is an inverse rail of a fixed point of the accelerated map of T_z iff z = 3 (z·V_n + 1 = 4^n for all n forces z = 3).
5. Annealed exponent window: λ_z(a) := (1 + z^a)/2^(1+a) is the mean of (z^b/2)^a over a fair parity bit. λ₃(a) < 1 iff 0 < a < 1 and λ₃(1) = 1; λ₁(a) < 1 for all a > 0; λ_z(a) > 1 for all a > 0 when z ≥ 5.

*Proof.* 1: binomial theorem. 2: T_z(2k−1) + T_z(2k) = (z(2k−1)+1)/2 + k. 3: T^m(r + 2^m t) = T^m(r) + 3^(s_m(r)) t (OM-S5), sum over r and use 1. 4, 5: direct. ∎

Interpretation (kept separate from the theorem). The "load-bearing discovery" of the campaign brief — observer covariance (4^n − 1)/3 = inverse Collatz rail — is the same arithmetic fact as "3x+1 is the unique zx+1 map whose multiplier has mean exactly one": the binary aperture carries second moment 4 per bit, and 3 + 1 = 4. It places 3x+1 exactly on the boundary between the trivially convergent z = 1 and the supercritical z ≥ 5: log-subcritical (3 < 4) but mean-critical. It also explains the two critical exponents met elsewhere: the annealed Lyapunov window is 0 < a < 1 (item 5), whereas the vacuum is normalizable only for a > 1 (INVERSE_TREE.md OM-T6). **There is no exponent at which a power weight is both annealed-contracting and vacuum-normalizing; a = 1 is the common endpoint, and it is an identity, not an inequality.** A mean-one multiplier means averaged arguments have zero margin at the natural scale; every unconditional gain must come from fluctuations (the δ = θ − E(θ) pressure of ST-01, classical) or from the non-averaged structure of a selected orbit.

OBSERVED: M_m/4^m for m ≤ 10 is recorded in the receipt (block_M_m); no closed form is claimed.

## OM-B4 — Where positivity enters: the one-sided additive term (CLASSICAL identity, framed as the residual)

For any integer x and its first j steps, x_j = (3^(s_j)/2^j)(x + r_j) with r_j = Σ_{i<s_j} 2^(d_i)/3^(i+1) ≥ 0, where d_i is the position of the (i+1)-th odd step (Bernstein's series, truncated). In ℤ₂ the series converges to −x. In ℝ it is non-decreasing. Consequently:

- for x > 0 the additive term *helps* growth: x_j ≥ (3^(s_j)/2^j)x, and a periodic word can close up only if it contracts (3^s < 2^l);
- for x < 0 it *opposes*: |x_j| = (3^(s_j)/2^j)(|x| − r_j), and a periodic word closes up only if it expands (3^s > 2^l). Expanding periodic words are combinatorially simple (1^∞, (110)^∞, …), which is why negative cycles are found immediately; contracting ones need 2^l/3^s = ∏_{odd x_i}(1 + 1/(3x_i)) ≤ (1 + 1/(3x_min))^s, a near-resonance of 2 and 3 (classical Baker/continued-fraction territory).
- If Σ 1/(multiplier at odd times) converges, the same rational series has a real limit r_∞ > 0 and the 2-adic limit −x: Ψ(x) := x + r_∞ = x·∏_{odd x_i}(1 + 1/(3x_i)) satisfies Ψ(Tx) = (3^b/2)Ψ(x) (the classical residue product, here read as an exact linearization). Ψ(x) < ∞ for a positive integer x would be a divergent trajectory with summable reciprocals; for a periodic expanding word both limits are the same rational and force x = −r_∞ < 0.

So sign enters only through the *one-sidedness of the carry sum r_j*: an Archimedean positivity statement about a series whose 2-adic value is pinned. No theorem is claimed here; this identifies the object on which a positivity-specific argument would have to act — a two-place inequality for Bernstein's series — and explains why every sign-blind instrument in OM-B2 must fail.

## OM-B5 — Productive failures recorded

- **Attempt: find a power weight with both a gap and component detection.** FAILED — receipt OM-T6(d) with RCX-05. Residual: the a = 1 identity above.
- **Attempt: derive a contradiction from window separation alone.** FAILED — receipt: 5x+1 control and the absence of any complexity upper bound (OM-S6). Residual: the named open problem of an upper bound on the factor complexity of integer parity sequences.
- **Attempt: capture/compression certificate special to the trivial cycle.** FAILED as a distinguishing mechanism — receipt OM-S5: every periodic word, including negative-cycle words, has the same certificate. Residual: the shadowing bound.
- **Attempt: finite-resolution arithmetic Lyapunov function.** REFUTED — receipt OM-B1.
