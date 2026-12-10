# A fourth moment for the selected two-prime echo

**SP-1 to SP-5 · PROVED LOCAL.** This is a deterministic estimate on the primary and its pairing with the actual complement. It uses the selected charges without averaging over the numerator. The estimate applies equally to a coherent comparison seed. The last section identifies the resulting limitation.

## Object and result

Use [CM-05–07](../principia_communionis/ECHO.md) at `8ff7af64`. For $b=16$, the literal zero-seeded lift at $N=2B+1$ gives the complete 3- and 5-power factors $Q_p$ of its reduced denominator and a unit charge $c_Q$ modulo $Q=Q_3Q_5$. Set $e(x)=\exp(2\pi i x)$, $\ell=h(16^d-1)$, $h\ne0$, $d\ge1$. Put

$$
 A(t)=e(\ell c_Q[16^{-t}]_Q/Q),\quad
 q_p=Q_p/\gcd(Q_p,\ell),\qquad q=q_3q_5 .
$$

Throughout this note $q$ denotes the **reduced echo conductor**, distinct from the terminal denominator of CM-05. After CRT reduction $A$ is a product of two phases $e(c_p[16^{-t}]_{q_p}/q_p)$, with unit charges for $q_p>1$ and missing factors equal to one. The proof permits arbitrary such charges and any powers $q_p$ including 1. The DFT convention on $1\le t\le B$ is

$$
 \widehat A(k)=B^{-1}\sum_{t=1}^B A(t)e(-kt/B),\quad 0\le k<B.
$$

**SP-1.** Uniformly for every $B\ge1$, and also on replacing $A(t)$ by $A(t)e(\gamma t)$ for any real $\gamma$,

$$
 \sum_k |\widehat A(k)|^4 \ll D(B,q),\qquad
 D(B,q)=\frac1q+\frac{\sqrt q}{B^{3/2}}. \tag{1}
$$

The fourth moment is the collision probability of the normalized Fourier powers. In the CM-05 range $|h|d\le B^{1-\epsilon}$, $B^{1+\epsilon}\ll q\ll B^2$ and $D\ll B^{-1/2}$. That last estimate still holds for $\sqrt B\ll q\ll B^2$ and improves to $O(1/B)$ when $q\asymp B$. The stronger conclusion concerns **sets** of frequencies. The pointwise fourth root of (1) alone would give a weaker worst-bin estimate at $q\asymp B^2$ than CM-TILT.

## Proof of SP-1

### Complete sums and smooth windows

