# How many radix rungs can replay one BBP defect?

The raw BBP carry has a deterministic tail that sets the length of a run of coherent frequencies. For the four-lane pi formula and the growing clock in [PR 738](https://github.com/femboy2112/SUCC/pull/738), the length is logarithmic in the shell size. Finite corrections to the tail move the transition by a calculable number of rungs. Exact correction makes the carrier repeat on every aligned sample. These conclusions hold for every initial seed, which supplies a control for their use in a normality argument.

## The shell and its boundary term

Write $b=16$, $d=16$, $\beta=b^4$, $e(t)=\exp(2\pi i t)$ and
$$
g(n)=\frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2},
\qquad U_n=bU_{n-1}+g(n),\quad U_0=s.
$$
The authentic seed is $s=0$. Set $D_n=U_{n+d}-U_n$, $I_B=\{n\in[B,2B):4\mid n\}$, and use the normalized counting mean on $I_B$. The shell weight from PR 738 is $w_n=1-\cos(2\pi B^2D_n^Z/d)$, with $D_n^Z$ that paper's zero-seeded return for the zero-period polynomial $Z$. The proof uses only $|w_n|\le2$ and the in-shell translation estimate $|w_{n+4r}-w_n|\ll r/B$. Its locked-seed lower bound also uses the paper's uniform $w_n\ge w_*>0$. Put $Q=\beta^{\lfloor\log_\beta B^2\rfloor}$, so $B^2/\beta<Q\le B^2$. Fix an integer $h\ne0$ throughout.

Expanding the four simple fractions under an integral gives
$$
D_n=b^n(b^d-1)(s+\pi/16)+A(n),\qquad
A(x)=T(x)-T(x+d),\quad
T(x)=\int_0^1 t^{8x}\frac{4-2t^3-t^4-t^5}{16-t^8}\,dt.
$$
Indeed $T(n)=\sum_{j\ge1}b^{-j}g(n+j)$ and $T(0)=\pi/16$ by the BBP formula.

## A positive representation and the correction coefficients

Factor $4-2t^3-t^4-t^5=(1-t)(t^2+2)(t^2+2t+2)$. Let $\rho$ place mass equal to the coefficient of $t^j$ in $(t^2+2)(t^2+2t+2)/(16-t^8)$ at each integer $j\ge0$. These masses sum to one. Let $\nu$ be the convolution of $\rho$, a unit mass at 1, and **unnormalized** Lebesgue measure on each of $[0,1]$ and $[0,8d]$. Substitution $t=\exp(-v)$ yields
$$
A(x)=\int_0^\infty e^{-8xv}v^2\!\int e^{-uv}\,d\nu(u)\,dv
    =2\int (8x+u)^{-3}\,d\nu(u).
$$
In particular the positivity of the tail and the sign of every derivative have a common arithmetic source. For an integer $p\ge0$, remove the first $p$ terms of this boundary expansion:
$$
P_p(x)=\sum_{j=0}^{p-1}c_jx^{-3-j},\quad E_p=A-P_p,\quad
c_j=\frac{(-1)^j(j+2)!}{j!\,8^{j+3}}\int u^j\,d\nu(u).
$$
For reference $c_0=d/32$, $c_1=-3d(8d+7)/512$, and $c_2=d(64d^2+84d+55)/1024$. Each $c_j$ is rational, since $\rho$ is an explicit geometric mixture of integer masses and the other moment integrals are rational.

For each fixed $k,p\ge0$, $(-1)^{k+p}E_p^{(k)}(x)$ is positive, decreasing, and comparable to $x^{-3-p-k}$ for $x\ge1$. To see this, subtract the degree $p-1$ Taylor polynomial of $e^{-uv}$ before taking the Laplace transform. The signed remainder has constant sign $(-1)^p$ and absolute value at most $(uv)^p/p!$, with the convention of using $e^{-uv}$ for $p=0$. After averaging over $\nu$, its ratio to $v^p$ tends to the strictly positive moment $\int u^p d\nu/p!$ as $v\downarrow0$. Differentiation inserts $(-8v)^k$. Upper and lower bounds follow by integrating, using a fixed small neighborhood of $v=0$ for the lower bound.

## The raw and partially corrected energy

