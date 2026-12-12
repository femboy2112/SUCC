# The Frontier Ladder: R0, R1 and TARGET PS

*Continue into Main XXIX · [Whiting out and π](Bookset-Vol-VII-Whiting-Out-and-Pi.md)*

*Encyclopedia of Observational SUCC — Frontiers. This article lays out the strict ladder of signed statements below base-16 π normality, the single necessary-and-sufficient criterion TARGET PS at the top of the proven reductions, the sharp-but-insufficient SP3 deficit, the logarithmic "moat" that normalizes to one, the necessary Diophantine cost, and the moving-resolution alternate route. Every rung named here is **OPEN for π**. For the source these statements are made about, see [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md); for the full scoreboard see [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md).*

## 1. Plain-language meaning

Proving π base-16 normal means proving that a certain signed exponential sum cancels for every nonzero mode. That target sits at the top of a **ladder**: a chain of strictly weaker statements, each of which would follow from normality and each of which is still unproven for π. The weakest rung, R0, merely asks that the binary digit changes of π occur with positive lower density on late shells. Above it is R1, then two "digit-change" rungs, then normality itself.

Separately, the theory has distilled normality to one inequality, **TARGET PS**: a single signed pair-count at the one fixed width $1/16$. The decisive and carefully guarded fact is that TARGET PS is *equivalent* to normality — the equivalence is a proved conditional theorem — but the inequality itself has **not** been proved. The strongest thing actually proved on the real source, SP3, is a sharp constant that is nonetheless far too small to close TARGET PS.

## 2. Why it is necessary in the framework

A theory of finite observers needs a map of exactly how far the evidence reaches and where it stops. The ladder is that map: it separates statements that are genuinely weaker (and might be attacked first) from the full target, and it attaches explicit thresholds and witnesses to each rung so that no finite computation can be mistaken for a proof. TARGET PS is the single load-bearing obligation the whole π program points at; SP3 is the honest high-water mark; the Diophantine cost and the hostile seed are the fences that show which easy routes are already closed.

## 3. How it differs from the conventional use

Conventional normality proofs (for artificial constants, or for almost-every number) do not come with a *source-specific* reduction to one inequality on an authenticated orbit, nor with a ledger of which implications are proved "for every real number" versus proved "for π". Observational SUCC keeps both distinctions explicit. In particular the ladder implications (LMF-03) are theorems about *every* real number — so they prove nothing about π's statistics on their own — while the thing that would matter, the selected premise for π, remains open at every rung.

## 4. Rigorous definitions (declared model)

**Shell means.** With $z_n=\{16^n\xi\}$ and integer $B\ge1$,

```math
W_B(h)=\frac1B\sum_{n=B}^{2B-1}e(h z_n),\qquad
\nu_B=\frac1B\sum_{n=B}^{2B-1}\delta_{z_n}.
```

**The ladder (LMF-03; every implication strict, with explicit witnesses).**

| Rung | Signed form | Digit form |
|---|---|---|
| R0 | $`\limsup_B\mathrm{Re}\,W_B(1)\lt 1`$ | binary digit changes have positive lower shell density |
| R1 | $`\limsup_B\lvert W_B(1)\rvert\lt 1`$ | no shell limit is a single fixed-point mass |
| (CH) | $`\limsup_B\mathrm{Re}\,W_B(15)\lt 1`$ | hex digit changes $`d_n\ne d_{n+1}`$ have positive lower shell density |
| (CH$`_k`$) | $`\limsup_B\mathrm{Re}\,W_B(16^k-1)\lt 1`$ | $`d_n\ne d_{n+k}`$ with positive lower shell density |
| normality | $`W_B(h)\to 0`$ for all $`h\ne 0`$ | — |

with normality $\Rightarrow$ (CH$_k$) $\Rightarrow$ (CH) $\Rightarrow$ R1 $\Rightarrow$ R0. **For π all rungs are OPEN.**

**TARGET PS**. On each integer shell start blocks at $B$ and at every $B\lt t\lt 2B$ with $2t-1$ prime, let $S_B$ be the ordered pairs more than $\lfloor B^{1/5}\rfloor$ blocks apart, and $d_{n,l}=\lVert v_l-v_n\rVert_{\mathbb{R}/\mathbb{Z}}$. The criterion is: for every $\varepsilon\gt0$ there is $B_0$ so that for **every** integer $B\ge B_0$,

```math
\sum_{(n,l)\in S_B}(1-16\,d_{n,l})_+\ \le\ \frac{\lvert S_B\rvert}{16}+\varepsilon B^2 .
```

Equivalently, with $L_B(1)=B^{-2}\sum_{S_B}[16(1-16d_{n,l})_+-1]$, the criterion is $\limsup_B L_B(1)\le0$.

## 5. A simple worked example — why SP3 cannot be pushed to TARGET PS

**SP3** sums the two fresh forcing terms over the full far mask. With the natural logarithm it proves

