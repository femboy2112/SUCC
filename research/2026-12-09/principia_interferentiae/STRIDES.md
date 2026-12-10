# Forcing a linear number of aligned frequencies in the original two-port split

**ST-1 through ST-4. PROVED LOCAL.** This gives a one-sided arithmetic test for normality. The witness uses the actual two-port complement of [CM-05](../principia_communionis/ECHO.md) without moving either port into it. The stride can be macroscopic. We correlate only clocks lying inside the shell, which removes the usual loss proportional to lag divided by shell length. Everything below is deterministic.

## ST-1. A finite family of tests that a bias must pass simultaneously

Use $b=16$, $e(x)=\exp(2\pi i x)$, $N=2B+1$, $\beta=15\pi/16$, $y_n=\{b^n\beta\}$, and $W_B(h)=B^{-1}\sum_{t=1}^B e(h y_{N-t})$ for nonzero integer $h$. With the literal zero-seeded lift and CRT quantities of CM-05 set

$$
 P_t=[c_Q b^{-t}]_Q/Q,\qquad F_t=[w]_{b^t}/b^t,\qquad Z_t=\{P_t+F_t\},\qquad X_t=e(hZ_t).
$$

Extend $X_t$ by zero outside $1\le t\le B$. Write $\bar X$ for its mean on the shell (complex conjugation below uses an overline on a factor). From the CM-05 endpoint bound,

$$
 |\bar X-W_B(h)|\le 2\pi |h|(1+\tau_N)/(15B),\qquad
 \tau_N=15/[(8N+1)(8N+2)].
$$

Take an integer $H\ge2$ and any positive integer stride $s$ with $(H-1)s\le B/2$. At $d=js$, $1\le j<H$, put $m=B-d$, $\ell=h(b^d-1)$ and

$$
 C_d=\frac1B\sum_{t=d+1}^B X_{t-d}\overline{X_t}
     =\frac1B\sum_{t=d+1}^B A_d(t)G_d(t),\quad
 A_d(t)=e(\ell P_t),\qquad G_d(t)=e(\ell F_t).
$$

The equality holds termwise by radix shift. Both endpoints used in each product are present. Replacing $X$ by the completed tape changes $C_d$ by at most $4\pi |h|(1+\tau_N)/(15B)$ even for $d$ comparable to $B$. No extrapolation of the missing $d$ terms.

With $u_j=2(H-j)/H^2$ the following finite inequality holds

$$
 |\bar X|^2\le (1+(H-1)s/B)
 \left[H^{-1}+\sum_{j=1}^{H-1}u_j\Re C_{js}\right]. \tag{1}
$$

Indeed $H^{-1}\sum_{i=0}^{H-1}X_{t-is}$ has sum $B\bar X$ and support of length at most $B+(H-1)s$. Cauchy–Schwarz and expansion of its squared norm prove (1).

If $|W_B(h)|\ge\eta>0$ along some subsequence, then for all large witnessing shells $|\bar X|^2\ge 3\eta^2/4$. For **every** $H\ge4/\eta^2$ and admissible $s$, the weighted real sum in (1) is at least $\eta^2/4$. Thus at least $\eta^2H/16$ distinct $j$ have $\Re C_{js}\ge \eta^2/8$, since $|C_d|\le1$ and $u_j\le2/H$. This is simultaneous, even for strides chosen after inspecting the source.

## ST-2. Matching the conductor to the observed time span

Now restrict $s$ to products of powers of 3 and 5 with

$$
 B/(10H)<s\le B/(2H).
$$

For fixed $H$ such strides exist for all large $B$, including the largest power of 3 below or equal to the upper limit. There are $\gg_H\log B$ choices giving disjoint lag sets. Indeed for each $a$ with $3^a\le B/(2H)$ multiply $3^a$ by the largest power of 5 within the remaining budget. Spacing the $a$'s by $1+\lfloor\log_3 H\rfloor$ gives disjoint ranges of $v_3(js)$. These are deterministic simultaneous constraints, with no independence between tests assumed.