Define
$$
C_B^{[p]}(k)=\mathop{\rm mean}_{n\in I_B}w_n e\big(kQ[D_n-P_p(n)]\big),
\quad L=\left\lceil\log_\beta\frac{B^{3+p}}{|h|Q}\right\rceil.
$$
The raw commutator is $p=0$. We have $L=(p+1)\log_\beta B+O_{h,p}(1)$. For any fixed $a>0$, set $R_a=L+\lfloor a\log_\beta B\rfloor$. Uniformly for integers $1\le R\le R_a$ as $B\to\infty$,
$$
\boxed{\displaystyle\sum_{0\le r<R}|C_B^{[p]}(h\beta^r)|^2
=\min(R,L)\,|C_B^{[p]}(h)|^2+O_{a,p,h,d}(1).}
$$
The summed error stays bounded while the number of included rungs tends to infinity. The contribution from $L\le r<R_a$ is itself $O_{a,p,h,d}(1)$. The boundary is located to within bounded energy. A gradual transition over the first few rungs around $L$ is consistent with the estimate.

**Proof.** Write $W_r=|h|Q\beta^r/B^{3+p}$. On reindexing $n$ to $n+4r$ and moving the endpoints back to $I_B$, each rung average differs by $O(r/B)$ from the mean of $u_n V_r(n)$, where
$$
u_n=w_n e\big(hQ b^n(b^d-1)(s+\pi/16)\big),\qquad
V_r(n)=e\big(hQ\beta^r E_p(n-4r)\big).
$$
The boundary has $O(r)$ points and the shifted weights differ by $O(r/B)$. The error in the sum of squares is $O(R_a^2/B)=o(1)$ since all means are bounded. Below $L$, $|V_r-1|\ll W_r$ and $\sum_{r<L}W_r=O(1)$ by geometric growth. Thus the first $\min(L,R)$ energies sum to $\min(L,R)|\operatorname{mean}u|^2+O(1)$. The anchor $C_B^{[p]}(h)$ differs from $\operatorname{mean}u$ by $O(W_0)$, with $LW_0=o(1)$.

For the high rungs, consider $L\le s'<r<R_a$. Their inner product is the normalized exponential sum on $4j\in I_B$ with phase
$$
f(j)=hQ\big[\beta^rE_p(4j-4r)-\beta^{s'}E_p(4j-4s')\big].
$$
At each fixed derivative order $k$, the two terms have the same derivative sign before subtraction. The smaller term has absolute size at most $\beta^{-1}$ times the larger, by the monotonicity just proved. Consequently $f^{(k)}$ has fixed sign and $|f^{(k)}|\asymp_{k,p,d}W_r B^{-k}$ throughout the shell.

If $1\le W_r\le B^{1/2}$, replacing the normalized sum by its normalized integral costs $O((1+W_r)/B)$ by intervalwise integration. The integral is $O(W_r^{-1})$ by integration by parts since $|f'|\asymp W_r/B$ and $f'$ is monotone. The inner product is therefore $O(\beta^{-(r-L)}+B^{-1/2})$.