For one prime power $p^a$, the period for $a\ge2$ is $p^{a-1}$ and $16^{-t}$ traverses $1+p\mathbb Z$ modulo $p^a$. Indeed $v_p(16^s-1)=1+v_p(s)$ by binomial expansion first for $s$ prime to $p$, then on successive $p$th powers. The complete mean vanishes. The cyclic correlation at lag $s$ is a geometric sum over this same coset, so vanishes unless $p^{a-2}\mid s$. At most $p$ lags per period survive. Expanding the squared unnormalized Fourier sum by lags bounds it by $p\cdot p^{a-1}=p^a$. For $a=0,1$ take period one and the trivial bound. The periods at 3 and 5 are coprime, hence CRT factors the complete DFT. This rederives the part of [RV-05](https://github.com/femboy2112/SUCC/blob/5f02a4eb69fbef51e788fdaea178c21b1dc80593/research/2026-12-09/principia_relativitatis/JOINT_PRIMARY.md) needed here.

For a product $f$ of this form with conductor $u$ and at least one nonconstant port, the complete DFT has zero DC and maximum unnormalized modulus at most $\sqrt u$. Suppose $w$ is a smooth weight on $O(1)$ intervals of total length $O(M)$, $M\ge1$, with derivatives of orders $j=0,1,2$ bounded by $O(M^{-j})$. Then

$$
 \left|\sum_{t\in\mathbb Z} w(t) f(t)\right|\ll\sqrt u . \tag{2}
$$

In fact $|\sum_t w(t)e(\alpha t)|\ll M(1+M\|\alpha\|)^{-2}$ by the trivial bound and twice differencing the weight. Here $\|\alpha\|$ denotes distance to the nearest integer. For period $T$ the sum of these bounds over nonzero frequencies $m/T$, divided by $T$, is $O(1)$ by comparison to the integral of $(1+x)^{-2}$. Fourier inversion proves (2). A constant product must instead be charged $O(M)$.

### Fejér sampling of squared correlations

First weight the interval by a smooth $w$ as above, supported on $[1,B]$ at integer points, $1\le M\le B$. Set $a(t)=w(t)A(t)e(\gamma t)$, zero outside the interval, and

$$
 C(s)=B^{-1}\sum_t a(t+s)\overline{a(t)},\qquad
 p_k=\left|B^{-1}\sum_t a(t)e(-kt/(2B))\right|^2,\quad 0\le k<2B.
$$

The doubled grid keeps the sample aperiodic. For $|s|<B$, $\sum_k p_k e(ks/(2B))=2C(s)$ by orthogonality. Choose integers $L,H\ge1$ with $(H-1)L<M$. Then

$$
 \begin{aligned}
 \sum_k p_k^2
 &\le \sum_{k,l} p_kp_l\left|H^{-1}\sum_{j=0}^{H-1}e((k-l)jL/(2B))\right|^2\\
 &=4\sum_{|j|<H}\frac{H-|j|}{H^2}|C(jL)|^2. \tag{3}
 \end{aligned}
$$

Every term in the double sum is nonnegative and the diagonal gives the left side. The even bins alone give the desired ordinary $B$-grid moment. No wraparound correlation was substituted.

Take $L$ dividing $q$ and $H=\lceil M/L\rceil$. The derivative at $s=jL>0$ has conductors $u_p=q_p/\gcd(q_p,16^s-1)$, so $u=u_3u_5\le q/L$. The modulation contributes only a constant. Both ports are constant exactly when $R\mid s$, where

$$
 R=\prod_{p=3,5}p^{\max(v_p(q_p)-2,0)}\ge q/225 .
$$

Among $1\le j<H$ their number is at most $H\gcd(R,L)/R\le225HL/q$. For these lags and the diagonal, use $|C|\ll M/B$. For all others (2) with $w(t+s)\overline{w(t)}$ gives $|C|\ll\sqrt{q/L}/B$. This weight obeys the same smoothness and support bounds, uniformly in the shift. Negative lags have the same absolute values. Thus (3) gives

$$
 \sum_k p_k^2\ll (M/B)^2
 \left(\frac{L}{M}+\frac{L}{q}+\frac{q}{L M^2}\right). \tag{4}
$$

For $q\le M$ use $L=1$. For $q>M$ take the largest power of the prime of the larger port at most $\sqrt{q/M}$, allowing 1. This divides $q$, since that port is at least $\sqrt q$, and is within a factor five of the desired stride. Both cases yield

$$
 \sum_k p_k^2\ll (M/B)^2\left(q^{-1}+\sqrt q/M^{3/2}\right). \tag{5}
$$

### Exact interval, no logarithmic loss

Take a smooth $\psi$ equal to zero on $x\le1/2$ and one on $x\ge1$. Write $\chi_M(t)=\psi(t/M)\psi((B+1-t)/M)$. At integer points $\chi_1$ is exactly the interval indicator. Telescope it as the sum of $\chi_M-\chi_{2M}$ over powers of two $1\le M\le B$. The next scale is at least $B+1$ and gives zero. Each difference has the required derivative bounds and is supported in two edge intervals of total length at most $4M$. Taking fourth roots in (5), then summing by the triangle inequality in $\ell^4$, costs at most a constant times

$$
 B^{-1/2}\sum_{M\text{ dyadic}\le B}
 (M^{1/2}q^{-1/4}+M^{1/8}q^{1/8})
 \ll q^{-1/4}+B^{-3/8}q^{1/8}.
$$

Taking fourth powers proves (1).

## SP-2. What the actual complementary spectrum must supply

Write $F(t)=e(\ell [w]_{16^t}/16^t)$ with the actual complementary word $w$ of CM-05. The oriented pairing is $B^{-1}\sum_t A(t)F(t)=\sum_k\widehat A(k)\widehat F(-k)$. For **any** data-dependent set $S$ of $K$ ordinary bins,

$$
 \left|\sum_{k\in S}\widehat A(k)\widehat F(-k)\right|
 \le\left(\sum_{k\in S}|\widehat A(k)|^2\right)^{1/2}
 \ll (K D(B,q))^{1/4}. \tag{6}
$$

This follows by Parseval and two Cauchy–Schwarz inequalities. The same proof works on any real translate of the frequency grid with opposite translates on the two sides. Thus a $K$-bin approximation to $F$ with empirical RMS error $\delta$ bounds the pairing by $\delta+O((KD)^{1/4})$, by taking the best orthogonal projection on those bins.

In particular the CM-06 witnesses of persistent $|W_B(h)|\ge\eta$ for fixed $h$ require $K\gg_\eta\sqrt B$ for error at most $\eta^2/16$ on each of the indicated positive-density lags. Indeed their raw pairings have modulus at least $\eta^2/8$ eventually. This raises CM-07's $B^{1/3}/\log^2 B$ threshold and holds even if every lag chooses its own frequency set. With $H=B^\kappa$ as there, removing arbitrary $o(\sqrt B)$ bins per lag and harmonic leaves the same asymptotic signed Green test. Use (6) on $d\le B^{\kappa'}$, $|h|\le B^\nu$, with $\kappa<\kappa'<1$, $0<\nu<1-\kappa'$, and the summable tails and predictable error of CM-06.