The reduced two-port conductor satisfies, uniformly for $2\le H\le B/2$ and all such $s,j$,

$$
 q=\frac{Q_3Q_5}{\gcd(Q_3Q_5,h(b^{js}-1))},
 \qquad c_h B\le q\le C B H . \tag{2}
$$

For the lower bound $v_p(16^{js}-1)=1+v_p(js)$ at $p=3,5$ bounds the gcd by $15|h|js$. For the upper bound $\gcd(Q_3Q_5,h(b^{js}-1))\ge\gcd(Q_3Q_5,s)\gg s$ because each $p$-part of $s$ is at most $B$ and $Q_p\asymp B$ by TC-01 and RV-04. Constants are independent of all choices except as indicated. In particular the time length $m$ and $q$ are comparable for fixed $H$. This is an intentional change of lag regime from CM-05.

Use **ordinary $m$-point** normalized Fourier transforms of the two arrays at $t=d+1,\ldots,B$ with the same origin and negative analysis exponent. Define

$$
 a_k=\sqrt m\,\widehat A_d(k),\qquad g_k=\sqrt m\,\widehat G_d(-k).
$$

For uniform $k$ their second moments are both one and $C_d=(m/B)\mathbb E_k a_k g_k$. By [SP-1](SPECTRUM.md), applied on this shifted interval (the shift multiplies each charge by a unit),

$$
 \mathbb E_k |a_k|^4 \le C_h'\sqrt H . \tag{3}
$$

This uses $m\ge B/2$ and (2). Thus on ANY $K$ data-selected bins, even those maximizing the absolute products, the sum of absolute contributions to $C_d$ is at most

