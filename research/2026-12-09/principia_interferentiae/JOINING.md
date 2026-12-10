# A joining test with the chosen observer left out

**Question.** Can a common record explain the complementary side of a persistent signed echo, even when the record is selected using the entire authenticated tape? How much primary/complement dependence would survive after revealing the records of other observers?

**Provenance.** Local deductions from [CM-05 to CM-07](../principia_communionis/ECHO.md) at `8ff7af641e65c45b4503fa99e7cefb8444503dc2`. Compare [CM-10](../principia_communionis/INFORMATION.md) for disjoint words inside one short span and [NU-11](../principia_nucleationis/SELECTION.md) for the reverse digit exponential bound. The new features are arbitrary shared records, separated sites spread over a polynomial horizon, conditioning on the other sites and a sharper entropy cost for the actual signed correlation. All logs are natural. All probabilities on the physical tape sample a clock uniformly from a fixed finite shell. Random selection of sites below is a counting convention.

## J1. The primary stays uniform at most sites after an arbitrary common disclosure (PROVED LOCAL)

Keep the actual CRT split $P(t),F(t),Z(t)$, $1\le t\le B$, $Z=P+F$ on the circle, $b=16$. Fix a nonzero integer $h$. Choose $H=\lfloor B^\kappa\rfloor$, $0<\kappa<1$. For $1\le d\le H$ use either the shifted column ($a=0$) or the echo ($a=1$)

$$
 x_d=\{h(b^d-a)P(t)\},\quad y_d=\{h(b^d-a)F(t)\},\quad
 c_d=|\mathbb E_t e(x_d+y_d)|,\qquad e(z)=\exp(2\pi i z).
$$

These are exact rational columns even at the first $d$ entries. CM-05 pays for their boundary when compared with the completed echo. With $a=0$ the first $d$ entries also cost at most $2d/B$ and the rest transport by $Z(t-d)$ with a summable phase error, so $c_d=|W_B(h)|+O((d+|h|)/B)$ uniformly.

Let $T=T(t)$ be **any one** record with at most $K$ values, common to the candidate sites. It may be computed from the entire selected source, including phases. The decoder can use the chosen $d$. Write $M=b^L$, $U_d=\lfloor M x_d\rfloor$, $V_d=\lfloor M y_d\rfloor$. Suppose

$$
 K\le B^\tau,\quad M\le B^\lambda,\quad \tau,\lambda\ge0,
$$

and assume **either** of the following apertures

$$
 \text{(i)}\quad \tau+\lambda<\kappa,\quad \tau+2\lambda<1/3,
 \qquad\text{or}\qquad
 \text{(ii)}\quad 2\tau+3\lambda<\kappa.
$$

Then for some $\xi>0$ depending only on the exponent slack, uniformly in the record,

$$
 \frac1H\sum_{d=1}^H
 \operatorname{TV}\big(\mathcal L(U_d,T),\operatorname{Unif}_M\otimes\mathcal L(T)\big)
 =O(B^{-\xi}).
$$

The actual law $\mathcal L(T)$ is retained. The reference uniform digit word is used only in the comparison.

**Proof.** First take (i). Choose $\lambda<r<\min(\kappa-\tau,1/6-\tau/2)$, $R=\lfloor B^r\rfloor$. Partition the sites into consecutive groups of length comparable to $D=\min(H,\lfloor B^{1/3}\rfloor)$, attaching any short remainder to its predecessor. For each $0<|k|<R$, set $f_{d,k}=e(kx_d)$. To estimate projections extend these columns to all integers by the modular formula for $P$, weighted by a fixed smooth cutoff $\psi(t/B)$ supported on $[-1,2]$ in scaled coordinates and equal to one on $[0,1]$. Extend the common predictor space by zero and use $B^{-1}$ times counting measure throughout. All projections onto this space retain their original norms. Within a group the extended off-diagonal inner product for $d>d'$ is

