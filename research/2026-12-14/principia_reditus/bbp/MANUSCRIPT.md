# XB — Source-specific anti-locking on the BBP zero-seeded chronology, rational mutations as Green-energy transport, and the wall for the CUCC resonant diagonal

**Date:** 2026-12-14 (v2, after two independent audits; see §12 "Audit response"). **Track:** BBP (`XB-` IDs). **Base-16 normality of π remains OPEN.** Nothing here proves or makes progress on it. Every equivalence or criterion below is labelled as such and does not count as progress.

**Workspace.** I read the Main XXX integration worktree but did not modify it. It was at HEAD `cc3c78c8a9206cf28d0d44407c75c5f0c7f179d6` on branch `integration/succ-main-xxx-returning-carrier-2026-12-14`. At reading time it already held uncommitted changes I did not make: four modified docs registry files and one untracked `docs/integration/main_xxx/`. All files of this packet are in `research/2026-12-14/principia_reditus/bbp/`.

## 0. Verdict in five lines

1. **XB-01 (BOUNDARY).** Seed-covariant statements (those that survive `U_n ↦ U_n + 16^n c`: the recurrence, the completion identity, tail bounds, digit/carry extraction from the completed orbit) hold at every seed, and the same-forcing seeds realize every real orbit. Statements that pin the seed (`U_0 = 0`, `U_1 > 0`, rationality of registers) are *not* covariant; they are exactly the literal-source information. For finite observational data (finitely many digits, or registers known to finite precision) the consistent seeds form an interval in which non-normal seeds are comeager, while almost every seed is normal. No seed-covariant argument, no finite observational data and no random-seed ensemble can settle the zero seed.
2. **XB-02 (PROVED + PROVED-FINITE).** Rational mutations act on the Green energy as exact transport. The arithmetic-progression energy `E_P` is *exactly invariant*, `J(mutated) <= E_P(literal)`, and the mutation is a unitary rotation of polyphase sectors. A base-16 masking family (P = 2, c = 1/17) shows that no *linear* transfer or inverse exists: `J(pooled) <= Cε⁴` while `E_2 >= 0.0151ε²` and `J(mutated) >= 0.00195ε²` (one-sided bounds; the exact value `ε⁴/96` belongs only to the truncated, cell-smeared D = 2 model).
3. **XB-03 (CONDITIONAL on Mahler 1953 / Zeilberger–Zudilin 2020).** This is the requested source-specific estimate. Every `P`-periodic stretch of hex digits of `π/16` starting after position `n >= 1` has length `< 41n + 42P - 41`. The bound holds for the literal zero seed and fails for these same-forcing locked mutations: the coherent seed `-α`, every fixed rational target, the GA-24-type lock and HB-06's wrong-anchor lock (both shadow a fixed point from time 0), and every full δ-lock of a window `[n, λn)` to a target of period `P` with `λ >= 42 + 42P/n` (more generally, to a target of height `d` with `λ >= 42 + 42 log_16 d / n`). **The height qualifier is necessary:** the literal orbit itself is fully `1/256`-locked on `[100, 4300)` (aspect 43) to a target of period 4302 (receipts I2/N11). Credit: the `P = 1` case is ZSC-04 (effective `41n`; asymptotic `6.1033`), and the asymptotic rational-orbit form is GA-29. This theorem consolidates them for all periods with explicit constants; it is modest. It is Mahler's theorem restricted to denominators `16^{n-1}(16^P - 1)`: its "source specificity" separates irrationals with an effective irrationality measure from rational and near-rational orbits; it uses no property of the BBP chronology beyond `16α = π`.
4. **XB-04 (PROVED, with imports).** Normality is equivalent to nothing pointwise. It implies `κ_P = 0` (lock depth `o(n)`), and `o(n)` is sharp. An `O(log n)` bound is neither necessary nor sufficient (Thue–Morse). Irrationality-measure input caps at `κ_P(α) <= μ(π) - 1 <= 6.1033`. No μ-bound can even give `κ_1(α) < 1`: Shallit's number has `μ = 2` and `κ_1 = 1`.
5. **XB-05 (BOUNDARY: the wall).** The CUCC resonant diagonal reduces to the tent law `t_{B,q}` (GA-22). For every `N` there is a *fixed* same-forcing control `x*` that satisfies all of the following inputs about π at once: the forcing, the first `N` digits, Mahler's effective inequality verbatim, `μ = 2` and transcendence. Its existence uses Zeilberger–Zudilin. The explicit control `y = K/16` satisfies all of them except the digit prefix, and it obeys XB-03 verbatim. Their resonant line nevertheless collapses to `δ_0`. (The exact source datum `U_0 = 0` is deliberately *not* among these inputs; with the forcing it defines α.) Pointwise lock information splits exactly: an explicit inequality (XB-05(b1)) shows that *uniformly bounded* lock depth, or (CH), excludes collapse, but every lock bound `g(n) → ∞`, however slow (e.g. `⌈log₂ n⌉`), is compatible with collapse (XB-05(b2)); and even bounded lock depth does not give cancellation (Thue–Morse). A *fixed* rational control collapses on a shell only if the literal orbit itself is mean-locked there to a periodic orbit, so it is not an α-independent witness; the α-independent rail-preserving collapse exhibited here is shell-dependent (a dyadic one that satisfies XB-03 at every n). **Beyond XB-03 no source-specific diagonal inequality follows from the listed inputs.** The minimal missing input is a density statement such as (CH), which is OPEN.

---

## 1. Setup and notation

- `α = π/16`.
- `r(n) = 4/(8n-7) - 2/(8n-4) - 1/(8n-3) - 1/(8n-2) = (120m²+151m+47)/(512m⁴+1024m³+712m²+194m+15)` with `m = n-1` (receipts A1, A2).
- `U_0 = 0`, `U_n = 16U_{n-1} + r(n)`.
- `α = Σ_{n>=1} 16^{-n} r(n)` is the BBP formula (Bailey–Borwein–Plouffe 1997, classical).
- `T_n = Σ_{j>=1} 16^{-j} r(n+j)`, so `U_n + T_n = 16^n α`.
- `r` is strictly decreasing (A3, coefficient-sign proof). Hence `0 < T_n < r(n+1)/15 < (8n+1)^{-2}` (A4).

**Same-forcing seed.** For `c ∈ R` put `U_0(c) = c` and `U_n(c) = 16U_{n-1}(c) + r(n)`. Then `U_n(c) = U_n + 16^n c` exactly (A5) and `U_n(c) + T_n = 16^n(α+c)`. Write `z_n(x) = {16^n x}`. The dynamical reading of the BBP digits is standard (Bailey–Crandall, Experimental Math. 10 (2001), 175–190).

**Green energy** (repository J; BF/TD/GA conventions).
- `B2(t) = t² - t + 1/6` on `[0,1)`, extended 1-periodically.
- For a probability measure μ on `T = R/Z`, `J(μ) = ∬ B2({s-t}) dμ dμ = Σ_{h≠0} |μ̂(h)|²/(2π²h²)`, where `μ̂(h) = ∫ e(-hx) dμ(x)`.
- Basic properties: `J >= 0`, `J = 0` iff μ is Haar, `J(δ_a) = 1/6`, and `J(τ_s μ) = J(μ)` for translations.
- The kernel `B2({s-t})` is positive semidefinite, with coefficients `1/(2π²h²)`. So `J(μ) = ||ψ_μ||²` for the linear "Green feature" `ψ_μ`. Consequently J is a convex quadratic form, and the cross energy `C(μ,ν) = ⟨ψ_μ,ψ_ν⟩ = ∬ B2({s-t}) dμ dν`.

**Windows.**
- For `I = [B, B+L)`, `μ_I(x) = |I|^{-1} Σ_{n∈I} δ_{z_n(x)}`. Shells are `I_B = [B, 2B)`.
- For `P >= 1`: `I_j = {n ∈ I : n ≡ j mod P}`, `w_j = |I_j|/|I|`, `μ_{I,j}`.
- The **AP energy** is `E_P(I;x) = Σ_j w_j J(μ_{I,j}(x))`.

**Tent law.** This is GA-22's object, transported to the BBP clock:
`t_{B,q}(x)(k) = B^{-1} Σ_{n∈I_B} (1 - q||z_n(x) - k/q||)_+`, for `k ∈ Z/q`, with `u_q` the uniform vector.
- GA states it on the Gaussian clock, `Y_N = {4y_N}`, `|4y_N - 16^N π| <= 12/(8N+1)`, so `Y_N ≈ z_{N+1}(α)`.
- The one-step index shift and the `O(q/B)` transport error are inherited from PE-04/GA-17 and not re-proved here.

**Lock depth.**
- For `x ∈ [0,1)` with hex digits `d_i`, `P >= 1`, `n >= 0`: `k_n^{(P)}(x) = max{k >= P : d_{i+P} = d_i for n+1 <= i <= n+k-P}`, possibly `∞`.
- The lock exponent is `κ_P(x) = limsup_n k_n^{(P)}(x)/n`.

---

## 2. Provenance, donors, and verified citations

**Repository donors** (read-only, paths relative to the repository root):
- `research/2026-12-12/principia_bifurcationis_bbp/README.md`: BF-04 (polyphase DFT), BF-05 (nonlinear inverse), BF-06 (base-4 masking), BF-07 (certified cells and the next-probe sentence "A same-forcing anchor c changes … U_n by 16^n c").
  - BF-07 reports completed energies `3.86090238e-5` at B=4096 and `5.44917606e-6` at B=16384. Our independent recomputation gives `3.8609023848e-05` and `5.4491760696e-06`, an exact match to the displayed precision.
- `research/2026-12-12/principia_transductionis_bbp/README.md`: TD-04/05 (sorted J formula) and TD-07 (source-selection firewall; shell-dependent wrong-origin seeds near `1/15`).
- `research/2026-12-12/principia_holographiae_bbp/README.md`: HB-06 (hostile same-forcing, same-rail wrong-anchor control).
- `research/2026-12-11/principia_periodorum/README.md`: PE-04 (Gaussian logarithm clock and its transport).
- `research/2026-12-13/principia_gandalf/`: GA-17/18/22/24/29/30 (`CUCC_PRIMITIVE_COUPLING.md`, `CUCC_RESONANCE.md`, `TRIGONOMETRIC_CUCC.md`).
- `research/2026-11-11/innovation_arithmetic_decoupling/`: `CARRY_FLUX.md` and `SOURCE_MAP.md`.
  - ZSC-01…06; ZSC-02 defines (CH).
  - ZSC-04 gives runs `<= 41n` and the ladder L0–L4.
  - ZSC-05 gives witnesses W1–W3.
- `research/2026-10-31/seed_superposition/RATIONAL_SEED_NORMALITY_ERRATUM.md`: RM-01…04, the qualitative Wall theorem.
- `docs/PI_NORMALITY_FRONTIER.md`:
  - R0/R1;
  - the failed-gate endpoint set `E` paragraph, with dense eventual-Thue–Morse controls;
  - "an explicit rational seed can prescribe any finite carry word while preserving the literal forcing".
- `research/2026-12-09/operation_causal_vacuum/README.md`.

**About the phrase in the task.** The phrase "authentic prime-complement CUCC diagonal … must cancel on the actual zero-seeded BBP chronology" does **not** occur verbatim; a grep found no match. The operative definitions are:
- **GA-22:** the selected cyclic diagonals converge "toward a **common unknown resonance**". "The remaining target is ‖t_{B,q}−u_q‖₁→0 for every fixed q … This is equivalent to selected equidistribution."
- **GA-24:** "Source-specific next target must split the literal seed from this rational mutation in the resonant line."
- The closest sentence is in `operation_causal_vacuum/README.md`: "The actual complementary arithmetic must cancel to leading order at fixed real resolution."

**External citations.** All were verified in this session, 2026-12-14. Status is given as I verified it.

