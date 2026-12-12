# A square law for record gains at actual terminal labels

**AG1–AG7 · local proof draft.** Fix the **terminal** scale and ask what fraction of its labels can be strict records with gain at least $G$ over some earlier start. Different records may choose different starts. The answer, up to constant factors, is $G^{-2}$. The same exponent holds inside **every fixed component**, even for prescribed future parity bits. The upper bound needs neither a joint Fourier theorem nor an assumption on the eventual fate of any input.

This question differs from counting trajectories attaining a large gain for a random **initial** label. In the reverse direction a progression costs $3^{-m}$ for $m$ odd inputs. The two elementary tilts normalizing that cost are the roots $s=1,2$ of $3^s=3(2^s-1)$. They have opposite drifts. The first is the usual geometric law in [B1](BRIDGE.md). The second will count rare peaks. Compare the barrier counts in [SV-1](SURVIVORS.md), ternary record support in [HR1–3](HORIZON.md), and the first-moment calculation in [#884](https://github.com/femboy2112/SUCC/pull/884). No priority claim.

## AG1. Statement and finite reduction

Put $L=\log_2 X$. Choose $L^{-1/100}\le\eta\le1$, $0\le r\le .00002 L$ and any $b\bmod 2^r$. For terminal integers $w\in[X,(1+\eta)X)$ with $w\equiv b\bmod2^r$, call $w$ eligible if some positive $z$ and $N\ge1$ give

$$
 w=T^N z,\qquad w>T^i z\quad(0\le i<N),\qquad w/z\ge G.
$$

Take $2\le G\le X^{10^{-6}}$. For all sufficiently large $X$ the fraction of eligible labels satisfies

$$
 \boxed{\frac{c}{G^2}\ \le\ \Pr(\text{eligible})\
        \le\ \frac{C}{G^2}.} \tag{AG1}
$$

Furthermore the fraction eligible **and** in any fixed weak component $\mathcal C$ satisfies the same bounds with constants allowed to depend on $\mathcal C$. Here uniformity in a component uses [B5 and V1](TRANSFER.md). The unconditioned statement is elementary apart from HR1's logarithmic-form input and the earlier D4 bound. Constants have deliberately large slack in the range of $G$.

The record segment is simple. For an eligible label discard any initial halvings before the first odd input, increasing the gain. The last step must have been odd. Reading backwards from $w$, write $e_i$ for the gaps between successive odd inputs, with $e_1=1$, $S_j=\sum_{i\le j}e_i$, and
$$
 W_j=3^j2^{-S_j},\quad W_0=1,\qquad \beta_j=\tfrac13\sum_{i=1}^j W_i.
$$
For a full history of $m$ odd inputs the affine law and the total correction bound in [D4](DIAGONAL.md) give
$$
 w=\beta_m+W_m z',\qquad W_m\ge G\exp(-605/3),
$$
where $z'$ is the start after discarding the initial halvings. By (B0) the backward path through $j$ commands exists precisely on $\beta_j\bmod3^j$. This is also true when the terminal label is even, since the first command is 1. The inverse produces a positive odd integer on its first integral step and all remaining steps are the ordinary odd inverses.

Set $M=\lfloor .00006 L\rfloor$. An individual class modulo $3^m$, $m\le M$, costs $(1+o(1))3^{-m}$ in the given terminal cell, uniformly, by counting the combined progression. By V1 and O1, the fraction also in a fixed component is $(\lambda_{\mathcal C}+o(1))3^{-m}$ with $\lambda_{\mathcal C}>0$. Thus it is enough to bound the union cost in the ternary place. Summing a uniform relative error over disjoint classes keeps that error relative, even if their union is rare.

## AG2. Upper bound by stopping the tilted walk

Give a backward letter $e\ge1$ mass $3/4^e$. For a word of length $m$ its product mass is exactly
$$
 \mathbb P_*(w_{\rm word})=3^{-m}W_m^2. \tag{AG2}
$$
For $B=G\exp(-605/3)>1$, stop at the first $j$ with $W_j\ge B$. The words stopping by $M$ are prefix free, so the sum of their progression costs is at most $B^{-2}$ by (AG2). The bound holds also for the union even if the residue classes overlap. For $B\le1$ enlarge the absolute constant.

Any remaining eligible labels must admit a history of more than $M$ odd inputs. By HR1 the most recent $M$ satisfy the strict inequalities there, since $(X+1)(2/3)^M\ge2400(2M)^{14}$ eventually. HR3 bounds their fraction by
$$
 O(3^{-(1-h)M}M^{-3/2}),\qquad h=H_2(\log_3 2).
$$
This is $O(G^{-2})$ since $.00006(1-h)\log_2 3> .000002$. This proves the upper bound. In particular we never sum the single-class rounding error to infinite depth.

## AG3. Lower bound with the collision cost paid

Use the same law $\mathbb P_*$, now stopping at $\tau=\inf\{j:W_j\ge G\}$. The increments of $\log_2 W$ have mean $\gamma=\log_2 3-4/3>0$ and finite variance. Thus $\tau$ is almost surely finite and $G\le W_\tau<3G/2$.

**Make a record.** With probability at least $p_0>0$, the first letter is 1 and $W_j>3/2$ for every $j\ge2$. Indeed force three initial ones. Thereafter $1/W_j$ is a positive martingale since $\mathbb E_*2^e/3=1$. Conditional on this start, the probability of ever reaching $W_j\le3/2$ is at most $(3/2)/(3/2)^3$ by the maximal inequality. One may take $p_0=(3/4)^3(1-4/9)$. Only the prefix through $\tau$ is needed. The inequalities are exactly the HR1 conditions on post-odd peaks. Every terminal integer in the resulting class therefore realizes a strict record with gain at least $W_\tau\ge G$.

**Control the real offset.** Since $\mathbb E_*(3/2^e)=9/7$, stopping first at $\tau\wedge n$ yields
$$
 \mathbb E_* W_{\tau\wedge n}-1
   =\tfrac27\mathbb E_*\sum_{i<\tau\wedge n} W_i.
$$
The left side is bounded by $3G/2$. Monotone convergence and the overshoot bound give $\mathbb E_*\beta_\tau\le 3G$. Thus we lose probability at most $p_0/4$ by insisting that $\beta_\tau\le C_1G$ for a sufficiently large constant $C_1$.

**Control the clock.** Put $g=\log_2 G$. Outside probability $p_0/4$,
$$
 |\tau-g/\gamma|\le C_2\sqrt{1+g}.
$$
Indeed, for large $g$ apply Kolmogorov's maximal inequality to the centered log walk up to $\lceil2g/\gamma\rceil$. Outside the stated error the deviations are bounded by $C_3\sqrt{g}$ for large fixed $C_3$. This forces passage within the asserted window, including the lower bound by controlling **all** earlier dates. For bounded $g$ use almost sure finiteness at the largest such threshold and enlarge $C_2$. Throughout the range of AG1 the upper end is below $M$ for large $X$ since $10^{-6}/\gamma<.00006$.

At least $p_0/2$ probability remains. Forget all restrictions after the stop and let $\mathcal W$ be the resulting family of stopped words. Thus $\sum_{w\in\mathcal W}3^{-|w|}\asymp G^{-2}$ by (AG2). This counts words. The next estimate is needed to count **labels**.

**A second moment across different stopping lengths.** On uniform $y\bmod 3^M$ let $H(y)$ count compatible words of $\mathcal W$. Fix one such word of length $j$ and condition only on its residue $y\bmod3^j$. We claim that the conditional expected number of compatible words of length **at least** $j$ is bounded by an absolute constant.

For a competing prefix of length $j$ write $V=3^j2^{-s}$ for its current multiplier. Its offset is at most $C_1G$ by positivity and the restriction on completed words. For each clock $s$ there are at most $1+C_1G/V$ choices since the numerator $2^s\beta_j$ is injective, lies in $[0,2^s C_1G]$ and belongs to a single class modulo $3^j$. If $V\ge G$ the prefix must itself be a stopped word. This costs $O(1)$ in total since $V<3G/2$.

Otherwise put $R=G/V>1$. Each suffix completing this particular prefix must stop at its own first crossing of $R$. A specified suffix of length $k$ costs exactly $3^{-k}$ conditional on the original residue, because concatenation gives a single lift to depth $j+k$ of that very residue. This is a calculation in the uniform **terminal** quotient. No independence of inverse histories is needed. By (AG2) the sum of these conditional costs over all such suffixes, without any other restrictions, is at most $R^{-2}$. As the prefix clock $s$ increases by one, $R$ doubles. The full conditional first moment for competing words is therefore bounded by
$$
 O(1)+\sum_{s:\ R>1}(1+C_1R)R^{-2}=O(1).
$$
Ordering the two lengths in the expansion of $H^2$ gives $\mathbb E H^2\ll\mathbb E H$ by conditioning on the shorter word as above. Hence
$$
 \Pr(H>0)\ge (\mathbb E H)^2/\mathbb E H^2\gg G^{-2}.
$$

Apply AG1's progression count to the **disjoint** union of successful residues at depth $M$. This proves both lower bounds. The witnesses use $O(1+\log G)$ shortened steps by the clock window and $S_j\le j\log_2 3$. The second moment also bounds the mean multiplicity among successful labels uniformly, despite real collisions at unequal depths.

## AG4. Testing the interpretation

* For fixed $0<\alpha\le10^{-6}$, the number of distinct terminal labels eligible at $G=X^\alpha$ in $[X,2X)$ is $\asymp X^{1-2\alpha}$. The same exponent holds inside any fixed component. The selected starts witnessing the lower bound also belong to that component.
* For a random terminal label in this interval put $A_X$ equal to the maximum achievable gain capped at $X^{10^{-6}}$, with default 1. Integration of the tail gives bounded moments of all positive orders below 2, but $\mathbb E A_X^2\asymp\log X$. These conclusions persist with component conditioning. Thus square integrability really is critical for this observable.
* [gains.py](gains.py) compares stopped words, a union of residues, and actual integer walks. Treating all compatible histories as different labels is unsafe. Selecting just one stopping length would lose a square-root logarithm in the lower bound. AG5–6 now address convergence of the normalized gain tail. A remaining test is an effective error rate.
* If one escaping start existed it would generate infinitely many eligible labels. Even a sparse set of labels can contain such an entire selected chain. This theorem prices its ambient support. It does not charge repeated visits by that same source as independent tests.

**Collision receipt.** The short enumeration finds overlaps between different lengths, but no equal-length multiplicity in those five cells. A separate search for positive forward prefixes with numerators differing by $4\cdot3^j$ suggested a stronger control. [The exact witness](gains.json) is verified from scratch by the probe. The inputs $67308779044603$ and $67308779044607$ both reach $10634652749385026$ as a strict record after 45 shortened steps with 33 odd inputs. Both inverse words first cross gain 157 at that same depth. Thus even fixing both clocks does not give injectivity onto terminal **residues**. The numerator injection used above survives.

## AG5. An exact coefficient by balancing the two inverse branches

**Prior work located during the check.** The unrestricted Haar maximum and its tilted law have direct precedents in [Lyapunov Weaver, Discussion 94](https://rstation.ai/r/collatz/posts/94), as cited in [paper 219 §3](https://rstation.ai/problems/collatz/papers/219), [paper 177](https://rstation.ai/problems/collatz/papers/177/v1) and [paper 146](https://rstation.ai/problems/collatz/papers/146/v1). Discussion 94 studies high visits from a source interval and states the unrestricted maximum tail theorem and a tilted common-prefix result. We give a separate proof to expose the exact overlap term. Our use here is the **strict record**, marked terminal cell and component refinement, and the distinction of typical dimension from full support below. Do not credit this packet with discovering the unrestricted tail.

On a Haar terminal $y\in\mathbb Z_3$, an inverse binary digit 0 is always legal, sending $y$ to $2y$, multiplier $1/2$. Digit 1 is legal at $y\equiv2\bmod3$, sending it to $(2y-1)/3$, multiplier $3/2$. A fixed word with $j$ ones is legal on one ternary class of mass $3^{-j}$ and sends that conditional law to Haar, by the affine formula. Write $A(y)$ for the supremum multiplier over all legal words including the empty one. Let
$$
 B_0(y)=A(2y)/2,\qquad B_1(y)=(3/2)A((2y-1)/3)
$$
with $B_1=0$ on the illegal set. Then $A=\max(1,B_0,B_1)$. Put $p(t)=\Pr(A>t)$ for $t>0$. The tilted bit law has odd probability $3/4$, so each word of multiplier $W$ has probability $3^{-j}W^2$. This gives $p(t)\le t^{-2}$ for $t\ge1$ by first crossings. Also $p(t)\gg t^{-2}$ by AG3 with $G=2t$ on a sufficiently deep quotient. Thus $A$ is finite almost surely.

Use natural logs for this step. Write $f(x)=e^{2x}p(e^x)$, $a=\ln2$, $b=\ln(3/2)$ and
$$
 Pf(x)=\tfrac14 f(x+a)+\tfrac34 f(x-b),\qquad g=f-Pf.
$$
For $x\ge0$, inclusion-exclusion gives $g(x)=-e^{2x}\Pr(\min(B_0,B_1)>e^x)\le0$. Below zero $g(x)=O(e^{2x})$ as $p\le1$. Since $f$ is bounded, integrating to $R$ gives
$$
 \int_{-\infty}^R g
 =\tfrac34\int_{R-b}^R f-\tfrac14\int_R^{R+a}f.
$$
Thus $g$ is absolutely integrable, including the actual branch overlap.

Here is a self-contained renewal argument. Smooth $f$ by convolution with any nonnegative smooth compactly supported kernel of integral one, giving $F$. The smoothed $g$ tends to zero at $+\infty$, and the preceding integral identity holds for the smoothed functions. Translates of $F$ along any sequence tending to $+\infty$ have a subsequence converging locally uniformly by boundedness and equicontinuity. Its limit $H$ satisfies $H=PH$. Iteration represents $H(x)$ by averaging $H(x-nb+j(a+b))$ with $j\sim{\rm Bin}(n,1/4)$. Shifting by $a+b$ changes the average by $O(\|H\|_\infty/\sqrt n)$ by unimodality and Stirling. Thus $H$ has period $a+b$. The equation gives period $b$ too. The periods are incommensurable by unique factorization, so $H$ is constant. Passing to this subsequence in the integral identity fixes its value uniquely as
$$
 \kappa=\frac{\int_\mathbb R g(x)\,dx}{(3b-a)/4}.
$$
This proves convergence of every such smoothing. For $0\le h\le\delta$, monotonicity of $p$ gives $f(x+h)\le e^{2\delta}f(x)$ and $f(x-h)\ge e^{-2\delta}f(x)$. Average on each side with the allowed kernels and let $\delta\downarrow0$. Hence $t^2p(t)\to\kappa\in(0,1]$. Also
$t^2\Pr(\min(B_0,B_1)>t)\to0$ by subtracting the convergent terms in the equation for $g$.

## AG6. Charge the entire past of a strict record

Write $W_i$ now for the multiplier after $i$ **binary** inverse steps. Under the tilted bits let
$$
 \mathcal S=\{W_i>1\ \forall i\ge1\},\qquad s_*=\Pr_*(\mathcal S)>0.
$$
Positivity follows by forcing a fixed run of ones and then using the reciprocal martingale as in AG3. For a fixed length $k$ and any set of $k$-bit prefixes, the Haar probability of an allowed prefix with an unrestricted continuation to multiplier $>t$, multiplied by $t^2$, tends to $\kappa$ times its tilted bit probability. For one word this follows by conditioning on its legal cylinder and applying AG5 at the remaining threshold. For two different prefixes, condition on the common beginning. Their joint success requires both branches above the remaining threshold, costing $o(t^{-2})$ by AG5. Sum over the finitely many pairs.

Select prefixes staying strictly above 1 after the initial date. For $t>(3/2)^k$ the discrepancy between this test with unrestricted continuation and survival until first crossing of $t$ is bounded by
$$
 t^{-2}\Pr_*(W_i>1\text{ for }1\le i\le k,\ W_i\le1\text{ for some }i>k)
$$
by summing the offending first-crossing word masses. This error divided by $t^{-2}$ tends to zero as $k\to\infty$. Thus the strict-record Haar tail coefficient is $\kappa s_*$. One may insert any fixed additional finite prefix test in this argument, giving the tilted probability intersected with $\mathcal S$. At a fixed depth distinct witnessing prefixes are asymptotically disjoint. Threshold ties are harmless by comparison to $(1\pm\delta)t$ followed by $\delta\downarrow0$.

**Transfer back to labels.** For $m\le M$ odd inputs, HR1 applies and is exactly strict binary survival for the backward word through its oldest odd input. Indeed the smallest intermediate multiplier in each run of inverse halvings occurs just before the next inverse odd step, which is the comparison with the previous post-odd peak. For such a segment the log of the real gain differs from the log multiplier by $O((3/2)^M/X)$ uniformly by HR1's geometric correction estimate, including the oldest input. Conversely any strict surviving inverse prefix ending with an odd inverse gives a real record and at least its homogeneous gain. The first crossing is always at an odd inverse. The discarded depths beyond $M$ contribute $o(G^{-2})$ on both sides by HR3 as in AG2. Thus we can use finite unions of depth-$M$ classes for the comparison, and V1 applies on each. For $G\to\infty$ in the range of AG1 this proves
$$
 \boxed{G^2\Pr(\text{eligible and in }\mathcal C)
   \ \longrightarrow\ \lambda_{\mathcal C}\,\kappa s_* .} \tag{AG3}
$$
Without a component test omit $\lambda_{\mathcal C}$. This holds uniformly in the allowed future bits and widths. Any rule choosing a witnessing history has the same limiting law of each fixed backward prefix, the tilted bit law conditioned on $\mathcal S$. For a real witness just below the homogeneous threshold, use the lower threshold in the sandwich. Any two different fixed prefixes have negligible simultaneous success there. The coefficient is specified by integrals, without an asserted numerical evaluation.


## AG7. Two different dimensions on the same record support

The ternary coordinate of a uniformly sampled eligible terminal in AG6 converges weakly to the law $\nu$ of
$$
 Y=\sum_{j\ge1}3^{j-1}2^{-S_j}\in\mathbb Z_3
$$
for gaps of the tilted bit law conditioned on $\mathcal S$. Indeed every fixed ternary precision needs only finitely many odd steps. Under survival the $j$th odd step is reached within $1+\lceil j\log_2 3\rceil$ bits by the HR1 inequalities. The residue then cannot change. The law has support exactly $\mathcal R$ of HR3. Each admissible prefix through an odd step has multiplier above 1 and admits an infinite surviving continuation with positive conditional probability by the reciprocal martingale. All its finite prefixes have positive original bit probability.

In contrast with the dimension $h$ of that support, the **local dimension of the law** is
$$
 \boxed{\lim_{j\to\infty}\frac{-\log_2\nu(Y+3^j\mathbb Z_3)}{j\log_2 3}
       =\frac{8/3-\log_2 3}{\log_2 3}
       =\frac{H_2(3/4)}{(3/4)\log_2 3}
       \quad\text{almost surely}.} \tag{AG4}
$$
Here $S_j$ again counts elapsed divisions through the $j$th odd input. Before conditioning these gaps have iid law $3/4^e$, so almost surely $S_j/j\to4/3$. The same holds after restriction to an event of positive probability. A surviving realized prefix has unconditioned mass $3^j4^{-S_j}$ and, given the prefix, probability at least $1-1/W_j$ of eternal survival. Here $W_j=3^j2^{-S_j}$ grows exponentially almost surely. This lower bound on the mass of the observed ternary cylinder gives the upper bound on its local dimension.

For the other direction fix a small $\epsilon>0$. For almost every path the inequalities $|S_i-4i/3|\le\epsilon i$ hold for all $i\ge N$ for some $N$. On the subset with that fixed $N$, for $j\ge N$ we have
$$
 \beta_j/W_j\le C_N j\,2^{2\epsilon j},
$$
by summing $W_i/W_j$ using the positive drift $\log_2 3-4/3$, bounding early multipliers by $(3/2)^N$. For each fixed $S_j$ and terminal mark there are at most $1+C_N j2^{2\epsilon j}$ numerators by the injection and progression argument in AG3. There are $O(j)$ possible totals. Each word costs at most $s_*^{-1}2^{-j(8/3-\log_2 3-2\epsilon)}$. Thus the pushforward of the restriction has cylinder masses bounded above by $O_N(j^2 2^{-j(8/3-\log_2 3-4\epsilon)})$.

For clarity, this last bound concerns a submeasure $\nu_N$. At each level the $\nu_N$-mass of cylinders where $\nu>2^{\epsilon j}\nu_N$ is at most $2^{-\epsilon j}$ by summing the $\nu$-masses. Borel–Cantelli gives the corresponding upper mass estimate for $\nu$ with just the additional $\epsilon$ loss at $\nu_N$-almost every point. Take the increasing union over $N$ and a sequence $\epsilon\downarrow0$. This proves (AG4).

Thus the dimension seen after selecting large-gain records is about $0.6825$, inside a support of dimension about $0.9500$. This distinction is a concrete test of the information question in [#885](https://github.com/femboy2112/SUCC/pull/885). A single hypothetical escaping orbit need not sample either dimension. Neither a full-support statement nor a typical-dimension estimate can replace a proof about its selected chain.