$$
 B^{-1}\sum_{t\in\mathbb Z}|\psi(t/B)|^2 e\big(k h(b^{d-d'}-1)P(t-d')\big).
$$

The constant shift $a$ has canceled. Here $|kh|(d-d')\le 2|h| R D\le B^{1-\epsilon}$ eventually for fixed $\epsilon>0$. We claim a bound $\delta=C B^{-1/6}$ for this smooth version of CM-TILT at zero tilt. The reduced conductor product $q=q_3q_5$ lies between $c B^2/(|kh|(d-d'))$ and $CB^2$ by CM-05. If $q\le B^{5/3}$, [SP-1, equation (2)](SPECTRUM.md) gives $O(\sqrt q/B)$ as at least one port is nonconstant. Otherwise both $q_p\gg B^{2/3}$. Use $J=\lfloor B^{1/3}\rfloor$ shifts of stride $A=3^{\lfloor (2/3)\log_3 B\rfloor}$. For the unnormalized weighted summand $u(t)$, its sum equals the sum of $J^{-1}\sum_{j=0}^{J-1}u(t+jA)$ over $O(B)$ points. In the squared norm of the latter average, diagonal terms contribute $O(B/J)$. For a gap $1\le j<J$ the derivative has $q'_3\ll B^{1/3}$, $B^{1/3}\ll q'_5\ll B$ since $q'_5\ge q_5/(5j)$, and a smooth product weight with derivatives of orders $l\le2$ bounded by $O(B^{-l})$. SP-1 (2) gives $O(B^{2/3})$ per unnormalized correlation. Thus Cauchy-Schwarz bounds the squared original sum by $O(B(B/J+B^{2/3}))$, proving the claim.

On a group of $m$ sites the extended Gram matrix differs from $a_0 I$ by Frobenius norm at most $m\delta$, where $a_0=B^{-1}\sum_t|\psi(t/B)|^2=O(1)$. For any common subspace of dimension at most $K$ the sum of squared projection norms is at most $a_0 K+\sqrt{K}m\delta$. Indeed the column operator times its adjoint has the same nonzero eigenvalues as the Gram matrix. Its trace against a rank-$K$ projector is bounded by the sum of its largest $K$ eigenvalues, since the diagonal weights of that projector in an eigenbasis lie in $[0,1]$ and sum to $K$. For $K\le m$ bound the sum of the top $K$ deviations from $a_0$ using Cauchy-Schwarz and the Frobenius bound. For $K>m$ use the total trace $ma_0$. In particular, projection onto functions of $T$ yields

$$
 H^{-1}\sum_d \|\mathbb E[f_{d,k}\mid T]\|_2^2
 \le C'(K/D+\sqrt{K}\,\delta)=\Gamma_K.
$$

This proof permits choosing the common subspace after seeing the data. Choosing a different subspace at each site is a different operation.

Under (ii) choose $r>\lambda$ with $2\tau+3r<\kappa$ and $R=\lfloor B^r\rfloor$. Choose $w$ with $\tau+2r<w<\kappa-\tau-r$. Use groups of sites with a common residue modulo $S=3^{\lfloor w\log_3 B\rfloor}$. Each group has size comparable to $H/S$. For $d>d'$ in a group the same off-diagonal sum has reduced conductor product

