# Repulsion and the moving center of selected carry coincidences

**Main XXVII paper deduction, fixed-width PS-04.** On every sufficiently late shell, the signed contribution of pairs with cofactor distance at most $h/(1024B^3)$ is $O(1/\log B)$, where $h$ is the clock lag. In a wider neighborhood of radius $(1+\lfloor\log_2 B\rfloor)h/B^3$, all but $o(B^2)$ ordered pairs concentrate, if present, near an explicit rational offset determined by two fresh injections. On the actual PS far mask this gives an explicit lower bound $12-16\log 2$ for the limiting inferior of the total deficit from maximal signed weight. The locked seed attains this absolute constant. The signed contribution on the rest of the fixed tent remains **OPEN**. [Proof spine](PROOF_SPINE.md) · [PS-01–05, PR #749](../../research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md)

A follow-up verifies four genuine selected clock pairs in the moving tube, decodes the three even-lag numerators, and bounds the cost of persistent tracking on the full signed tent. The all-shell upper bound for the selected source remains open. [Chronological carry and the moving center](../../research/2026-12-08/chronological_tent/README.md)

## Source and quantifiers

Set $b=16$, $U_0=0$, $U_n=bU_{n-1}+r(n)$ and $x_n=\{U_n\}$. Use the canonical four-pole BBP injection below. The inherited positive tail is $T_n=\sum_{j\ge1}16^{-j}r(n+j)$ and $z_n=\{U_n+T_n\}=\{16^n\pi/16\}$. Use the authenticated history $H_n=\operatorname{lcm}(3,1,3,\ldots,2n-1)$ and $v_n=\lfloor H_n x_n\rfloor/H_n=x_n-a_n$, with $0\le a_n<1/H_n$. LC-01–04 identifies this cofactor from the genuine history. TF-01–05 gives a complementary way of selecting the injection using its denominator lattice and even-step binary signatures. The ensuing bounds use the real forcing and retain the zero seed for every selected measurement. [LC-01–04, PR #747](../../research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md) · [TF-01–04, PR #748](../../research/2026-12-07/interferentia_talisman/FRESH_RIGIDITY.md) · [TF-05 controls](../../research/2026-12-07/interferentia_talisman/SHADOWS.md)

For each integer $B\ge2$ and each $1\le h<B$, consider every $B\le n<2B-h$. Write $\delta_h=h/B^3$, $t_{n,h}=(v_{n+h}-v_n)\bmod1$, and $d_{n,h}=\|t_{n,h}\|_{\mathbb T}$. This orientation matters in the moving-center estimate. PS-04 computes $t_{n,h}$ as its authentic residue $R_{n,n+h}/H_{n+h}$. Its signed summand at $q=1$ is $K_1(t)=16(1-16\|t\|_{\mathbb T})_+-1$. The far mask $S_B$ keeps ordered pairs whose prime-birth block indices differ by more than $\lfloor B^{1/5}\rfloor$. We count one orientation per lag and double to obtain ordered-pair bounds. Constants below are uniform in $h$, in $n$ and under restriction to any subset of the pairs. All asymptotics concern integer $B\to\infty$.

## 1. An isolated hit at the tip

**XXVII-SP1.** Suppose $H_B\ge1024 B^3$, as holds eventually since $\log H_B\sim2B$. If $d_{n,h}\le\delta_h/1024$, every subsequent start $n+s$ at the same lag, in the shell, with
$1\le s\le L_h=\lfloor\log_{16}(B^3/h)\rfloor$ satisfies $d_{n+s,h}>\delta_h/1024$. In particular the number of such hits at lag $h$ is at most $\lceil(B-h)/(L_h+1)\rceil$. Their total absolute signed PS contribution divided by $B^2$ is $O(1/\log B)$, including on the far mask.

**Proof.** Pair the positive pole in the original injection with each negative pole. For real $u\ge2$ this gives

$$
r(u)=\frac4{8u-7}-\frac2{8u-4}-\frac1{8u-3}-\frac1{8u-2}
=\sum_{(A,j)\in\{(6,4),(4,3),(5,2)\}}\frac{A}{(8u-7)(8u-j)}.
$$

Each denominator factor lies between $4u$ and $8u$. Differentiating each positive product gives $15/(32u^3)\le-r'(u)\le15/(4u^3)$. Integrating across $h$ at each pair of successive clocks inside the shell yields
$$
(15/256)\delta_h\ \le\ D_i:=r(n+i)-r(n+h+i)\ \le\ (15/4)\delta_h
$$
for $i\ge1$ while both clocks stay in the shell. Cofactor rounding changes a signed raw gap by less than $1/H_B$ because both remainders lie in $[0,1/H_B)$. Choose the real representative $w_0$ of $x_{n+h}-x_n$ with $|w_0|\le2\delta_h/1024$. Define an unwrapped lift $w_s=16 w_{s-1}-D_s$. It represents the signed raw difference at start $n+s$. Its first step satisfies
$$
w_1\le (32/1024-15/256)\delta_h<-2\delta_h/1024,
$$
and every further step stays below that threshold. On the other hand,
$$
|w_s|\le16^s(2/1024+1/4)\delta_h<1/2
\quad(0\le s\le L_h).
$$
Thus the circular gap has magnitude $|w_s|$, and removing the cofactor offsets cannot return the gap to the original band. Hit starts are at least $L_h+1$ ticks apart. Now $L_h\ge\lfloor 2\log_{16}B\rfloor$ for all $h<B$. Sum the counting bounds over $h$, double, and use $|K_1|\le15$. This gives the asserted estimate directly on the selected source.

## 2. Localization through two fresh injections

**XXVII-SP2.** Let $W=1+\lfloor\log_2 B\rfloor$ and define the positive rational moving center

$$
g_{n,h}=\frac{r(n+1)-r(n+h+1)}{15}.
$$

Among all ordered pairs, at most $O(B^2\log\log B/\log B)$, oriented by the earlier clock first, satisfy **both**
$$
d_{n,h}\le W\delta_h,\qquad
\|t_{n,h}-g_{n,h}\|_{\mathbb T}>\delta_h/W .
$$
Consequently the $B^{-2}$-normalized signed contributions of the wider tip and of the band of radius $\delta_h/W$ around $g_{n,h}$ differ by $O(\log\log B/\log B)$ on $S_B$. These widths differ by the factor $W^2$.

**Proof.** For a positive summand $A/(pq)$ in the pole split, where $p=8u-7$ and $q=8u-j$, its second derivative is
$128A(p^{-3}q^{-1}+p^{-2}q^{-2}+p^{-1}q^{-3})$.
Hence $0<r''(u)\le45/(2u^4)$. Put $D_j=r(n+j)-r(n+h+j)$, now also for clocks beyond the shell. A double integral of this derivative gives
$|D_j-D_1|\le(45/2)(j-1)h/B^4$. With $\theta_{n,h}=T_n-T_{n+h}$, the exact positive BBP tail therefore gives
$$
0\le g_{n,h}-\theta_{n,h}
=\sum_{j\ge1}16^{-j}(D_1-D_j)
\le \frac{\delta_h}{10B}.
$$
Here $\sum_{j\ge1}(j-1)16^{-j}=1/225$. Also $\delta_h/256\le g_{n,h}\le\delta_h/4$ by the first derivative bounds, using $n+h+1\le2B$. The narrow band is contained in the wider tip for $W\ge2$.

The completed signed gap equals $t_{n,h}-\theta_{n,h}+a_{n+h}-a_n$ on the circle. Since $H_B^{-1}+\delta_h/(10B)\le\delta_h/(2W)$ for every $h$ eventually, each exceptional pair has completed distance $\rho_n=\|z_{n+h}-z_n\|_{\mathbb T}$ in
$$
[\alpha,\beta]=[\delta_h/(2W),(W+1)\delta_h].
$$
Fix $h$. From any first visit to this annulus, for $0\le s\le P=\lfloor\log_{16}(1/(2\beta))\rfloor$ we have $\rho_{n+s}=16^s\rho_n$. This is the literal completed chronology and the upper bound prevents wrap past half a turn. Within those $P+1$ clocks the number of visits is at most $Q+1$, where $Q=\lfloor\log_{16}(\beta/\alpha)\rfloor$. Partition the $B-h$ starts into intervals of $P+1$ consecutive clocks and use the first visit in each interval. This proves the explicit upper bound $(Q+1)\lceil(B-h)/(P+1)\rceil$. Uniformly, $Q=O(\log W)$ and $P\gg\log B$ because $h<B$. Sum, double and apply $|K_1|\le15$. The same termwise argument allows the far mask throughout.

## 3. A sharp absolute saving for the full signed far sum

**XXVII-SP3.** For the PS-04 far mask, put $L_B(1)=B^{-2}\sum_{S_B}K_1(t)$. With the natural logarithm,
$$
\liminf_{B\to\infty}\bigl(15|S_B|-B^2 L_B(1)\bigr)\ \ge\ 12-16\log 2>0 .
$$
This saves a constant in the unnormalized sum. The comparison seed below attains the constant with the same forcing, so any improvement in its order that excludes this control must use additional information.

**Proof.** The exact defect of a pair from its maximum signed weight is $15-K_1(t)=\min(16,256d)$. Outside the wider tip we have $d>W\delta_h\ge g_{n,h}$. Inside the narrow band we have $d\ge g_{n,h}-\delta_h/W$ by the reverse triangle inequality. SP2 leaves only $o(B^2)$ exceptions. Since $0<g_{n,h}\le 1/(4B^2)$, their lost comparison weight is $o(1)$ in the unnormalized sum. Also $\sum\delta_h/W=O(1/W)$, and omitting the $o(B^2)$ near pairs costs $o(1)$ in the sum of $g_{n,h}$. Here we use the PS-03 prime-gap bound for the prescribed mask. Thus
$$
15|S_B|-B^2 L_B(1)\ \ge\ 256\cdot 2\!\sum_{B\le n<l<2B} g_{n,l-n}-o(1).
$$
The pole split gives $r(n+1)=15/(64n^2)+O(n^{-3})$. The cumulative error from replacing the two injections in each $g$ by their leading terms is $O(B^{-1})$. The doubled sum converges to
$$
\frac1{32}\int_1^2\int_u^2 (u^{-2}-v^{-2})\,dv\,du
=\frac1{32}\int_1^2 (3-2u)u^{-2}\,du
=\frac{3/2-2\log 2}{32}.
$$
The first integral is strictly positive. Multiplication by 256 gives the stated constant. This yields only a $B^{-2}$-scale improvement in the normalized far energy.

## 4. What remains to prove

SP1 removes a shrinking part of the positive tent from the normalized far sum. SP2 also permits replacing its wider tip by a tube whose center and radius are known before measuring either cofactor. The rational center records the drift which the forward expansion can track. To conclude base-16 normality one still needs the signed comparison
$$
\sum_{(n,l)\in S_B}(1-16d_{n,l})_+\ \le\ |S_B|/16+o(B^2)
$$
on every late shell, including the tube left by SP2 and the shoulder out to $1/16$. The first derivative only controls the tip scale $h/B^3$. Neither it nor the second-derivative calculation pays that fixed-width comparison. [PS-03/04](../../research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md)

**Hostile seed and falsification opportunity.** Retain the four-pole forcing and put $U_0=-\pi/16$ in a comparison trajectory, projecting its raw phases on the same declared grids. Its completed gap is identically zero, so its signed cofactor gap differs from $g_{n,h}$ by at most $H_B^{-1}+\delta_h/(10B)$. Thus *all* its pairs lie in the narrow band eventually. On this seed $|d_{n,h}-g_{n,h}|\le H_B^{-1}+\delta_h/(10B)$, whose sum is $o(1)$. All distances lie below $1/16$ eventually. Hence its unnormalized deficit tends to exactly $12-16\log 2$, and its normalized far energy tends to 15. This control breaks the zero-seed passport. It shows exactly where an attempt to deduce TARGET PS from drift, curvature and a known forcing alone fails. An attempt using the selected seed must give an independent bound on the surviving tube or exploit cancellation against the rest of the signed kernel. Any two near-zero hits within the spacing of SP1, with the stated grid threshold and clock endpoints, would falsify SP1.

## Exact finite calibration

Run `python research/main_xxvii/selected_pair_probe.py` from the root. It uses exact fractions for the four signed poles, the zero-seed recurrence and the cofactor projection. Integer comparisons on a common denominator test all distinct pairs, including wrapped gaps. The three shell starts were fixed before execution. Counts below concern the PS far mask, with each unordered pair counted once. [Executable](../../research/main_xxvii/selected_pair_probe.py)

| $B$ | Far pairs | SP1 hits | Wider tip outside narrow band | Narrow-band hits |
|---:|---:|---:|---:|---:|
| 83 | 2,872 | 0 | 3 | 0 |
| 137 | 8,297 | 0 | 1 | 0 |
| 211 | 20,495 | 0 | 5 | 0 |

The exact floors of the ordered full far deficits in SP3 were 86,261, 249,158 and 615,247. Using the grouped sum of the two injections with the curvature and grid errors gave rational enclosures $[789790,890131]/10^6$, $[838937,900524]/10^6$ and $[865691,905920]/10^6$ for the corresponding locked deficits.

The probe also changes a rational seed twice on each shell to engineer one exact raw coincidence and one gap in the outer part of the wider tip. The cofactor coincidence cleared the finite threshold and its next 3, 3 and 4 starts respectively were excluded. Twelve rational tail terms with an analytic remainder certified a point on the locked curve for each shell. These controls exercise inclusion, exclusion and the sign of the moving center even though the three actual shells had no SP1 hits. A second implementation or a longer run can challenge the finite counts. The all-shell conclusions above use the derivative and packing proofs.
