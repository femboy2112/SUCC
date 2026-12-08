# Two-time independence at a density-one set of arithmetic lags

**Theorem on the original three deep BBP returns.** Use the fixed-prime definitions and shell of [DC-06/07](../../2026-12-06/interferentia_deep_carrier/SIGNAL.md), with \(b=16^4,d=16,\theta=1/16,M=36\) and \(q=b^{\lfloor\log_b B/16\rfloor}\). Let \(p\in\{5,37,73\}\) and write \(X_p,Y_p\) for the genuine shell-thresholded deep primary return and its complementary signal. Sample uniform stride-four starts \(n\) in the shell. For every sufficiently large shell there is an explicit common exceptional set of at most \(O(B^{1/3})\) stride lags among \(1\le r\le\lfloor\sqrt B\rfloor\). At every other lag, set
\[
 j=n-4r,\quad F=\lfloor qX_p(n)\rfloor,\quad P=\lfloor qX_p(j)\rfloor,
 \quad T=(\Lambda_j,\ldots,\Lambda_n).
\]
The joint law of \((P,F,T)\) differs from two independent uniform \(q\)-ary words times the actual law of \(T\) by \(O(B^{-1/24}+B^{-1/8}\log^3 B)\) in total variation. At incomplete windows pad unavailable old bins with a fixed symbol and mark the transcript. In particular,
\[
H(F\mid P,T)=\log q-o(1),\qquad I(F;P\mid T)=o(1),
\]
uniformly in the allowed lag and all three choices of \(p\). The two words each have the full native growing precision of DC-06. The estimate includes the local records at every intermediate physical tick.

One can choose the first allowed lag above \(\lfloor\sqrt B/2\rfloor\) for every sufficiently large \(B\), using just the three modular tests below. Then every old word is from a completed return known strictly before clock \(n\). Restricting \(T\) to measurements available through clock \(n\) preserves the joint-law bound by projection. Its interval of addressed measurements grows as a positive multiple of \(\sqrt B\). Here \(T\) records the specified plateau, residue address and three local readouts. Absolute time remains hidden as in DC-06.

## Enumerate possible resonances before sampling the complementary signal

Write \(K_p(s)=\lfloor\log_p(8s)\rfloor\), \(\ell_p=\lfloor\log_p(B)/16\rfloor\), \(Q_p=p^{K_p(B)-\ell_p}\asymp_p B^{15/16}\), \(J=\lfloor B^{1/6}\rfloor\). Exclude \(r\) if some prime and some nonzero integer pair with \(|h|,|k|\le J\) satisfies
\[
                    Q_p\mid h+k b^r.
\]
For large \(B\) neither axis supplies a solution. If \(k\ne0\) and \(v=v_p(k)\), then \(p^v\le J\); any solution has \(v_p(h)=v\). Dividing through prescribes one unit value of \(b^r\) modulo \(Q_p/p^v\). By the exact \(v_p(16^9-1)=1\) from MV-06 and \(p\nmid4\), \(v_p(b^9-1)=1\). The order of \(b\) modulo \(p\) divides 9, so the lifting-the-exponent formula gives order modulo \(p^e\) at least \(p^{e-1}\). Hence the period after division is at least \(Q_p/(pJ)\gg_p B^{37/48}\), longer than \(\sqrt B\). Each pair excludes at most one lag per prime; summing over the three primes gives \(O(J^2)=O(B^{1/3})\). This is an upper bound on the test's exceptions. A failed test reserves a lag for further examination.

## Real leading words after conditioning on the local records