| Result used | Citation | Verification status |
|---|---|---|
| `μ(π) <= 7.103205334137…` | D. Zeilberger, W. Zudilin, *Moscow J. Comb. Number Theory* 9 (2020) 407–419, DOI 10.2140/moscow.2020.9.407, arXiv:1912.06345 (v2, 8 Jan 2020) | arXiv abstract page and journal reference read; best **refereed** bound found |
| `μ(π) <= 7.6063` (older) | V. Kh. Salikhov, *Russian Math. Surveys* 63:3 (2008) 570–572 | bibliographic record seen; not used in proofs |
| `\|π - p/q\| > q^{-42}` for all positive integers `p`, `q >= 2` | K. Mahler, "On the approximation of π", *Indag. Math.* 15 (1953) 30–42 (= Proc. KNAW Ser. A 56); reprint in *Documenta Math. Series* 8 (2019), see right | statement read on the EMS Press reprint page; the repository's SOURCE_MAP also lists it as "seen". **v2 bibliographic correction:** the reprint is "Reprint: On the approximation of π (1953)", *Documenta Mathematica Series* vol. 8, *The Legacy of Kurt Mahler* (EMS Press, 2019), pp. 557–570, DOI 10.4171/dms/8/31 (Crossref record read 2026-12-14) |
| newer claim `μ(π) < 7.101862832357` | Y. Bai, arXiv:2609.11276 (v1 10 Sep 2026, v2 11 Sep 2026) | **unrefereed** preprint, no journal reference; NOT used |
| claim `μ(π) = 2` | N. A. Carella, arXiv:1902.08817 (math.GM, v10 2022) | **unrefereed**, no journal reference; NOT used (and irrelevant: XB-04(d), XB-05(a)) |
| `Σ_{k>=0} u^{-2^k}` (`u >= 3`) has partial quotients in `{0,u-2,u-1,u,u+2}`, with exact counts for the truncations `B(u,v)`; bounded; transcendental (Schneider 1957, p. 35) | J. Shallit, *J. Number Theory* 11 (1979) 209–217, Thms 8–9 | author's PDF read; Thm 8 counts for `u=16`, `v<=10` reproduced exactly (F1, N8) |
| irrationality exponent of `Σ_{k>=0} t_k b^{-k}` (Thue–Morse) is 2, for every integer `b >= 2` | Y. Bugeaud, *Ann. Inst. Fourier* 61 (2011) no. 5, 2065–2076, DOI 10.5802/aif.2666 | journal abstract page read |
| normal Liouville numbers exist | Y. Bugeaud, *C. R. Math. Acad. Sci. Paris* 335 (2002) no. 2, 117–120, DOI 10.1016/S1631-073X(02)02456-1 (Thm 2) | record and abstract-level statement seen |
| classical and standard results | Borel (1909) a.e. normality; Baire category; Legendre's theorem and convergent bounds (Hardy–Wright); Thue (1912) overlap-freeness of Thue–Morse (see Allouche–Shallit, *Automatic Sequences*, 2003); Birkhoff's ergodic theorem and ergodicity of Bernoulli shifts; Wall (1949, thesis) rational-translation invariance of normality (as attributed in RM-01) | standard |

---

## 3. XB-01 — Seed-blindness boundary (BOUNDARY; PROVED)

**Domain and quantifiers:** all same-forcing seeds `c ∈ R` for the literal forcing `r(n)`.

**Theorem XB-01.**
- **(a) Covariant layer (v2, restricted after audit K1).** Call a statement about `(r, T, U)` *seed-covariant* if it remains true when `(U_n)` is replaced by `(U_n + 16^n c)` for every `c ∈ R`. Every seed-covariant statement holds at every seed, by A5. Examples: statements about the forcing alone (monotonicity of `r`, tail bounds on `T_n`); the recurrence `U_n(c) = 16U_{n-1}(c) + r(n)`; the completion `U_n(c)+T_n = 16^n(α+c)`; digit, carry and width identities expressed through the completed orbit, e.g. `d_{n+1}(α+c) = ⌊16{U_n(c)+T_n}⌋`.
  - *Non-covariant statements exist and are exactly the source-pinning data.* `U_0 = 0`; `U_1 > 0` (true at `c = 0`, where `U_1 = r(1) = 47/15`, false at `c = -α`, where `U_1 = 47/15 - π < 0`; receipts I1, N10); `U_n ∈ Q` and the prime-rail denominator structure of the registers (false at irrational seeds). The v1 wording "every identity or inequality built from `r(n)` and the recurrence" was false as a universal statement and is WITHDRAWN (§12).
- **(b) Realization.** `c ↦ α + c` is a bijection of `R`. Every base-16 orbit is the completed orbit of exactly one seed. In particular:
  - `c = -α` gives `z_n ≡ 0`;
  - `c = 1/15 - α` gives the fixed point `1/15`;
  - `c = p/q - α` gives an eventually periodic orbit.
- **(c) Formal consequence.** Let `H(c)` be any hypothesis true for all seeds in a set `𝒞` that contains one seed `c*` with `α + c*` non-normal; `𝒞 = R` (every seed-covariant hypothesis) and any `𝒞 ∋ -α` qualify. Then `H(c) ⟹ (α+c normal)` is false. A valid implication must use a non-covariant hypothesis that fails at `-α` and at every rational target.
- **(d) Finite observational layer (v2, restricted after audit gap 1).** Let `𝒟` be *finite observational data* about the orbit: finitely many hex digits `d_1…d_N`, any finite word determined by finitely many digits (e.g. a finite carry word), or registers `U_0,…,U_N` known to an absolute precision `ε > 0`.
  - The set of seeds consistent with `𝒟` contains an open interval around `0`. For digits: α is irrational, so it lies in the interior of its N-cylinder `[P_N, P_N + 16^{-N})`. For registers to precision ε: `|U_n(c) - U_n| = 16^n|c| < ε` for all `n <= N` iff `|c| < ε16^{-N}`.
  - For every `N >= 0`, the seed `c_N = ξ_N - α` with `ξ_N = P_N + 16^{-N}/15` (`P_N` the N-digit truncation) is consistent with the first `N` digits; `ξ_N` is rational with digits `1111…` afterwards.
  - In every open interval of seeds, the set of seeds with non-normal orbit is comeager.
  - Hence finite observational data cannot certify normality or any asymptotic digit frequency.
  - *Not covered:* exact registers. `U_0(c) = c`, so the exact datum `U_0 = 0` pins `c = 0`, and with the forcing it defines α. Exact source data are therefore not observationally indistinguishable from other seeds; for them the only obstruction is (c) (the argument must use non-covariant structure). Likewise a proof is a finite certificate and is not excluded by (d). The v1 clause "no finite certificate … includes any exact registers `U_0,…,U_N`" is WITHDRAWN (§12).
- **(e) Measure layer.** Lebesgue-almost every seed has a normal orbit (Borel). Averaging any orbit functional over seeds with an absolutely continuous law yields statements about almost every seed. Such statements say nothing about the null set `{0}`. Replacing the selected source by a random ensemble is therefore not a proof route.

**Proof.**
- (a)–(c) are immediate from A5 and the bijection. The K1 sign: `π > 47/15` is certified from the literal register enclosure (I1) and from Machin (N10).
- (d) The consistency intervals are computed in the statement. The rational `ξ_N` lies in the N-cylinder of α. For comeagerness, let
  - `V_n = ⋃_{m∈Z} (m16^{-n}, m16^{-n} + 16^{-2n})`. This is open; for `x ∈ V_n`, `{16^n x} ∈ (0,16^{-n})`, so digits `n+1…2n` of `x` vanish.
  - `O_M = ⋃_{n>=M} V_n`. This is open and dense: every interval contains some `m16^{-n}` with `n >= M`, and `V_n` contains a right-neighbourhood of it.
  - By Baire, `G = ⋂_M O_M` is a dense `G_δ`.
  - Every `x ∈ G` has digit 0 with frequency `>= 1/2` in its first `2n` digits for infinitely many `n`. So `x` is not even simply normal.
  - Intersect with `I - α`.
- (e) is Borel's theorem. ∎

**Credits:** BF-07's next-probe sentence (anchor `c` changes `U_n` by `16^n c`), TD-07, HB-06, GA-24, ZSC-06, RM-01…03, and the "every real ξ" statements of the frontier. The frontier's explicit rational seed that "can prescribe any finite carry word while preserving the literal forcing" is the prior form of the finite-precision layer (d).

**Adversarial countermodels:** `-α`, `ξ_N - α`, the comeager set.

**Next falsification opportunity:** any claimed normality step must be shown to fail at `c = -α` and at the XB-05 controls `y-α`, `W1-α` and `TM-α`.

---

## 4. XB-02 — Rational mutations as exact Green-energy transport (PROVED; PROVED-FINITE receipts)

**Domain.** Real `x` (the literal case is `x = α`). The rational seed is `c = a/(2^e q)` with `q` odd and in lowest terms. Put `P = ord_q(16)` (`P = 1` if `q = 1`), `n_0 = ⌈e/4⌉`, and `s_n = {16^n c}`.

**Theorem XB-02.**
- **(a) Periodicity.** `s_{n+P} = s_n` for all `n >= n_0`. If `q = 1` (a dyadic seed), then `s_n = 0` for `n >= n_0`, so the mutated orbit *coincides* with the literal one from time `n_0`.
- **(b) Exact AP invariance.** Write `s_(j) := s_n` for any `n >= n_0` with `n ≡ j (mod P)`; this is well defined by (a). For every window `I ⊂ [n_0, ∞)` and every residue `j`, `μ_{I,j}(x+c) = τ_{s_(j)} μ_{I,j}(x)`. Hence each AP sub-energy and `E_P(I;x+c) = E_P(I;x)` are **exactly** invariant.
- **(c) Transfer.** `J(μ_I(x+c)) <= E_P(I;x)` and `J(μ_I(x)) <= E_P(I;x)`.
- **(d) Sector identity.** Suppose `P | |I|`, so `w_j = 1/P`. Put `A_l = P^{-1} Σ_j e(jl/P) ψ_{μ_{I,j}}`. Then `E_P = Σ_{l=0}^{P-1} ||A_l||²` and `||A_0||² = J(μ_I)`.
  - The mutation sends `ψ_j ↦ T_{s_j} ψ_j`, a unitary translation. At each frequency `h` this acts on `(A_l(h))_l` as the DFT-conjugate of `diag(e(-h s_j))`: a unitary that conserves `Σ_l |A_l(h)|²` and moves energy between the pooled sector `l = 0` and the hidden sectors.
- **(e) Aligned Fourier relation.** If `I = [B, B+L)` with `P | B` and `P | L`, then `μ̂_{I,j}(h) = μ̂_{I,0}(16^j h)`. Hence `J(μ_{I,j}) <= 16^{2j} J(μ_{I,0})` and `E_P <= ((256^P - 1)/(255P)) J(μ_{I,0})`. (Remark, audit 2: if residues are labelled relative to `B`, i.e. `I_j = {B + j + mP}`, the hypothesis `P | B` can be dropped; the partition, hence `E_P`, is the same.)
- **(f) No linear transfer or inverse (base-16 BF-06 analogue).** There is an absolute `C < ∞` with the following property. For every `ε ∈ (0, 1/16]` there are probability measures `μ_±` and orbits `x` such that, for windows `I = [0, 2M)`, `M → ∞`:
  - `J(μ_I(x)) → J(ν) <= C ε⁴`;
  - `E_2(I;x) → (J(μ_+)+J(μ_-))/2 >= 0.0151 ε²`;
  - `J(μ_I(x + 1/17)) → J(ν') >= 0.00195 ε²`.

  Consequently, for `P = 2` and `c = 1/17`, neither `E_2 <= C' J(μ_I)` nor `J(μ_I(x+1/17)) <= C' J(μ_I(x))` holds with `C'` independent of `x`. (Other `(P, c)` are not treated here.) In this family `J(mutated) >= c_0 J(literal)^{1/2}` with `c_0 = 0.00195/√C`.
- **(g) Nonlinear inverse (IMPORT).** BF-05 applied with `(a, b, r) = (16, 16^P, P)` bounds each `J(μ_{I,j})` by a function of `J(μ_I)` that tends to 0 with it. With (c), `J(μ_{I_B}(α+c)) → 0 ⟺ J(μ_{I_B}(α)) → 0`; this is Wall's theorem for shells (RM-01). At the computed shells the BF-05 bound is **vacuous**. NUMERICAL readout H, for `P = 2, 4` at B = 1024, 4096, 16384: the best BF-05 bound on a sub-energy over `K <= 11` is `P/6`, attained at `K = 1`. That is `1/3` and `2/3`, above the trivial bound `1/6`.