```math
\liminf_{B\to\infty}\big(15\lvert S_B\rvert-B^2 L_B(1)\big)\ \ge\ 12-16\log 2\approx 0.909 \gt 0 .
```

Now run the **hostile locked seed**: keep the four-pole forcing but set $U_0=-\pi/16$. Its completed gap is identically zero, so its signed cofactor gap differs from the moving center $g_{n,h}$ by at most $H_B^{-1}+\delta_h/(10B)$; all its pair distances lie below $1/16$ eventually, and its unnormalized deficit tends to **exactly** $12-16\log2$ while its normalized far energy tends to $15$. So SP3's constant is *attained* by a seed that is not normal. The lesson is quantitative: SP3 saves only order $B^{-2}$ from the normalized maximum $15\lvert S_B\rvert/B^2$, which tends to $15$ — it controls only the forcing tip-scale $h/B^3$, not the fixed-width shoulder out to $1/16$. Drift, curvature and known forcing alone therefore cannot deduce TARGET PS. **SP3 is PROVED-LOCAL, sharp, and INSUFFICIENT.**

## 6. Main established results (with status labels)

- **TARGET PS $\iff$ normality (Proof Spine Step 6).** The fixed-width inequality is necessary and sufficient for π base-16 normality: sufficiency from the positive-semidefinite tent spectrum on modes $b\nmid h$ plus Weyl, necessity from summability at fixed width. **CONDITIONAL paper theorem** — the *equivalence* is proved; the inequality is **OPEN**. A writer must never restate this as "normality proved" or "π normality reduced to a single inequality that holds".
- **TARGET PS itself.** **OPEN** for the original zero seed. A finite sweep certifies individual shells only; the statement quantifies over all sufficiently large integer shells, and the hostile locked seed obeys the same forcing.
- **SP3 deficit.** $\liminf_B(15\lvert S_B\rvert-B^2L_B(1))\ge 12-16\log2$, locked seed attaining equality. **PROVED-LOCAL**, sharp, **INSUFFICIENT** (§5).
- **The ladder implications.** normality $\Rightarrow$ (CH$_k$) $\Rightarrow$ (CH) $\Rightarrow$ R1 $\Rightarrow$ R0 hold for **every real number** (LMF-03). **PROVED-LOCAL**, but they prove nothing about π; all rungs **OPEN for π**.
- **R1 sufficient premise.** Positive lower density of raw middle-half two-step returns would give R1 (hence R0); #745 proves $1-\lvert W\rvert^2\ge p_B(1-2\pi\delta_B)/2-4/B$. **PROVED-LOCAL** reduction, but a periodic $1/7$ (or period-three) control already passes that nibble gate, so finite counts cannot certify the selected premise. R1 and R0 **OPEN**.
- **Thresholds in the canonical units** (LMF-04/05): $\limsup_B D(\nu_B)\lt\tfrac14\Rightarrow$ R1, $\lt\tfrac1{60}\Rightarrow$ (CH), $\lt\tfrac1{4(16^k-1)}\Rightarrow$ (CH$_k$); constants $1/4$ and $1/60$ sharp for shells; the coherent control has $D=15/32$. **PROVED-LOCAL** sufficient conditions — a finite set of shells below a threshold is not evidence.
- **The logarithmic moat.** The best proved absolute loss is $\lvert S_N^U(h)\rvert\le N-\tfrac1{14}\max(0,\lfloor\log_8N\rfloor-\max(J_2,1+\lceil\log_{64}\lvert h\rvert\rceil))$ (coefficient improved $1/1250\to1/29\to1/14$). **PROVED-LOCAL.** The normalized bound tends to **one, not zero**: a logarithmic absolute loss is not $o(N)$ cancellation.
- **Necessary Diophantine cost.** A real saving $\eta$ at one mode on all large shells forces $\lVert16^m\xi\rVert\ge c\,16^{-\frac{2-\eta}{2+\eta}m}$, a restricted base-16 exponent strictly below $1$. **PROVED-LOCAL** (holds for every real number). It is **necessary, not sufficient**; no irrationality-measure bound supplies it — even an (unrefereed) $\mu(\pi)=2$ yields no saving; the refereed record is $v_{16}(\pi)\le 6.1033$. It is explicitly **not** claimed that $v_{16}(\pi)\lt1$ is false.
- **Moving-resolution alternate route.** At growing resolution $q\asymp B^{1/5}$, a subpolynomial signed far sum $\log(1+\max\{L_B(q_J),0\})/\log B\to0$ on all shells would also suffice, via single-residue amplification. **OPEN.** It is a *second sufficient route*, not a premise of the fixed-width equivalence; its matching subpolynomial upper estimate is unproved (the **unresolved premise**), and its reverse implication holds only at fixed width.

## 7. Limitations and counterexamples

