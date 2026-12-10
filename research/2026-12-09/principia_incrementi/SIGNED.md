# The remaining signed pair sum

**SC-1 to SC-3 · PROVED LOCAL.** We can remove logarithms and the self-pair contribution from the final test. At a chosen increasing resolution the desired estimate has just one sign. This note gives the precise pairing, the Green bound with no entropy continuity penalty in the chart transfer, and a finite comparison on the true and modified windings.

## SC-1. Orientation and normalization

On $B<n\le2B$, take the zero-root [CH-1](../principia_interferentiae/CHARTS.md) chart at an actual old prime $p$, $t=2B+1-n$. At resolution $M=16^\ell$ use

$$
 H_n=[\lfloor 2M X_p(t)\rfloor]_2,\quad
 \sigma_n=(-1)^{H_n},\quad
 D_n=[\lfloor M X_p(t)\rfloor+\lfloor M F_p(t)+1/2\rfloor]_M .
$$

Let $N_j$ be the number of clocks with $D_n=j$, $A_j$ their sum of signs, $r$ the number of occupied rows. Only occupied rows enter quotients. Define

$$
 G_p=\frac1B\sum_j\frac{A_j^2}{N_j},\qquad
 V_p=\frac1B\sum_j|A_j|,\qquad
 O_p=\frac1B\sum_{\substack{n\ne n'\\D_n=D_{n'}}}
 \frac{\sigma_n\sigma_{n'}}{N_{D_n}} .
$$

Use ordered pairs. Exactly,

$$
 V_p^2\le G_p=\frac rB+O_p\le V_p\le1,\qquad O_p\ge-M/B .
$$

Expand the square, paying one per occupied row for the diagonal. The two inequalities are Cauchy–Schwarz and $|A_j|\le N_j$. The signed sum rewards equal primary bits at the same joint readout, penalizing opposite bits. Normalization gives each row its empirical probability instead of the square of that probability. No assumption about the relative phases of different primes enters this pairing.

There is an equivalent spectral reading. Give each clock a vector $f(n)=\sigma_n\sqrt{B/N_{D_n}}\,\mathbf e_{D_n}$ in the orthonormal basis of occupied rows. With normalized temporal Fourier coefficients $B^{-1}\sum_n f(n)\exp(-2\pi i k n/B)$ the zero-frequency squared norm is $G_p$ and the sum over all frequencies is $r$ by Parseval. In particular eliminating the time-diagonal baseline means subtracting $r/B$, even if many rows are empty.

## SC-2. One upper bound, with quantifiers

Write hats for separate medians over the CH-1 bank. In the ideal law of [BT-1](BIT.md), the row masses of positive and negative signs are $x_j=X_j/2$ and $y_j=Y_j/2$, in the notation there. Thus the ideal $G$ is exactly $R_M/4$. The function $(x-y)^2/(x+y)$ with the zero convention is 3-Lipschitz in each variable on the nonnegative quadrant. The CH-1 TV bound at $2M$ therefore gives

$$
 |\widehat G-R_M/4|\ll B^{-\xi},\qquad
 |\widehat O-R_M/4|\ll B^{-\xi}+M/B .
$$

The bounds hold separately on every good chart. The median of a difference need not be a difference of medians. In these inequalities each statistic is compared directly with the same scalar on a strict majority.

For $2M\le B^\delta$, shrink $\delta$ below one. Apply BT (3) with the actual $R_M$ in place of its information upper bound. Its proof gives $R_n\le R_M+24\ell/B$ on all the folded scales. For the Green estimate only the ideal $\Delta$ bounds of BT-3 are needed. Consequently, with $c=-\log(9/10)/\log16$,

$$
 \boxed{J(\mu_B)\ll
 \max(0,\widehat O)+M/B+B^{-\xi}+\ell/B+M^{-c}.} \tag{1}
$$

The same substitution for the bit information works in the [native path bound](RAILS.md) with its own exponent and endpoint error. In particular,

$$
 \pi\text{ normal in base }16\
 \Longleftrightarrow\
 \exists\, M_B=16^{\ell_B}\to\infty,\quad 2M_B\le B^\delta,\quad
 \limsup_{B\to\infty,\ B\ {\rm dyadic}}\widehat O(B,M_B)\le0 .
$$

Sufficiency is (1) and the shell criterion. Necessity follows from convergence at each fixed $M$ to uniformity of the continuous rounding hats and a slow diagonal choice. This does not require negative correlation at every level. Indeed the finite data below include both signs. The same criterion holds with rotation averages of $O_p$ because the ideal pair law is unchanged under the opposite rotations of [RT-1](ROTATIONS.md) and CH-1 controls all thirteen at once at $26M$. Those bounds on information near its maximum do not imply the upper limit here.

## SC-3. A falsifier with the same terminal primary

Keep the CH-1 divisor $D=Q_3 Q_5 p$ and charge $c_D$ but replace
$w_D=[z_D+c_D D^{-1}]_{16^B}$ by $[c_D D^{-1}]_{16^B}$. This deletes the integer winding at that terminal. The new sum at clock $t$ is $c_D/(D16^t)$ modulo one. For $16^t>2MD$ the complementary half-cell quantizer therefore reads exactly as on $-X_p(t)$. The primary has odd denominator dividing $D$, so the fractional part of $M X_p$ has distance at least $1/(2D)$ from $1/2$. On the exact lock every positive sign falls at $D_n=0$ and every negative one at $D_n=M-1$. For $M\ge2$ these rows are distinct. Changing one sign-location contribution can decrease $\sum|A_j|$ by at most two. Therefore

$$
 V_p\ge1-\frac{2\lfloor\log_{16}(2MD)\rfloor}{B}.
$$

Since $D=O(B^3)$ this forces $G_p\to1$ and $O_p\to1$ for every such chart when $M=o(B)$. The mutation is terminal-specific and need not come from a common changed seed.

**OBSERVED.** [signed_probe.py](signed_probe.py) and its [receipt](signed_receipt.json) enumerate every prime of the finite CH-1 bank at $\gamma=1/4$ for four shell sizes, with the same primes used for both windings. Here are central order statistics at $M=16$. Decimals are rounded for display. At $B=128$ the row gives the interval between the two middle values.

| $B$ | Primes | Selected $G_p$ | Selected $O_p$ | Deleted winding $G_p$ |
|---:|---:|---:|---:|---:|
| 128 | 104 | 0.12003 to 0.12060 | −0.00497 to −0.00440 | 0.96926 |
| 512 | 339 | 0.02745 | −0.00380 | 0.99222 |
| 1024 | 625 | 0.01467 | −0.00096 | 0.99610 |
| 2048 | 1151 | 0.00806 | +0.00025 | 0.99805 |

At $B=2048$ the baseline $16/B=0.0078125$ is close to the observed selected score. The difference is signed. In all twelve tested shell-resolution cells, even the largest selected $V_p$ was below the smallest deleted-winding $V_p$. These are dependent charts of the same input. No finite bank is presumed to have reached the CH aperture. No rate, randomness model or extrapolation follows.

**OPEN.** Show that positive excess over the self-pair baseline cannot persist on a majority of actual charts at a suitable growing depth. The exact row formula permits evaluating the statistic in linear time per chart. It also exposes the danger of replacing the winding by a model that only reproduces the primary.