**Proof.**
- (a) For `4n >= e`, `16^n c = 2^{4n-e} a/q`. Then `16^{n+P}c - 16^n c = 2^{4n-e} a (16^P - 1)/q ∈ Z`, because `q | 16^P - 1`.
- (b) For `n ∈ I_j`, `z_n(x+c) = z_n(x) + s_(j)` mod 1. J is translation invariant.
- (c) Convexity of the quadratic form `J(·) = ||ψ_·||²`: `||Σ w_j ψ_j||² <= Σ w_j ||ψ_j||²`. Apply this to `ψ_j = T_{s_j}ψ_{μ_{I,j}}`, and also to the literal sub-measures.
- (d) Parseval on `Z/P`: `Σ_l ||A_l||² = P^{-2} Σ_{i,j} C_{ij} Σ_l e((i-j)l/P) = P^{-1} Σ_j J_j`. `A_0` is the pooled feature. Translation `T_s` is unitary on the feature space, since the norm `Σ |f̂(h)|² 2π²h²` is translation invariant.
- (e) `I_j = {B + j + mP}`, so `16^{B+j+mP} h = 16^{B+mP}(16^j h)`. Then `J(μ_j) = Σ_{h≠0} 16^{2j} |μ̂_0(16^j h)|²/(2π²(16^j h)²) <= 16^{2j} J(μ_0)`.
- (f) The construction and estimates:
  - **Measures.** Let `u` be the uniform law on `{0,…,15}`, `v = δ_0 - δ_1`, and `p_± = u ± εv`. Let `μ_+` (resp. `μ_-`) be the law of `Σ d_k 16^{-k}` with independent digits whose laws alternate `p_+, p_-, p_+, …` (resp. `p_-, p_+, …`).
  - **Invariance.** `T_16 μ_± = μ_∓`, and both are `T_256`-Bernoulli, hence ergodic.
  - **Fourier factorization.** Write `h = h'16^m` with `16 ∤ h'`, `φ_±(t) = û(t) ± εg(t)`, `g(t) = 1 - e(-t) = v̂(t)`, and `σ_k = +` for odd `k`, `-` for even `k`. Then `μ̂_+(h) = Π_{j>=1} φ_{σ_{m+j}}(h'16^{-j})` and `ν̂(h) = (F_+(h') + F_-(h'))/2`, where `F_s(h') = Π_k φ_{sσ_k}(h'16^{-k})`.
  - **Upper bound on `J(ν)`.** Since `û(h'/16) = 0`, expand `Π(c_k+x_k) + Π(c_k-x_k) = 2Σ_{|S| even} Π_{k∈S} x_k Π_{k∉S} c_k`. Every surviving `S` contains 1 and some `k >= 2`. So `|F_+ + F_-| <= 2ε|g(h'/16)|(exp(εS(h')) - 1)`, where `S(h') = Σ_{k>=2}|g(h'16^{-k})| <= 5 + 2log_16|h'|`. This gives `|ν̂(h)| <= 2e^{5/16} ε² (5 + 2log_16|h'|) |h'|^{0.0451}`. Summing `|ν̂|²/(2π²h²)` over `h = h'16^m` (both signs of `h'`) gives `J(ν) <= Cε⁴` with `C = (256/255)(4e^{5/8}/π²) Σ_{h'>=1} (5+2log_16 h')² h'^{-1.909} < ∞`.
  - **Lower bound on `J(μ_+)`.** `μ̂_+(1) = εg(1/16) Π_{k>=2} φ(16^{-k})`. We have `|û(t)| >= 1 - (85/2)π²t²` and `ε|g(t)| <= 2πεt`, so the product has modulus `>= 0.991`. Hence `|μ̂_+(1)| >= 0.3866ε` and `J(μ_+) >= |μ̂_+(1)|²/π² >= 0.0151ε²`; likewise `μ_-`.
  - **Lower bound on `J(ν')`.** `ν̂'(1) = (εg(1/16)/2)(e(-1/17)Π_+ - e(1/17)Π_-)` with `|Π_+ - Π_-| <= πε/60`. So `|ν̂'(1)| >= 0.139ε` and `J(ν') >= 0.00195ε²`.
  - **Realization by orbits.** For μ_+-almost every `x` (Birkhoff for `T_256`), the even-time sub-measures converge to `μ_+`. The odd-time ones converge to `T_16μ_+ = μ_-`, because `T_16` maps μ_+-generic points to μ_−-generic points almost surely. The mutation by `1/17` translates even times by `1/17` and odd times by `16/17 ≡ -1/17`. J is weakly continuous. Each such `x` is a same-forcing seed `x - α` (XB-01).
- (g) BF-05's proof uses only positivity `μ_{I,j} <= w_j^{-1} μ_I`, the consecutive-orbit shift relation, and its `G_K` functional. All three hold verbatim for `b = 16^P`. ∎

**Finite exact receipts.** Literal certified shells `B = 1024, 4096, 16384`, cells of width `16^{-8}`, certified enclosure `±2/16^8`. Twelve mutations `c = 1/q` with `q ∈ {3,5,15,17,51,85,255,7,13,9,257,65537}`.
- **D1 (implementation check only):** `E_P` is equal **exactly as rationals** for literal and mutated clouds, and so are all sub-energies. As audit 1 notes, this is tautological by construction (the mutated clouds are exact translates of the rounded literal points); it checks the code and carries no evidence beyond the proof of (b). The same applies to the invariance part of N5.
- **D2:** `J <= E_P` in every case.
- **D3:** the sector identities hold exactly for `P = 2, 4`, literal and mutated.
- **N5:** an independent O(B²) pair sum in Node reproduces `J`, `J_mut` (q = 17, 7, 257) and `E_2`, `E_3`, `E_4` at B=1024, and `J` at B=4096, exactly.
- **Observed:**
  - `J(mutated)/J(literal)` ranges over `[0.2517, 1.6473]`; it equals exactly 1 for `q | 15` (P=1: a constant translation).
  - Example sectors, B=16384, P=2: literal `(5.449e-6, 6.848e-6)`, mutated q=85 `(3.327e-6, 8.971e-6)`, with exactly the same sum.
- **G1:** in the D=2 truncated masking model with **cell-uniform smearing** (each depth-2 cylinder carries uniform mass), `J(pooled) = ε⁴/96` **exactly** for all six ε. N9 recomputes `1/96` by a 16-term sum. **G3 (v2):** the constant is discretization-dependent: the same signed perturbation placed as point masses at the cell left endpoints gives `ε⁴/64` exactly. Only the order `ε⁴` is model-independent (proof of (f)).
- **G2:** `E_2/ε² ≈ 0.0758` and `J(mutated)/ε² ≈ 0.0418` (D = 2, 3; `ε = 2^{-4}…2^{-10}`). The ratio `J(mutated)/J(pooled)` grows from `1.03e3` to `4.2e6`.

**Credits:** Wall's theorem and RM-01 (qualitative); BF-04 (sector Parseval), BF-05 (inverse), BF-06 (base-4 masking). New here: the exact AP-energy invariance and transfer inequality on the repository's J, the aligned Fourier relation, and the base-16 masking with the mutation readout.

**OPEN.** Is there a power inverse `E_P <= C_P J(μ_I)^θ + O_P(1/|I|)` on orbit sub-measures for some `θ > 0`? (f) forces `θ <= 1/2`.

**Next falsification opportunity:** an orbit family with `E_P ≍ J^θ` for some `θ < 1/2`.

---

## 5. XB-03 — Source-specific anti-shadowing (CONDITIONAL on imported Mahler 1953 / Zeilberger–Zudilin 2020; PROVED given them)

**Lemma (shadowing / no wrap; PROVED).**
- **Orbit form.** Let `0 < δ < 1/17`. If `||16^m(x - ξ)|| <= δ` for `m = n, …, n+L-1`, then `dist(16^n(x-ξ), Z) <= δ16^{-(L-1)}`. The converse holds trivially.
  - *Proof.* Let `e_m` be the signed residual. Then `16e_m - e_{m+1} ∈ Z` and `|16e_m| <= 16δ < 1 - δ`, so `e_{m+1} = 16 e_m`.
- **Digit form.** Suppose digits `d_{n+1..n+k}` of `x` are P-periodic with block `A` (as an integer) and prefix integer `D_n`. Then `ξ = (D_n(16^P-1) + A)/(16^n(16^P-1))` shares the first `n+k` digits of `x`, so `|x - ξ| <= 16^{-(n+k)}`.

**Theorem XB-03.**
- **(a) Effective, all periods.** For all `n >= 1` and `P >= 1`: `k_n^{(P)}(α) <= 41n + 42P - 42`. For `n = 0`: `k_0^{(P)} <= 42P`.
- **(b) General rational target, effective.** Let `ξ = a/d` and `δ < 1/17`. If `||16^m(α-ξ)|| <= δ` on `[n, n+L)` with `n >= 1`, then `L < 41n + 42log_16 d - 40 + log_16 δ`. For example, the literal orbit has no full δ-lock to any purely periodic target of period `P` (so `d | 16^P - 1`) on a window `[B, λB)` with `λ >= 42 + 42P/B`. **The dependence on the target's height cannot be dropped** (audit K2): with `B = 100`, `P = 43B + 2 = 4302` and `ξ` the purely periodic number whose block is the first `P` hex digits of α, `|16^m(α - ξ)| < 1/256` for every `m ∈ [100, 4300)`, a full δ-lock of aspect 43; (b) is not violated because its bound is `> 184700 > L = 4200` (receipts I2, N11). Without a height bound every orbit is fully locked on any finite window to a suitable target.
- **(c) Asymptotic (Zeilberger–Zudilin).** For every `ν > μ(π)`, and in particular every `ν > 7.103205334137…`, `k_n^{(P)}(α) <= (ν-1)n + νP + C_ν`. Hence `κ_P(α) <= μ(π) - 1 <= 6.103205334137…`.

**Proof.**
- (a) `π = 16α`. With `q = 16^{n-1}(16^P - 1) >= 15`, `p/q = 16ξ` gives `|π - p/q| <= 16^{1-n-k}`.
  - Reduce to `p'/q'`. If `q' >= 2`, Mahler gives `> q'^{-42} >= q^{-42} > 16^{-42(n-1)-42P}`. If `q' = 1`, `|π - p'| > 1/8`.
  - So `1 - n - k > -42n + 42 - 42P`.
  - For `n = 0`, use `q = 16^P - 1`.
- (b) The lemma gives `|α - ξ - M16^{-n}| <= δ16^{1-L-n}`. The rational `16(ξ + M16^{-n})` has denominator `<= 16^{n-1}d`; apply Mahler.
- (c) Identical, with `|π - p/q| >= c_ν q^{-ν}` for all `q >= 1` (finitely many exceptions absorbed). ∎

**Source specificity: holds for `c = 0`, fails for same-forcing locked mutations.**
- **Coherent seed `c = -α`:** the orbit is `≡ 0`, so the lock depth is `∞` at every n.
- **Every fixed rational target `c = ξ - α`, `ξ ∈ Q`:** the digits are eventually periodic, so `k = ∞`. Receipt E3: `1/7` (P=3), `1/15` (P=1), `5/17` (P=2) and `1/257` (P=4) all have `k_0 >= 600 > 42P`.
- **Contrast: fixed rational *mutations* `c = a/q` are not violators.** Their orbit is that of the irrational `α + a/q`. Since `16(α + a/q) = π + 16a/q`, the same proof gives `k < 41n + 42P - 41 + 42log_16 q`: XB-03 holds with a height-shifted constant. This is consistent with XB-02 (such mutations are harmless).
- **GA-24-type locks (BBP-clock transport):** `s_B = -a/d`, `d` the least power of 3 `>= 16^{2B}B²`, `a = round(d·α̃)`.
  - These approximate the coherent seed, so `|α + s_B| < 16^{-2B}` and the lock starts at **time 0**. The digits `1..2B` are all 0 or all F, giving `k_0 >= 2B > 42` for `B >= 22`.
  - Receipt E0: `k_0 >= 2053, 8199, 32775` at B = 1024, 4096, 16384, with `d = 3^5182, 3^20690, 3^82715`.
  - Every full δ-lock of a window `[B, λB)` to a target of period `P` with `λ >= 42 + 42P/B` also violates (b); the threshold depends on `P` (equivalently on the target height), see the K2 example above.