$$
 \frac{cB^2}{|kh|H}\le q_3 q_5
 =\frac{Q_3 Q_5}{\gcd(Q_3 Q_5,kh(b^{d-d'}-1))}
 \le \frac{CB^2}{S}.
$$

The lower bound uses $v_p(b^{d-d'}-1)=1+v_p(d-d')$ at $p=3,5$. The upper bound uses $S\mid d-d'$ and $S\mid Q_3$ eventually since $Q_3\asymp B$. The lower bound diverges as $r+\kappa<2$, so at least one reduced port is nonconstant. The smooth zero-mean completion SP-1 (2), based on [RV-05](../principia_relativitatis/JOINT_PRIMARY.md), gives off-diagonal magnitude $O(S^{-1/2})$ after division by $B$. The same Gram argument now gives

$$
 \Gamma_K=C''\left(KS/H+\sqrt{K/S}\right).
$$

In either case $R\Gamma_K$ is polynomially small. For clarity, smooth each $x_d$ by adding independent noise on the circle with Fejér density $R^{-1}|\sum_{j=0}^{R-1} e(jz)|^2$. Its frequencies vanish for $|k|\ge R$ and all coefficients have modulus at most one. Parseval, Cauchy-Schwarz and the last estimate give mean conditional TV of the smoothed variable from circle Haar at most $\tfrac12\sqrt{2R\Gamma_K}$, averaging over $d,T$. Removing the smoothing changes a bin only if the noise exceeds distance $q$ from zero or the smoothed point is within $q$ of a boundary. The first probability is $O(1/(Rq))$ by the bound $1/(4R\|z\|^2)$ on the density, with $\|z\|$ distance to an integer. The second is at most $2Mq$ plus the conditional TV just bounded. Take $q=(MR)^{-1/2}$. The desired mean TV is $O(\sqrt{R\Gamma_K}+\sqrt{M/R})$, a power saving under the stated slack. This argument includes points exactly on boundaries. $\square$

## J2. A signed correlation costs at least its squared magnitude in nats per digit (PROVED LOCAL)

Write $\epsilon_d$ for the unsmoothed TV in J1 and $h_2$ for binary entropy in nats. For $1\le L\le B$ the finite bound is

$$
 \frac{I(U_d;V_d\mid T)}{L}\ \ge \left(c_d-\frac{L-1}{B}-\frac{4\pi}{(b-1)L}\right)_+^2
 -\epsilon_d\log b-\frac{h_2(\epsilon_d)}{L}.
$$

**Proof.** Compare the joint empirical law $p$ of $(U_d,V_d,T)$ with $q_0=\operatorname{Unif}_M\otimes\mathcal L(V_d,T)$. Under $q_0$ condition on $V_d,T$. Only $U_d$ is resampled. Align $\theta$ with the argument of the actual mean defining $c_d$, using zero for a vanishing mean. Set

$$
 S=\sum_{j=0}^{L-1}\Re\big[e^{-i\theta} e(b^j(U_d+V_d)/M)\big].
$$

Each term under $q_0$, conditional on all digits of $U_d$ to the right of digit $j+1$ (numbered from the left), is a cosine over a rotated regular 16-gon. Its odd moments vanish by antipodality. Its second moment is $1/2$ by the second Fourier coefficient, and all even moments of positive order are at most $1/2$. For $m\ge1$, $(2m)!/(4^m m!)\ge1/2$ by the ratio $(2m+1)/2$. Comparing power series gives the conditional exponential bound $\exp(s^2/4)$ for real $s$. Integrate digit 1 first, then 2 and so on. Later terms do not involve the earlier digits, so $\log\mathbb E_{q_0}\exp(sS)\le Ls^2/4$.

Under $p$, replacing the two quantized arguments by the actual phases costs at most $4\pi\sum_{j<L}b^j/M<4\pi/(b-1)$ in the sum. For $t>j$, radix advancement by $j$ replaces $t$ by $t-j$ exactly for both $P,F$. The $j$ terms at the edge change that average by at most $2j/B$. Hence $\mathbb E_p S\ge Lc_d-L(L-1)/B-4\pi/(b-1)$. Nonnegativity of relative entropy to the tilted law proportional to $e^{sS}q_0$ gives $D(p\|q_0)\ge s\mathbb E_p S-Ls^2/4$. Optimize over $s\ge0$.

Finally $D(p\|q_0)=I(U_d;V_d\mid T)+\log M-H(U_d\mid T)$. Couple $U_d$ maximally to a uniform word within each $T$ cell. The average mismatch probability is $\epsilon_d$, and the entropy of the mismatch bit plus at most $\log M$ per mismatch bounds the entropy deficit by $h_2(\epsilon_d)+\epsilon_d\log M$. This proves the inequality without assuming independent carries or paying a separate carry bit. $\square$

**Stronger finite rate.** The squared positive part in J2 can be replaced by $\Lambda_{16}$ evaluated at the same positive part, where for $0\le z\le1$

$$
 \Lambda_b(z)=\sup_{s\ge0}\left(sz-\log\left[\frac1b\sum_{k=0}^{b-1}\exp(s\cos(2\pi k/b))\right]\right).
$$

Indeed $\exp(s\cos\alpha)=\exp(se^{i\alpha}/2)\exp(se^{-i\alpha}/2)$ has an absolutely convergent Fourier series with nonnegative coefficients for $s\ge0$. Averaging over a rotated regular polygon keeps only frequencies divisible by $b$, with maximum at zero rotation. The same digit proof and relative entropy tilt give this rate. It dominates $z^2$ by the previous moment estimate, and $\Lambda_b(1)=\log b$ since exactly one summand achieves $\exp(s)$ and all others are exponentially smaller as $s\to\infty$. Continuity at one follows by testing each fixed $s$ and then taking the supremum, using $\Lambda_b\le\log b$. Thus a full lock forces asymptotically the full digit information in the paid aperture.

## J3. Sparse observer coalitions and an unconditional exclusion (PROVED LOCAL)

Let $L\to\infty$ within J1. For all but $o(H)$ sites the lower bound is $c_d^2-o(1)$ by Markov's inequality, with an exceptional fraction bounded by a negative power of $B$. Thus persistent $|W_B(h)|\ge\eta>0$ on a subsequence forces at least $\eta^2-o(1)$ nats per digit on almost every shifted site. For the echo columns use CM-06 with the rectangular band. On at least $\eta^2 H/8-O(1)$ sites on the witnessing shells, $c_d\ge\eta^2/8$ eventually, so almost all of this set pay at least $\eta^4/64-o(1)$ nats per digit. These statements are simultaneous for a fixed common record. The exceptional sites may change with the record.

More strongly, draw an ordered tuple of $s$ distinct sites uniformly from any bank of size at least $cH$, $c>0$ fixed. Allow $s$ to grow. Reveal a common $K_0$-state record $T_0$ fixed across possible tuples and, when testing site $i$, reveal the $U,V$ words of **all other sampled sites**. If

$$
 K_0 M^{2(s-1)}\le B^\tau,\qquad M\le B^\lambda,
$$

with either J1 aperture, then the J2 bound with right side $c_{d_i}^2-o(1)$ holds at **every** sampled site for a fraction $1-o(1)$ of tuples, each time conditional on this enlarged disclosure. To see this, fix the other indices first. Their records form one common transcript as the missing index varies. J1 still has polynomial slack on the remaining bank by nonnegativity and its positive relative size. A union bound over $s=O(\log B)$ finishes the proof. For instance $L=\lfloor\sqrt{\log B}\rfloor$ and $s=\lfloor c'\sqrt{\log B}\rfloor$ work with a sufficiently small $c'>0$ and constant $K_0$. With this sampling almost all tuples also have pairwise gaps greater than $H^{1/2}$ by a union bound. The horizon can therefore greatly exceed the word length permitted for a contiguous uniform block. There is also a **joint** lower bound. Use the shorter record $(T_0,U_{d_1},\ldots,U_{d_{i-1}})$ at site $i$, which only requires $K_0 M^{s-1}\le B^\tau$. The same union argument and J2 give, on a fraction $1-o(1)$ of tuples, with $\mathbf U,\mathbf V$ in the chosen order,

$$
 \frac{I(\mathbf U;\mathbf V\mid T_0)}L
 =\sum_{i=1}^s\frac{I(U_{d_i};\mathbf V\mid T_0,\mathbf U_{<i})}{L}
 \ge\sum_{i=1}^s\frac{I(U_{d_i};V_{d_i}\mid T_0,\mathbf U_{<i})}{L}
 \ge\sum_{i=1}^s c_{d_i}^2-o(s).
$$

The equality is the chain rule. Adding the separate costs conditioned on all other sites would have no such justification.

A complementary exclusion uses J1's projection estimate directly. For any single $K$-dimensional space, let $Q$ be its empirical orthogonal projector. Write $g_d=e(y_d)$. Project $\overline{f_{d,1}}$ against $g_d$ using the usual conjugating inner product. For any nonempty set $A$ of sites,

$$
 \frac1{|A|}\sum_{d\in A}c_d
 \le \sqrt{\frac H{|A|}\Gamma_K}
 +\left(\frac1{|A|}\sum_{d\in A}\|(1-Q)g_d\|_2^2\right)^{1/2}.
$$

This follows by Cauchy-Schwarz on the projected and remaining terms, using $k=-1$ in the Gram bound. For this single frequency take the better of the two bounds for $\Gamma_K$, choosing in the second a power of three $S\asymp\sqrt H$, valid since $S=o(H)$ and $S\mid Q_3$ eventually. Both terms of the second bound then vanish for $K=o(\sqrt H)$. Thus any common space of dimension

$$
 K=o\left(\max\left\{\min\left(H,B^{1/3}\right),\sqrt{H}\right\}\right)
$$

misses a root mean square of at least $\eta^2/8-o(1)$ of the actual complementary echo on the CM-06 witness bank. The space can include nonlinear functions of arbitrarily chosen common observations. This differs from restricting each site's predictor to a small number of temporal Fourier frequencies. An upper bound on the actual mean error tending to zero on the whole bank for every fixed $h$ would suffice for normality, and remains open.

**Crucible and verdict.** A site-specific transcript $T_d=U_d$ with $M$ values makes the conditional information identically zero, even for the moving lock of CM-07 with $c_d\to1$ for $d=o(B)$. A common record disclosing $t$ also breaks the conclusion beyond the aperture. At the opposite extreme, the moving lock with no transcript has complementary phase essentially opposite to the primary on the surviving entries and passes the required high-information test. The lower bound rules out a low-cost shared explanation of persistent bias. It supplies no upper bound on the actual selected coupling. A discriminating next check is to bound the signed residual after the best common projection using the authenticated carry recurrence, with the lock kept as a competing source.