If $W_r>B^{1/2}$, put $q=\log_B W_r$ and $k=\lfloor q\rfloor+2$. Here $q\le a+O(1/\log B)$, so only finitely many derivative orders are used for any fixed $a$. The classical van der Corput derivative estimate for $N\asymp B$ and $|f^{(k)}|\asymp \lambda\asymp B^{q-k}$ gives
$$
N^{-1}\left|\sum_j e(f(j))\right|\ll_{a,p,d}
\lambda^{1/(2^k-2)}+N^{-4/2^k}\lambda^{-1/(2^k-2)}.
$$
See [Heath-Brown, equation (1)](https://arxiv.org/abs/1601.04493). For $k=2$ one has $1<k-q\le3/2$ in this case. For $k\ge3$, $1<k-q\le2$ and $4/2^k>2/(2^k-2)$. Both terms are $O(B^{-\delta_a})$ for some $\delta_a>0$. All constants here may depend on the fixed upper bandwidth $a$.

These estimates give a bounded absolute row sum of the Gram matrix on $L\le r<R_a$. In row $s'$, the earlier low-oscillation entries total $O((s'-L)\beta^{-(s'-L)})$, and later entries sum a geometric series. The remaining $O(\log B)$ entries cost $O(\log B[B^{-1/2}+B^{-\delta_a}])$. The Gram operator norm is bounded by the maximum absolute row sum. Its analysis operator consequently gives $\sum_{L\le r<R}|\operatorname{mean}u_n V_r(n)|^2\ll\operatorname{mean}|u|^2\le4$. This proves the assertion.

## What a fixed offset at the transition actually observes

The transition admits a continuous description with the same chronological data. Write $m=3+p$ and $\eta_B=|I_B|^{-1}\sum_{n\in I_B}u_n\delta_{n/B}$. On any sequence of shells, pass to a subsequence such that $W_L\to\theta\in[1,\beta]$ and $\eta_B$ converges weakly to a complex measure $\eta$ on $[1,2]$. Since $|u_n|\le2$ and the grid tends to Lebesgue measure, $|\eta|\le2\,dx$. For each fixed **signed** integer $j$,
$$
\lim C_B^{[p]}(h\beta^{L+j})
 =\int_1^2 e\!\left(\frac{\operatorname{sgn}(h)\,\theta\beta^j c_p}{x^m}\right)\,d\eta(x).
$$
Indeed $E_p(n-4r)=c_p(n-4r)^{-m}+O_p(B^{-m-1})$ for $r=L+j$, and $4r/B\to0$. Multiplying by $hQ\beta^r$ gives uniform convergence of the aligned boundary factor to the displayed continuous character. The translation error tends to zero. Thus one subsequential measure controls every fixed offset simultaneously.

As $j\to-\infty$, the right side tends to $\eta([1,2])$, the selected anchor along the same subsequence. As $j\to+\infty$ it tends to zero by the Riemann–Lebesgue lemma after the smooth coordinate change $y=x^{-m}$. At exact intermediate offsets it is a Fourier observation of the rescaled chronological phase density. This gives a precise continuum counterpart of the same forward recurrence. The high-offset limit alone holds for every admissible density, including nonzero ones.

## Which observation discriminates?

* The block $[0,L)$ has average energy $|C_B^{[p]}(h)|^2+O(1/L)$. A proof of its decay would give the selected-frequency cancellation in PR 738. Each subcritical rung largely replays the same sample.
* The block $[L,R_a)$ has energy density tending to zero for **every** seed. As $a$ increases, the full-bank density has upper limit at most $4(p+1)/(p+1+a)$. A diagonal choice of $a=a(B)\to\infty$ sufficiently slowly gives vanishing full-bank density for every seed, even with a locked carrier. This diagonal conclusion supplies no explicit rate for growing $a$.
* In the hostile control $s=-\pi/16$, the completed carrier is identically zero. The measured anchor tends to the shell mean of $w_n$ up to $O(B^{-1-p})$ and has magnitude bounded below. Its leading bank energy is therefore of order $L$ while its entire high bank still has bounded energy. The seed is a deliberately different recurrence initialization. This exhibits the specific logical gap in using high-band dilution as a source of cancellation for pi.
* Removing one more explicit coefficient increases $L$ by $\log_\beta B+O(1)$. At full correction $D_n-A(n)$ the aligned unweighted phases coincide exactly. This distinguishes the cancellation caused by the choice of observation from a change in the underlying orbit.

There is an exact finite replay of the same boundary, using ordinary rational arithmetic. Define
$$
H(k)=\sum_{i=1}^4 b^{4-i}\big[g(k+i)-g(k+d+i)\big].
$$
The recurrence gives $\beta D_k-D_{k+4}=H(k)$. Thus, for $n\ge4r$,
$$
\beta^r D_{n-4r}-D_n=\sum_{j=0}^{r-1}\beta^j H(n-4j-4).
$$
The right side depends only on the kicks between $n-4r+1$ and $n+d$. Multiplying the aligned raw phase by the inverse character of this ledger makes every rung agree sample by sample. The entire correction can be computed without knowing the seed or the value of pi. Given these same kicks, the ledger is predictable even when a coarse observer encounters a boundary at every rung. A physical firewall, an entropy-production law, and base-16 normality would each require additional premises.

## Reproduction

Run `python3 probe_bbp_tail_clock.py` and compare standard output to `bbp_tail_clock_receipt.json`. The script computes rational recurrence states for three seeds and checks all 450 replay identities. It also tests the two declared mutations, computes the first three coefficients independently from the moments, and brackets the exact tail 18 times. On the full shell $B=65536$ it encloses the unweighted Gram entries $|\operatorname{mean} V_r\overline{V_0}|$ by reducing each rational local ledger to a character bin. Each reported integer endpoint is in units of $10^{-5}$. At rung 1 the raw interval is $[0.76563,0.77564]$ and the once-corrected interval is $[0.99500,1]$. At rung 2 the respective intervals are $[0.00295,0.01296]$ and $[0.08718,0.09719]$. The grid covers all 16,384 chronological addresses. The recurrence, tail brackets and trigonometric enclosure use rational arithmetic throughout. These Gram observations test the boundary characters and do not measure the authentic carrier's Fourier coefficient.