More specifically, for any $a>0$, bins with $|\widehat A(k)|<a/\sqrt B$ contribute at most $a$ in absolute pairing. Bins with $|\widehat A(k)|>T B^{-1/4}$ in the same conductor range contribute $O(1/T)$, since their squared mass is at most $B^{1/2}T^{-2}\sum_k|\widehat A(k)|^4$. Both estimates also hold for the **sum of absolute products** there. Any constant signed witness therefore needs a constant signed contribution in the intermediate amplitude range for sufficiently small fixed $a$ and large fixed $T$.

## SP-3. Continuous frequencies

Let $d\sigma_A(\theta)=B|B^{-1}\sum_t A(t)e(-t\theta)|^2 d\theta$. Integrate (1) over grid translations in $[0,1/B)$ to get $\int (d\sigma_A/d\theta)^2d\theta\ll B D(B,q)$. For any measurable set $E$, possibly scattered or selected using both spectra,

$$
 \sigma_A(E)\ll (|E| B D(B,q))^{1/2}.
$$

The signed continuous pairing restricted to $E$ is bounded by $\sqrt{\sigma_A(E)}$ by Cauchy–Schwarz and the unit mass of the reflected $F$ spectrum. In the same aperture this discards every set of total length $o(B^{-1/2})$ without a bound on its number of components. This concerns the spectrum of the primary echo, distinct from the temporal spectrum of the completed field in CM-04.

## SP-4. A linear number of bins in each one-prime representation

There is a stronger obstruction if the receiver demodulates **one** prime at a time. Write the actual CRT factorization $A=A_3 A_5$, and let

$$
 F_{(3)}=A_5 F,\qquad F_{(5)}=A_3 F .
$$

Then $A_pF_{(p)}=AF$ exactly. This changes which signal is expanded in the temporal Fourier basis, while preserving every signed time-domain product. These rephased signals differ from the raw two-prime complement of SP-2.

For every fixed $h\ne0$ and every CM-06 persistent-bias subsequence with $|W_B(h)|\ge\eta>0$, there are $\gg_\eta H$ lags $d\le C_\eta H$ for which **both** $F_{(3)}$ and $F_{(5)}$ require $\gg_{\eta,h} B$ temporal bins for RMS error $\le\eta^2/16$. To see this, discard lags divisible by $3^r$ or $5^r$. Their count is at most $C_\eta H(3^{-r}+5^{-r})$, less than half the CM-06 witness lower bound for sufficiently large fixed $r=r(\eta)$. On the rest $q_p\asymp_{\eta,h} B$ for both primes by the valuation identity and the original full depths $Q_p\asymp B$. Apply (6) to $A_p$ alone with its other port absent. This gives the stated bound as the same raw pairing has modulus at least $\eta^2/8$.

The one-prime version also gives an **averaged deletion theorem**. Use either off-diagonal weight $\omega_d$ of CM-06 and its Green harmonic weights $w_h$. For every $(d,h)$ choose $p\in\{3,5\}$ and a set of $K_{d,h}$ bins in that one-prime representation, all choices allowed to depend on the data. If $V_{d,h}$ is the sum of the absolute products $|\widehat A_p(k)\widehat F_{(p)}(-k)|$ in those bins, then

$$
 \sum_{d\ge1,h\ne0}\omega_d w_h V_{d,h}
 \ll \left(\sum_{d\ge1,h\ne0}\omega_d w_h K_{d,h}/B\right)^{1/4}. \tag{7}
$$

Indeed $B D(B,q_p)\ll 1+|h|p^{v_p(d)}$ even with saturated conductor reduction. For either monotone lag weight the total mass of multiples of $p^j$ is at most $p^{-j}$, by grouping consecutive blocks of length $p^j$ and bounding their last terms by block averages. Thus $\sum_d\omega_d p^{v_p(d)/2}\ll 1$, and $\sum_{h\ne0} w_h |h|^{1/2}<\infty$. Consequently $\sum_{d,h}\omega_d w_h (B D(B,q_p))^{1/2}\ll 1$ even for adaptive $p$, by majorizing with the sum over the two choices. Apply (6) in absolute-product form and Cauchy–Schwarz to $(K_{d,h}/B)^{1/4}(B D(B,q_p))^{1/4}$, then Cauchy–Schwarz once more to the first factor using bounded total weight. This proves (7).