$$
 (C_h'\sqrt H\, K/m)^{1/4}. \tag{4}
$$

Apply Cauchy–Schwarz first to $a_k,g_k$ on those bins, then to $|a_k|^2$ and the indicator. In particular, if a temporal Fourier approximation to $G_d$ with $K$ bins has RMS error $\le\eta^2/16$ on a witness lag of ST-1, projecting on those bins gives $K\gg_h\eta^8 B/\sqrt H$. Taking $H=\lceil4/\eta^2\rceil$ gives **linear** $K\gg_h\eta^9 B$. This is on the original complementary word, at the selected lags. For $H\to\infty$ the bound is still super-square-root when $H=o(B)$, and the number of required lags per stride tends to infinity.

## ST-3. A bounded, signed statistic on ordinary-size modes

There is stronger content than approximation rank. Let $\mathcal D_k$ mean both $|a_k|,|g_k|\in[\rho,T]$ with $0<\rho<1<T$. Define

$$
 C_d^{\rho,T}=\frac mB \mathbb E_k\,1_{\mathcal D_k}\Re(a_k g_k).
$$

Discarding either small factor costs at most $2\rho$ in total by the first moments. The union of both upper tails has probability at most $2/T^2$ by the second moments. Hölder with (3) gives

$$
 |\Re C_d-C_d^{\rho,T}|\le 2\rho+(2C_h'\sqrt H/T^2)^{1/4}. \tag{5}
$$

For a bias $\eta$, fix $H=\lceil4/\eta^2\rceil$, $\rho$ small and $T$ large so this costs $\le\eta^2/16$. On each ST-1 witness lag at least the fraction $\eta^2/(32T^2)$ of all bins obey $\mathcal D_k$ and $\Re(a_k g_k)\ge\eta^2/32$. Otherwise their bounded contributions plus the rest could not give $C_d^{\rho,T}\ge\eta^2/16$. Thus the primary and complement must align at ordinary amplitudes on a positive fraction of frequencies, at a positive fraction of these lags, for each of the disjoint stride choices. Magnitudes alone cannot certify the signs.

**A sufficient arithmetic estimate, OPEN.** Write $\mathcal S_{B,H}$ for the smooth strides in ST-2. It suffices, for each fixed $h\ne0$ with $16\nmid h$, to prove

$$
 \liminf_{H\to\infty}\ \limsup_{B\to\infty}\
 \min_{s\in\mathcal S_{B,H}}\sum_{j=1}^{H-1} u_j C_{js}^{1/H,H^2}\ \le 0 . \tag{6}
$$

The $B$ limit can use just dyadic shells. Indeed (5) costs $o_H(1)$ uniformly, so (1) bounds the squared limsup by zero. All other fixed harmonics follow by shifting the shell a fixed number of clocks, then CM-01/02 and the cofinal shell theorem give base-16 normality. The minimum is legitimate because (1) holds for every stride. The condition asks for one successful stride in a growing menu on each large shell at each of a cofinal sequence of fixed resolutions. No absolute values are taken inside the sum. Conversely if nonnormality occurs the argument above gives a strictly positive obstruction uniform over all large fixed $H$ and all their strides along one subsequence.

## ST-4. Why this test is only sufficient

Here is a normal comparison tape which fails even the minimum in (6). For each dyadic $B$ split digit positions $B+2,\ldots,2B+1$ into two halves, ignoring finitely many initial digits. Let $P_B$ be the largest power of 3 at most $B^{1/3}$ and $R_B$ the largest power of 5 at most $B^{1/3}$. In the first half repeat a length-$P_B$ prefix of a fixed normal tape, truncating the last copy. Do the same with length $R_B$ in the second half. Such a starting tape exists, for example by applying the strong law to disjoint blocks of independent uniform digits at each fixed offset and length and intersecting the countably many probability-one events. In the new tape the frequency error for any fixed word over complete copies tends to zero, including the vanishing proportion of joins. Partial copies through shell $B$ cost $O(B^{1/3})$ digits in total. This proves normality on all prefixes.

For any fixed $H$ and large $B$, every stride in the menu is divisible by at least one of $P_B,R_B$. Otherwise it would be smaller than $P_BR_B\le B^{2/3}$.

Take the half with the matching period. For fixed $H,s$, the bracket in (1) is exactly $B^{-1}$ times the sum of squared moduli of the zero-extended $H$-term stride averages. Use only outputs near the outer edge of the matched half. If the matched half is first, use outputs $t$ between $B/4$ and $3B/8$ in forward shell order. If last, use the time-reversed average and the same range from that edge (reflection preserves total energy). In either case at least $\lfloor H/4\rfloor$ terms contribute for all sufficiently large $B$. They agree in phase up to $O_h(16^{-B/8+O(1)})$ when their digit tails have that much room before the half ends. In the reversed case some tails can approach the right edge. Dropping their errors costs $O_h(1/H)$ in the average by summing the geometric bound over distinct positions. Hence for all sufficiently large fixed $H$ the bracket has a uniform positive lower bound as $B\to\infty$, even after the diagonal $1/H$ is removed. The shell ordering in (1) can be reversed because real autocorrelations are unchanged.

For a literal comparison CRT split keep the primary and choose the complementary word so that the terminal integer matches the constructed $B$ digits, as in the CM-07 moving-seed control. Explicitly, for target integer $v$ take $w=[v+c_Q Q^{-1}]_{16^B}$. Then $Z_t=\{(v+c_Q/Q)/16^t\}$ and the completed comparison phases differ by at most $16^{-t}$. This contributes $O_h(1/B)$ to each overlap and (5) still applies. The resulting normal tape fails (6). Thus the new test asks for additional decorrelation. It is neither necessary for normality in this model class nor known for the selected source. Alternatively [O1](OBSTRUCTION.md) realizes these words to the same overlap accuracy even with all post-onset denominators fixed, by a separate seed for each shell. No counterexample here uses the literal zero boundary.
