# What the arithmetic coupling can hide

**Scope.** UK-1–3 and UZ-1–2 are DISCLOSED (local proofs, with the classical inputs identified below). The two arithmetic experiments have different operators. The shared rule is to compare the response to a source mutation in *the same* observation coordinates. The proofs use neither native Einstein stability nor a zero-location table.

## K. The actual addition diagonal

Use the [Main XXIX passport](../../../docs/PI_NORMALITY_FRONTIER.md), [SE-01](../../2026-12-08/principia_selector/PROOFS.md), [original BBP series](https://ntrs.nasa.gov/citations/19970009337) and the following pinned donor results.

| Cut | Use |
|---|---|
| [HB #918](https://github.com/femboy2112/SUCC/tree/309df323dabecf00ed4643fda62546359dd4a704/research/2026-12-12/principia_holographiae_bbp) | Clock separation by multiplicative orders. Our packet uses primes to the first power. |
| [TD #919](https://github.com/femboy2112/SUCC/tree/855162e4abd69ce94cb12f7254c7fe6dd643e243/research/2026-12-12/principia_transductionis_bbp) | TD-04 vacuum test at fixed rotor energy |
| [BF #920](https://github.com/femboy2112/SUCC/tree/eafa75be03a352ba46570e948f130fc0d3fc2f5c/research/2026-12-12/principia_bifurcationis_bbp) | Even-clock tail, BF-15 elementary monodromy |
| [GA #921](https://github.com/femboy2112/SUCC/tree/4045a42531935e2a241469dacc722cfac2da7f68/research/2026-12-13/principia_gandalf) | GA-14–15 primitive Green spline, GA-19–24 common tape and rational lock, GA-25–26 real quadratures |

Set $b=16$, $e(t)=\exp(2\pi i t)$ and $I=[B,N]$ on integer clocks, $B\ge2$, $N=2B-1$. Use

$$
U_0=0,\qquad U_n=b U_{n-1}+r_n,\qquad
r_n=\frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2}.
$$

The actual phase is $x_n=U_n\bmod1$. The mutation $x_n(s)=U_n+b^n s\bmod1$ changes only the origin. Completion adds
$T_n=\int_0^1t^{8n}(1-t)/[(2-t^2)(t^2-2t+2)]\,dt$
so $U_n+T_n=b^n\pi/16$, $0<T_n<(8n+1)^{-2}$. This fixes the full winding before projection. The elementary crossing convention in BF-15 gives $M_n(h)=e(h x_n)$, not the commutator for arbitrary grades.

### UK-1. Literal prime complements resist adaptive polynomial phase models

Take the good members of the SE-01 bank
$4B<p\le8B-7$, $p\equiv1\pmod4$, $\operatorname{ord}_p(b)\ge p^{1/3}$.
Write $P$ for their count. Then $P\sim 2B/\log B$ by fixed-progression PNT after excluding $O(B^{2/3}/\log B)$ primes dividing $\prod_{j\le(8B)^{1/3}}(b^j-1)$. The $p$-primary phase of $U_n$ throughout $I$ is particularly simple,

$$
 A_p(n)=[4b^{n-1}]_p/p,\qquad C_p(n)=x_n-A_p(n)\pmod1 .
$$

Indeed only $p$ itself occurs, as $2p,3p$ hit absent lanes and $4p>16B$. Its initial coefficient is 4 for $p=1\bmod8$, $-1$ for $p=5\bmod8$. Multiplying by $b^{n-1-(p-j)/8}$ with $j=1,5$ respectively gives the common result by $2^{(p-1)/2}=+1,-1$ respectively modulo $p$. This uses SE-01 before scaling by 15. In particular these are **literal** rails, without the Gaussian clock shift in GA-19.

For any fixed nonnegative degree $d$, some $c_d>0$, every integer $0<|h|<4B$, and any common sequence $|f_n|\le1$,

$$
\frac1P\sum_p\sup_{\deg Q\le d}
\left|\frac1B\sum_{n\in I} f_n e(-h A_p(n)-Q(n))\right|^2
\le P^{-1}+O_d(B^{-c_d}).
$$

Each real polynomial may be chosen **after seeing its own complement**. Putting $f_n=M_n(h)$, all except an $O_d(B^{-c_d/2})$ fraction (shrink $c_d<1$) require absolute coefficient sum at least $\tfrac12 B^{c_d/4}$ to approximate $e(h C_p)$ within normalized $L^1$ error $1/2$ by a finite sum of such polynomial phases. Indeed the inner product of that unit tape with its approximation has modulus at least $1/2$. Markov and the supremum bound finish. This is a power obstruction for most primes on each shell. It leaves room for an exceptional chosen prime, unlike the overlapping-shell logarithmic obstruction for linear phases in Main XXIX.

**Proof.** For distinct $p,q$ the cross term is $e(a b^{n-1}/(pq)+R(n))$ with $a$ a unit mod $pq$ and $\deg R\le d$. At degree zero apply Bourgain–Chang [authors' manuscript, Thm 4.1, Cor. 4.5, pp. 38,42](https://math.ucr.edu/~mcc/paper/122%20NewExp.pdf), as in GA-19. Explicitly the modulus has two prime factors, each component order exceeds $(pq)^{1/16}$ for large $B$, and starting shifts preserve the unit. Every subinterval of length at least $B^{1/4}$ therefore has a power saving, shorter intervals cost $O(B^{-3/4})$ after normalization by $B$. One can instead average over $k$ independent shifts in $[1,\lfloor B^{1/8}\rfloor]$ as in GA-19, applying Thm 4.1 to the injective powers with fibers of size one, $\gamma=1/5000$, and paying $O_k(B^{-7/8})$ endpoints. In detail, $A=\{b^j:1\le j\le\lfloor B^{1/8}\rfloor\}\pmod{pq}$ has size $(pq)^{\delta}$ with $\delta\to1/16$, hence $0<\gamma<\delta/25$ and $1<(pq)^{-\gamma}|A|$. The normalized average of $e(a b^{n-1}\prod_{l=1}^k u_l/(pq))$ over $u_l\in A$ is $O((pq)^{-\epsilon})$ for fixed $k>k(\gamma)$ by that theorem. Averaging in $n$ differs from the desired interval sum divided by $B$ by at most $2k\lfloor B^{1/8}\rfloor/B$ because only the two ends change.

For each additional degree use shifts $1\le j\le H=\lfloor B^{1/8}\rfloor$. Cauchy on the sum of $H$ translates of the zero-extended sequence bounds the normalized square by $O(1/H)$ plus $O(1)$ times the largest normalized autocorrelation at shifts $1,\ldots,H-1$. The phase now has polynomial degree one less, and coefficient $a(b^j-1)$ still a unit by the order bound. This proves the cross estimate on arbitrary subintervals by induction. Select the maximizing polynomial per prime (compact coefficients mod one). The unit kets $|v_p\rangle=(e(hA_p(n)+Q_p(n)))_n$ in normalized shell $\ell^2$ have Gram row sums in absolute value at most $1+O_d(PB^{-c_d})$. Apply the synthesis norm bound to $\sum_p|\langle v_p|f\rangle|^2$. No independence is used.

**Crucible.** A different $f_p=e(hA_p)$ at each prime violates the conclusion. The actual quadrature matrix $Q=\mathbb E_n u(A_p)u(C_p)^T$ with $u(t)=(\cos(2\pi h t),\sin(2\pi h t))^T$ satisfies
$4\det Q=|\mathbb E e(h(A_p-C_p))|^2-|\mathbb E M_n(h)|^2$
by the addition formulas. UK-1 suppresses the first term on average for fixed $h$ (take $2h$ and $f=M(h)$). The second term is **exactly shared**. A source-dependent fit to many prime columns may fail for the wrong seed too.

### UK-2. Exact extremal bound on that common line

Define $B_2(t)=t^2-t+1/6$ on $[0,1)$ and periodically extend. Set $K(t)=B_2(t)-b^{-2}B_2(bt)$, $K(0)=85/512$. The loss from complete lock is

$$
 D(s)=K(0)-\sum_{b\nmid h}\frac{|B^{-1}\sum_{n\in I}e(h x_n(s))|^2}{2\pi^2 h^2}
 = B^{-2}\sum_{i,j\in I}[K(0)-K(x_i(s)-x_j(s))].
$$

For the actual orbit, every harmonic is the actual prime/complement product at every bank prime. The equality is GA-15 or the absolutely convergent Fourier series of $B_2$. Define **rational** data

$$
 q_i=b^{i-N},\qquad L_i=\sum_{k=i+1}^N b^{i-k}r_k=q_i U_N-U_i,
 \qquad z_{ij}=\frac{L_j-L_i}{q_j-q_i}\quad(i<j).
$$

Let $d_*$ be any weighted median of $z_{ij}$ with weights $q_j-q_i$. Then

$$
 \boxed{D(0)\ \ge\ \min_{s\in\mathbb R}D(s)=
 \frac{30}{16 B^2}\sum_{i<j}(q_j-q_i)|d_*-z_{ij}|
 =\frac{15(3-4\log2)}{1024 B^2}+O(B^{-3}).}
$$

The inequality is strict for all sufficiently large $B$. The sharp bound prices what the four signed injections force even if the origin may be chosen maliciously. It tends to zero, so it does not establish uniform escape from lock.

**Proof of the exact formula.** Write $u=\|t\|_{\mathbb T}$. Then

$$
 K(0)-K(t)=u(1-u)-b^{-2}\{bt\}(1-\{bt\})\ge 7u/16,
$$

with the drop exactly $15u/16$ for $u\le1/16$. The particular lift $-L_i$ is attained by $s=-U_N b^{-N}$. Since $L_i=T_i-q_iT_N$ strictly decreases to zero, this yields loss at most $(15/16)(8B+1)^{-2}$. For any minimizer (compact circle), the triangle inequality through each clock and the lower bound give diameter at most $(32/7)B D(s)<0.068/B$. Lift near one point to a real interval of this diameter, possible since twice the diameter is below $1/2$. All pair drops are now linear. Every integer $b y_{i-1}+r_i-y_i$ of the lifted recurrence is the same integer $k$, since their spread is at most $17(0.068/B)+15/(8B+1)^2<1$. Here $r_i<15/(8i-7)^2$ follows by splitting the four fractions into three positive differences. Thus

$$
 y_i=k/15-L_i+q_i d,\qquad d=y_N-k/15.
$$

The resulting real objective is exactly the displayed weighted absolute deviation, minimized by a weighted median (one-sided derivatives). Conversely, pairs with $j=N$ carry at least $15(B-1)/16$ weight out of at most $16(B-1)/15$. Hence every median has $|d_*|\le16L_B/15$. The lift $-L_i+q_i d_*$ fits inside the linear range and is attained by $s=(d_*-U_N)b^{-N}$. This proves attainment without any extrapolation of the local spline. At $B=2$ the loss can be zero. For $B\ge3$ it cannot vanish, since all phases equal would require equal consecutive injections mod one and these are strictly decreasing in $(0,1)$ on the transitions, by the positive split.

**Strictness at the literal origin.** For large $B$ the median is unique. Otherwise choose a threshold strictly inside a median interval avoiding all slopes. Pairs with $j=N$ and $i\ge\lceil 1.3 B\rceil$ have slope greater than $-0.7 L_B$ for large $B$ and together exceed half the weight. Indeed $T_i=1/(64 i^2)+O(i^{-3})$ by the endpoint expansion below, and $1-q_i\ge15/16$. Thus the threshold exceeds $-0.7 L_B$. For the first $k=\lceil2\log_{16} B\rceil$ clocks $i$, **every** outgoing slope is below it. To see this, $z_{ij}\le z_{iN}=-L_i/(1-q_i)$ because consecutive slopes are increasing (the positive decreases of $T_i$ shrink by its moment integral and increments of $q_i$ grow, then subtract $T_N$ from each slope). Here $L_i/L_B\to1$ uniformly on those first clocks.

Give pairs below the threshold sign $+1$, all others $-1$. Equal weights on the two sides would force $\sum_{i<j}\pm(16^{j-B}-16^{i-B})=0$. The lowest $k$ coefficients are $2r-B+1$ for $r=0,\dots,k-1$ since every incident edge there has sign $+1$, including all edges going out to later clocks. Modulo $16^k$, multiply the polynomial by $(1-16)^2$. The residue is $15(B-1)+32$ by summing the finite geometric and differentiated geometric series. This is strictly between zero and $16^k$ eventually, a contradiction. A unique median is a contact $z_{ij}$ and forces $x_i(s)=x_j(s)$.

No such contact occurs at the selected origin for large $B$. For lag $1\le l<B$ it would force every bank order to divide $l$. There are at most $O(B^{2/3}\tau(l))$ candidates by counting integers $p\equiv1\bmod d$ over divisors $d\mid l$, $d\ge(4B)^{1/3}$. This is $o(P)$ by the elementary divisor bound $\tau(l)=O_\epsilon(l^\epsilon)$ (absorb $a+1\le 2^a$ into $p^{a\epsilon}$ except for finitely many primes, with finite constants there). Thus the true rails exclude exact worst-case saturation, even though there is no uniform margin from this argument.

There is also an explicit, very small separation. Set $D_N=\operatorname{lcm}(1,\dots,8N)$ and $w=B-1$. Given uniqueness and absence of a contact on the selected source, choose the median pair $i<j$. Both drops $D(0)$ and $\min D$ are integer multiples of

$$
 [256 B^2 D_N 16^w(16^{j-i}-1)]^{-1}.
$$

Indeed $D_N U_n$ is integral, and $d_*=(L_j-L_i)/(q_j-q_i)$. Substituting $L_j-L_i=(q_j-q_i)U_N+U_i-U_j$ gives $d_*=U_N+16^{N-i}(U_i-U_j)/(16^{j-i}-1)$, so $D_N(16^{j-i}-1)d_*$ is integral. Each optimal lift thus has denominator dividing $D_N16^w(16^{j-i}-1)$. The spline has affine pieces with coefficients in $\frac1{256}\mathbb Z$, by expanding $B_2$ at each radix break. Strictness therefore gives at least the displayed increment even without evaluating the selected energy. This separation shrinks exponentially.

**Asymptotic.** The rational kernel multiplying $1-t$ in the tail integral equals $1+O(1-t)$ on $[0,1]$. Two beta integrals give the stated expansion. Replacing $-L_i+q_i d_*$ by $-T_i$ costs $O(B^{-3})$ in loss since $\sum q_i\le16/15$ and $T_N+|d_*|=O(B^{-2})$. The remaining double Riemann sum has Lipschitz integrand $|u^{-2}-v^{-2}|$ on $[1,2]^2$, with integral $3-4\log2$. This proves the coefficient.

### UK-3. Sharpness even with the whole bank retained

Round the optimal rational seed to the nearest multiple of $3^{-m}$ with $3^m\ge16^N B^4$. The origin has changed, **every** bank primary is unchanged, and each clock moves by at most $q_i/(2 B^4)$. Since the rounding displacement has one sign, the global $15/16$ Lipschitz spline changes $D$ by at most $15/(32 B^4)$. Thus even keeping the full bank and the complete raw injections cannot improve the asymptotic coefficient for this class of wrong origins. These are triangular mutations. Their completed phases satisfy $x_i(s)+T_i=q_i(d_*+T_N+O(B^{-4}))\bmod1$, with loss $O(B^{-3})$. The leading raw loss is a forcing effect which completion can remove. The full Green energy $J$ dominates the primitive one, so TD-04 gives a nonvanishing lower bound on the half energy-constrained diamond distance from vacuum at every fixed positive budget for these mutations. The primitive Fourier phases, real addition determinant, and controlled braid return all use the same chronological source.

**Verdict.** The new selected bound excludes the exact extremum. REFUTED is any fixed improvement of its leading loss coefficient from the bank and local forcing alone, allowing arbitrary rational origins. A useful next test must use the exact zero anchor to bound a *density* of departures from a locked phase, allowing occasional large excursions. UK-2's localization requires total loss small enough to control the diameter and cannot establish such a density. R0, R1 and literal $\pi$ normality remain unpaid.

## L. Local source resolution versus global passivity

Use [CI-07](../../2026-12-11/principia_circuitus/WEIL.md), [QUADRATURAE #915](https://github.com/femboy2112/SUCC/tree/903a9425eebd82c6adbd8cab4df8c757f9949598/research/2026-12-12/principia_quadraturae) VB-04–06, TG-04–06 and CS-05–07, [FR #916](https://github.com/femboy2112/SUCC/tree/65e66262f6e496cab727d37e60b60adb78efdd51/research/2026-12-12/principia_fibonacci_recursiva) FR-19–23 and [VA #917](https://github.com/femboy2112/SUCC/tree/84d729ca72460899bccf0680da9e198f5a826c5b/research/2026-12-12/principia_vacui) VA-08. The positive tilted probability law on $\Re s>1$ and its small-aperture uniform components do not continue as that probability factorization to the critical line.

### UZ-1. Pole-free local measurement with fifth-order archimedean error

Use the [classical completion](https://dlmf.nist.gov/25.4) $\xi(s)=s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)/2$. In CI-07 normalization, real smooth compact $f$ annihilating $e^{\pm x/2}$, $F(t)=\int f(x)e^{itx}dx$, $T_a f(x)=f(x+a)$, the signed form is

$$
 W(f)=\int (\Re\psi(1/4+it/2)-\log\pi)|F(t)|^2\frac{dt}{2\pi}
 -2\sum_{n\ge2}\Lambda(n)n^{-1/2}\langle f,T_{\log n}f\rangle .
$$

This is conductor one with actual prime powers and zero composite weights off prime powers. The two pole terms vanish by the test conditions. Keep the signed form throughout. Fix an integer $n\ge2$, $a=\log n$ and $0<\delta<\log(1+1/n)$. Fix a nonzero nonnegative $v\in C_c^\infty((-1/2,1/2))$. Put $v_\delta(x)=\delta^{-1/2}v(x/\delta)$, $u=(\partial_x^2-1/4)v_\delta/\| (\partial_x^2-1/4)v_\delta\|_2$. The compensated reports $u\pm T_a u$ kill both moments by parts. Then

$$
 \frac{W(u+T_a u)-W(u-T_a u)}4
 = -\Lambda(n)n^{-1/2}-R,\qquad
 0<R\le \frac{36\delta^5\|v\|_1^2}{\|v''\|_2^2}
 e^{-(a-\delta)/2}\frac{z(1+11z+11z^2+z^3)}{(1-z)^5},
 \quad z=e^{-2(a-\delta)}.
$$

**Proof.** The supports and gap to neighboring log integers leave exactly the contact at $a$ with unit autocorrelation. On this off-diagonal the constant terms including $-\log\pi$ vanish. In the digamma expansion the nonconstant terms are $-2\beta_j/(\beta_j^2+t^2)$, $\beta_j=2j+1/2$, $j\ge0$, with inverse Fourier transforms $-e^{-\beta_j|x|}$. One can first truncate the series. The subtracted digamma series against $|F|^2$ converges by rapid decay and a summable $O((1+t^2)/(j+1)^2)$ bound on the compensated terms. The off-diagonal series converges absolutely by the support gap.

Writing $C=\| (\partial_x^2-1/4)v_\delta\|_2$, integration by parts gives
$$
 R=C^{-2}\sum_{j\ge1}e^{-\beta_j a}(\beta_j^2-1/4)^2
 \left(\int e^{\beta_j x}v_\delta(x)dx\right)
 \left(\int e^{-\beta_j x}v_\delta(x)dx\right).
$$

The $j=0$ term is exactly absent. Use $C^2\ge\delta^{-4}\|v''\|_2^2$ by parts, $(4j^2+2j)^2\le36 j^4$ and the fourth differentiated geometric sum. This gives the estimate. The differential compensation is the infinitesimal version of TG-04's finite lag filter, $[(e^h+1)I-e^{h/2}(T_h+T_{-h})]/h^2\to1/4-\partial^2$ on smooth tests. Its inverse is convolution with $e^{-|x|/2}$ on the line by the unit derivative jump for the negative second derivative. Inverting on arbitrary compact data creates exponential tails and may leave the test class. Thus a positive inverse Green operator cannot replace the signed $W$.

A fake weight $w$ at six changes this reading by exactly $-w/\sqrt6$. Doubling $\Lambda(2)$ changes it at two by $-\log2/\sqrt2$. An erroneous extra half-density changes that same prime's contribution to $-\log2/2$. Moving the contact by more than $\delta$ removes its contribution at the original reading. At fixed $n$ the known Gamma remainder vanishes as $\delta^5$, but resolution for large $n$ costs width below order $1/n$.

### UZ-2. Matched Euler and non-Euler countermodels

Can a bounded hierarchy of damped responses reliably identify these local contacts? No uniform stability holds in this explicit *varying-conductor* family. Take $m$ positive even, $N=6^m$, $A=2^{m+1}$, $C=3^m$, $M=AC=2N$. Define

$$
 E(s)=(1+A\, A^{-2s})(1+C\, C^{-2s}),\quad
 H(s)=E(s)+\sqrt N\,[N^{-s}+2(4N)^{-s}-3(2N)^{-s}].
$$

Compare $\Xi_D(s)=M^s\xi(s)D(s)$ for $D=E,H$. Both completion factors have conductor parameter $M^2$ in this convention, the same Gamma and pole factors, exact reflection and the same values at 0 and 1. Indeed $M^s E(s)=(A^s+A^{1-s})(C^s+C^{1-s})$, and the additional symmetric term is $\sqrt N(2^s+2^{1-s}-3)$. These are explicit comparison functions, without primitive conductor or automorphic claims. The first modifies only local Euler factors at 2 and 3. The second violates multiplicativity at $2^m,3^m$.

Expand $-\partial_s\log(\zeta D)$ as a Dirichlet series sufficiently far right (absolute convergence by the small nonconstant tail), defining its signed source coefficients. The first difference is at the non-prime-power $N$, equal to $\sqrt N\log N$ by the linear term in the logarithm. Hence the local signed source forms, defined by CI-07 with those coefficients and the common additional constant $2\log M$, have UZ-1 polarized readings differing by **exactly** $-\log N$ at $a=\log N$. No zero-side trace formula for these controls is needed.

In contrast take CS-06's $s=1/2+(15/2)(1+w)/(1-w)$ and $b_j^D=[w^j](\Xi_D'/\Xi_D)(s(w))$, prime denoting $s$ derivative. On $|w|\le1/3$, $\Re s\ge17/4$. The common completion cancels. Here $E=1+o(1)$, $E'=o(1)$, $H-E=O(N^{-15/4})$, $H'-E'=O(N^{-15/4}\log N)$ uniformly. Thus Cauchy's estimate yields

$$
 \max_{0\le j\le 2\log N}|b_j^H-b_j^E|
 \ll N^{-15/4+2\log3}\log N.
$$

Even the corresponding Toeplitz matrices coalesce in operator norm by a row sum, while the local contact separation grows. This refutes a uniform stable reconstruction from these initial jets across this family, **not** exact identifiability from the infinite source, or from noiseless digits with unbounded precision. A next probe is to bound the loss for fixed conductor under a declared resolution and noise model. Independent positivity of the full original completed form from SUCC source inequalities is still missing. No nontrivial zero locations were used.

**External status, checked 2026-12-14.** The [Lean FRO and Mathlib Initiative statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) certifies Alpöge's released RH proof and statement. [Sutherland's checks](https://math.mit.edu/~drew/grh/) report independent compilation, kernel checks and statement comparison. The [December 4 Clay update](https://www.claymath.org/news/millennium-prize-problems-update/) acknowledges the announcement and discusses the ongoing evaluation and human understanding. No local replay of those checks or prize determination. **Independent RH proof by SUCC in this packet — no.**

## Executed controls

From this directory run `python probes/prime_response.py` and compare with [raw output](probes/prime_response.json). Only rational and integer arithmetic is used. The script checks positive and signed injections, backward finite tails against forward history, median contacts and direct kernel gaps, grid and lock controls, 3-power mutations and exact primary extraction including a reflected-sign failure. The small cases through $B=9$ compare every bend on the listed shells. The zero two-clock minimum was retained as a boundary case after rejecting a strict-positivity test at that size. The larger shells are calibration, with no fitted parameters. Some shells overlap. At $B=109$ the raw gap is in $[164130136086,164130136087)10^{-12}$, while the minimum and rounded wrong-origin gaps have lower ticks 278513 and 278514 respectively in the same units. A separate polarized source-term check uses exact integer support at the contacts 2 and 6, including a shifted-address mutation, weight doubling and erroneous half-density. The matched tests at $m=2,4,6$ check reflection, preserved endpoints, first changed address, failed multiplicativity and exact formal log coordinates of the change at $s=8$. OBSERVED only on these inputs. No numerical test of Bourgain–Chang, infinite asymptotics, Gamma integration or all-depth positivity is claimed. No interpretation as independent external replication.