In particular one can delete a vanishing **average fraction** of bins, even deleting whole exceptional lags, before testing decay of the signed weighted raw echo. The CM-06 transport and predictable-sector errors still apply to the original total. The replacement of that total by the trimmed sum costs (7). The two rephasings are alternative tests with a shared product, so their verdicts cannot be counted as independent evidence.

## SP-5. A bounded signed test with a relative-density cutoff

Fix the geometric or rectangular schedule $H=\lfloor B^\kappa\rfloor$, $0<\kappa<1$, and let $S_B$ be its CM-06 causal energy. For each $(d,h)$ choose the prime as in SP-4. Give triples $(d,h,k)$ weight $\omega_d w_h/B$, with $k$ uniform on the ordinary grid. Write

$$
 U=\sqrt B\,\widehat A_p(k),\qquad V=\sqrt B\,\widehat F_{(p)}(-k).
$$

Both have second moment one over $k$ at each fixed $(d,h)$. For integer $R\ge2$, form $T_B(R)$ by summing $\operatorname{Re}(UV)$ with those weights, retaining only

* $1\le |h|\le R$, $1\le d\le R H$, and $3^R\nmid d$, $5^R\nmid d$,
* $1/R\le |U|,|V|\le R$,
* bins outside any additional data-dependent deletion of at most $B/R$ bins per $(d,h)$.

With the deletion rule fixed arbitrarily for each $B,R$, one has

$$
 |S_B-T_B(R)|\ll o_{B\to\infty}(1)+
 R^{-1/4}+R^{-1/2}+R^{-1}+3^{-R}+5^{-R}+e^{-R}. \tag{8}
$$

First, CM-06 makes the full weighted real raw pairing differ from $S_B$ by $o(1)$, including its vanishing diagonal, via the transport estimate and lag and harmonic tails. For each $(d,h)$ the mean absolute product over $k$ is at most one. Thus the harmonic cutoff costs $O(1/R)$ and the lag cutoff $O(e^{-R})$ for the geometric law or zero for the rectangle. The exceptional valuations cost at most a constant times $3^{-R}+5^{-R}$ as above. On either small-amplitude set the mean absolute product is at most $1/R$ by the other factor's unit RMS. The union of the two large-amplitude sets has relative size at most $2/R^2$ by Parseval, so (7) charges $O(R^{-1/2})$. The extra deletion costs $O(R^{-1/4})$ by (7). This proves (8) for all sufficiently large $B$.

Consequently, on all integer shells or all dyadic shells, CM-BAND yields

$$
 \pi\text{ normal in base }16
 \quad\Longleftrightarrow\quad
 \lim_{R\to\infty}\limsup_{B\to\infty}|T_B(R)|=0 .
$$

Indeed (8) bounds the discrepancy between the inner limsup and $\limsup_B S_B$ by a function tending to zero. No fixed deletion fraction or fixed amplitude cutoff is asserted harmless. If $\limsup_B S_B>0$, a sufficiently large **fixed** $R$ gives a positive lower bound on $T_B(R)$ along a subsequence. Since the integrand there is bounded by $R^2$ and total weight is at most $1/6$, a positive weighted fraction of triples must then have $\operatorname{Re}(UV)$ bounded below by a positive constant. The converse requires the signed sum, since positive and negative contributions can cancel. This is a bounded-observable reformulation. The new arithmetic input is the uniform integrability estimate (7), and proving the required signed cancellation is still open.

## Crucible and remaining estimate

If $q=1$, the unmodulated primary is constant and its fourth moment is one. Dropping constant derivatives without a resonance count would fail. In the other direction any $B$-bin unit-power spectrum has fourth moment at least $1/B$, so the order at $q\asymp B$ cannot improve uniformly. No sharpness is asserted at $q\asymp B^2$.

The moving dyadic lock of CM-07 takes $w=[c_Q Q^{-1}]_{16^B}$. Then $A(t)F(t)=e(\ell c_Q/(Q16^t))$, with $0\le c_Q<Q$. The mean differs from one by $O((d+|h|)/B)$ by dropping $t\le d$ and summing a geometric progression. This passes (1) while retaining coherence across many bins. Thus exclusion of sparse spectral sets **cannot by itself** prove decay. A next probe is to keep the literal and locked words paired against exactly the same primary and measure the signed intermediate-bin contribution of SP-2 after the strongest complementary bins are removed. Even successful finite discrimination would leave the uniform asymptotic cancellation of that contribution open.
