# One added prime determines the form of the limiting coupling

**CH-1 to CH-4. PROVED LOCAL.** The two primary and complementary tapes of [CM-05](../principia_communionis/ECHO.md) have an unknown joint law. Keep 3 and 5, append **one actual old prime**, and recompute the exact binary word. For almost every such choice the two digit words have a universal form, even if the selected phase distribution is arbitrarily biased. Each word separately looks uniform. Their sum carries the entire remaining signal, up to a specified rounding. This works on polynomially growing finite alphabets. The estimates are for the actual zero boundary.

These are additional decompositions of the same arithmetic state. Averaging over alternative initial conditions would instead change the state.

## CH-1. The new charts and the assertion

Use $N=2B+1$, $b=16$, $t=1,\ldots,B$, $n=N-t$, $Y_t=\{b^n\beta\}$, $\beta=15\pi/16$. Let $\mu_B$ be the actual empirical law of $Y_t$. Use uniform $t$ for probabilities. Write $R_N=A/q$, $Q=Q_3Q_5$, and take $\mathcal P$ from [AR-1](ARITHMETIC.md) with any fixed $0<\gamma<1/2$. Thus $p>B$ has depth one in $q$, is already activated by $B$, and has order at least $B^\gamma$. There are $(5+o(1))B/\log B$ choices. For $D=Qp$, compute

$$
 E_D=q/D,\quad c_D=[A E_D^{-1}]_D,\quad
 z_D=\lfloor R_N-c_D/D\rfloor,\quad
 w_D=[z_D+c_D D^{-1}]_{b^B}.
$$

Define $X_p(t)=[c_D b^{-t}]_D/D$, $F_p(t)=[w_D]_{b^t}/b^t$. Then

$$
 X_p(t)=P_t+[c_p b^{-t}]_p/p\pmod1,\qquad
 \|X_p(t)+F_p(t)-Y_t\|_{\mathbb T}\le(1+\tau_N)b^{-t}. \tag{1}
$$

Here $P_t$ is the old primary and $c_p=[A(q/p)^{-1}]_p$. The first identity is CRT on the two coprime factors of $D$. For the second, $X_p+F_p=(z_D+c_D/D)b^{-t}\pmod1$ by the definition of $w_D$, and the omitted fraction lies in $[0,1)$ before applying the positive BBP tail bound. This is an actual binary complement, even when the new integer $z_D$ differs by one from the old integer.

At integer resolution $M\ge2$, let $U_p=\lfloor M X_p\rfloor$, $V_p=\lfloor M F_p\rfloor$. Put $S_M$ equal to $\lfloor MY\rfloor$ plus a Bernoulli bit of mean $\{MY\}$ given $Y\sim\mu_B$, reduced modulo $M$. The bit describes linear interpolation of each atomic mass between neighboring grid points. It is used to define a comparison law only. Put $U_*$ uniform modulo $M$ independently of $S_M$.

**Theorem.** For every fixed $0<\epsilon<1$ there are $\delta,\xi>0$ such that, outside at most $\lceil B^\epsilon\rceil$ primes in $\mathcal P$, **simultaneously for all** $2\le M\le B^\delta$,

$$
 \operatorname{TV}\left(\mathcal L(U_p,V_p),\
 \mathcal L(U_*,S_M-1-U_*\bmod M)\right) \ll B^{-\xi}. \tag{2}
$$

In particular the actual sum $U_p+V_p+1$ modulo $M$ has asymptotically the rounded output law, while each component alone is asymptotically uniform. The same exceptional set works for all the displayed resolutions. No specific prime, including a rule choosing the largest one, is certified to be outside the exceptional set.

### Proof

Take an arbitrary $J=\lceil B^\epsilon\rceil$ of the primes and set $K=\lfloor B^a\rfloor$, $R=\lfloor B^r\rfloor$ with $0<a<r<1$. Use a common record $T=\lfloor K Y_t\rfloor$. For each $0<|k|<R$ the columns $f_p=e(kX_p(t))$ have pairwise inner products of magnitude $\le\zeta\ll B^{-c}$ with $c>0$ from AR-1 at sparsity two. Indeed the old primary cancels, and the other two numerator residues $\pm k c_p b^{-N}$ are units at their respective primes since $R<B<p$. These are exactly the characters of AR-1 in the native clock $n$.

