# An embedded observer carrying a BBP talisman

Suppose the observer knows exactly which experiment to perform while its outcome is still unknown. Give it the four signed BBP lanes, the clock, and a rule for asking whether an authentic return lies in a translated arc. Let it carry that rule as it walks. A read has a physical clock, a local coordinate, an error bound and a cost. A later observer can replay the same experiment using what it has learned. These choices realize the proposed augmented-reality compass on one specific SUCC carrier.

The experiment produced two different answers to “can the observer see it?” One exact return suffices for perfect prediction of future returns with the known forcing. On the actual π clocks 32 through 63, every clock could also see a near-antipodal partner, yet only 28 of the 32 could be paired simultaneously. Learning the local dynamics and obtaining enough distinct witnesses on the original chronology are different mathematical achievements.

This is a research child of [#744](https://github.com/femboy2112/SUCC/pull/744) at `b26a649be9081c8541bcc6ad5847176cb749a3c7`. The source-statistics question remains open. The model takes the [embedded observer and distributed towers](../../2026-12-02/principia_curvatura/DISTRIBUTED_RECURSION.md), [multi-place knowledge volume](../../2026-12-06/interferentia_mantissa_cocycle/KNOWLEDGE_VOLUME.md), [natural carrier](../interferentia_causal_horizon/HORIZON.md) and [compact lag criterion](../interferentia_mixed_history/COMPACT_LAG.md) as its starting point. Parallel [#743](https://github.com/femboy2112/SUCC/pull/743) treats predecessor access and primitive collision excess.

## The objective carrier and its moving chart

Put $b=16$, $x=\pi/16$, $U_0=0$ and $U_n=bU_{n-1}+r(n)$, where $r(n)$ is the literal four-pole row given in [the channel definition](INFORMATION.md). The authenticated unwrapped history satisfies $U_n+T_n=b^n x$, with $T_n=\sum_{j\ge1}b^{-j}r(n+j)$. The objective observer retains that history, the physical clock, the seed and the signed forcing. For a finite audit it replays rational states and uses a certified tail enclosure. An objective description of the infinite carrier need not be available as an input to a finite walker. [Classical BBP source identity](https://ntrs.nasa.gov/api/citations/19970009337/downloads/19970009337.pdf) · [Exact recurrence and tail bounds](../../../observational_succ/duck_bbp.py)

Use the return and its local time-dependent injection

$$
Y_n=(U_{n+2}-U_n)/16,\qquad y_n=\{Y_n\},\qquad
a_n=(r(n+3)-r(n+1))/16.
$$

**T1. Exact transport and withdrawal.** Subtract the two unwrapped successor equations to get $Y_{n+1}=16Y_n+a_n$. Equivalently, with $\psi_n(u)=\{(255u+16r(n+1)+r(n+2))/16\}$ on an unwrapped input, the square commutes:

$$
\psi_{n+1}(16u+r(n+1))=\{16\psi_n(u)+a_n\}.
$$

On the same-sign natural carrier $\Sigma_2=(\mathbb R\times\mathbb Q_2)/\operatorname{diag}\mathbb Z[1/2]$, lift the same rational reading as $[Y_n,Y_n]$. Subtract its authenticated binary coordinate $[0,Y_n]$ to obtain $L_n=[Y_n,0]$. Its current real port is $y_n$. The one-tick skew successor sends $L_n$ to $16L_n+[a_n,0]$. Subtracting the real tail difference $[(T_n-T_{n+2})/16,0]$ gives $[255\cdot16^{n-1}x,0]$, whose successor is exactly multiplication by 16. This specializes the earlier carrier construction to the compact port. An arbitrary point with the same current real phase can have a different past. The lift and its source labels specify what the objective record contains.

The subjective observer is a register updated **inside** the causal evolution. At physical time $t=n+2$ its permissible inputs are the newly acquired local reading, known forcing rows through $t$, and its previous memory. More generally let $s_t$ be the authenticated carrier with its clock, and $m_t$ its finite observer memory. An action chosen from the transcript selects a read $H(s_t,\alpha_t)$ and the next memory $m_{t+1}=A(m_t,\alpha_t,H(s_t,\alpha_t))$. The source follows its original successor through every action. A read spanning later clocks is delivered only when the last of them has occurred. Randomized actions use an explicitly supplied instrument seed. This skew product puts the walker and its records on the same chronology as the source.

One full rational $y_n$, its clock and the known future forcing **rule** suffice for that register to predict each subsequent rational $y$ at its due time. Finite precision has a price. A starting interval of diameter $w$ may span $16^k w$ in the lift after $k$ steps. A finite observer only certifies a comparison when the possible phases lie on one side of its boundary. It can retain a finer bracket or use another local read. In the [withdrawal experiment](withdrawal_receipt.json) a single exact observation at physical clock 5 sufficed for all 32 withheld return phases. Omitting the signed injection changed all 32 exact replies. The same update law also predicts the wrong-seed orbit $U_n(-x)=-T_n$ perfectly from its own anchor, although its return tends to zero. The latter is a control in the enlarged seed class.

A chart in the walker's own space must come with a calibrated map. For example a local coordinate $z'_n=\{y_n+c_n\}$ translates the target arc by $c_n$ and advances by $z'_{n+1}=\{16z'_n+a_n+c_{n+1}-16c_n\}$. A known orientation reversal requires a corresponding reversal of both the action and the test. General lossy charts support precisely the queries constant on their fibers; arbitrary local spaces require an access map and a separate sufficiency check. Dropping a chart label can make an adaptive observer report a pattern of its own choosing. [Adaptive null-chart controls](../interferentia_global_observer/ADAPTIVE_TRANSPORT.md)

## Knowledge plane, volume and dual volume

At fixed shell $B$ and scale $L$, let $N$ be uniform on the shell and let $z$ be a uniform query origin. Write $Q$ for this reference law. The local response density is $g_N(z)=16/L$ times the number of stride-two return phases in $[z,z+1/16)$. One plane contains the source, address, time and transport arrow of each read. The volume is the growing family of compatible questions the observer can answer after composing reads, refinements and clock steps. Each E-tower can refine one such family. A shared boundary of towers can join their records only for the same source, epoch and chart. Repeated copies of one read add no new distinction. The distributed closure theorem supplies the finite-model meaning of this E-Dyson-Sphere construction. [SUCC distributed recursion, PC-11–14](../../2026-12-02/principia_curvatura/DISTRIBUTED_RECURSION.md)

**T2. An operational dual volume.** Fix the question and experiment. For the nested finite record fields $\mathcal F_t$ on $(N,z)$, let $g_t=\mathbb E_Q[g_N(z)\mid\mathcal F_t]$. A plane can, for instance, retain $N$ and the first $t$ binary bits of the origin. Measured in squared likelihood units, the knowledge and remaining deficit for this target are

$$
K_t=\|g_t-1\|_{L^2(Q)}^2,\qquad V_t^-=\|g-g_t\|_{L^2(Q)}^2,\qquad
K_t+V_t^-=\mathscr C_{B,L}-1 .
$$

Conditional expectation is orthogonal projection. Thus each refinement transfers exactly $\|g_{t+1}-g_t\|^2$ from the residual to the visible part. Dyadic origin refinements at a retained clock recover $g$ almost everywhere because it is piecewise constant with finitely many arc endpoints. The formula describes what the record can resolve. To implement it the observer needs measurements, sufficient source data or certificates for the conditional averages. [Finite addresses](FINITE_DECK.md) give computable upper and lower certificates even when exact subcell values are unavailable. An adaptive policy may choose the next unresolved comparison from its transcript; to compare volumes it must retain past answers and account for every sampled clock. Choosing a new shell law or keeping only favorable hits changes the measure.

There are **two deficits** worth keeping. The residual $V_t^-$ is the information about this experiment still concealed by the observer's records. The source's departure from uniformity can remain completely visible after $V_t^-$ reaches zero. In bits the second deficit has an exact operational interpretation. Let a randomly selected local offset emit a width-$1/16$ bearing. Then its information about the offset, at a known clock, plus the emitted law's KL divergence from uniform is exactly four bits. The probability comes from sampling the clock, the offset and the instrument aperture. No law for the unknown digits of π enters. [Information identity and proof](INFORMATION.md)

## What the observer must find

| Question | Result and boundary |
|---|---|
| Can a familiar form appear in local coordinates? | T1 gives an exact commuting BBP port with a costed local clock. It certifies individual return predictions. |
| Can the internal model eventually replace the instrument? | Yes for every fixed finite family of transported rational cut queries under cofinal refinement, and for all raw future return phases after an exact anchor with known forcing. Uniform withdrawal at arbitrary deadlines or finite precision needs additional estimates. [Restricted and full Yoneda](YONEDA.md) |
| Is a persistent statistical defect locally visible? | If the compact normality criterion fails, some fixed finite binary resolution and translated query have a positive-rate bias on arbitrarily late shells at arbitrarily large local scales. Its location and onset can remain unknown. [Finite witness theorem](FINITE_DECK.md) |
| Is one nearby cancelling partner per clock enough? | On a certified π shell every clock has one, while four of the 32 remain unmatched in every simultaneous pairing. A matching and its dual cut give usable lower and upper witnesses. Growing-radius near-perfect matching for each harmonic has an exact equivalence with normality. [Local access and counterexample](ACCESS.md) |
| Must the selected source attain the four-bit limit? | **OPEN.** The finite-address signed occupation estimate below would establish it. Matched valuations and denominator growth alone admit opposite outcomes in an enlarged forcing class. [Parent rival construction](../interferentia_mixed_history/RIVALS.md) |

For a first arithmetic attack, ask the four-bit question $4\le\lfloor16\{Y_n\}\rfloor\le11$. Each hit separates the genuine unit phases two clocks apart. If its lower density is $\eta>0$ on all sufficiently late shells, the unit-mode shell mean $W$ satisfies $\limsup|W|\le\sqrt{1-\eta/2}<1$. This would give R1 and hence R0. We certified 16,255 hits among 32,749 clocks on the largest of five new shells. If this frequency can decay to zero on late shells, a limiting return history must live on an eight-digit Cantor set and carry at most three bits per hex tick. The unconditional all-shell lower bound remains open. For full normality the finite-deck criterion specifies the signed estimate at every fixed depth and translation. [Four-bit arithmetic target and counts](NIBBLE.md)

[Reproduction protocol](PROTOCOL.md) · [Validation and finite measurements](VALIDATION.md)