First work at an unshifted old clock \(j\) sampled on the original shell, with the pair \((X_p(j),\{b^r X_p(j)\})\) and original \(\Lambda_j\). Its \((h,k)\) character has combined frequency \(H=h+kb^r\). On any good plateau of available exponent \(K\) and carrier valuation \(\nu\), the chosen conditioning progression has \(v_p(g-1)=\ell_p-\nu\). After multiplying by \(H\), the effective conductor has exponent \(K-\nu-v_p(H)\), strictly greater than \(\ell_p-\nu\) because \(Q_p\nmid H\) and \(K\ge K_p(B)\). Consequently [DC-03/04's proof](../../2026-12-06/interferentia_deep_carrier/FOURIER.md) applies with the same square-root bound on each progression, uniformly in the magnitude of \(H\). In particular the *averaged absolute* conditional character is \(O(B^{-1/4}\log B)\). The size restriction in the earlier DC-04 statement was used to ensure exactly this conductor inequality; here the modular test proves it directly.

Apply the two-dimensional Erdős–Turán–Koksma inequality to the empirical conditional law in each occupied cell, then average. The sum of the Fourier weights \(1/(\max(1,|h|)\max(1,|k|))\) in the truncation box is \(O(\log^2 B)\). Average rectangular discrepancy is at most \(O(J^{-1}+B^{-1/4}\log^3 B)\); arbitrary rectangles cost at most four anchored rectangles. Binning to the \(q\)-by-\(q\) partition costs at most \(q^2\le B^{1/8}\) times this discrepancy in average total variation. This proves the required product estimate for the comparison experiment. [Weighted Erdős–Turán–Koksma inequality, Theorem E.2.3](https://www.cs.purdue.edu/homes/spa/temp/ait22.pdf#page=438)

Shifting the shell by \(4r\) costs \(O(r/B)\) of the mass. A window whose endpoints or intervening times cross a shell edge or a cut of DC-02 has total mass \(O((r+d)B^{1/16-1})=O(B^{-7/16})\). On all other windows the pair is exactly the two actual deep phases and every intermediate local label is a deterministic function of \(\Lambda_j\) by the plateau rotation and the known address displacement. Map \(\Lambda_j\) to that predicted transcript in the comparison law and couple to the real experiment, charging the exception probability twice for the real law and its transcript marginal. The total-variation error stated in the theorem follows. A coupling conditional on the entire observed transcript costs at most binary entropy of the error plus the error times \(2\log q\) for the joint words. The joint entropy thus approaches \(2\log q\) with absolute deficit \(o(1)\), giving both displayed information conclusions by the chain rule. The same proof, or deterministic projection, covers any compressed transcript.

## Residual consequence and limits

Let \(S=\lfloor qY_p(n)\rfloor\) be the actual residual. The same carry and completion argument as DC-07 now gives
\[
\log q-H(\lfloor qR_n\rfloor)\le I(F;S\mid P,T)+\log6+o(1).
\]
The loss in the coefficient of the DC-07 nonnormality lower bound is **zero** at these long lags. On any witnessing subsequence with fixed block length \(k_0\) and deficit \(\delta>0\), each prime and each allowed lag satisfy
\[
\liminf \frac{I(F;S\mid P,T)}{\log B}
\ge \frac{\delta}{16 k_0\log b}.
\]
The lag can vary by shell. Proving a vanishing conditional rate for one such prime and an allowed lag sequence on all shells is sufficient for base-16 normality. This paper does not establish that remaining signal estimate. Conditional independence here compares two observations of **one carrier**. The observed signal and carrier are a separate pair.

The construction excludes actual modular resonances and controls crossing probabilities; neither may be dropped. A lag with \(b^r\equiv1\pmod{Q_p}\) makes the frequency \((-1,1)\) resonant; a complete principal-unit orbit can then retain that character at sufficiently deep observation. At zero lag the real words coincide identically for the actual source. The [finite check](prime_lag_screen_probe.py) compares direct lattice-character enumeration with the modular test, checks hostile resonances and the fixed-prime unit-order argument, and tests the time transport against actual filtered returns. Finite examples illustrate integer identities; the all-shell result uses the estimates in the proof.

## A second old word at full precision

The same arithmetic test works at three times on a modestly longer observation window. Put \(R=\lfloor B^{2/3}\rfloor\), \(J=\lfloor B^{1/5}\rfloor\), and take stride offsets \(0<r<s\le R\). Observe the two old \(q\)-bins at \(j,j+4r\), the present \(q\)-bin at \(j+4s\), and the full intervening local transcript. Exclude an offset pair if any of the three \(Q_p\) divides
\[
 h_0+h_1 b^r+h_2 b^s
\]
for a nonzero frequency triple bounded by \(J\). If both variable coefficients vanish, divisibility is impossible eventually. Otherwise fix the lag of the other variable coefficient. After dividing by the valuation of the chosen coefficient, the free lag has at most one solution in \([1,R]\), since its period is \(\gg B^{15/16-1/5}=B^{59/80}\). This bounds the count of exceptional ordered pairs by \(O(J^3R)\), a fraction \(O(B^{-1/15})\). Restricting to macroscopically separated offsets, for example \(R/4\le r\le R/3\) and \(3R/4\le s\le R\), preserves that exceptional-fraction estimate.

For all remaining ordered pairs the three-dimensional Erdős–Turán–Koksma sum costs \(O(\log^3 B)\) over the uniform \(O(B^{-1/4}\log B)\) conditional character bound. Multiplying discrepancy by \(q^3\le B^{3/16}\), and coupling across the \(O(R B^{1/16-1})\) bad-window mass, gives joint total-variation error
\[
 O\big(B^{-1/80}+B^{-1/16}\log^4 B+B^{-13/48}\big).
\]
Thus even after two full older words and their intervening local history, the fresh word has conditional entropy \(\log q-o(1)\). The residual obligation and its coefficient apply unchanged. The two older words, their separation, and the start-to-present interval can all grow together. The argument uses an explicit exclusion test on lag pairs and supplies no independent-sampling assumption on actual times.