Projection onto functions of $T$ has rank at most $K$. As in [J1](JOINING.md), the Gram matrix differs from the identity by Frobenius norm at most $J\zeta$. Hence

$$
 \frac1J\sum_p\|\mathbb E(f_p\mid T)\|_2^2
 \le K/J+\sqrt K\,\zeta .
$$

Add independent circular noise with Fejér density $R^{-1}|\sum_{i=0}^{R-1}e(ix)|^2$ to $X_p$. Parseval and Cauchy–Schwarz bound its mean conditional TV from Haar by $O(\sqrt{R(K/J+\sqrt K\zeta)})$. For the original $K$ bins pay also the noise tail outside $(KR)^{-1/2}$ and the chance the smoothed point is that close to a boundary. As in J1 these cost $O(\sqrt{K/R})$ plus the previous TV. Therefore

$$
 \frac1J\sum_p\operatorname{TV}\big(\mathcal L(\lfloor K X_p\rfloor,T),\
 \operatorname{Unif}_K\otimes\mathcal L(T)\big)
 \ll \sqrt{R(K/J+\sqrt K\zeta)}+\sqrt{K/R}.
$$

Choose $a+r<\epsilon$, $a/2+r<c$ as well as the previous strict inequalities. The right side saves a power. Apply this to the worst $J$ primes ranked by these TV distances. Every other prime has distance bounded by the same average. The constants are uniform and $|\mathcal P|>J$ eventually.

Now couple the fine bin pair to the independent comparison by common mass. In that comparison fill the uniform bin with a uniform continuous point $X_*$ and sample $Y_*$ from the original empirical law in its designated $T$ cell independently of $X_*$. On a successful match, $X_p,Y_t$ lie within $1/K$ of $X_*,Y_*$ respectively. For $t\ge\lceil\log_b K\rceil$ equation (1) puts $F_p$ within $4/K$ of $Y_*-X_*$ on the circle. Both $X_*$ and $Y_*-X_*$ are marginally uniform. Thus the coarse bins agree with those of the comparison pair except for additional mass $O(M/K+(\log B)/B)$ by a union bound over the bin edges. This estimate applies for every $M$ in the same good chart, with no need for simultaneous success of all the couplings. Take any $0<\delta<a$.

Finally write $MX_*=U_*+v$ and $MY_*=j+u$. Then $v$ is uniform on $[0,1)$ independently of $U_*,Y_*$. The second bin equals $j-1-U_*+\mathbf 1_{v\le u}$ modulo $M$. This is (2), including the sign and the unit shift. At $u=0$ the equality event has probability zero. $\square$

**Echo version.** Replace $X_p,F_p,Y_t$ by their multiples modulo one by $\ell=h(16^d-1)$. For fixed $h\ne0$, $1\le d\le B^\kappa$, $0<\kappa<1$, discard $p\mid\ell$ and apply the proof separately to each lag. The number discarded is $O_h((1+d)/\log B)$ by AR-1. The same Gram estimate applies since multiplication by $\ell$ is invertible at active primes. In the coupling drop $t<d+\lceil\log_b(K|h|)\rceil+1$, so the error of (1) after multiplication is $O(1/K)$ at the retained clocks. The additional discarded mass is $O_h((d+\log B)/B)$. Thus for each lag (2) holds with the corresponding rounded echo, with a power saving uniform in the lag. The exceptional primes may depend on the lag. Averaging the exceptional fraction over any probability law on those lags shows that most primes work for most lag mass, by Markov. This claim does not require one chart succeeding at every lag.

## CH-2. Information and the unresolved direction

For $\tau$ the error in (2), each marginal is within $\tau$ of uniform. Independence of $U_*$ and $S_M$ gives

$$
 I(U_p;V_p)=\log M-H(S_M)+O\big(\tau\log M+h_2(\tau)\big). \tag{3}
