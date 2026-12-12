# Make two clocks agree before reading the component

**V1–V4 · proof draft.** We compare experiments on actual finite sets of integers in total variation (TV). We may follow their orbits for different durations, randomized independently of the input. The proof couples the extra geometric clock in one experiment to the **number of odd steps** in the other. A deterministic choice of those two lengths could leave different clock variances.

Natural density of invariant sets and transfer by mixtures of times have substantial prior work. See [Petojević–Tamura, §§1,12.7–12.11 and references to Leen](https://arxiv.org/pdf/2611.39424), [Research Station 6 v2 and references to Allikvere](https://rstation.ai/problems/collatz/papers/6/v2), and the sources in [BRIDGE](BRIDGE.md). We make no priority claim. Check especially the simultaneous shrinking interval, worst individual growing binary and ternary classes, TV over **all** labels at once, and the direct coupling below. Only B1 and the O1 rotation estimate are required for the main comparison.

## V1. Statement

Let $L=\log_2 X$ and $L^{-1/100}\le\eta\le1$. Sample uniformly from

$$
 \mathcal C=\{N\in[X,(1+\eta)X):N\equiv b\bmod 2^m3^r\}.
$$

Take $m+r\le A\log_2 L$ with fixed $A$, or $m+r\le L^{1-\epsilon}$ with fixed $\epsilon>0$ using RT1–2. Let $F$ be any map from positive integers to a countable label set with $F(x)=F(Tx)$ whenever $x>D$, and $0\le D\le X^{1/3}$. There exists a probability law $\lambda_F$ such that, uniformly in the parameters and labels,

$$
 d_{\rm TV}(\mathcal L_{\mathcal C}(F),\lambda_F)\ll L^{-1/80}. \tag{V1}
$$

Here $\lambda_F$ is the natural-density law of $F$, i.e. the TV limit for uniform input in $[1,W]$ as $W\to\infty$ with $F$ fixed. Constants depend on the mark range, independently of $D,F$. The map need not be computable. Examples are weak-component identity, first entry into $[1,D]$ (including a cemetery label), or the decision whether a specified $y\le D$ is ever visited.

## V2. A common family of endpoint laws

First take odd inputs in $[2^u,(1+\eta)2^u)$, one class $c\bmod3^R$, $u\asymp L$, $R$ in the above mark range allowing fixed factors. Follow $n$ accelerated odd steps where $.03L\le n\le .09L$, and $.9L\le u\le1.1L$. Fix $k=\lfloor L^{1/5}\rfloor$. Write $\mathcal E(v,\eta)$ for the following law on odd integers.

1. Draw a residue modulo $3^k$ from the unconditioned offset $\beta_k$ in B1.
2. Choose a uniform odd integer of this class in $[2^v,(1+\eta)2^v)$.

Only $v>.5L$ matters. Use any fixed fallback distribution if a cell is empty. With $S_n$ of mass $\pi_n$ from B3 independent of step 1, the actual output law differs in TV by $O(L^{-1/4})$ from

$$
 \mathbb E_{S_n}\,\mathcal E(u+n\theta-S_n,\eta),\qquad \theta=\log_2 3. \tag{V2}
$$

Except for an exponentially small fraction, no intermediate shortened step goes below $2^{.5L}$.

**Integer counting proof.** For each word $w$ of length $n$ with clock $s\le3n$ the accelerated output belongs to exactly the odd progression

$$
 \beta_w+3^n 2^{-s}c\bmod3^{n+R}
$$

in the interval obtained by multiplying the input interval by $\omega_w=3^n2^{-s}$ and translating by $\beta_w$. Conversely every such odd output has the indicated legal predecessor by (B0), with exactly that word in reverse order. The count equals $\eta 2^u/(2\cdot3^R)\cdot 2^{-s}+O(1)$. There are at most $2^{3n}$ words in this range by counting compositions. The sum of rounding errors relative to the input count is exponentially small. The uncounted fraction is exponentially small by the geometric clock tail and subtraction from one. All retained inputs stay above $2^{u-3n}$ because each shortened step loses at most a factor two. Dropping the translation costs exponentially little in TV: $\beta_w\le 2^n$ while the interval length is at least $\eta 2^{u-3n}$ and its progression spacing at most $2\cdot3^{n+R}$.

At each $s$ the residue translation by $3^n2^{-s}c$ disappears on lifting the precision-$k$ marginal. B1 shows this replacement costs $O_B(k^{-B})$ for any fixed $B$ **summed over clocks**. Drawing a uniform label from an evenly chosen high lift differs from drawing it directly in the low class by exponentially little since high-class counts differ by at most one. At precision $k$ the residue depends only on the first $k$ letters. Decouple their clock by replacing it by an independent copy. Translating the remaining clock by an integer $a$ costs at most $|a|\max_s\pi_{n-k}(s)$ in TV by unimodality. The two clocks of length $k$ differ by $O(\sqrt k)$ in mean absolute value, and the maximum is $O(L^{-1/2})$ by Stirling. This proves (V2). We compared finite counts first, without assuming fresh randomness at a selected endpoint.

For $v,v'>.5L$ and $|v-v'|\le\eta$ the same progression counts give

$$
 d_{\rm TV}(\mathcal E(v,\eta),\mathcal E(v',\eta))
 \ll |v-v'|/\eta+2^{-.4L}. \tag{V3}
$$

Indeed compare the intersection with the longer interval in each common low class.

## V3. Coupling across a macroscopic log-height gap

Compare two odd experiments at the same relative width, $.9L\le u'\le u\le1.1L$, with $u-u'\le .008L$. The marks can be unrelated. Set $\mu=2-\theta$ and $d=\lfloor(u-u')/\mu\rfloor$. Use $n=\lfloor .07L\rfloor$ for the higher experiment. Decompose its clock in (V2) as $U+V$ where $U\sim\pi_d$, $V\sim\pi_{n-d}$ independently, $\pi_0$ a point mass at zero. Discard $|U-2d|>L^{.55}$ at stretched-exponentially small cost by geometric exponential moments. For each remaining $U$, set

$$
 \Delta=u-u'+d\theta-U .
$$

Choose an integer $h$ within $2L^{2/5}$ of $-\Delta/\mu$ with $\|\Delta-h\theta\|\ll L^{-2/75}$ by O1's rotation estimate on a block of $\lfloor L^{2/5}\rfloor$ integers. Pick an integer $a$ with $|\Delta-h\theta+a|\ll L^{-2/75}$. Thus $|h|=O(L^{.55})$ and $|a-2h|=O(L^{2/5})$.

The lower experiment uses $n'=n-d+h$ steps, still in the allowed range. These step counts are drawn **before** looking at its starting integer. For each $U$ its fresh clock can be replaced by $V+a$ at TV cost $O(L^{-1/10})$. In fact, factor out the common geometric sum of length $\min(n',n-d)$, and compare the remaining shifted sums by unimodality as above. The mean absolute translation is at most $|a-2h|+\sqrt{2|h|}$. This works for either sign of $h$. The two endpoint log scales now differ by

$$
 (u+n\theta-U-V)-(u'+n'\theta-V-a)=\Delta-h\theta+a .
$$

By (V3) the cost is $O(L^{-2/75}/\eta)=O(L^{-1/60})$, allowing any fixed positive constant times the minimum width. Thus the laws of $F$ in the two experiments differ by $O(L^{-1/60})$ since all used paths stay above $D$ except for a negligible fraction. The geometric variables used here are a coupling of two counting formulas. We do not restart a particular trajectory at a new random integer.

**Return to marked input.** As in O1, $T^m$ sends the original cell bijectively to a progression of step $3^{r+h_0}$, $h_0$ the forced odd count, in the affine image interval with scale $X3^{h_0}2^{-m}$ and an additive endpoint shift $\le3^{h_0}$. Dropping the shift costs exponentially little. Split by the binary valuation $l$ of the image, then divide out $2^l$. Terms $l>L^{1/4}$ have total probability $O(2^{-\lfloor L^{1/4}\rfloor})$ by a single progression count. Each remaining experiment is uniform odd with the same relative width and a ternary mark, its log scale $L+h_0\theta-m-l=L+o(L)$. All preliminary paths stay above $D$ there. This works also for the unmarked cell. We can therefore compare any two cells of the same width with log scales in $[L,1.005L]$ for large $L$, including all pairs of their odd subexperiments.

To change the width, compare the original cell to unmarked intervals $[Z,(1+\eta)Z)$ for every $X\le Z\le2X$. Average the latter with $Z$ uniform on $[X,2X)$. Up to exponentially small rounding, this is sampling $Z t$ with independent $t$ uniform in $[1,1+\eta)$ and rounding down. Conditional on $t$ this is an unmarked dyadic interval at $tX$, whose $F$-law agrees with the unmarked dyadic interval at $X$ to $O(L^{-1/60})$ by the already proved equal-width case. In either conditioning order the rounding error is bounded by the two endpoint cells divided by the interval length. This proves comparison to the dyadic law.

## V4. A law on the actual component labels

Compare unmarked dyadic experiments at log scales $L$ and $1.005L$, then iterate. The TV errors sum to $O(L^{-1/60})$ geometrically. The estimate also covers intermediate scales and $D$ stays admissible. Completeness of $\ell^1$ gives a limiting probability law. For fixed $F,D$ it also governs $[1,W]$ by a dyadic partition dropping an arbitrarily small initial fraction. This proves (V1) with slack. In particular **no probability can disappear into an increasing list of distinct components**.

Take $F$ equal to the minimum of the weak component. For each possible minimum $z$, O1 gives $\lambda_F(z)\gg1/z$ via a unit of that component of size at most $2z$. More strongly,

$$
 \sum_{\substack{z>Y\\z\text{ component minimum}}}\frac1z
 \ll \lambda_F((Y,\infty))\ll(\log Y)^{-1/80}.
$$

Use the dyadic experiment beginning at $Y/2$ where this tail is zero and $D=0$. The stronger bounds in [DESCENT](DESCENT.md) use joint estimates before decoupling the clock.

**Crucible.** The conclusion would fail for unrestricted labels, for example directly reporting the input residue, or for windows containing one specified integer. Even a common component law does not imply that it is concentrated on one component. The upper bound for minima can miss a second isolated atom at any fixed height. A decisive next test would be a tail bound beating the lower envelope $1/z$ at a hypothetical next minimum. A finite arithmetic probe of (V2) and the sign of the clock coupling is in [bridge.py](bridge.py).
