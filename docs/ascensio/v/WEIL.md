# The SUCC route to the completed Weil form

[Ascensio V](../ASCENSIO_V.md) · [Pinned comparisons](../../integration/ascensio_v/README.md) · [Reproduction](../../integration/ascensio_v/REPLAY.md)
[Reviewed result · Signed-form descent and the bounded RM-05 reserve](WEIL_REVIEW.md)


**Review plan.** The proposed arguments and selected computations below carry no new mainline proof status. Check each donor claim in its original scope.

Keep three statements separate in every live summary. The [Lean FRO and Mathlib Initiative joint statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) reports certification of Alpöge’s external formal proof. The [Clay Mathematics Institute update of 23 December](https://www.claymath.org/news/millennium-prize-problems-update-2/) discusses the work of human understanding and assessment. The external development was not replayed here. The [SUCC handoff](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/RH_HANDOFF.md) asks for an independent source-side construction. Its repository-local status stays open. Riemann–Zappa is the distinct marked current construction in the [campaign overview](../ASCENSIO_V.md).

## What would count

Use [CI-07](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/research/2026-12-11/principia_circuitus/WEIL.md). For every $L>0$, real smooth $f$ compactly supported in $(-L,L)$ with both $\int f(x)e^{\pm x/2}dx=0$, write $F(t)=\int f(x)e^{itx}dx$ and $g(a)=\int f(x+a)f(x)dx$. The signed functional is

$$
 W_L(f)=\frac{1}{2\pi}\int_{\mathbb R}
 \left(\Re\psi(1/4+it/2)-\log\pi\right)|F(t)|^2\,dt
 -2\sum_{\log n<2L}\Lambda(n)n^{-1/2}g(\log n).
$$

The moments remove the poles on this class. Retain the pole terms if using the full complex [PA-04/05](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/research/2026-12-14/principia_acuum/THEOREMS.md) formulation. Match conventions for radius, full length, half-density, sign, support, conductor and phase before comparing numbers. A dense family needs a continuity proof in the appropriate topology. Construction may use actual prime powers and archimedean data. Do not use nontrivial zero positions or fit the result to a known answer.

The objective is nonnegativity on the entire admissible domain. A proposed factorization $W=\|Af\|^2-\|Bf\|^2$ helps if a source-derived contraction $B=CA$ is actually constructed. Building the contraction by assuming the inequality is circular. A second route via [CH-07](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/research/2026-12-14/principia_chebyshevi/THEOREMS.md) seeks $\log(1+\int_{a_0}^T|R_1(a)|^2\,da)=o(T)$ with its stated normalization. The ordinary-prime off-diagonal, main term, cross terms and endpoint pulses must be combined with their signs. Bounding the diagonal alone cannot close it.

## Where CUCC supplies a real test

For a linear report $q:V\to Y$ and a Hermitian form $W$, the quadratic reading $W(v,v)$ descends through $q$ exactly if $\ker q\subseteq\operatorname{rad}W$. Necessity follows by varying $v+t u$ for every $u\in\ker q$ and real and imaginary $t$. The mixed term must vanish for every $v$. Sufficiency follows by expansion. This is AO-1 applied to a signed form.

For a finite extension with matrix $\left(\begin{smallmatrix}K&B\\B^*&D\end{smallmatrix}\right)$ require $K\succeq0$, $\operatorname{ran} B\subseteq\operatorname{ran}K$ and $D-B^*K^\dagger B\succeq0$. The mutation $K=0,B=1,D=1$ passes a naive Schur-only check. Its quadratic value on $(-1,1)$ is $-1$ and on $(0,1)$ is $1$. Both have the same second-coordinate report, and the hidden axis has zero self-energy. Store this as a mandatory hostile test for report descent and matrix extension.

## An actionable audit correction

The historical [Main XXXII frontier](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/integration/main_xxxii/CURRENT_FRONTIER.md) flags RM-05 for a possible floating-point issue. [The manuscript](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/research/2026-12-16/principia_renormalisationis_multiclock/MANUSCRIPT.md) and [checker](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/research/2026-12-16/principia_renormalisationis_multiclock/certificate.py) distinguish floating factor proposals from integer residual checks against outward intervals.

The intake replay ran the pinned checker with its imported sources, assertions enabled, Python 3.12.16, NumPy 2.3.5 and one OpenBLAS thread in disposable scratch. The [saved JSON](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/research/2026-12-16/principia_renormalisationis_multiclock/certificate.json) reproduced byte for byte. Its SHA-256 is `a03198458ea4ce474e26048bfe6bea0ec60e43e85efef114cb12dd3c6f0e104b`.

| Block | Dimension | Residual row-sum upper bound, rounded up | Checker threshold |
|---|---:|---:|---:|
| Even | 337 | $5.063\times10^{-15}$ | $5\times10^{-14}$ |
| Odd | 340 | $6.070\times10^{-15}$ | $5\times10^{-14}$ |

This addresses reproducibility of the checker and the characterization of its arithmetic. The manuscript’s $10^{-14}$ continuum claim at **full length** $139/100$ still needs review of the analytic reduction, image tails, interval implementation and lift from finite matrices. Independently recompute a residual block and the tail enclosure. Reject a zero factor, wrong half-density and matched non-Euler source. Check composite 6 is outside at 1.39 and active in the 1.8 control. Preserve the frozen warning and attach a dated, scoped review. Do not quietly promote its mathematical status.

**Where the new spectral branches help.** Use #1214–18 for source-marked Hurwitz pulse normalization and #1235/37/39 for six-cell phase and reflection conventions. Retain both parity sectors, support at zero and all polar terms. The ordinary Euler factors at 2 and 3 at $s=2$ multiply to $3/2$, not 6. The Bernoulli $1/6$ identity is a calibration. The raw parity failure and comparison-cell versus actual-cell distinction are controls. A meromorphic comparison does not construct the signed Weil inequality.