$$

Use the entropy continuity bound from J2 on the two marginals and the joint alphabet of size $M^2$. In particular an upper bound of zero in the limit for the **unconditional** mutual information, at each fixed $M=16^L$, $L\ge1$, is now both necessary and sufficient for normality when tested by the median across this prime bank. Necessity follows by continuity of the rounding hats and the uniform grid law under Haar. Conversely $(3)$ and compactness at fixed $M$ force the rounded distributions to approach uniform by strict entropy maximization. As $L\to\infty$ the rounding moves points by at most $1/M$. This forces $\mu_B$ to approach Haar, hence normality by the cofinal shell theorem. The same conclusion holds on dyadic shells. There is no assertion of vanishing unnormalized information at arbitrary moving depth under normality.

There is also a frequency statement. For integers $u,v$,

$$
 \mathbb E e((uU_p+vV_p)/M)
 =\mathbf 1_{u=v\bmod M}\ e(-v/M)\,\mathbb E e(v S_M/M)+O(\tau).
$$

This follows by the exact uniform character sum, with error at most $2\tau$. Thus **all off-diagonal frequencies** at this resolution vanish together in almost all of these genuine charts. The remaining diagonal is precisely where a common transport between the two ports reads the total phase. This conclusion is unconditional. It leaves the signed diagonal, including its actual phase, intact.

## CH-3. An exact Green energy for what remains

For any circle probability $\mu$, define $s_j=\Pr(S_M=j)$ from that law, $\nu_M=\sum_j s_j\delta_{j/M}$ and $\lambda_M$ the uniform grid. Use the Bernoulli quadratic form $J$ of [CM-01](../principia_communionis/BAND.md) also for signed measures. Let $f$ be the mean-zero periodic primitive of $\mu-dx$ and $P_M f$ its orthogonal projection to constants on each grid interval. Then

$$
 \mathcal E_M(\mu):=J(\nu_M)-\frac{1}{6M^2}
 =J(\nu_M-\lambda_M)=2\|P_M f\|_2^2,\qquad
 J(\mu)=2\|f\|_2^2. \tag{4}
$$

Indeed the final identity follows from Fourier coefficients and Parseval, since $f'=\mu-dx$. The distributional derivative of $P_M f$ has atom at $j/M$ equal to the following cell average minus the preceding one. Against the continuous piecewise linear hat of height one at this vertex and zero at the others, integration by parts gives exactly this difference as $s_j-1/M$. The integration is valid also with atoms, for instance by smoothing the hat and using bounded convergence for its derivative against the bounded primitive. For $M=1$ take the constant hat. Thus $(P_M f)'=\nu_M-\lambda_M$. The Fourier coefficients of $\lambda_M$ live only at multiples of $M$ where those of $\nu_M-\lambda_M$ vanish. This proves orthogonality and $J(\lambda_M)=1/(6M^2)$.

For every positive integer $r$,

$$
 \mathcal E_{rM}-\mathcal E_M=2\|(P_{rM}-P_M)f\|_2^2,\qquad
 0\le J(\mu)-\mathcal E_M\le 2/M .
$$

There is a sharper exact error. For independent $X,Y\sim\mu$, let $i=\lfloor MX\rfloor$, $j=\lfloor MY\rfloor$, $u=\{MX\}$, $v=\{MY\}$. Then

$$
 J(\mu)-\mathcal E_M(\mu)=
 \frac{1}{6M^2}-\frac{2\mathbb E[u(1-u)]}{M^2}
 +\frac2M\mathbb E[\mathbf 1_{i=j}\min(u,v)(1-\max(u,v))]. \tag{4a}
$$

Round the endpoints independently on $[0,1]$, allowing a rounded 1. In $B_2(\{x-y\})=(x-y)^2-|x-y|+1/6$ the quadratic expectation increases by the two rounding variances. In distinct cells order is preserved, so the absolute difference is unchanged in expectation. In one cell its increase is $(u+v-2uv-|u-v|)/M$, proving (4a). The last contribution is bounded by the collision probability divided by $2M$. The **sharp uniform bound** is

