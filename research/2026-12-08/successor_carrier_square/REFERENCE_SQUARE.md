# A convergent reference from two unit counting clocks

There is a form on a literal rectangular counting carrier that converges with an explicit error for the actual input. Write $I_B=[B,2B)\cap\mathbb N$ and $I_K=[K,2K)\cap\mathbb N$. Each chronological clock $n$ carries weight $1/B$, each spectral clock $k$ carries weight $1/K$. At $(n,k)$ observe $p_n+kZ_n\pmod1$, where $Z_n$ is the positive original Oily mixed-lag mass with a fixed list of $m$ lags, rank $r=m+2$, and coefficient $C=(r-1)!\prod a_i/64$. The selected tape has $p_n=\{U_n\}$ from the original zero seed. The following estimates hold for **every** array of old angles $p_n$, including arrays chosen separately on each shell.

Let $m_0$ denote circle Haar measure, $\mu_B$ the unshifted empirical law, $\nu_k$ the law on row $k$, and $\mathbb E_K$ ordinary normalized counting over $I_K$. The Bernoulli energy is $J(\sigma)=\sum_{h\ne0}|\widehat\sigma(h)|^2/(2\pi^2 h^2)$ on zero-mass real signed measures. The observable here averages **row energies**, so it controls typical individual rows as well as the mixed marginal.

**Reference theorem.** For every integer $K\ge1$ and all sufficiently large $B$, uniformly in the input array,

$$
 \begin{aligned}
 \mathbb E_K J(\nu_k-m_0)&=\frac{1}{6B}+O_{\mathbf a}\left(\frac{B^r\log(2B)}K+B^{-r}\right),\\
 \mathbb E_K J(\mu_B-\nu_k)&=J(\mu_B-m_0)+\frac{1}{6B}
        +O_{\mathbf a}\left(\frac{B^r\log(2B)}K+B^{-r}\right).
 \end{aligned}
$$

Take $K=B^{r+2}$. The first quantity is $1/(6B)+o(1/B)$, even for a locked input. The coefficient $1/6$ is the Green energy of one point. Exactly $B$ of the $B^2$ ordered time pairs lie on the diagonal. The second quantity retains the entire old angular discrepancy, with the same diagonal correction. This gives a source-native comparison against Haar whose normalization is fixed by the lengths of two successor paths.

**Proof.** Put $c_0=C/2^{r+1}$ and $c_1=rC/2^{r+2}$. The [fixed-rank mass bound and the appended-unit identity](https://github.com/femboy2112/SUCC/blob/d32a9c22f8e81d7ada284b404fa03ee9060b0cf0/research/2026-12-08/principia_operatoris_iii/RANK_AND_ACTION.md) give, for sufficiently large $B$ and $n,l\in I_B$,

$$
 c_0 B^{-r}\le Z_n\le C B^{-r},\qquad
 |Z_n-Z_l|\ge c_1 B^{-r-1}|n-l|.
$$

For the second bound, sum $Z_i-Z_{i+1}$ between the two clocks; each is a positive mass of rank $r+1$ with leading coefficient $rC$. Let $H=\lfloor B^r/(2C)\rfloor$. At $1\le h\le H$, neither $hZ_n$ nor $h|Z_n-Z_l|$ exceeds a half turn. The geometric sum gives $|\mathbb E_K e(kx)|\le\min(1,1/(2K\|x\|_{\mathbb T}))$, where $e(x)=\exp(2\pi i x)$. Use positive Fourier convention temporarily.

Write $V_k(h)=B^{-1}\sum_n e(h p_n)e(hkZ_n)$. In $\mathbb E_K|V_k(h)|^2$ the diagonal is $1/B$. The two orders at distance $j$ contribute at most $(B-j)B^{r+1}/(K h c_1 jB^2)$ in absolute value. Thus

$$
 \left|\mathbb E_K|V_k(h)|^2-1/B\right|
 \le \frac{B^r(1+\log B)}{K h c_1},\qquad
 |\mathbb E_K V_k(h)|\le \frac{B^r}{2K h c_0}.
$$

The second bound uses the distance of the true $Z_n$ from zero. Spacing between different $Z_n$ alone would allow a resonant offset in this cross term. These inequalities are uniform over the phases of the old tape. Summing the first against $1/(\pi^2 h^2)$ gives the first conclusion since $\sum_{h\ge1}1/(\pi^2h^2)=1/6$. Beyond $H$ the error against $1/B$ is at most $1/(\pi^2H)$. Expanding $|\widehat\mu_B(h)-V_k(h)|^2$ and using $|\widehat\mu_B(h)|\le1$ gives the second conclusion. The additional cross term costs at most $B^r\zeta(3)/(Kc_0\pi^2)$ on the low modes and $2/(\pi^2H)$ on the rest. This derives the two errors for all $K$, including the range where they give only a coarse estimate.

**Interpretation and countercontrol.** On phase coordinates $s=k Z_n$ the horizontal increment is $k(Z_{n+1}-Z_n)$ and the vertical increment is $Z_n$. Incrementing both indices gives $(k+1)Z_{n+1}$ around either path, with mixed increment $Z_{n+1}-Z_n$. The row energy uses two independently counted positions $n,l$ from the same row and preserves their common frequency $k$. A single specially chosen frequency can alias the full shell, as in [the phase-square theorem](POLYNOMIAL_PHASE.md). The rectangular averaging statement still applies. Keeping the old tape fixed across rows is essential: if it were allowed to depend on the frequency as $p_{n,k}=-k Z_n$, every shifted row would be the same point mass. On the locked tape $p_n=0$ one has $J(\mu_B-m_0)=1/6$ exactly, so the averaged signed readout tends to $1/6$. On the authentic changed BBP seed $-\pi/16$ the raw phases are $-T_n\pmod1$ with $T_n=O(B^{-2})$, and the same limit follows. On the genuine zero seed, vanishing of the averaged signed readout on all dyadic shells is equivalent to normality; the dyadic-to-prefix step uses the radix-invariance argument in the phase-square theorem. The source supplies the convergent reference unconditionally. The estimate $J(\mu_B-m_0)\to0$ still requires a property of the selected old phase.

**Finite calibration.** The [executable check](ref_square_probe.py) evaluates the row average over the entire integer-frequency range, including its $k=K$ boundary, by summing the periodic Bernoulli quadratic between integer crossings. Initial phases and native shifts are enclosed on a rational grid from the original four-pole source. Every integer in the reported sums counts with unit weight. The [receipt](ref_square_receipt.json) records exact numerators, a common denominator, and certified transport radii separately from display decimals.
