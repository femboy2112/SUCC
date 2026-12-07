# A packet truncation with a persistent circle error and faithful return statistics

Consider the two-loop positive BBP packet grades from [the Oily–Macaroni construction](../../2026-10-26/OILY_TOTIENT_THIRD_SHADOW.md). The [finalized OS-09/10 proof](../../2026-12-06/interferentia_ordinal_strands/PACKETS.md) already gives the critical scale, constant and nonvanishing circular displacement. The [concurrent packet calibration](https://github.com/femboy2112/SUCC/tree/8c396c3d83cfd94406b99c979628c1d987a7a832/research/2026-12-06/interferentia_ordinal_strands) computes the size of the packet tail and tests unwrapped states and returns at a common grade. Here the cutoff is part of the algorithm for each state and advances when the clock advances. At the critical cutoff the unwrapped error stays positive on an entire radix scale. Nonetheless the rational sequence produced by this algorithm is equidistributed on the circle if and only if π is hexadecimal normal. Its fixed-lag returns approximate the genuine returns in density, unconditionally.

## The critical scale

Put $u=x-x^2/2,\ v=x^2/2,\ p_j=(1-x)\sum_{i=0}^j u^i v^{j-i}/4$, for $0\le x\le1$. Write $R_M=\sum_{0\le j<M}p_j,\ R=\sum_{j\ge0}p_j$ and $T_M=\int_0^1(R-R_M)\,dx$. The exact cutoff-$M$ state is
$$
 U_n^{(M)}=16^n\int_0^1R_M(x)\,dx-\int_0^1x^{8n}R_M(x)\,dx.
$$
Replacing $R_M$ by $R$ gives the original zero-seeded four-tap $U_n$. Positivity therefore pins its unwrapped error between $(16^n-1)T_M$ and $16^nT_M$.

For clarity the tail constant follows directly from the two polynomials. Since $u-v=x(1-x)$, one has $p_j=(u^{j+1}-v^{j+1})/(4x)$ on $0<x\le1$. Above $y=1-x=1/2$, the original positive geometric series has integrated tail $O(M(3/8)^M)$ since $0\le v\le u\le3/8$ there. Below $y=1/2$ the integrated $u$-term in the geometric tail, multiplied by $2^M$, is
$$
 \int_0^{1/2} \frac{(1-y^2)^{M+1}}{4(1-y)(1+y^2)}\,dy.
$$
The subtracted $v$-term after that scaling is $O(1/M)$ by $2v=(1-y)^2$. Rescale $z=\sqrt M\,y$ and use the integrable Gaussian majorant to obtain $\sqrt M\,2^M T_M\to C=\sqrt\pi/8$.

Fix any integer $s$. For all sufficiently large $n$ let
$$
 j=\lfloor\log_4 n\rfloor,\quad B=4^j,\quad x_n=n/B,\qquad
 M(n)=4n-j+s,\quad \widetilde U_n=U_n^{(M(n))}.
$$
Initial nonpositive cutoffs for a negative $s$ can be set to one. Throughout an entire annulus $B\le n<4B$, uniformly,
$$
 E_n:=U_n-\widetilde U_n=D_s x_n^{-1/2}+o(1),
 \qquad D_s=C\,2^{-s-1}. \tag{1}
$$
Indeed $16^n 2^{-M(n)}=2^{j-s}=\sqrt B\,2^{-s}$, $\sqrt{M(n)}=2\sqrt n(1+o(1))$ uniformly, and the two state-error bounds differ by only $T_{M(n)}=o(1)$. At $s=0$ every sufficiently late error lies strictly inside $(0,1/2)$ and its liminf and limsup are $\sqrt\pi/32$ and $\sqrt\pi/16$. Thus circle distance itself stays away from zero. For a uniform start in one full annulus, (1) and Riemann sums give the limiting error law with density $2D_s^2/(3z^3)$ on $D_s/2<z<D_s$. This law concerns approximation error, without assertions about the individual phases.

## Which observations survive?

**Fixed physical returns.** For each fixed integer $d\ge1$, $E_{n+d}-E_n=o(1)$ uniformly on each sufficiently late annulus away from starts straddling its upper endpoint. In fact (1) and bounded derivative of $x^{-1/2}$ on $[1,4]$ bound the difference by $O(d/B)+o(1)$. At most $O(d\log N)$ starts through $N$ straddle annulus endpoints. It follows that
$$
 \frac1N\sum_{n\le N}\left|
 e^{2\pi i h(U_{n+d}-U_n)}
 -e^{2\pi i h(\widetilde U_{n+d}-\widetilde U_n)}\right|\to0
$$
for each fixed integer $h$. The same conclusion holds on any fixed arithmetic progression of starts. The true return at a common frozen grade involves $(16^d-1)16^nT_{M(n)}$. Evaluating the second endpoint at $M(n+d)$ changes that term. On the few crossing starts the error may have a nonzero jump; for $d=1$ along $n=4^j-1$ the jump tends to $D_s/2$.

**Full circle frequencies.** For each fixed integer $h$, the Cesàro mean of $e^{2\pi i h U_n}$ tends to zero if and only if the Cesàro mean of $e^{2\pi i h\widetilde U_n}$ does. To see why, for $B\le n<4B$ put $w_n=e^{-2\pi i hD_s(n/B)^{-1/2}}$. Both $w_n$ and $\bar w_n$ have bounded magnitude and uniformly bounded total variation inside each annulus. Their changes at annular endpoints are bounded. Consequently
$$
 \sum_{n<N}n\,|w_{n+1}-w_n|=O_{h,s}(N).
$$
Indeed every full or partial annulus contributes $O(B)$ and $\sum_{4^j\le N}4^j=O(N)$. For a bounded sequence with partial sums $L_n=o(n)$, partial summation bounds its weighted sum by $|L_N|+\sum_{n<N}|L_n|\,|w_{n+1}-w_n|=o(N)$, by splitting off finitely many early $n$. Apply this first to the original characters and $w_n$, then to the compiled characters and $\bar w_n$. Relation (1) makes the phase approximation error in each direction $o(1)$. This establishes the equivalence for every fixed frequency. The zero-seeded source satisfies $U_n=16^{n-1}\pi-\int x^{8n}R(x)\,dx$ with the last term tending to zero. Weyl's criterion and the radix orbit characterization of normality finish the claim. The compiled stream consists of explicit rational states at increasing grades. Its equidistribution remains open.

**Controls.** The [exact check](critical_packet_probe.py) integrates the independent binomial expression
$$
 p_j=\frac{x^j}{4}\left((1-x/2)^{j+1}-2^{-j-1}x^{j+1}\right)
$$
and compares compiled states with the literal four rational taps. It uses exact fractions for the regular step, the annulus boundary, and adapted versus frozen lag-16 returns. It also compares the graded polynomial against the original two-loop expression. The [receipt](critical_packet_receipt.json) records the rational inequalities and descriptive decimals. Resolving normality along this representation would require independent bounds on the compiled rational exponential sums; its agreement in limiting frequency cannot itself supply such a bound.