$$
 0\le J(\mu)-\mathcal E_M(\mu)\le 1/(2M)-1/(3M^2).
$$

Indeed the error is the convex functional $2\|(I-P_M)f\|_2^2$, so averaging point masses cannot exceed the worst point mass. In (4a) a point mass gives $1/(6M^2)+2u(1-u)(1/M-1/M^2)$, maximized at a cell midpoint. Nesting gives the nonnegative increment formula above.

Apply (4) to the observed law of $(U_p+V_p+1)\bmod M$ placed on the grid, subtracting the same $1/(6M^2)$. Its discrepancy from $\mathcal E_M(\mu_B)$ is at most $2\tau/3$ since $|B_2|\le1/6$ and the two pair laws have TV at most $2\tau$. Consequently for **any** $M_B\to\infty$ below the paid polynomial aperture the median observed score is

$$
 J(\mu_B)+O(M_B^{-1}+B^{-\xi}). \tag{5}
$$

This is a single growing-resolution Green test with a controlled error, even though the stronger moving-depth entropy claim would be unwarranted. The same proof with the echo version of CH-1 at $h=1$ computes the CM-06 raw signed echo moment by the linear statistic $\sum_j s_j B_2(j/M)$ within $O(1/M+B^{-\xi})$, without squaring away its sign.

## CH-4. Primitive innovation at finite resolution

Let $T:x\mapsto bx\bmod1$ and $b\mid M$. The coarser rounding of $T_*\mu$ at $M/b$ is exactly $T_*\nu_M$ because the same fractional part and adjacent vertices are used. Consequently

$$
 \mathcal D_M(\mu)=\mathcal E_M(\mu)-b^{-2}\mathcal E_{M/b}(T_*\mu)
 =\sum_{b\nmid h}\frac{|\widehat{\nu_M}(h)|^2}{2\pi^2h^2}.
$$

The grid constants cancel exactly. This is the phase-only sector of [CT-03/04](https://github.com/femboy2112/SUCC/blob/0f72b2f411de6029d15e2f87841e9c4874e915d2/research/2026-12-09/principia_consortii/THEOREMS.md), here evaluated on a positive rounded law. It is nonnegative and increases along multiples of $M$. To see the latter, let $Q_b$ denote averaging over translations by $j/b$. On functions it projects onto the $b$-divisible Fourier sector and commutes with $P_M$ since these translations permute whole cells. Thus $\mathcal D_M=2\|(I-Q_b)P_M f\|_2^2$, using $(P_M f)'$ above and $b\mid M$. Orthogonal nesting proves monotonicity. Its error from the full primitive sum is at most $J(\mu)-\mathcal E_M(\mu)$ by projection contractivity. For shell laws $T_*\mu_B$ differs by one endpoint from $\mu_B$, so the full primitive sum is $(1-b^{-2})J(\mu_B)+O(1/B)$. All these formulas work with the measured grid law to the TV accuracy above, since its primitive kernel is bounded by $1/6$ in modulus. Monotonicity is for the common interpolated law. Independent empirical rounding errors must still be paid.

**Crucible.** For $\mu=\delta_0$ the rounded law is exactly locked, both comparison marginals are uniform, and $\mathcal D_M=(1-b^{-2})/6$ for every $b\mid M$. For Haar every score vanishes after subtracting grid energy. A single fixed grid can miss an entire nonconstant law, for example $\mu=\lambda_M$. A prime-dependent record revealing the tested column defeats the common-record step of the proof. The empirical pair occupies at most $B$ cells. Its TV from the comparison is at least one minus the sum of the largest $\min(M,\lceil B/M\rceil)$ rounded masses, since each $s_j/M$ occurs $M$ times. In the uniform case the bound sharpens to $1-B/M^2$. A growing aperture cannot be extended without cost. Taking a median handles the proved exceptional set but supplies no reason for the diagonal to be small. The unresolved arithmetic estimate is cancellation of the diagonal for the literal $R_0=0$ winding.
