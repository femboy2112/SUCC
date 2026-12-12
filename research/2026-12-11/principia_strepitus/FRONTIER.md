# Source audit and a sharper primitive BBP transport estimate

## Steelman · one clock, shared preparation, actual marks

Can one common noisy preparation replace independent noise at every gate? The strongest usable reading keeps the entire clock trajectory and computes exactly which two-time phases survive. The result below improves a deterministic bound on the authentic BBP source and prices a **single** random mark in a separate intervention.

**Observed at pinned heads.** [Replay and merge bases](sibling/receipt.json) start at main `129234ac`. #888 includes #887. #890 and #888 share the SOCIETATIS step `a548169f`. #892 includes all of #888. #889 and #891 each meet #888 at that main snapshot. Cross-references in papers do not establish Git ancestry. These are scoped snapshots, with no presumption of merge or statistically independent confirmation.

| Source and exact passage | What survives into this experiment |
|---|---|
| [#887 CNJ-01–04](https://github.com/femboy2112/SUCC/blob/80c48200e527b3712a2237423114d060bee626a1/research/2026-12-11/principia_coniunctionis/CORE.md) | Jointly realized reports determine the coupling space. Its signed marginal-null sector alone supplies no preparation law. |
| [#888 SO-07–09](https://github.com/femboy2112/SUCC/blob/03794e2046758c1f80345df7743491fc922dff61/research/2026-12-11/principia_societatis/NORMALITY.md), [TE-08](https://github.com/femboy2112/SUCC/blob/03794e2046758c1f80345df7743491fc922dff61/research/2026-12-11/principia_tempestivitatis/HORIZON.md) | A tape can have uniform pair margins of adjacent triples while the triple sum vanishes modulo the radix. The conditional predecessor energy then jumps from zero to maximal at depth two. Even normal tapes have no universal diverging lower rate for the first detection depth. |
| [#889 AN-06–07](https://github.com/femboy2112/SUCC/blob/6f23b7a849c7c05c8167bed4018bc7b25865b7d7/research/2026-12-11/principia_anuli/HORIZON.md) | The finite synchronization horizon and all fixed-depth asymptotics have different quantifiers. AN-07 recovers SO-07's criterion. |
| [#890 FD-08–10](https://github.com/femboy2112/SUCC/blob/83b0656bae5f7a9359c884f1961b6e3fc34cbd5d/research/2026-12-11/principia_fidelitatis/BBP.md) | The literal drives have odd reduced denominators. Fixed-grid reversal is exact yet increasingly ill-conditioned on the circle. CRT recovery requires certified marks, interval and error budget. |
| [#888 SP-01](https://github.com/femboy2112/SUCC/blob/03794e2046758c1f80345df7743491fc922dff61/research/2026-12-11/principia_speculi/MIRROR.md), [#891 PT-01–04](https://github.com/femboy2112/SUCC/blob/e2bc28725de5afa8749b340b4b29de060b24c04e/research/2026-12-11/principia_portarum/THEOREMS.md), [#892 IN-01–03](https://github.com/femboy2112/SUCC/blob/3df283b2d9ef12e1faed5d2c1b5c9eaf664c00a6/research/2026-12-11/principia_instructionis/INSTRUCTIONS.md) | Shift, adjoint and boundary tests with unbounded counters give a programmable model. Constant and sparse outputs refute automatic output normality. A physical finite FPGA requires a resource bound. |
| [#892 IN-08](https://github.com/femboy2112/SUCC/blob/3df283b2d9ef12e1faed5d2c1b5c9eaf664c00a6/research/2026-12-11/principia_instructionis/ABEL_BBP.md) | IN8a transfers small primitive Abel energy to chronological shells using the **completed** orbit. IN8b pays a logarithm for raw-to-completed transport. We improve this last cost. |

## Crucible · two clock traps in PT-06

Use [the proof spine](../../../docs/principia/PROOF_SPINE.md) with
$t_n=4/(8n+1)-2/(8n+4)-1/(8n+5)-1/(8n+6)$,
$U_0=0$, $U_{n+1}=16U_n+t_n$ and
$T_n=\sum_{j\ge0}16^{-j-1}t_{n+j}$.
Then $U_n+T_n=16^n\pi/16$ and $0<T_n\le(8n+1)^{-2}$.

**Refuted if read as exact identification.** PT-06(a)'s forced recursion gives the head. Its first output is $\{t_0\}=2/15$, whereas $\{\pi\}=2/15+T_1$. PT-06(d)'s tested sum starts at $k=1$, so it also omits $\{16^nt_0\}=2/15$ at every integer $n\ge0$. Translation can change star discrepancy. [The implementation](https://github.com/femboy2112/SUCC/blob/e2bc28725de5afa8749b340b4b29de060b24c04e/research/2026-12-11/principia_portarum/portarum_core.py) starts at $K+2$, safely in the periodic regime. Its regression $P_K(D_K^*)^2<1$ covers $5\le K\le8$.

**Proved locally.** Let $P_K$ be the lcm of orders of 16 modulo the odd parts of all four conductors for $1\le k\le K$. For every fixed integer $d\ge1$ the joint rail period satisfies $P_K\gg_d K^d$. The $8k+4$ lane includes every odd modulus from 3 to $2K+1$. Choose $d$ distinct odd primes $p$. For $m=\lfloor\log_p(2K+1)\rfloor$ and $c_p=v_p(16^{\operatorname{ord}_p16}-1)$, the order modulo $p^m$ contains $p^{\max(0,m-c_p)}$ for $m\ge1$. Indeed raising a unit $1+p^cu$ with $p\nmid u,c\ge1$ to the power $p$ adds one to the valuation of its difference from 1 by binomial expansion, and raising to an exponent prime to $p$ leaves it unchanged. Multiply the distinct prime powers in the lcm. This concerns the joint period, which may exceed that of the reduced sum. By comparison, propagating the tail bound for the complete head through $j$ more unforced steps costs $16^j/(8K+9)^2$. This bound loses fixed accuracy after only $2\log_{16} K+O(1)$ steps. The full-period test has no direct chronological transfer by this estimate.

## Verdict · square-root logarithm and the price of a ternary mark

**Proved locally, conditional only on the stated BBP identity.** Allow an additive seed $\alpha$ and set $z_n=\{16^n(\pi/16+\alpha)\}$, $x_n=\{z_n-T_n\}$. Thus the same forcing starts at $x_0=\{\alpha\}$. For $0<r<1$ put

$$
\nu=(1-r)\sum_{n\ge0} r^n(\delta_{x_n}-\delta_{z_n}),\qquad
D_\alpha^2=\frac{1}{4\pi^2(1-r)^2}
\sum_{16\nmid h}\frac{|\widehat\nu(h)|^2}{h^2}.
$$

1. Uniformly, **including the selected seed zero**, $D_\alpha^2\le1+\tfrac{3}{64}\log(1/(1-r))$. Thus IN8a may use the raw square-root energy plus $2\pi(1-r)\sqrt{1+\tfrac{3}{64}\log(1/(1-r))}$ by the reverse triangle inequality.
2. Set $r=B/(B+1)$, $B\ge2$ integer. Draw **one** uniform $Y$ on $\{0,1/Q,\ldots,(Q-1)/Q\}$, $Q=3^\ell$, $\ell\ge1$. Uniformly in $B,\ell$,
   $$
   1+\sup_{\alpha\in\mathbb Q,\ \mathrm{den}(\alpha)\ \mathrm{odd}}
          \mathbb E D_{\alpha+Y}^2
   \asymp 1+\frac{\ell}{3^\ell}\log B .
   $$
   The upper bound includes all real seeds. The lower bound permits a different adversarial rational seed at each horizon. In particular the logarithm in part 1 is sharp in this uniform squared sense. Keeping the normalized mean square bounded in the worst case costs a minimum of $\log_3\log B+\log_3\log\log B+O(1)$ ternary digits asymptotically for this intervention.

**Proof.** Take circular intervals $I_n=[z_n-T_n,z_n)$, $F=\sum r^n1_{I_n}$ and let $P$ average the sixteen translates by multiples of $1/16$. This orthogonal projection retains precisely the frequencies divisible by 16. Since $F'=\nu/(1-r)$ distributionally, Parseval gives $D_\alpha^2=\|(1-P)F\|_2^2$. Bound by $\|F\|_2^2$ and group pairs by larger index $n$. Their cost is at most $(2n+1)r^n T_n$, proving part 1 by the logarithmic series.

For a continuous uniform $Y$, every nonzero time gap has a uniform relative phase because $16^n-16^m$ is a nonzero integer. Every mixed projected overlap has zero expectation, leaving exactly $\sum r^{2n}\|(1-P)1_{I_n}\|_2^2\le\sum T_n$. With the discrete mark the relative shift for gap $d=n-m>0$ is uniform on a subgroup of size

$$
a_d=Q/\gcd(Q,16^d-1)=3^{\max(0,\ell-1-v_3(d))}.
$$

Use the same lifting argument at 3. For any interval of length $T_m$ a translated grid puts at most $T_m+1/a_d$ mass there. Integrating over $I_n$ in relative coordinates bounds expected unprojected overlap by $T_n(T_m+1/a_d)$. Also

$$
\frac1{a_d}=\frac3Q\left(1+\sum_{i=1}^{\ell-1}2\cdot3^{i-1}1_{3^i\mid d}\right),
\qquad
\sum_{d\le n}\frac1{a_d}\le(2\ell+1)n/Q
$$

with equality on whole periods $Q$. The diagonal and product terms are summable. The rest costs $O((\ell/Q)\sum_{n\ge1}r^n/n)$, proving the upper bound.

For the lower bound assume $B\ge2Q$. Let $H$ be $T_0$ truncated before index $2B$, and $\alpha=-\lfloor3^{6B}H\rfloor/3^{6B}$. Before adding $Y$ every right endpoint through $B$ lies in $[0,2\cdot16^{-B}]$ by the tail bound and $3^6>16^2$. On $Q\le m<n\le B$ we have $1/(300n^2)\le t_n/16\le T_n\le1/(64n^2)$ by the positive split in the spine. Here $2\cdot16^{-B}<1/(600B^2)$ for $B\ge6$. Distinct centers on the $Q$-grid, including their $1/16$ translates, are separated by at least $1/(16Q)$ before the tiny offsets. Hence overlap requires equal grid centers and zero translate. This occurs for the unshifted pair with probability $1/a_{n-m}$ and then the overlap is at least $1/(600n^2)$. Subtracting $P$ retains $15/16$ of it.

The projected squared norm on this block therefore has expectation $\gg(\ell/Q)\log(B/(2Q))$ by summing full periods of gaps for $n\ge2Q$ and using $r^{2B}\ge e^{-2}$. The early block has bounded mean square by the upper proof truncated at $Q$, since $\ell\log Q/Q$ is bounded. The late block has bounded norm by $\sum_{n>B}r^n\sqrt{T_n}=O(1)$. Use $\|u+v\|^2\ge\|u\|^2/2-\|v\|^2$ and absorb $O(1)$ in the additive 1 of the claim. For $B<2Q$ the right side is bounded already. ∎

**Open.** The correction controls transport error. Neither its smallness nor averaging altered seeds proves cancellation of the actual raw energy, physical vacuum randomness, or a claim about selected Collatz integers. A sharper source probe would bound the same shrinking-interval overlaps at seed zero without averaging. The rounded adversary defeats an improvement uniform over all odd rational seeds.

**Finite checks.** Run `python sibling/overlap.py` here and compare [the receipt](sibling/overlap.json). It uses rationally truncated completions, compares projected overlap with the Bernoulli kernel on 1,170 pairs and checks the alias sum through $3^7$. A wiring mutation at clocks 7 and 10 on the rounded adversary cuts the mean projected overlap to exactly one third when a common ternary mark is replaced by fresh independent marks. For the earlier [scoped replay](sibling/sources.py), run `python sibling/sources.py` with Node and all pinned Git objects and history locally available. It executes the cited revision code in temporary copies. Counts, equality scopes and hashes are in the first receipt. These are regression controls. The estimates above use the infinite tail analytically.
