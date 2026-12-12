# AN-06–07 — The synchronization horizon and normality as total fixed-depth Gollum

## AN-06 — How long can the present repeat the record? One inequality for Collatz and for π

For a deterministic observation sequence u (a parity journal, a digit tape) let LCE(i,j) be the length of the longest common window starting at clocks i < j, and define the **shadow exponent**

    ρ(u) := lim sup_{j→∞} max_{i<j} LCE(i,j) / j.

LCE(i,j) is the length of time for which the third observer, comparing Frodo's present (clock j) with Sam's record (clock i), sees perfect agreement: a *Ring episode* (N2 of AN-01). ρ rations these episodes against the clock.

**Theorem.**
(a) *Collatz* (inherited: #884 OM-S1/OM-S2; precedent Dubickas; restated in this currency). For a positive integer x and clocks i < j with T^i(x) ≠ T^j(x): 2^(LCE(i,j)) ≤ |T^j(x) − T^i(x)| < (3/2)^j (x+1). Hence ρ ≤ log₂(3/2) = 0.585 for every non-periodic orbit; for zx+1, ρ ≤ log₂(z/2). Against a fixed ring (any periodic word of period l, positive, negative or rational realizer): the episode lasts < lθ + log₂(x+1) steps (OM-S5), sharp for x = 2ⁿ − 1 and x = 8ⁿ − 5.
(b) *Digit tapes* (PROVED LOCAL from an imported irrationality measure). Let α be irrational with finite irrationality exponent μ(α), and u its base-b digits. For every ε > 0 and all sufficiently large j, every i < j has LCE(i,j) ≤ (μ(α) − 1 + ε)·j. Hence ρ(u) ≤ μ(α) − 1. For π, μ(π) ≤ 7.10321 (Zeilberger–Zudilin 2020, imported; the same input gives shell injectivity in DIFFUSIONIS DFU-02), so ρ ≤ 6.1033 in every base; for Lebesgue-almost every α, μ = 2 and ρ ≤ 1.
(c) *Control.* For the Liouville number Σ_k b^(-k!), LCE(k!+1, k!+2) = k·k! − 2 (digit positions; inside the run of k·k! − 1 zeros after the digit 1 at position k!), so ρ = ∞: with no Diophantine pin the Ring holds the fellowship for arbitrarily long.

*Proof of (b).* If the windows of length m at i < j agree, |{b^jα} − {b^iα}| < b^(-m), so |qα − P| < b^(-m) with q = b^j − b^i < b^j and P an integer. By the definition of μ, |α − P/q| ≥ q^(-μ-ε) for q large, whence b^m < q^(μ−1+ε) < b^(j(μ−1+ε)). ∎ (c): the digit 1 at position k! is followed by k·k! − 1 zeros.

**Corollary (complexity) and the comparison that matters.** As in OM-S3, windows per digit satisfy lim inf p_u(n)/n ≥ 1/ρ. This exceeds the trivial aperiodicity bound 1 only if ρ < 1:

| source | proved ρ ≤ | non-trivial? | expected (random-like) LCE |
|---|---|---|---|
| 3x+1 orbit | 0.585 | **yes** (≥ 1.71 windows per bit) | ~ 2 log₂ j |
| 5x+1 orbit | 1.32 | no | ~ 2 log₂ j |
| π, any base | 6.1033 | no | ~ 2 log_b j |
| almost every real | 1 | exactly critical | ~ 2 log_b j |
| Liouville | ∞ | — | — |

So the selected-orbit rigidity available for Collatz (integrality plus Archimedean size) is strictly stronger than what the best irrationality measure gives for π; even the conjectural μ(π) = 2 would only reach the Morse–Hedlund threshold. In this currency the normality debt reads: **proved LCE ≤ 6.11·j, needed LCE = O(log j)-type statistics.** OBSERVED (exact digits, Machin, integer arithmetic): among the first 20 000 decimal digits of π the longest repeated window has length 8 (starts 15051 and 15433); among the first 12 000 hexadecimal digits, length 6 — on the birthday scale 2 log_b N, four orders of magnitude inside the proved horizon.

**Reading.** "Sometimes Sméagol finds its ring and goes Gollum, and Sam, Frodo or both must intervene." In Collatz the break is forced by an explicit congruence in which both enter: (2^l − 3^s)·x − P_w(3) ≡ 0 (mod 2^(lr)) — Frodo's height x and Sam's carry P_w(3); the episode ends when 2^(lr) exceeds |(2^l − 3^s)x − P_w(3)|. For π the break is forced by the Diophantine quality of π against the denominators b^j − b^i. In both cases the intervention is not a choice: it is an inequality between two places of the same number.

**The rings themselves.** For T_z, rings are the periodic words whose realizer P_w(z)/(2^l − z^s) is an integer. Known: one for 3x+1 on positive integers, three on negative integers, three for 5x+1 on positive integers (probe D replays all seven). "One Ring" is the cycle half of the Collatz conjecture; "every journey ends at it" is the divergence half. Nothing here bounds the number of rings.

## AN-07 — Normality ⇔ a fair die and total Gollum at every dyadic depth (PROVED LOCAL; equivalent to SO-07/DFU-01 in substance)

For a tape u over {0,…,b−1}, N ≥ 1 and L ≥ 1 let p_N^L be the empirical law of the pair (u[n, n+L), u[n+L, n+2L)), n uniform in [0, N).

**Theorem.** u is normal in base b if and only if
(F) every digit has asymptotic frequency 1/b, and
(G_k) for every k ≥ 0, with L = 2^k, p_N^L − (its first marginal) ⊗ (its second marginal) → 0 as N → ∞
(equivalently, the empirical mutual information between Sam's last 2^k digits and Frodo's next 2^k digits tends to 0).

*Proof.* (⇒) Normality gives p_N^L → uniform on b^(2L) words, which is a product. (⇐) Induction on k: L-blocks, L = 2^k, are asymptotically uniform. k = 0 is (F). The first marginal of p_N^L is the empirical L-block law on [0,N); the second is the same law on [L, N+L), differing by at most L/N in total variation. Both tend to uniform by the induction hypothesis, so (G_k) gives p_N^L → uniform on 2L-blocks. Uniformity at all lengths 2^k gives uniformity at all lengths by marginalization (boundary error ≤ 2^k/N). Mutual information is continuous on a finite simplex and vanishes exactly on products. ∎

**Insight (the inversion).** In a normal tape the fixed-depth third observer is *required* to read garbage (N1) at every depth: Sam's finite record must tell Sméagol nothing about Frodo's next block. The failure of normality is not Gollum; it is the Ring (N2) or any residual structure. Meanwhile nothing is destroyed: the tape is deterministic, the clock index determines every digit, and the information that has left every fixed depth sits at unbounded depth — DIFFUSIONIS' "diffusion into the horizon", and the oily-macaroni picture, as a theorem about where mutual information is allowed to live.

**Why dyadic depths suffice, and the false friend.** SOCIETATIS SO-08's tape is pairwise uniform at lags inside a triple yet fails normality; condition (G_1) (past 2 against next 2) detects it, because dyadic doubling tests every order of correlation. Probe E: de Bruijn cycles satisfy (F) and (G_k) exactly at their order; the periodic tape fails (G_0); the SO-08 tapes for b = 2, 3, 4 are exactly pairwise uniform and fail (G_1) in 16, 81, 256 cells.

**What this does not do.** It is a criterion, not an estimate; no statement about the digits of π is proved beyond AN-06(b). SO-09's audit bounds (edits, erasures) are the right way to attach it to an instrument.
