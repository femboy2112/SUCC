# AN-03–05 — The Collatz fellowship: the path map is a tree automorphism, its coherence spectrum is ternary, and the sign of an integer is a boundary ray

Notation: T the shortened Collatz map; b_j(x) = T^j(x) mod 2; Q_n(x) = Σ_{j<n} b_j(x)2^j the journal integer (CONVOLUTIONIS CN-01's pure signal P_w(1)); N_S = x mod 2ⁿ uniform, N_F = Q_n(N_S) — the matched SUCC/FUCC clock pair of CN-02 realized by the Collatz path. The **portrait** of the path is g_j(r) := T^j(r) mod 2 for 0 ≤ r < 2^j, and

    ε_j := 2^(-j) Σ_{r<2^j} (−1)^(g_j(r)) = A_j/2^j.

Classical input: x ↦ Q_n(x) is a bijection of ℤ/2ⁿ compatible with reduction (Terras 1976; a 2-adic isometry, Bernstein–Lagarias 1996), i.e. an automorphism of the rooted binary tree; equivalently b_j(x) = x_j ⊕ g_j(x mod 2^j), x_j the j-th binary digit (changing x by 2^j changes T^j(x) by the odd number 3^s).

## AN-03 — Coherence theorem for tree-automorphism pairs (PROVED LOCAL)

**Theorem.** Let α be any bijection of ℤ/2ⁿ with α(x)_j = x_j ⊕ g_j(x mod 2^j) (a level-preserving automorphism of the binary tree), X uniform, and ε_j = E(−1)^(g_j). Then
1. the bits of α(X) are independent fair bits;
2. Cov(X_i, α(X)_j) = δ_ij ε_j/4 — the bit cross-covariance matrix is **diagonal**;
3. V_± := Var(X ± α(X)) = Σ_{j<n} 4^j (1 ± ε_j)/2, so V_+ + V_- = (4ⁿ − 1)/3 (CN-02's budget) and **each binary level j carries its own quantum 4^j of the covariance budget, split between the common and the relative clock in the ratio (1+ε_j) : (1−ε_j)**;
4. (Walsh triangularity) E(−1)^(α(X)_j + ⟨m,X⟩) = 0 unless the top bit of the mask m is j, in which case it equals the Walsh coefficient ĝ_j(m mod 2^j).

*Proof.* Given X_0…X_{j−1}, α(X)_j = X_j ⊕ const is a fair bit, hence independent of the lower bits of X; it is a function of X_0…X_j, hence independent of the higher bits. This gives 1, the off-diagonal part of 2 and 4. For i = j: E[X_j(X_j ⊕ g_j)] = ½P(g_j = 0), so the covariance is ¼(2P(g_j=0) − 1). 3 is bilinearity with Var(X) = Σ4^j/4. ∎

**Collatz instance and the fellowship reading.** (a) g_0 = g_1 = 0, so ε_0 = ε_1 = 1 and **x ≡ Q_n(x) (mod 4) for every integer**: the two lowest bits of Frodo and of Sam's journal are permanently locked. (b) At level j the *linear* third observer — CN-02's relative clock N_S − N_F — holds the pair with coherence ε_j; the path-adapted observer of AN-02 (relative clock N_F − Q_n(N_S)) holds it perfectly at every level. "The CUCC observer emerges in a basis that respects the overall path" is the statement that conjugation by the tree automorphism turns the spectrum (ε_j) into (1,1,1,…). (c) Bit reversal is a hostile control: it is a bijection but not a tree automorphism and its covariance matrix is not diagonal.

## AN-04 — The Collatz coherence spectrum: exact values and a ternary light-cone recursion (PROVED LOCAL; decay OBSERVED / CONJECTURED)

**Exact values** (A_j = 2^j ε_j, j = 0,…,23; exact integers, receipt): 1, 2, 2, 6, 6, 14, 18, 34, 34, 30, 14, 38, 42, 114, 178, 282, 362, 354, 570, 790, 1042, 2482, 4206, 4254. Hence ε_2 = 1/2, ε_3 = 3/4, ε_10 ≈ 0.0137, ε_23 ≈ 5.07·10⁻⁴, and by AN-03.3

    Corr(N_S, N_F) at n = 24  =  60271246813 / 93824992236885  ≈  6.42·10⁻⁴,     V_-/(V_+ + V_-) = 0.49968.

At 24-bit aperture the linear relative clock already splits the conserved budget almost evenly: it reads the perfectly synchronized Collatz pair as noise, except for the two locked bits. This is Gollum in the sense N1, produced by a basis mismatch, not by any loss: the mutual information of the pair is the full n bits throughout.

**Theorem (ternary recursion).** For i ≥ 0 and c mod 3^i let A_j(c; 3^i) := Σ_{r<2^j, r≡c (3^i)} (−1)^(g_j(r)). Then A_0(c; 3^i) = [c ≡ 0] and

    A_{j+1}(c; 3^i) = A_j(c/2; 3^i) + Σ_{t=0}^{2} (−1)^t A_j( (3c+1)/2 − 2^j t ; 3^(i+1) ).

In particular (i = 0), with e_j = 1 for even j and e_j = 0 for odd j,

    A_{j+1} = 2·(A_j − A_j(e_j; 3)),   i.e.   ε_{j+1} = 2^(-j) Σ_{r<2^j, r ≢ e_j (mod 3)} (−1)^(g_j(r)).

*Proof.* Split r < 2^(j+1) by parity. Even r = 2k: T^(j+1)(r) = T^j(k), and r ≡ c iff k ≡ c/2. Odd r = 2k+1: T(r) = m := 3k+2, which runs over all m ≡ 2 (mod 3) in [0, 3·2^j), and r ≡ c (mod 3^i) iff m ≡ (3c+1)/2 (mod 3^(i+1)). Write m = ρ + 2^j t with ρ < 2^j, t ∈ {0,1,2}; by cylinder transport T^j(m) = T^j(ρ) + 3^s t, so its parity is g_j(ρ) ⊕ (t mod 2). For i = 0 the three classes 2 − 2^j t (mod 3) are all of ℤ/3 with signs +,−,+, the minus sign falling on the class e_j. ∎

**Reading.** The binary coherence of the path at depth j+1 and ternary resolution 3^i is computed from depth j at resolution 3^(i+1): Sam's ternary ledger is consumed one digit per binary level. This is the exact dual of the forward trade (one binary digit spent, one ternary digit earned per odd step; DCP-06, RCX-01), now for the *observer's coherence* rather than for the state. The i = 0 corollary says: the bias at the next level is the present bias with one ternary residue class deleted — "Sam checks the seed mod 3 and Sméagol loses that third".

**OBSERVED / CONJECTURED (AN-C1).** If the class sums were equidistributed the corollary would give ε_{j+1} ≈ (2/3)ε_j. The exact values show |A_j| ≈ 2^(0.52 j) for j ≤ 23, i.e. ε_j at the square-root noise floor 2^(-j/2), and all A_j > 0. The largest Walsh coefficient of g_j (computed for j ≤ 20, numpy, not in the committed probe) decays more slowly, ≈ 2^(-0.24 j), and sits on masks made of the top few bits below j. **Conjecture AN-C1:** ε_j → 0, and max_m |ĝ_j(m)| → 0. Not proved: it is a mixing statement for the Collatz conjugacy at the binary place, of the kind proved for the ternary place in Tao (2022). Falsification: a subsequence with |ε_j| bounded below. Cost note: the recursion is structural, not a shortcut — reaching level j at resolution 3^i needs level 0 at resolution 3^(i+j) — so extending the exact table means direct enumeration, about j·2^j operations (feasible offline to j ≈ 30–32 in chunks, not done here). OBSERVED for 8 ≤ j ≤ 21 (receipt): A_j/2^(j/2) stays between 0.44 and 2.13 and the centered class sums (A_j(c;3) − A_j/3)/2^(j/2) stay below 0.65 in absolute value — bounded at the square-root scale, with a persistently positive mean that is not explained here.

## AN-05 — Leadership handoff and the sign rule (PROVED LOCAL; a reformulation, no new strength)

Let x ≥ 1 have binary length L.
1. **Frodo leads for L steps.** For j < L, b_j(x) = x_j ⊕ g_j(x mod 2^j): each journal bit reveals exactly one fresh digit of the seed. The first L journal bits determine x (bijection), and Sam's ration of binary digits is then exhausted.
2. **Then Sméagol leads.** For j ≥ L, b_j(x) = g_j(x): the journal is the portrait of the path read along the zero ray above x. No further information about the seed arrives; everything the fellowship still learns is structure of the path itself.
3. **Sign rule.** For a negative integer −y and j ≥ the length of y, b_j(−y) = 1 ⊕ g_j(−y mod 2^j): the portrait read along the one ray, complemented.

*Proof.* T^j(x) for 0 ≤ x < 2^j is by definition the table defining g_j; −y ≡ 2^j − y + 2^j·(odd) changes the parity once. ∎ (Probe A: all |y| < 400, j ≤ 12.)

Consequences, stated without inflation. (i) Collatz is equivalent to: along every zero ray the portrait is eventually the alternating word; the three known cycles of negative integers are three different eventual behaviours along one rays. Positive and negative integers are the **two kinds of boundary ray of one and the same automorphism** — the first formulation in the CUCC thread in which sign is structural rather than absent (compare #884 OM-B2). It does not by itself separate the two rays. (ii) After the handoff the observer has no seed digits left to spend, but OPERATION OILY-MACARONI OM-S2 still forbids a repeated n-window below height 2ⁿ: this is the regime where every expanding pattern must be re-bought with height (OM-S5), i.e. where Gollum episodes are rationed (AN-06).

## What this does not do

It does not bound ε_j, does not exclude cycles or divergence, and the coherence theorem holds for every tree automorphism, including the conjugacies of 5x+1 and of 3x−1 (same proof; z-blind and sign-blind in the sense of #884 OM-B2, except for item 3 of AN-05, which only names the ray).