- **HB-06's same-rail wrong-anchor control.** Its seed has a large denominator `Q` coprime to the selected primes and puts `α + c` within `1/Q` of `1/15`. Since `1/15` sits at relative position `1/15` in each of its cylinders, the digits of `α + c` equal `1` at positions `1 … m` whenever `16^{-m}/15 > 1/Q`. So `k_0 >= log_16(Q/15) - 1`, which exceeds `42` once `Q > 16^{45}`. This is the same argument; no receipt was computed for this control here.
- **Not violated by** (see XB-05):
  - Shallit's `y = K/16`. Its `16y = K` obeys Mahler's inequality, so (a) holds for `y` by the same proof (E5 finite check consistent).
  - The dyadic shell lock. It obeys (a) at **every** n: an exact finite check for `n < 2B` (no censoring), and the theorem for α at `n >= 2B` (E4: 0 violations at all three shells).

**Finite receipts.**
- **C1 / N7:** bound (a) holds at every `n ∈ [0, 33094 - P]` for `P <= 8`, on both independent digit routes. There were 0 censored stretches: every stretch ends at an observed mismatch inside the certified data.
- **Observed record lock excesses** `k - P` on that range:

  | P | max excess | first position n |
  |---|---|---|
  | 1 | 3 | 1665 |
  | 2 | 4 | 11804, digits `282828…` (confirmed by BBP extraction, N4) |
  | 3 | 3 | 11189 |
  | 4 | 3 | 3458 |
  | 5 | 4 | 32682 |
  | 6 | 3 | 828 |
  | 7 | 3 | 300 |
  | 8 | 3 | 7446 |

  These are `≈ log_16 N`. This is an OBSERVED finite readout consistent with typical behaviour; it is not evidence for normality.

**Credits.**
- ZSC-04 already proves the `P = 1` case: effective runs `L <= 41n` via Mahler, with the remark that `41` improves asymptotically to `6.1033` (Zeilberger–Zudilin) and would become `1 + ε` under `μ(π) = 2`.
- GA-29 proves the asymptotic window/height form for any rational orbit, via Zeilberger–Zudilin with `ν = 7.2`.

**Rival reading (audit 2, accepted).** XB-03 is Mahler's theorem restricted to denominators `16^{n-1}(16^P - 1)` and is strictly weaker than Mahler. Its separation of the literal seed from locked mutations is the separation of an irrational number with an effective irrationality measure from rational and near-rational orbits; the BBP chronology enters only through `16α = π`.

New here, and modest:
- the effective version for every period `P` with explicit constant;
- the effective height form (b);
- the explicit check that GA-24's literal lock (from time 0) violates it while a dyadic variant does not;
- finite verification on two independently certified digit routes.

**Next falsification opportunity:** a certified literal P-periodic stretch beyond the bound. This is impossible if the imports hold; finding one would refute an imported theorem or the digit certification.

---

## 6. XB-04 — Diophantine ceiling and the honest gap to normality (PROVED; imports named)

**Theorem XB-04.**
- **(a)** If `x` is normal in base 16, then `κ_P(x) = 0` for every fixed `P`.
- **(b) Sharpness.** For every `f(n) = o(n)` there is a normal `x` with `k_n^{(1)}(x) >= f(n)` for infinitely many n. So **no** `O(g(n))` lock bound with `g = o(n)`, and in particular `O(log n)`, is necessary for normality.
- **(c)** Bounded lock depth implies neither normality nor near-uniform tent laws. Take `x_TM = Σ_{k>=1}(1 + t_k)16^{-k}`, with `t` the Thue–Morse sequence. It has:
  - `k_n^{(P)} <= 2P` for all n, P (Thue 1912: overlap-free);
  - `μ(x_TM) = 2`, since `x_TM = 1/15 + Σ t_k 16^{-k}` (Bugeaud 2011);
  - `||t_{B,4}(x_TM) - u_4||_1 = 1` for **every** B. The orbit lies in `[1/15, 2/15]`, so `t(2) = t(3) = 0` and `t(0), t(1) >= 1/4`.
- **(d) Diophantine ceiling.**
  - `κ_P(α) <= μ(π) - 1 <= 6.103205334137…` (XB-03(c)); effectively `κ_P(α) <= 41`.
  - **No upper bound on μ, not even `μ = 2`, and not Mahler's effective inequality, implies `κ_1 < 1`.** The control `y = K/16`, `K = Σ_{k>=0} 16^{-2^k}`, has `μ(16y) = μ(K) = 2` and `|K - p/q| > 1/(20q²) >= q^{-42}` (`q >= 2`), yet `κ_1(y) = 1`.
  - So `κ_P(α) = 0`, which normality requires by (a), is beyond any μ-type input.
- **(e) Exit counting.** The Diophantine route yields only `Ω(log N)` digit changes among the first N digits (ZSC-04: `>= log_42 N - 2`). This is sharp for the route: `y` satisfies the same inputs with `2log_2 N + O(1)` changes. Normality forces `(15/16 + o(1))N` changes. The gap is logarithmic versus linear.
- **(f) Independence.**
  - Normal Liouville numbers exist (Bugeaud 2002), so normality does not imply `μ < ∞`.
  - `y` is non-normal with `μ = 2`, so `μ = 2` does not imply normality.

**Proof.**
- (a) Suppose `k_n >= εn` for infinitely many n. By pigeonhole, infinitely many of those n share one period block `w`. On such a stretch every length-`MP` window is a rotation of `w^M`. The prefix of length `n+k` therefore contains `>= k - MP + 1` occurrences of the `<= P` words `rot_i(w)^M`. This frequency is `>= (εn - MP)/(n + εn) → ε/(1+ε)`, contradicting the normal limit `<= P16^{-MP}` once M is large.
- (b) Start from any normal sequence (Borel). Choose `n_{j+1} >= 2^{n_j}` and overwrite positions `n_j+1 … n_j+f(n_j)` with 0. Up to N the overwritten positions number `<= f(n_J) + Σ_{j<J} n_j = o(N)`. Changing a density-zero set of positions preserves every block frequency. To rule out a necessary bound `k_n = O(g(n))` for a given `g = o(n)`, apply this with `f = ⌈√(n·g(n))⌉`: then `f = o(n)` and `g = o(f)`, so `k_n >= f(n)` infinitely often is incompatible with `k_n = O(g)`.
- (c) A P-periodic word of length `2P+1` is an overlap `axaxa`; Thue–Morse has none. The tent claim is direct.
- (d)
  - **Bound on `|K - p/q|`.** By Shallit Thms 8–9 (with `u = 16`) every partial quotient of `K` lies in `{0, u-2, u-1, u, u+2}`, so `a_i <= 18` for all `i`. Convergents satisfy `|K - p_n/q_n| > 1/((a_{n+1}+2)q_n²)`, and Legendre gives `|K - p/q| >= 1/(2q²)` for non-convergents.
  - **Lower bound on `κ_1(y)`.** The digits of `y` are 1 at positions `2^k + 1`. At `n = 2^k + 1` the zero run has length `2^k - 1`.
  - **Upper bound.** `κ_1(y) <= μ(16y) - 1 = 1` by the argument of XB-03(c).
- (e) `y` has digit changes only next to positions `2^k+1`. For normal numbers the pair frequency of `aa` is `1/16`. ∎

**Correction to the task framing.** "Normality needs O(log n)-type control" is false as stated. Normality needs, and is not implied by, `o(n)` lock depth (a). `O(log n)` is neither necessary (b) nor sufficient (c); it is only the typical (almost-everywhere, longest-run) scale. The real gap between the Diophantine route and normality is **pointwise versus statistical**: lock depth `O(n)` and `Ω(log N)` exits, against density-one equidistribution.

**Next falsification opportunity:** any claimed derivation of `κ_1(α) < 1`, (CH) or R0 from μ-type inputs must fail on `y`.

---

## 7. XB-05 — The wall for the CUCC resonant diagonal (BOUNDARY; PROVED given the named imports)

**Reduction (inherited).** By GA-22, the average selected cyclic diagonal is asymptotically the tent defect `t_{B,q} - u_q` of the actual sum law. GA-22 is conditional on GA-19–21's imported short-sum theorem as stated there and is not re-proved here. `t_{B,q}` is a functional of the orbit alone, defined for every real orbit. A source-specific diagonal inequality is therefore an inequality on `t_{B,q}(α)`.