- **The equivalence is not the inequality.** Only TARGET PS $\iff$ normality is proved; TARGET PS is open, so normality is open.
- **SP3's constant is attained by a nonnormal seed**, so any order-improvement that excludes the locked control must use genuinely new information (§5).
- **Finite sweeps are not certificates.** Donor far-sum values are negative at $B=31,67$ and positive at $B=259,1021$; probes certifying shells through $65{,}535$ or $131072$, and $32{,}768$-shell runs, are finite calibration only. "A long finite word cannot establish its asymptotic frequencies."
- **A periodic control passes R1's gate**, and the failed-gate endpoint set has Hausdorff dimension $7/8$ with dense eventual-Thue–Morse controls of irrationality exponent $2$ — approximation properties alone do not exclude π/16.
- **Irrationality measure does not help R0.** $\mu(\pi)=2$ (even if correct) yields no saving; the restricted exponent $\lt1$ at denominators $16^m$ is a different, open condition.

## 8. The frontier status table (authoritative)

The following is the canonical status table carried verbatim from the editorial spine (§9); the dedicated [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md) page promotes the full scoreboard.

| Item | Status | One-line | Key ref |
|---|---|---|---|
| base-16 π normality | OPEN | not proved in any form | PI_FRONTIER_CONTRACT, CLAIM_LEDGER |
| Weyl gate $`\sum e(hx_t)=o(N)`$ | CLASSICAL equivalence | states what must be proved | PI_FRONTIER_CONTRACT 20–28 |
| TARGET PS | OPEN | nec.+suff. inequality (equivalence proved, inequality open) | PROOF_SPINE Step 6 |
| SP3 deficit ≥12−16log2 | PROVED-LOCAL | sharp but INSUFFICIENT (order B⁻² saving) | SELECTED_PAIR_ESTIMATE §3 |
| R0 / R1 | OPEN | weakest rungs; R1⇒R0 | PROOF_SPINE line 114 |
| log moat (coeff 1/14) | PROVED-LOCAL | normalizes to 1 NOT 0 — not o(N) | Pi-Normality |
| RH | OPEN | separate program; "PROVED: NO"; needs source-derived Weil form | RH_HANDOFF |
| Gamma mirror identity | PROVED-LOCAL | exact on declared state/operator domain only | DM-05/AC-01 |
| entanglement-derived geometry | PROVED-LOCAL | exact in specified families; NOT universal Einstein | AC-04/05, EX-09 |
| native coupled matter | PROVED-LOCAL (classical) | inverse-designed, not derived from BBP source | DM-06/07 |
| raw gravitational contrast | UNRESOLVED | ~1e-13 under stencil floor ~2e-6 | IC-07 |
| factorial unfolding | PROVED-LOCAL | resources via paid entanglement; full-fan REFUTED | EX-01/03/04 |
| Demonis focusing (DM-08) | CONDITIONAL | H1–H4: cofinal calibration + complete continuation | principia_demonis |
| selected sublinear entropy transport | OPEN | — | DM-02 |
| source-selected winding | PROVED-LOCAL | cannot be replaced by reference/CRT ensemble | Luminis L2 |
| general physical ER=EPR | OPEN | model-level only; multipartite pairwise REFUTED | PO-09 |
| quantum gravity / backreaction | OPEN | every "quantum" piece on fixed classical background | — |

## 9. Related concepts and PRINCIPIA chapters

Related concepts: [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md) · [The Pi Normality Program](The-Pi-Normality-Program.md) · [SUCC FUCC Duality and the Gamma Seed](SUCC-FUCC-Duality-and-the-Gamma-Seed.md) · [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md) · [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md) · [The Riemann Connection](The-Riemann-Connection.md) · [Current Research Frontiers](Current-Research-Frontiers.md) · [Glossary and Notation](Glossary-and-Notation.md).

PRINCIPIA chapters: [Bookset Vol II Genesis to Proof Spine](Bookset-Vol-II-Genesis-to-Proof-Spine.md) (the Talisman/Interferentia quintet feeding Step 6 of the proof spine).

## 10. Primary repository references

- `docs/principia/PROOF_SPINE.md` — Step 6 conditional theorem (L15, L94–96), Step 5 TARGET PS box (L94), the dependency table (L7–18), SP3 (L117–122), R1/R0 (L114), the moving-resolution alternative (L100), and the RH fence (L124).
- `docs/principia/SELECTED_PAIR_ESTIMATE.md` — SP1/SP2/SP3 (XXVII-SP1–SP3, §§1–3), the sharp constant $12-16\log2$ (L74–90), the hostile locked-seed falsification (L100), and the exact finite calibration table (L104–114).
- `docs/PI_NORMALITY_FRONTIER.md` — Main XXVII selected carry target (L7–29), §9 ladder/thresholds/Diophantine cost (L374–461, LMF-03/04/05, ZSC-01/02/06), R0 as smallest rung (L84–89).
- `docs/PI_FRONTIER_CONTRACT.md` — the Weyl normalization (L13–28), the logarithmic-loss coefficients $1/29$ and $1/14$ (L228–236, L267–283), and the fenced routes A–F.
- `docs/CLAIM_LEDGER.md` (L50–55) and `docs/RH_HANDOFF.md` for the separate completed-Weil program.
