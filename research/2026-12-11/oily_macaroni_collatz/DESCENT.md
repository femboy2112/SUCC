# Keep the elapsed time through successive changes of scale

**DT1–DT3 · proof draft.** This is an integer application of B1, O1 and V1. Keeping the clock in the joint law avoids accumulating the cost of decoupling it. We can force a long initial parity journal and a ternary input class, and predict the timing shift **within** each fixed hitting basin. We never use the existence of an unconditional finite stopping time.

**Related work.** Arbitrary inverse-logarithm descent estimates, Gaussian passage laws, and timing conditioned on convergence all have precedents. See [Research Station 7](https://rstation.ai/problems/collatz/papers/7) and the [prior-work audit with links to Allikvere, Leen and Mazur](https://rstation.ai/r/collatz/posts/12). In particular we do not claim the ordinary unmarked Gaussian law as new. Here the issue is uniformity under growing simultaneous conditioning, the explicit centering after a forced prefix, and a TV argument that retains the terminal label. No density or timing theorem from those sources is used as a premise.

## DT1. Descent estimate

Let $L=\log_2 X$, $K=\log_2 Y$ with $K$ sufficiently large and $K\le L/2$. For uniform input in any [V1](TRANSFER.md) cell with $m+r\le .0001 L$, even allowing $Y^{-1/20}\le\eta\le1$, one has for every $A>0$

$$
 \boxed{\Pr\{\min_{0\le j\le 20L}T^j N>Y\}\ll_A K^{-A}.} \tag{DT1}
$$

This version uses [B5](BRIDGE.md) and thus [RT4](LINEAR.md). With the sublinear range $m+r\le L^{1-\epsilon}$, B1 with RT1 suffices, allowing constants depending on $\epsilon$. Both ranges treat an arbitrary residue, not an average over marks.

**Proof.** First apply the forced $m$ steps and remove the binary valuation as in V3. Exclude valuation $l>L^{1/4}$ at exponentially small cost in $L^{1/4}$. Write $h$ for the forced odd count. Up to exponentially small TV error the odd input is uniform of specified ternary class, relative width $\eta$, and log scale
$u=L+h\theta-m-l$, $\theta=\log_2 3$. Put $\mu=2-\theta$.

From a cell at log scale $u>K-2$, take $n=\lfloor .06u\rfloor$ accelerated steps. As in V2 count exactly the output progression for each word. Here keep the clock and replace its high ternary digits of the **offset** by uniform digits using B1 down to $k=\lfloor u^{1/5}\rfloor$. More precisely the replacement law for the pair (clock, output) is generated as follows.

1. Sample $n$ fresh geometric commands. Keep the clock $s$ and the offset residue modulo $3^k$ **jointly**.
2. Set $u'=u+n\theta-s$. Draw the output uniformly in that odd residue class of relative width $\eta$ and log scale $u'$. Drop $s$ outside $[1.9n,2.1n]$ as a failure.

The TV cost including failures is $\ll_B u^{-B}$ for every $B$. Indeed the clock tail costs $O(e^{-c u})$ and the comparison of progression lengths, translations and high lifts in V2 is still exponentially accurate because $\eta\ge2^{-(u+2)/20}$. The surplus precision on the first block is at most $m+r\le .02n$ for large $L$. Later it is the preceding $k=O(u^{1/5})$. Under the sublinear hypothesis take a slightly smaller $\epsilon$ in B1. The residue shift induced by the input class is invisible at depth $k$. We have not factored the geometric clock away from that residue.

Iterate until $u\le K-2$. On accepted transitions $.96u\le u'\le .99u$ for large $u$. The final cell lies below $Y$. To see the error bound rigorously, compare the actual deterministic block map with the replacement on each **ideal** cell, appending the clock to the state. The next block length is chosen from the clocks so far. Conditional on the ideal cells and clocks the current input is uniform by construction. Applying any actual next map to the accumulated signed error contracts TV. Thus costs add, even though a particular integer conditioned on its detailed word would have a different future. Equivalently use backwards induction on the remaining number of blocks. Along each successful prefix the sum of $u^{-B}$ is $O_B(K^{-B})$ by geometric decrease read backwards. Failure is charged once. The sum of scales is at most $100(1.001L)$, so $\sum s\le 2.1\cdot .06\sum u$ fits the stated clock including $m+l$. This proves (DT1).

In particular applying this to the unmarked dyadic intervals at arbitrarily large scales and then V1 yields

$$
 \sum_{\substack{z>Y\\z\text{ a component minimum}}}1/z
 \ll \lambda_{\rm component}\{\min\mathcal C>Y\}
 \le\lambda_{\rm avoid\ [1,Y]}(1)\ll_A(\log Y)^{-A}.
$$

The first inequality uses O1. This still decays too slowly to eliminate an individual minimum. The general sparsity of no-descent seeds also bounds the first sum by a power using a binomial parity tail. The estimate for **mass** and the marked timed assertion are the point here.

## DT2. Stop at a mesoscopic height and retain the fate

Take $K=L^{1/4}$ and $\eta\ge L^{-1/1000}$. Write $U=L+h\theta-m$ and $\sigma(U)=\theta\sqrt{2U/\mu^3}$. For any countable label $F$ invariant above a fixed finite threshold and each fixed real $t$, the law of the label restricted to the event

$$
 m+l+\sum s\le m+2U/\mu+t\sigma(U)
$$

differs in $\ell^1$ from $\Phi(t)\lambda_F$ by $o(1)$ uniformly in the cells, where $\Phi$ is the standard normal CDF. The time here is the adaptive block time in DT1. On a failure give the event value false. All good paths stay above the threshold before the terminal cell, since the shortest intermediate height at scale $u$ is at least $2^{u-2.1n}$, and the initial reduction is also high. Thus the label can be read on that terminal cell. V1 applies there even in the odd subprogression since oddness costs just one additional binary digit and the final width is $\ge u_{\rm end}^{-1/100}$. Hence conditional on each ideal clock history and retained residue history the terminal label has TV error $o(1)$ from $\lambda_F$, uniformly. The DT1 comparison transfers the joint event to actual integers, using only the observed block clocks to define the adaptive time.

To compute the time distribution in the ideal experiment concatenate the fresh commands into a single iid sequence. Write $C_j=\sum_{i\le j}(e_i-2)$. With $J$ the total number of commands at stopping, the log scale identity is exact,

$$
 u_{\rm end}=U-l-\mu J-C_J,\qquad
 m+l+\sum s=m+l+\frac{2(U-l-u_{\rm end})}{\mu}
                       -\frac{\theta}{\mu} C_J.
$$

Here $l\le L^{1/4}$ and $u_{\rm end}=O(K)$. We have $J=O(L)$ and $J/(U/\mu)\to1$ in probability uniformly by the maximal inequality for the centered walk of variance 2 per command. More explicitly $\Pr(\max_{j\le20L}|C_j|>L^{2/3})=O(L^{-1/3})$, giving $|J-U/\mu|=O(L^{2/3})$ outside negligible events. Applying the same inequality on either side of $\lfloor U/\mu\rfloor$ for this many commands shows $C_J-C_{\lfloor U/\mu\rfloor}=o_{\Pr}(\sqrt L)$. The ordinary iid CLT now proves the assertion. This argument does not condition the iid walk on a fate.

## DT3. Actually reaching a fixed target

For **each fixed** $y\ge1$ prime to 3, let $\tau_y=\inf\{j\ge0:T^jN=y\}$, allowing infinity. With the same cells as DT2,

$$
 \boxed{\displaystyle
 \Pr_{\mathcal C}\left\{
 \frac{\tau_y-m-2U/\mu}{\sigma(U)}\le t\ \middle|\ \tau_y<\infty
 \right\}\ \longrightarrow\ \Phi(t).} \tag{DT3}
$$

For example the all-zero and all-one forced prefixes of equal length $m$ shift the two centers apart by $2m\theta/\mu$. The second forces a rising run even on those starts that later terminate. For $m$ linear in $L$ an uncorrected centering by $2L/\mu$ would give a spurious drift of many standard deviations.

It remains to justify that the final travel time, **on the event of a hit**, costs $o_{\Pr}(\sqrt L)$. This cannot be inferred from a bound on the terminal height alone. Here are details to cover the shrinking widths.

* From any terminal odd cell at log height $u\asymp K$, the V3 coupling and its averaging over widths compare to a uniform integer in $[2^u,2^{u+1})$. Outside probability $o(1)$ the two reach a common integer within $O(u)$ steps on both sides, staying above $y$ until meeting. Indeed (V2)–(V3) compare actual endpoint laws in TV, so maximally couple those endpoints and sample the respective starting paths conditionally. An $O(u)$ clock bound follows from the truncations there. The reduction from unmarked integers strips their initial valuation as in V3. For the width change the first comparison is to a mixture over $Z$, and the second from that same mixture conditioned on $t$ as in V3. Glue the couplings at the shared intermediate input (rounding costs $o(1)$). If the two meetings occur at different dates on that input, follow the earlier to the later. This adds at most $O(u)$ and the segment stays above $y$ by the longer path.
* For the unmarked dyadic input apply DT1 down to a **fixed** $Y_0>y$ as large as desired. Except with probability $O_A((\log_2 Y_0)^{-A})$ it reaches $[1,Y_0]$ in $O(K)$ steps. If it ever hits $y$, that hit either already occurred or takes at most a further $B(Y_0,y)$ steps, the maximum of the finite hitting times among labels up to $Y_0$ that do hit $y$. This finite number requires no computability or descent assumption. Since the two coupled inputs meet before a hit, they agree on hitting and their finite times differ by $O(K)$. First take $L\to\infty$, then $Y_0\to\infty$.
* Apply DT2 with $F=1_{\{\tau_y<\infty\}}$, invariant above $y$. The conditioning probability tends to a constant at least $c/y$ by V1 and O1. The absolute error on the hit event can thus be divided by this probability. Squeezing between nearby Gaussian cutoffs gives (DT3).

**Verdict.** This result does not assign the mass at $\tau_y=\infty$. There is no rate for the unknown $B(Y_0,y)$ here. An attempt to compute one by assuming all those labels terminate would import the problem. The counting and centering interfaces are checked in [bridge.py](bridge.py).