**Theorem XB-05.** Fix `q >= 2`.
- **(a) Diophantine wall.** Let `y = K/16`, with digit 1 at positions `2^k+1`. The fixed seed `c_y = y - α` satisfies all of:
  - (i) `|16y - p/q'| > q'^{-42}` for all `q' >= 2` (Mahler's inequality with π replaced by `16y = K`);
  - (ii) `μ(16y) = 2`, so it satisfies every upper bound `μ <= ν` with `ν >= 2` that is known (or claimed) for π;
  - (iii) `16y` is transcendental;
  - (iv) all forcing identities (XB-01);
  - (v) XB-03(a) and XB-03(c) verbatim, by the same proofs.

  Yet `||t_{B,q}(y) - δ_0||_1 → 0`, i.e. `||t_{B,q} - u_q||_1 → 2(1 - 1/q)`.
  - **Explicit N-digit variant.** `x_N = P_N(α) + Σ_{2^k>N} 16^{-2^k}` is a rational translate of K. It agrees with α in N digits, has `|x_N - α| < 16^{-N}` and `μ = 2`, is transcendental, and collapses in the same way. It obeys the explicit Mahler-type inequality `|16x_N - p/q| > 16^{1-2N}/(20q²)`, but not, as far as is proved, Mahler's constant for small `q`.
  - **Combined witness (CONDITIONAL on Mahler 1953 and Zeilberger–Zudilin 2020).** Put `x*_M = P_M(α) + 16^{-M}K`. There is `M_0` such that for every `M >= M_0`:
    - `x*_M` agrees with α in its first `M` digits;
    - `|16x*_M - p/q| > q^{-42}` for all integers `p` and `q >= 2` (Mahler's inequality verbatim);
    - `μ(16x*_M) = 2`, and `16x*_M` is transcendental;
    - XB-03(a) and XB-03(c) hold verbatim;
    - `||t_{B,q}(x*_M) - δ_0||_1 → 0` for every `q`.

    `M_0` is not computed; it depends on the ineffective constant in Zeilberger–Zudilin.
  - Hence **no inequality excluding collapse of the resonant line can be derived** from any combination of: the forcing; the first `N` certified digits, for any `N`; Mahler's effective inequality; an upper bound `μ(π) <= ν` with `ν >= 2`, including the unrefereed `μ = 2` claim; transcendence; and XB-03 itself. Take `x*_M` with `M >= max(N, M_0)`. This holds even along a subsequence of shells and at a single q. **Scope (v2):** the exact zero initial condition `U_0 = 0` (equivalently, the full literal source) is *not* among the listed inputs; with the forcing it defines α, and XB-05(a) says nothing about arguments that use it beyond the listed consequences.
  - **Prior form.** `docs/PI_NORMALITY_FRONTIER.md` (paragraph on the failed-gate endpoint set `E`) already records that dense eventual-Thue–Morse controls, with irrationality exponent 2 and correct finite prefixes, show that "those approximation properties and finite prefix correctness do not alone exclude the canonical point". Part (a) is the same wall stated for the resonant line, with Mahler's exact inequality and XB-03 added to the inputs.
- **(b) Pointwise layer (v2, rewritten after audit K3).** The v1 sentence "No lock-depth statement controls the line" is WITHDRAWN as stated: it is true at the cancellation layer but false at the non-collapse layer. The exact picture:
  - **(b1) Non-collapse inequality (PROVED, elementary; holds for every x).** For `n >= 0` let `ℓ_n = k_n^{(1)}(x)` (the length of the constant run `d_{n+1} = … = d_{n+ℓ}`) if `d_{n+1} ∈ {0, F}`, and `ℓ_n = 0` otherwise. Then for every `q >= 1` and `B >= 1`
    `t_{B,q}(x)(0) <= 1 - B^{-1} Σ_{n∈[B,2B)} min(1, q·16^{-(ℓ_n+1)})`.
    Corollaries (criteria, not progress):
    - *bounded lock depth:* if `k_n^{(1)}(x) <= C` for all `n` in the shell, then `t_{B,q}(x)(0) <= 1 - min(1, q16^{-(C+1)})`;
    - *(CH)-form:* `t_{B,q}(x)(0) <= 1 - min(1, q/256) · #{n ∈ [B,2B): d_{n+1} ≠ d_{n+2}}/B`, so (CH) (ZSC-02) implies non-collapse with an explicit margin;
    - *digit-set form:* `t_{B,q}(x)(0) <= 1 - min(1, q/16) · #{n ∈ [B,2B): d_{n+1} ∉ {0,F}}/B`.
    For α all three inputs are OPEN.
  - **(b2) Every lock bound tending to infinity is compatible with collapse (PROVED; finite instance PROVED-FINITE).** Let `x_g` have hex digits in `{0,1}` with ones exactly at `a_0 = 4`, `a_{j+1} = a_j + ⌈log₂ a_j⌉ + 1`. Then for every `P >= 1` and every `n >= max(4, 2^{P-1})`:
    `k_n^{(P)}(x_g) <= max(2P - 1, ⌈log₂ n⌉)`,
    and for every `q >= 1`, `B >= 4`, `R >= 1`, with `γ_B = ⌈log₂ B⌉ + 1`:
    `t_{B,q}(x_g)(0) >= (1 - R(⌊(B+R-1)/γ_B⌋ + 1)/B) · (1 - q16^{-R}/15)`.
    Taking `R = R_B → ∞` with `R_B = o(log B)` gives `t_{B,q}(x_g)(0) → 1`: collapse. The same construction with gaps `g̃(a_j) + 1`, where `g̃(n) = inf_{m>=n} g(m)`, works for **any** `g(n) → ∞` and gives `k_n^{(P)} <= max(2P-1, g(n))` for `n` large (depending on P). So the scale `⌈log₂ n⌉`, which is the typical longest-run scale for normal numbers, already allows collapse.
  - **Dichotomy.** A pointwise hypothesis "`k_n^{(1)}(α) <= g(n)` for all large n" excludes collapse if `g` is bounded (b1), and is compatible with collapse if `g(n) → ∞` (b2). A bounded `g` is false for every normal number (a normal sequence contains arbitrarily long constant runs), so a pointwise hypothesis that is compatible with normality and of the form `g → ∞` cannot exclude collapse. The intermediate case `liminf g < ∞ = limsup g` is governed by (b1) applied to the set `{n : g(n) <= C}`; if it has positive lower density in late shells, non-collapse follows with margin `density · min(1, q16^{-(C+1)})`. The converse construction for density-zero such sets is not written out here.
  - **Cancellation layer.** `x_TM`: `k_n^{(P)} <= 2P` (bounded) and `μ = 2`; consistent with (b1), `t_{B,16}(x_TM)(0) = 0` (non-collapse), yet `||t_{B,4} - u_4||_1 = 1` for every B. So no pointwise lock statement, even a uniformly bounded one, gives cancellation. W1 (ZSC-05: `k_n^{(P)} <= 2√n + 2P + O(1)`, `κ_P = 0`, collapse) remains a valid but weaker witness than (b2).
  - So the line needs **density** information: the fraction of `n ∈ [B,2B)` spent near each point. (b1) is the exact place where density enters.
- **(c) Rail wall.**
  - **(i) Fixed rational controls (v2, restated after audit gap 2).** A fixed seed keeps the prime-rail apparatus defined on all late shells iff `c ∈ Q`, since the registers must be rational. For `c = a/d`, the rails at `p ∤ d` are unchanged.
    - *Cancellation:* by XB-02 and RM-01, `t_{B,q}(α+c) → u_q` for all q ⟺ `t_{B,q}(α) → u_q` for all q.
    - *Collapse (Proposition, PROVED).* Let `c = a/(2^e q_0)`, `P = ord_{q_0}(16)`, `I = [B, 2B) ⊂ [n_0, ∞)`, `q >= 2`, and put `m_j(B) = |I_j|^{-1} Σ_{n∈I_j} ||z_n(α) + s_(j)||`, the mean distance of the literal residue-class sub-orbit from the point `-s_(j)`. Then
      `2 Σ_j w_j m_j(B) <= 1 - t_{B,q}(α+c)(0) <= q Σ_j w_j m_j(B)`.
      Hence `α + c` collapses along a sequence of shells iff the literal orbit's residue-class sub-orbits concentrate in mean on the periodic orbit `{-s_(j)}` of `-c` along those shells. Example: `c = 1/17` (P = 2) collapses on shell B iff α mean-shadows `{16/17, 1/17}` (digits `F0F0…`/`0F0F…`) there.
    - *Consequence.* A fixed rational control collapses on a shell only if the literal orbit itself is mean-locked there to a periodic orbit; it is therefore not an α-independent witness, and whether it happens is a property of the literal source. Nothing proved excludes it: XB-03 forbids only full sup-locks of aspect `>= 42 + 42P/B`, and says nothing about mean-locks on aspect-2 shells. (CH) for α does not exclude it either, since a mean-lock to `{16/17, 1/17}` has digits `F0F0…` with change density 1; (CH) for the digits of `α + c` would (XB-05(b1) applied to `α + c`). On the computed shells it does not happen (`t_{B,16}(α+1/17)(0) = 0.0627` at B = 16384, table below). The v1 sentence "Fixed rail-preserving controls are therefore never hostile asymptotically" is WITHDRAWN (§12).
  - **(ii)** Every **α-independent** rail-preserving collapse exhibited so far is **shell-dependent** (v1 said "requires"; that claim is WITHDRAWN as unproved, see (i)). Such controls already exist in the repository and lock from time 0: TD-07's shell seeds near `1/15`, HB-06's same-rail wrong-anchor control, and GA-24's 3-power lock. The variant added here, which keeps both the prefix and the tail of α, is the **dyadic shell lock** `c_B = -Σ_{i=B+1}^{2B-1} d_i 16^{-i}`. It has these properties:
    - it changes only the 2-primary part of every register, so all odd-prime rails are unchanged;
    - `|c_B| < 16^{-B}`;
    - its orbit equals the literal one for `n >= 2B`;
    - it gives `t_{B,q}(0) >= 1 - q·16^{-R} - R/B`, so it collapses.

    Each `α + c_B` differs from α in finitely many digits, so every asymptotic invariant (`μ`, `v_16`, `κ_P`, normality) coincides with α's. No asymptotic property of the number α can split α from this family on its own shell.
  - **(iii)** XB-03 **does** split the literal seed from GA-24's literal construction, which locks from time 0. That split is **not robust**: the dyadic shell lock collapses the same shell and satisfies XB-03 at every n (E4).

**Proof.**
- (a) For `n ∈ [B,2B)` let `m(n)` be the next 1-position of `y`. Then `||z_n(y)|| <= 2·16^{-(m(n)-n)}`. At most two 1-positions lie in `(B, 2B+R]`, so at most `2R` shell points have `m(n) - n <= R`. Hence `t(0) >= (1 - 2R/B)(1 - 2q16^{-R})`; take `R = √B`. Then `||t - δ_0||_1 = 2(1 - t(0))`.
  - (i): XB-04(d).
  - (ii): Shallit Thms 8–9 (bounded partial quotients, hence badly approximable, hence `μ = 2`).
  - (iii): Schneider (via Shallit).
  - `x_N`: for `n >= N`, `z_n(x_N) = z_n(K)`. μ is invariant under rational translation. For the Mahler-type bound, write `16x_N = 16K + 16R`, where `16R` has denominator dividing `16^{N-1}`. Then `|16x_N - p/q| = 16|K - p'/q'|` with `q' | 16^N q`, which is `>= 16/(20·16^{2N}q²)`.
  - `x*_M`, step 1 (prefix). `0 < 16^{-M}K < 16^{-M}`. Hence `|16x*_M - π| < 16^{1-M}`.
  - `x*_M`, step 2 (μ, transcendence). `16x*_M` is a nonzero rational affine image of `K`.
  - `x*_M`, step 3 (Mahler verbatim). Let `q >= 2`.
    - *Integer case.* If `p/q ∈ Z`, then `|16x*_M - p/q| >= ||π|| - 16^{1-M} > 1/8` for `M >= 3`, since `||π|| > 0.1415`.
    - *Reduction to K.* `16x*_M - p/q = 16^{1-M}(K - p''/q)` with `p'' = p16^{M-1} - q⌊16^M α⌋ ∈ Z`. So `|16x*_M - p/q| > 16^{1-M}/(20q²)`, by XB-04(d); if `p''/q` is an integer, use `|K - n| >= K > 1/16`.
    - *Large q.* Put `Q_1 = (20·16^{M-1})^{1/40}`. If `q > Q_1`, the bound above exceeds `q^{-42}`.
    - *Constants for small q.* By Zeilberger–Zudilin (`7.2 > μ(π)`) there is `c_0 > 0` with `|π - p/q| >= c_0 q^{-7.2}` for all `p` and all `q >= 1`. Put `q_1 = (2/c_0)^{1/34.8}`. By Mahler, `η = min_{2<=q<q_1} min_p (|π - p/q| - q^{-42}) > 0`. Choose `M_0 >= 3` with `16^{1-M} < η` and `16^{1-M} < (c_0/2) Q_1(M)^{-7.2}` for all `M >= M_0`. This is possible because `Q_1(M)^{-7.2} ≍ 16^{-0.18M}`.
    - *Small q.* For `2 <= q < q_1`: `|16x*_M - p/q| > |π - p/q| - 16^{1-M} > q^{-42}`. For `q_1 <= q <= Q_1`: `|16x*_M - p/q| > c_0 q^{-7.2} - 16^{1-M} > (c_0/2) q^{-7.2} >= q^{-42}`.
  - `x*_M`, step 4 (XB-03). The proofs of XB-03(a) and (c) use only step 3, the integer case and μ.
  - `x*_M`, step 5 (collapse). For `n >= M`, `z_n(x*_M) = z_{n-M}(K)`. The argument for `y` applies on the shifted window `[B-M, 2B-M)`, which contains at most two 1-positions of `K` within reach `R = √B` once `2B > 3M + √B`.
- (b1) Fix `n`. If `d_{n+1} ∉ {0,F}`, then `z_n ∈ [1/16, 15/16)`, so `||z_n|| >= 1/16`. If `d_{n+1} = 0` and the run has length `ℓ < ∞`, then `z_n < 16^{-ℓ} <= 1/16`, so `||z_n|| = z_n >= d_{n+ℓ+1}16^{-(ℓ+1)} >= 16^{-(ℓ+1)}`. If `d_{n+1} = F`, use `1 - z_n = Σ_i (15 - d_{n+i})16^{-i} >= 16^{-(ℓ+1)}` and `z_n > 15/16`. (If `ℓ = ∞` the term below is 0.) So `min(1, q||z_n||) >= min(1, q16^{-(ℓ_n+1)})` in all cases, and `t_{B,q}(x)(0) = 1 - B^{-1} Σ_n min(1, q||z_n||)`. The corollaries: `k_n^{(1)} <= C` gives `ℓ_n <= C`; at a change `d_{n+1} ≠ d_{n+2}` either `d_{n+1} ∉ {0,F}` (term `min(1,q/16)`) or `ℓ_n = 1` (term `min(1,q/256)`).
- (b2) *Lock bound.* Let `n >= max(4, 2^{P-1})` and let `[n+1, n+k]` be a P-periodic stretch (`d_{i+P} = d_i` for `n+1 <= i <= n+k-P`). Every one `a > 2^{P-1}` is followed by a gap `⌈log₂ a⌉ + 1 >= P + 1`. If the stretch contains a one `a`: `a - P >= n+1` would force `d_{a-P} = 1`, a gap `P`, impossible; `a + P <= n+k` would force `d_{a+P} = 1`, impossible; so `k < a + P - n <= 2P`. If it contains no one, `k <= a(n) - n - 1`, where `a(n) = a_{j+1}` is the next one and `a_j <= n` the previous one, so `k <= ⌈log₂ a_j⌉ <= ⌈log₂ n⌉`. *Collapse.* All gaps after `B` are `>= γ_B`, so at most `⌊(B+R-1)/γ_B⌋ + 1` ones lie in `(B, 2B+R-1]`, and at most `R` times that many `n ∈ [B,2B)` have a one in `(n, n+R]`. Every other `n` has `0 <= z_n <= Σ_{i>R} 16^{-i} = 16^{-R}/15`, hence tent value `>= 1 - q16^{-R}/15`. *General g.* `g̃` is nondecreasing, `g̃ <= g` and `g̃ → ∞`; the same two cases give `k <= max(2P-1, g̃(n))` once all gaps after `n - P` exceed `P`, and collapse because the gaps in shell B are `>= g̃(B) + 1 → ∞`.
  - **W1.** A shell contains `<= √B + 2` ones. Points within `R = B^{1/4}` before a one are a vanishing fraction. All other points lie within `2·16^{-R}` of 0. Gaps between ones exceed `P` eventually, so a P-periodic stretch contains at most one 1, giving `k <= gap + 2P`.
  - **TM.** See XB-04(c).
- (c)
  - (i) Rails and cancellation: definitional, together with the GA-22 equivalence and Wall. Proposition: `z_n(α+c) = z_n(α) + s_(j)` mod 1 for `n ∈ I_j`, so `||z_n(α+c)|| = ||z_n(α) + s_(j)||`. Since `1 - t_{B,q}(0) = B^{-1}Σ_n min(1, q||z_n(α+c)||)` and `2u <= min(1, qu) <= qu` for `u ∈ [0, 1/2]`, `q >= 2`, averaging over each `I_j` gives both inequalities.
  - (ii): `16^n c_B` is dyadic. Under `Q/Z = ⊕_p Q_p/Z_p`, adding it to a rational register changes only the 2-primary component. For `n ∈ [B, 2B-R)`, `z_n ∈ [0, 16^{-R})`.
  - (iii): E0 and E4. ∎

**Quantified sup-type split and its L1 imprint (v2, reworded after audits).** For a target of fixed period `P` (height `< 16^P`), XB-03 forces at least one exit from any δ-lock in every window `[n, λn)` with `λ >= 42 + 42P/n` (effective), or `λ > μ(π) + ε` for `n` large (ineffective, Zeilberger–Zudilin). In `[B, ΛB)` it therefore forces `O(log Λ)` exits from a lock to such a target. Without a height bound there are no forced exits at all (K2 example in §5). An exit at time `m` from a δ-lock to `0` means `||z_m|| > δ`, which contributes at least `min(1, qδ)/|I|` to `1 - t_{B,q}(0)`; so the non-collapse margin that the forced exits certify is `O(log Λ/((Λ-1)B)) → 0`. No Diophantine input certifies a non-vanishing margin: `y` satisfies all of XB-03 and has `1 - t_{B,q}(y)(0) <= 2R/B + 2q16^{-R}` with `R = √B` (the constant depends on q). Its windows of aspect `→ 2` are fully locked. Even the conjectural `μ(π) = 2` would exclude full locks only on windows of aspect `> 2`, never on GA's aspect-2 shells. This is rung L2 of ZSC-04's ladder ("at least one change in every shell `[B,2B)`"), which is recorded there as OPEN, with "no implication from μ alone".

**What a successful source-specific diagonal inequality would need.**
- **Non-collapse.** Excluding collapse is implied by **(CH)** (ZSC-02: positive lower density of hex digit changes in every late shell), now with the explicit margin of XB-05(b1): `t_{B,q}(0) <= 1 - min(1,q/256)·(change density)`. (CH) for π is **OPEN**, as are R0 and R1. This is a criterion, not progress.
- **Cancellation.** Full cancellation `||t_{B,q} - u_q||_1 → 0` for all q is equivalent to selected equidistribution (GA-22), i.e. base-16 normality: **OPEN**. This is a criterion, not progress.

**Finite exact controls** (B = 16384 shown; all three shells are in RECEIPT.json `E_controls`; tent values have certified error `<= q/16^8`, or `2q/16^8` for the GA lock).

| control (seed) | odd rails | `J(μ_B)` | `t_{B,16}(0)` | `‖t_{B,16}-u‖₁` | `‖t_{B,4}-u‖₁` | max lock excess in shell (P=1) | XB-03 |
|---|---|---|---|---|---|---|---|
| literal `c=0` | — | 5.449e-6 | 0.0657 | 0.0170 | 0.0079 | 3 | holds (theorem; C1) |
| `1/7` (P=3) | unchanged `p≠7` | 3.371e-6 | 0.0614 | 0.0168 | 0.0027 | — | holds with constant `+42 log_16 7` (Mahler after the rational shift `16/7`); harmless by XB-02 |
| `1/17` (P=2) | unchanged `p≠17` | 6.573e-6 | 0.0627 | 0.0183 | 0.0081 | — | holds with `+42 log_16 17` |
| `1/257` (P=4) | unchanged `p≠257` | 8.976e-6 | 0.0644 | 0.0196 | 0.0071 | — | holds with `+42 log_16 257` |
| dyadic `3/16^5` | unchanged | = literal (exactly) | = | = | = | — | eventually identical orbit |
| coherent `-α` | — | 1/6 | 1 | 1.875 | 1.5 | ∞ (receipt: "censored") | violated |
| Shallit `y=K/16` | undefined (irrational) | 0.166659 | 0.99993 | 1.87487 | 1.49997 | 16382 | **holds** (16y Mahler-compliant; E5) |
| `x_N`, N=1000 | undefined | 0.166659 | 0.99993 | 1.87487 | 1.49997 | 16382 | (c) holds (μ=2); (a) not claimed |
| W1 (ZSC-05) | undefined | 0.165868 | 0.99316 | 1.86133 | 1.49658 | 180 | κ=0 |
| Thue–Morse {1,2} | undefined | 0.137113 | 0 | 1.66103 | 1.00000 | 1 (k<=2P; E6) | holds (bounded) |
| dyadic shell lock `c_B` | **all unchanged** | 0.166646 | 0.99993 | 1.87485 | 1.49990 | 16382 | **holds at every n** (E4) |
| GA-type 3-power lock | unchanged `p≠3` | 0.166667 | ≈1 | 1.875 | 1.5 | — | violated at n=0 (E0) |

Notes on the table:
- `x_N` and `y` give identical readouts on these power-of-two shells. Since `z_n(x_N) = z_{n+1}(y)`, the shells differ only in their `≈1/16` point: `y` has it at `n = B`, `x_N` at `n = 2B-1`. Both points lie in the cell `[1/16, 1/16 + 16^{-8})`. The combined witness `x*_M` has no finite receipt; its Mahler property is ineffective.
- The literal `‖t_{B,16}-u‖₁` values are `0.0778`, `0.0323`, `0.0170` at B = 1024, 4096, 16384. These are OBSERVED finite values; no rate is fitted or inferred.

**v2 receipts for XB-05(b)** (RECEIPT.json `I_audit_response`; Node N12, N13).
- **I3 / N12 (PROVED-FINITE instance of (b2)).** For the control `x_g`, `k_n^{(P)} <= max(2P-1, ⌈log₂ n⌉)` holds at every uncensored `n` with `max(4, 2^{P-1}) <= n < 2^20`, for `P = 1…8`, with 0 violations (backward run-length in Python, naive forward scan in Node). The bound is attained (`k - ⌈log₂ n⌉ = 0` at `n = 4` for P = 1, 2). Mutation checks (`xb_mutation.py`, MUTATION_RECEIPT.json M1, range `n < 2^16`): the bound lowered by 1 is violated at 4141–5146 positions for each P = 1…8, and below `n = max(4, 2^{P-1})` the bound fails at up to 63 positions (P = 8), so the hypothesis `n >= 2^{P-1}` is needed.
- **I4 / N12.** Certified `t_{B,16}(x_g)(0)` (12-digit window enclosure, width `< 10^{-8}`):

  | B | certified `t_{B,16}(0)` | proved lower bound from (b2) | best R | `γ_B` |
  |---|---|---|---|---|
  | 2^10 | 0.911458 | 0.847656 | 1 | 11 |
  | 2^13 | 0.928906 | 0.866569 | 1 | 14 |
  | 2^16 | 0.940739 | 0.878648 | 2 | 17 |
  | 2^19 | 0.949207 | 0.896248 | 2 | 20 |

  These reproduce audit 2's values (0.9115, 0.9289, 0.9407, 0.9492). The approach to 1 is slow (`1 - O(log log B/log B)`); the finite values are OBSERVED, the limit is the theorem.
- **I5 / N13 ((b1) instances).** On the literal shells the lemma bound is `0.1362, 0.1204, 0.1208` against certified `t_{B,16}(α)(0) = 0.0767, 0.0648, 0.0657` (B = 1024, 4096, 16384). The literal change density is `0.9346, 0.9348, 0.9350` (OBSERVED), so the (CH)-form bound is `0.9416`. For `y` and W1 the lemma is sharp to `< 10^{-13}` (the 12-digit enclosure cannot separate them, so those six instances are a falsification test only: the certified lower enclosure never exceeds the bound). For Thue–Morse both sides are 0. A deliberately false strengthening (`16^{-ℓ_n}` in place of `16^{-(ℓ_n+1)}`) is falsified on literal, y and W1 at B = 1024, 4096 (MUTATION_RECEIPT.json M2), so the I5 test has teeth.

**Credits.**
- GA-22 (reduction and equivalence), GA-24 (rail-preserving lock), and GA-29 (asymptotic window split, with its remark that single-shell locks are not excluded).
- GA-30 (lacunary non-BBP counterexample to R0 from action bounds).
- TD-07 and HB-06 (shell-dependent wrong-anchor locks, HB-06 same-rail).
- ZSC-01 Remark 2 (Shallit witness, `μ=2`, `v_16=1`); ZSC-04 (ladder rung L2 OPEN, with no implication from μ); ZSC-05 (W1–W3).
- The frontier's eventual-Thue–Morse wall (finite prefix plus exponent 2) and the operation_causal_vacuum sentence.

New here:
- the wall restated for the resonant line, with an explicit list of inputs and the single combined witness `x*_M`, which includes Mahler's exact inequality and XB-03;
- the explicit Mahler-compliant fixed control `y`, which satisfies XB-03 verbatim;
- the dyadic shell lock, which keeps prefix and tail, preserves every odd rail and satisfies XB-03 at every n;
- the quantified `O(log Λ / B)` imprint;
- (v2) the explicit non-collapse inequality (b1), the collapse construction for every `g → ∞` (b2), and the fixed-rational-control Proposition (c)(i). Credit: the bounded-lock/non-collapse observation and the `⌈log₂ n⌉` control were proposed by Audit 2 (K3); the AP-collapse case of fixed controls was raised by Audit 1 (gap 2). "(CH) ⟹ non-collapse" was already stated qualitatively in v1 and rests on ZSC-02's definition; (b1) adds the explicit margin.

**Next falsification opportunity.** Any proposed source-specific diagonal inequality must be *false* for `y - α`, `x_N - α`, `W1 - α`, `TM - α` and the dyadic shell lock. So its proof must use a property of π that these controls lack, and the controls must be run against it first. All of them are scripted in `xb_probe.py` (`control_digits`). A proof of (CH) for π would break the wall at the non-collapse level, not at cancellation.

---

## 8. Failed attempts and productive failures (preserved)

- **F1. "An irrationality-measure bound for π prevents shell locking; so the resonant diagonal cannot collapse."** REFUTED as an inference, BOUNDARY. A full lock of `[B,2B)` sits at the Dirichlet scale `|π - p/q| ≈ q^{-2}`, which no μ-bound excludes. `y` realizes collapse with `μ = 2` and with Mahler's exact inequality (XB-05(a); E1, E5, F1, F2). `x*_M` does so while also keeping any prescribed finite prefix of α.
- **F2. "No long periodic stretches implies tent-law cancellation."** REFUTED by W1 (`κ = 0`, collapse) and Thue–Morse (`k <= 2P`, L1 = 1) (XB-05(b); E1, E6).
- **F3. "Rational mutations change the Green energy at most linearly", i.e. `J(μ(x+c)) <= C J(μ(x))`.** REFUTED (XB-02(f); G1, G2, N9). The ratio reaches `4.2e6` at `ε = 2^{-10}` in the exact models.
- **F4. "A linear inverse `E_P <= C J(pooled)` holds."** REFUTED (same family; BF-06 base-4 version inherited).
- **F5. "GA-24's lock is invisible to Diophantine information."** Partially corrected. The BBP-clock transport of GA-24's construction (GA-24 itself lives on the Gaussian clock) violates XB-03 at n=0 (E0). The robust version (the dyadic shell lock) evades it (E4). GA-29's caveat about single-shell locks stands.
- **F6. "BF-05 gives usable finite-shell control of AP energies."** Vacuous at `B <= 16384` (NUMERICAL readout H: best bound `P/6` for `P = 2, 4`, against the trivial `1/6`).
- **F7. Orchestrator framing "O(log n) control".** Corrected (XB-04(a–c)).
- **F8. Requested verbatim phrase about the CUCC diagonal.** Not found; the actual definitions are quoted in §2.
- **F9. Searching for a source-specific inequality on the resonant line beyond XB-03.** None was found. The obstruction is the wall XB-05, not a lack of effort on a particular functional. One collapsing control, `x*_M`, satisfies every input in the XB-05(a) list at once.
- **F10 (v2, WITHDRAWN after audit K1). "Every identity or inequality built from `r(n)` and the recurrence holds at every seed."** False: `U_1 > 0` holds at `c = 0` and fails at `c = -α` (I1, N10). Replaced by the seed-covariant formulation XB-01(a).
- **F11 (v2, WITHDRAWN after audit gap 1). "No finite certificate, including exact registers `U_0..U_N`, can certify normality."** Exact `U_0 = 0` pins the seed; the Baire argument applies only to finite observational data (digits, finite words, finite-precision registers). Replaced by XB-01(d).
- **F12 (v2, WITHDRAWN after audit K2). "XB-03 fails for every full lock of a window of aspect `> 42`" / "forces an exit in every window of aspect `> 42`".** False without a height bound on the target: the literal orbit is fully 1/256-locked on `[100, 4300)` to a period-4302 target (I2, N11). Corrected to `λ >= 42 + 42P/n` (target period P).
- **F13 (v2, WITHDRAWN after audit K3). "No lock-depth statement controls the line; any pointwise strengthening of XB-03 is insufficient."** False at the non-collapse layer: bounded lock depth excludes collapse (XB-05(b1)). Correct form: the dichotomy of XB-05(b) (bounded ⟹ non-collapse; any `g → ∞` compatible with collapse; nothing pointwise gives cancellation).
- **F14 (v2, WITHDRAWN after audit gap 2). "Fixed rail-preserving controls are never hostile asymptotically; rail-preserving collapse requires shell-dependent controls."** Unproved: a fixed rational control collapses exactly when the literal orbit is mean-locked to a periodic orbit on that shell (XB-05(c)(i) Proposition), which nothing proved excludes. Replaced by the Proposition and by "every α-independent rail-preserving collapse exhibited so far is shell-dependent".

---

## 9. Status table (v2)

| ID | Claim (short) | Status | Proof / receipt |
|---|---|---|---|
| XB-01(a) | seed-covariant statements hold at every seed; non-covariant (seed-pinning) statements such as `U_0 = 0`, `U_1 > 0`, register rationality are exactly the source data | **BOUNDARY** (PROVED) | §3; A5, I1, N10 |
| XB-01(b,c) | realization of every orbit; any hypothesis true at a non-normal seed cannot imply normality | **BOUNDARY** (PROVED) | §3 |
| XB-01(d) | finite observational data (digits, finite words, finite-precision registers) cannot certify normality (comeager non-normal seeds in the consistency interval) | **BOUNDARY** (PROVED; Baire) | §3 |
| XB-01(e) | a.e. seed normal; says nothing about `c = 0` | **BOUNDARY** (PROVED; Borel) | §3 |
| ~~XB-01(a) v1~~ "every identity or inequality built from r(n)" | — | **WITHDRAWN** (false: `U_1 > 0`) | F10 |
| ~~XB-01(d) v1~~ "includes exact registers `U_0..U_N`" | — | **WITHDRAWN** (exact `U_0 = 0` pins the seed) | F11 |
| XB-02(a–e) | rational mutation: periodicity, exact AP invariance, `J <= E_P`, sector identity, aligned Fourier relation | **PROVED**; finite **PROVED-FINITE** (D1 and the N5 invariance part are implementation checks only) | §4; D1–D3, N5 |
| XB-02(f) | no linear transfer or inverse, for `P = 2`, `c = 1/17` (base-16 masking; one-sided `ε⁴` / `ε²` bounds) | **PROVED** (Birkhoff/Bernoulli classical); models **PROVED-FINITE** | §4; G1–G3, N9 |
| XB-02(g) | nonlinear inverse | **IMPORT** (repository BF-05) + **NUMERICAL** vacuity readout | §4; H |
| XB-02 open | power inverse with `θ ∈ (0, 1/2]` | **OPEN** | — |
| XB-03(a,b) | effective anti-shadowing `k < 41n + 42P - 41`; general rational targets with height-dependent bound | **CONDITIONAL** on Mahler 1953 (PROVED given it) | §5; C1, N7, E0, E3, E4 |
| XB-03(c) | `κ_P(α) <= μ(π) - 1 <= 6.1033` | **CONDITIONAL** on Zeilberger–Zudilin 2020 | §5 |
| ~~XB-03 summary v1~~ "fails for every full lock of aspect > 42" | — | **WITHDRAWN** (needs target-height qualifier; literal aspect-43 lock to a period-4302 target) | F12; I2, N11 |
| XB-04(a,b) | normal ⟹ `κ_P = 0`; `o(n)` sharp | **PROVED** | §6 |
| XB-04(c) | bounded locks do not imply normality (TM) | **PROVED** given Thue 1912, Bugeaud 2011 | §6; E6 |
| XB-04(d) | no μ-input gives `κ_1(α) < 1` | **PROVED** given Shallit 1979 (author PDF read), Legendre | §6; F1, F2, N8 |
| XB-04(e,f) | exit counting (log vs linear); μ and normality independent | **PROVED** (ZSC-04, Bugeaud 2002 credited) | §6 |
| XB-05(a) | Diophantine wall: `y`, `x_N`, `x*_M` collapse while satisfying the listed inputs (`U_0 = 0` not among them) | **BOUNDARY** (PROVED given Shallit; `x*_M` CONDITIONAL on Mahler + Zeilberger–Zudilin; GA-22 reduction inherited) | §7; E1, E5, F1, F2 |
| XB-05(b1) | non-collapse inequality `t_{B,q}(0) <= 1 - B^{-1}Σ min(1, q16^{-(ℓ_n+1)})`; corollaries: bounded lock depth, (CH), digit-set forms | **PROVED** (elementary); instances **PROVED-FINITE** (literal, TM) / falsification test (y, W1). Criterion, not progress | §7; I5, N13, M2 |
| XB-05(b2) | for every `g → ∞` there is a collapsing control with `k_n^{(P)} <= max(2P-1, g(n))`; explicit `⌈log₂ n⌉` control | **PROVED**; finite instance **PROVED-FINITE** | §7; I3, I4, N12, M1 |
| XB-05(b) dichotomy / cancellation layer | bounded ⟹ non-collapse; `g → ∞` compatible with collapse; no pointwise statement gives cancellation (TM) | **BOUNDARY** (PROVED given Thue) | §7 |
| XB-05(c)(i) Proposition | fixed rational control collapses iff the literal residue-class sub-orbits mean-concentrate on the periodic orbit of `-c` (`2Σw_j m_j <= 1 - t <= qΣw_j m_j`) | **PROVED** | §7 |
| XB-05(c)(ii,iii) | dyadic shell lock: odd rails, prefix and tail preserved, collapses shell B, satisfies XB-03 at every n | **PROVED**; finite **PROVED-FINITE** | §7; E4 |
| ~~XB-05(b) v1~~ "no lock-depth statement controls the line" | — | **WITHDRAWN** (false at non-collapse layer) | F13 |
| ~~XB-05(c) v1~~ "fixed rail-preserving controls never hostile; collapse requires shell-dependent controls" | — | **WITHDRAWN** (unproved; replaced by the Proposition) | F14 |
| finite readouts | record locks, J ratios, literal tent L1, model ratios, literal change density | **OBSERVED** (exact rationals; certified enclosures) | RECEIPT.json |
| π base-16 normality; TARGET PS; R0; R1; (CH); non-collapse of `t_{B,q}(α)`; mean-lock exclusion for fixed rational controls on α | — | **OPEN** | — |

---

## 10. Exact reproduction (v2)

Run from `research/2026-12-14/principia_reditus/bbp/`, one at a time, in this order, never `python -I`:

```sh
timeout 1800 nice -n 10 python xb_probe.py > probe_stdout.txt 2>&1        # exit 0, ALL_PASS 34 checks, 51.1 s
timeout 1800 nice -n 10 node xb_check.mjs > check_stdout.txt 2>&1                                        # exit 0, ALL_PASS 13 checks, 14.8 s
timeout 1800 nice -n 10 python xb_mutation.py > mutation_stdout.txt 2>&1  # exit 0, ALL_MUTANTS_KILLED
```

The exit codes above were read from the shell (`$?`) after each command; the stdout files contain only the scripts' own output (v1's files had an appended `exit=0` line that the documented command does not produce; that is no longer the case).

**Order.** The probe writes `RECEIPT.json` and `alpha_hex_digits.txt`. The Node check reads them, recomputes everything it checks independently, writes `RECEIPT_node.json` and merges a `node_check` section into `RECEIPT.json`. The mutation script imports the probe's functions and writes `MUTATION_RECEIPT.json`. No receipt was written by hand.

**Determinism (v2).** Receipts contain no wall-clock fields, and the probe no longer carries over an earlier `node_check` section. Running probe + Node twice gave byte-identical `RECEIPT.json`, `RECEIPT_node.json` and `alpha_hex_digits.txt`. The `*_stdout.txt` files contain elapsed times and are therefore reproducible only modulo those lines.

**Environment:** Python 3.12.3, sympy 1.12 (symbolic monotonicity/tail proofs only), Node v22.23.1, Linux.

**Hashes** (sha256, final state):
- `xb_probe.py` 84f5c32785794ea9b65002d61f08cb4da3d70da15f1db9a3227974a5de0ea6f1
- `xb_check.mjs` ca22ffe6c73f8048adef76b939ed475bb49df94089f50af35a53dae3a01489d8
- `xb_mutation.py` 218c78f47c589879641cc949b658d7d2a4c17710461c1d783d191448cb4f147c
- `alpha_hex_digits.txt` b05f8506a22fb216dc9a7c48f048c65715426fc83bb671f1bd24b198d2299a3b (unchanged from v1). Digit-string hash `9fd6e722…6c8c` (33095 hex digits of π/16 from `U_33100`; Machin agrees on all of them).
- `RECEIPT.json` (after Node merge; deterministic) b8e5f92115ac3c056370c296771ba75dbeb977c2799f57df726a833644b6adcd
- `RECEIPT_node.json` (deterministic) b4240f255e73e702e3c52d889edf1dc9b63e1b4149088ea1ba0a87c0ef394a13
- `MUTATION_RECEIPT.json` 7c007109eab7a4e028d47e4c515bcab5095542302ccd248737ce39c22a4e3914
- `probe_stdout.txt` 7d713946cd00fadf3cd91fbb409bad3d56fdcadf37957c2e16825961b3337182, `check_stdout.txt` 5592e104d0b03c51cdcec3145e620156c137515f81af8f86d53318b766b7f819, `mutation_stdout.txt` 72f86ba1d129eef8c5ac6adcbe8e69392f6ec39fed6d43bed3bba10d0217ea2b (this run; modulo elapsed-time lines)
- `RECEIPT.json` records the sha256 of both scripts (`script_sha256`, `node_check.script_sha256`); `MUTATION_RECEIPT.json` records its own and the probe's. They match the values above.
- All v1 checks (A1…H, 28 checks) pass unchanged in v2; v2 adds G3 and I1–I5 (probe) and N10–N13 (Node).

**What the scripts certify.** All acceptance checks are exact integer/rational arithmetic. The digits of π/16 come from the literal zero-seeded register: `16^G α ∈ (Σ_{k<=G} ⌊16^{G-k} r(k)⌋, … + G + 1)`, with no external π digits. They are independently reproduced by:
- Machin's formula in BigInt (`28511 + 8379` terms, rigorous floor bounds);
- BBP modular digit extraction at n = 0, 1000, 11804, 20000, 32000.

In the ledger's terms the 33095 digits are *Demonstrated* by two independent rigorous-enclosure routes (engineering certificate, not kernel-checked). Floats appear only in labelled displays and the BF-05 NUMERICAL readout. The full repository suite, provenance scripts, Lean and hosted CI were **not** run; this is an isolated scratch packet.

---

## 11. Next falsification opportunities (ranked)

1. **Density input for π.** `y`, W1 and `x_g` all violate (CH), so any proof of (CH) or R0 for π must use a property they lack. By XB-05(b1) any such density statement gives an explicit non-collapse margin. Test candidate arguments against the scripted controls first.
2. **Mean-lock exclusion.** Prove, for some fixed rational `c` with `P >= 2`, that the literal orbit is not mean-locked to the periodic orbit of `-c` on late shells (XB-05(c)(i)). It is OPEN. It is not implied by XB-03, and not by (CH) for α either: the period-2 orbit `0F0F…` has change density 1. It is implied by (CH) for the digits of `α + c`, which is a different OPEN statement about α.
3. **XB-02 open exponent.** Find an orbit family with `E_P ≍ J^θ` for `θ < 1/2`, or prove a `θ`-power inverse for orbit sub-measures.
4. **Robust split in the resonant line.** Look for any functional of the literal source, beyond `t_{B,q}`, that separates α from the dyadic shell-lock family on shell B. By XB-05(c) it must use the literal digits inside the shell.
5. **Intermediate lock bounds.** Write out (or refute) the collapse construction for lock bounds `g` with `liminf g < ∞ = limsup g` whose small-value set has density zero in shells.

---

## 12. Audit response (v2)

Two independent audits were received: Audit 1 (proof audit, verdict BLOCK on two statement-level gaps) and Audit 2 (refutation attempt, verdict SURVIVED on substance with two killed sentences and one boundary leak). Every item is listed with its disposition. Withdrawn statements stay visible in §8 (F10–F14) and §9.

**Audit 1 (proof audit).**

| # | Item | Disposition |
|---|---|---|
| A1-G1 | XB-01(d) clause "includes … any exact registers `U_0,…,U_N`" is unsupported: exact `U_0 = 0` pins the seed; Baire works on cylinders | **CONFIRMED; claim WITHDRAWN and restated.** XB-01(d) now covers finite observational data only (digits, finite words, registers to precision ε, with the consistency interval `|c| < ε16^{-N}` computed). "Finite certificate" replaced by "finite observational data"; exact source data and proofs explicitly not covered (F11). |
| A1-G2 | XB-05(c)(i)→(ii) "fixed rail-preserving controls never hostile; collapse requires shell-dependent controls" does not follow; a fixed control collapses when α is AP-collapsed | **CONFIRMED; claim WITHDRAWN and replaced by a proved Proposition**: `2Σ_j w_j m_j <= 1 - t_{B,q}(α+c)(0) <= qΣ_j w_j m_j`, i.e. collapse of `α+c` ⟺ mean-lock of the literal residue-class sub-orbits onto the periodic orbit of `-c`. (ii) now reads "every α-independent rail-preserving collapse exhibited so far is shell-dependent" (F14). New observation from this repair: (CH) for α does **not** exclude such mean-locks (the orbit `0F0F…` has change density 1). |
| A1-m1 | XB-02(f) "Consequently…" proved only for `P = 2`, `c = 1/17` | **CONFIRMED; fixed** (sentence now names them). |
| A1-m2 | §0 "`J(pooled) ~ ε⁴`, `J(mutated) ~ ε²`" should be one-sided; exact `ε⁴/96` is a D = 2 model property | **CONFIRMED; fixed** in §0 and §4 (G1 now says "cell-smeared D = 2 model"). |
| A1-m3 | F5 says "GA-24's literal construction"; E0 is its BBP-clock transport | **CONFIRMED; fixed.** |
| A1-m4 | XB-04(b) needs the step `f = √(n·g)` to rule out a necessary `O(g)` bound | **CONFIRMED; added** to the proof. |
| A1-m5 | `s_j` notation in XB-02(b) | **CONFIRMED; fixed** (`s_(j)`, well defined for `n >= n_0`). |
| A1-m6 | L1-imprint paragraph argues the wrong direction; the ceiling is witnessed by `y`, constant depends on q | **CONFIRMED; reworded**: forced exits certify a margin `>= min(1,qδ)·#exits/|I|` = `O(log Λ/((Λ-1)B))`, and `y` shows no Diophantine input certifies more (`1 - t(y)(0) <= 2R/B + 2q16^{-R}`). |
| A1-m7 | XB-05(a) should state that `U_0 = 0` is not among the inputs | **CONFIRMED; added** (§0 item 5 and §7(a) "Scope"). |
| A1-R1 | `RECEIPT.json`/`RECEIPT_node.json` hashes not reproducible because of `elapsed_s` | **CONFIRMED; fixed more strongly than requested**: receipts no longer contain wall-clock fields or a carried-over `node_check`; two consecutive runs gave byte-identical receipts (§10). |
| A1-R2 | stdout files end with an `exit=0` line the documented command does not produce | **CONFIRMED; fixed**: regenerated with the documented commands; exit codes reported from the shell in §10. |
| A1-D1 | D1 and the N5 invariance part are tautological by construction | **CONFIRMED; relabelled** "implementation check only" (§4, §9). |
| A1-cert | "certified" digits are *Demonstrated* (engineering register) in ledger terms | **CONFIRMED; wording added** (§10). The two routes are rigorous integer enclosures, so AGENTS.md item 8 is met for these finite digits; no status change for any theorem. |
| A1-weak | E1, E3, F2 are weak but honestly labelled | **No change needed.** |
| A1-N8 | N8's "want" table was transcribed twice from the same reading of Shallit | **Acknowledged; no change.** Both encodings come from one reading of the author's PDF; an error in that reading would be common-mode. The theorem uses only Shallit's bounded-quotient statement (Thm 9), not the counts. |

**Audit 2 (refutation attempt).**

| # | Item | Disposition |
|---|---|---|
| A2-K1 | XB-01(a) "every identity or inequality built from r(n) and the recurrence holds at every seed" is false (`U_1 > 0`) | **CONFIRMED; claim WITHDRAWN** (F10) and replaced by the seed-covariant formulation. The counterexample is now a receipt: I1 (literal register) and N10 (Machin) certify `π > 47/15`. |
| A2-K2 | "fails for every full lock of a window of aspect > 42" and "forces an exit in every window of aspect > 42" lack a height bound | **CONFIRMED; claims WITHDRAWN** (F12) and corrected to `λ >= 42 + 42P/n` for targets of period P (height-dependent in general). The aspect-43 literal lock to a period-4302 target is reproduced exactly (I2, N11). |
| A2-K3 | XB-05(b) is a wall against cancellation, not non-collapse; bounded lock depth excludes collapse; `⌈log₂ n⌉` control collapses | **CONFIRMED in substance; claim WITHDRAWN** (F13) and replaced by XB-05(b1) (explicit non-collapse inequality, with bounded-depth, (CH) and digit-set corollaries) and XB-05(b2) (collapse for every `g → ∞`, proof given; the `⌈log₂ n⌉` control is verified exactly: I3, I4, N12; mutation-checked: M1, M2). Audit 2's numbers 0.9115, 0.9289, 0.9407, 0.9492 are reproduced. **Partially REJECTED as worded:** "for any *unbounded* g there is a collapsing control" and "no pointwise statement compatible with normality reaches non-collapse" are too strong. Counterexample to the first: `g(n) = 1` for even n and `g(n) = n` for odd n is unbounded, but `k_n^{(1)} <= 1` at every even n forces a digit change at every even n, so by (b1) `t_{B,q}(0) <= 1 - min(1,q/256)/2`: no collapse. The correct hypothesis is `g(n) → ∞`; the intermediate case is stated as open (§11 item 5). The second sentence is replaced by the weaker proved form in the Dichotomy. Audit 2's `k3.py` did not compute lock depths (its run loop has no effect); the lock bound is now verified by our scripts. |
| A2-rival | XB-03 is Mahler restricted to `16^{n-1}(16^P-1)`; its source specificity is only "effective irrationality measure vs near-rational" | **ACCEPTED**; stated in §0 item 3 and §5. No status change. |
| A2-cite | Mahler reprint is *Documenta Math. Series* 8, "The Legacy of Kurt Mahler", DOI 10.4171/dms/8/31, pp. 557–570 | **CONFIRMED** (Crossref record read 2026-12-14); citation corrected in §2. |
| A2-PB | `P | B` unnecessary in XB-02(e) | **ACCEPTED as a remark**, valid when residues are labelled relative to B (§4). |
| A2-1/96 | `1/96` is exact for the cell-smeared D = 2 model; point masses give `1/64` | **CONFIRMED**; new exact check G3 (`1/64` point-mass, `1/96` cell-smeared). |
| A2-survivals | all other proofs, constants, citations and finite values re-derived and reproduced | No change. |

**Net effect on the theorem list.** No theorem lost its proof and no status label was raised. Five sentences are WITHDRAWN (F10–F14). XB-01(a,d), the XB-03 summary and XB-05(b,c) were restated. Added: XB-05(b1) (PROVED, a criterion), XB-05(b2) (PROVED), the XB-05(c)(i) Proposition (PROVED), receipts G3, I1–I5, N10–N13 and the mutation receipt M1, M2. **π base-16 normality remains OPEN.**

---

**Fellowship.**
- *Frodo* follows the literal source: `U_0 = 0`, the four signed poles, digits certified from `U_33100` itself.
- *Sam* keeps the ledgers: exact AP energies, sector tables, lock arrays with hashes, tent laws, Machin and BBP cross-receipts.
- *Smeagol* proposes the route: π's irrationality measure as a source-specific lever that should keep the zero-seeded orbit off locks and so cancel the CUCC diagonal.
- *Gandalf* verifies:
  - XB-03 holds for the literal seed and fails for the coherent, rational-target and GA-24 locks;
  - rational mutations are exact AP-energy transport with no linear transfer;
  - the route's output is sup-type with vanishing L1 imprint;
  - (v2) two independent auditors re-derived every proof and killed five over-broad sentences, now WITHDRAWN and kept visible (F10–F14).
- *Gollum's* tempting false identification is "π is Diophantine-tame, hence its orbit cannot lock, hence the resonant diagonal cancels". Shallit's `y = K/16` refutes it: it is Mahler-compliant with `μ = 2` and satisfies XB-03 verbatim, yet it collapses. `x*_M` does the same while keeping any finite prefix of π/16. The `⌈log₂ n⌉` control `x_g` collapses with lock depth at the typical normal scale, and Thue–Morse has bounded lock depth yet does not cancel. (v2: Gollum's *second* temptation, caught by the auditors, was "no lock-depth statement controls anything"; bounded lock depth does exclude collapse, XB-05(b1).)

**π normality remains OPEN.**
