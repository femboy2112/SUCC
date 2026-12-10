# Affine uncertainty at the Oily–Macaroni endpoint

The original BBP kernel on the real tail is

$$
R(t)=\frac{1-t}{4(1-u)(1-v)},\qquad u=t-t^2/2,\quad v=t^2/2.
$$

Take the probability proportional to $t^N R(t)\prod_{i=1}^m(1-t^{k_i})dt$ on $0<t<1$, where $N=8n,\ k_i=8a_i$ with positive integer lags $a_i$. The empty product is allowed. This is the positive auxiliary integral law in [HG-05](https://github.com/femboy2112/SUCC/blob/b4b60ef7ea8ddbe4159644bcb909517833d387f4/research/2026-12-08/interferentia_harmonic_dual_seam/OILY_LAG.md). It uses the original four-pole forcing. Changing its homogeneous seed leaves this law intact. The measurement below uses the positive square-root amplitude. A phase-dependent preparation is a separate experimental choice.

## The exact defect measures departure from the Gamma family

On $L^2((0,\infty),dy)$ take multiplication $Q=y$ and the self-adjoint generator of dilations $D=-i(y\partial_y+1/2)$. Under the unitary log-coordinate map $f\mapsto e^{x/2}f(e^x)$, $D$ is $-i\partial_x$ on $H^1(\mathbb R)$. On a common smooth core, $[D,Q]=-iQ$. Take a positive density $p$ on its open support with $\psi=\sqrt p$, finite moments as used below, square-integrable dilation derivative, and vanishing $yp,y^2p$ at its boundaries. Put $s=1+y(\log p)'$. Integration by parts gives

$$
 E s=0,\qquad E(Ys)=-E Y,\qquad D\psi=-i s\psi/2.
$$

Consequently the Robertson defect factors exactly as

$$
 \delta(p)=\operatorname{Var}(Y)\operatorname{Var}(D)-(EY)^2/4
   =\frac{\operatorname{Var}(Y)}4\left\|s-\Pi_{1,Y}s\right\|_{L^2(p)}^2 .
$$

Here $\Pi_{1,Y}$ is least-squares projection on the affine functions of $Y$. On full positive support, equality requires and suffices for $s$ to be affine almost everywhere. Solving that differential equation, normalizability gives the Gamma shape/rate family. At shape $r=m+2$, rate one, $s=r-y$, so $\operatorname{Var}Q=r,\operatorname{Var}D=r/4$. Rescaling both operators by $1/r$ gives commutator coefficient $1/r$; an independent scaling of the second operator changes this coefficient. The source does determine the dimensionless relative variance $\operatorname{Var}Y/(EY)^2=1/r$.

## Which mixed lags saturate?

Set $Y=-N\log t$. Suppose $m$ stays fixed and $a_i/n\to\lambda_i\in[0,\infty]$. Write $d_0$ for the number of zero limiting ratios. The limiting density in this coordinate is proportional to

$$
 y^{1+d_0}e^{-y}\prod_{0<\lambda_i<\infty}(1-e^{-\lambda_i y}).
$$

Its score is

$$
 s(y)=2+d_0-y+\sum_{0<\lambda_i<\infty}\frac{\lambda_i y}{e^{\lambda_i y}-1}.
$$

The summands are positive at finite $y>0$, tend to zero at infinity, and have limit one at zero. Their sum is affine only when there are no summands. Hence the limiting uncertainty saturates exactly when every lag ratio tends to zero or infinity. If all are sublinear the shape is $m+2$.

This conclusion concerns dilation derivatives as well as weak limits. To prove moment convergence, divide each lag factor $1-e^{-(a_i/n)y}$ by $\min(a_i/n,1)$. It is then bounded by $\max(1,y)$. Apart from normalization the remaining density is $y e^{-y}A_0(y/N)$, where $A_0(x)=e^{-x}R(e^{-x})/x$. This is bounded relative to $y e^{-y}$ uniformly in $N$. The finite score is $2-y+(y/N)(\log A_0)'(y/N)+\sum g((a_i/n)y)$, with $g(z)=z/(e^z-1)$. The facts that $0\le g\le1$ and $x|(\log A_0)'(x)|\le C(1+x)$ supply an integrable majorant for the required moments. The latter bound follows from the analytic expansion at zero and $R(e^{-x})\to R(0)>0$ with exponentially small derivative at infinity. Dominated convergence gives convergence of $\delta$.

For a single lag $a_1/n\to1$, $p(y)=\frac43 y(e^{-y}-e^{-2y})$. With $g=y/(e^y-1)$, direct exponential integrals give

$$
 E Y=7/3,\quad \operatorname{Var}Y=37/18,\quad
 E g=1/3,\quad E(Yg)=1/2,\quad
 E(g^2)=8\sum_{j=3}^\infty j^{-4}=8\zeta(4)-17/2.
$$

For example, the last integrand simplifies to $(4/3)y^3e^{-3y}/(1-e^{-y})$, whose positive geometric expansion integrates term by term. By the projection formula,

$$
 \boxed{\delta(p)=\frac{37\pi^4}{810}-\frac{40}{9}>0.}
$$

Strictness follows directly from the nonaffine score. This positive excess involves the ordinary convergent $\zeta(4)$.

## The fixed-lag finite-clock expansion

For fixed $k_i$ and $r=m+2$, the same integral in $Y=-N\log t$ gives density proportional to $y^{r-1}e^{-y}A(y/N)$, where

$$
 A(x)=e^{-x}\frac{R(e^{-x})}{x}\prod_i\frac{1-e^{-k_ix}}{k_ix}.
$$

Using $R(e^{-x})=x-5x^2/2+37x^3/6+O(x^4)$ and expanding each lag factor gives

$$
 \log A(x)=c_1x+c_2x^2+O(x^3),\quad
 c_1=-(7+\sum_i k_i)/2,\qquad c_2=(73+\sum_i k_i^2)/24.
$$

In the finite law the score then equals $r-y+c_1 y/N+2c_2 y^2/N^2+o_{L^2}(N^{-2})$. Least-squares projection removes the entire affine part, including the first-order correction. In the limiting Gamma law,

$$
 (I-\Pi_{1,Y})Y^2=Y^2-2(r+1)Y+r(r+1),\quad
 \|(I-\Pi_{1,Y})Y^2\|^2=2r(r+1).
$$

These identities follow from the first four Gamma moments. The finite projection converges on this polynomial because the moments converge and the limiting variance is positive. Therefore

$$
 \boxed{\lim_{n\to\infty}(8n)^4\delta_{\log}
       =2r^2(r+1)\left(\frac{73+\sum_i(8a_i)^2}{24}\right)^2.}
$$

The constant 73 here comes from the quadratic Taylor coefficient of the kernel; its numerical coincidence with a named residue prime establishes no arithmetic relation. For changing kernels, multiplication by $\exp[b(\log t)^2]$ near $t=1$, cut off smoothly away from the endpoint, shifts $c_2$ by $b$ while preserving positivity, leading tail slope, and the limiting Gamma law.

For comparison define a fresh dilation instrument in the donor's coordinate $Y=N(1-t)$. Write

$$
 B(x)=\frac{R(1-x)}{x}\prod_i\frac{1-(1-x)^{k_i}}{k_ix}.
$$

The finite density is proportional to $y^{r-1}(1-y/N)^N B(y/N)$ on $0<y<N$. The density and its first derivative vanish at its upper boundary for $N>1$, so the zero extension meets the stated domain requirements for $N=8n$. Writing $b=(\log B)'(0)$, the score is $r-y+(b y-y^2)/N+o_{L^2}(N^{-1})$. The same projection gives

$$
 \boxed{\lim_{n\to\infty}(8n)^2\delta_{\rm linear}=r^2(r+1)/2.}
$$

For the two score expansions one can restrict to $y\le C\log N$, use analytic Taylor remainders there, and take $C$ sufficiently large. For the log chart the density and squared score tail are bounded by a polynomial times $e^{-y}$. For the linear chart the score has at worst one factor $(1-y/N)^{-1}$, and the density provides $(1-y/N)^N$, bounding the tail of the squared score by a polynomial times $e^{-(1-2/N)y}$. Here $B$ and its logarithmic derivative are bounded uniformly on $[0,1]$ for fixed lags. These estimates also justify convergence of the moments used for projection.

The two powers compare observers that each implement dilation of their own displayed coordinate. Under unitary transport of the *same* observable, every variance is preserved. The distinct powers falsify invariance of the finite-clock correction under independently declaring each nonlinear display to be the dilation coordinate. Neither expansion controls the selected digit orbit.

## Phase and normalization control

A positive density alone specifies no preparation phase. If $\psi$ is replaced by $e^{i\chi(y)}\sqrt p$, then $D\psi=e^{i\chi}\sqrt p(y\chi'-is/2)$ and the Robertson defect increases by $\operatorname{Var}(Y)\operatorname{Var}(Y\chi')$. The Schrödinger covariance additionally subtracts $\operatorname{Cov}(Y,Y\chi')^2$. Thus $\chi(y)=by$ leaves the covariance-corrected bound saturated on the Gamma family, while $\chi(y)=by^2$, $b\ne0$, gives strict excess even for that bound. This exposes the phase information needed to speak about minimum uncertainty when the raw input consists only of BBP probabilities.

## A source-native measurement of the clock scale

Freeze the integer lag list, put $W(t)=R(t)\prod_i(1-t^{k_i})$ and
$Z(N)=\int_0^1 t^N W(t)\,dt$. In the common, parameter-independent coordinate $x=-\log t$, the probability density is

$$
 p_N(x)=Z(N)^{-1}e^{-Nx}e^{-x}W(e^{-x}).
$$

Real exponents $N>0$ give a differentiable interpolation of the native clocks $N=8n$. At a base $N$, use two local parameter directions in $e^\gamma p_{Ne^\eta}(e^\gamma x)$. The first moves the clock while keeping the lag labels fixed. The second compresses the endpoint coordinate while keeping the clock fixed. Their scores at zero are $q=-(Y-\mu)$ and $s=1+x\partial_x\log p_N(x)$, where $Y=Nx$, $\mu=E Y$. Differentiating $Z$ under the integral sign is justified on compact subintervals of $N>0$ by exponential tails. The score identities above give the Fisher information matrix and its determinant

$$
 I_N=\begin{pmatrix}\mathrm{Var}(Y)&\mu\\[2pt]\mu&E s^2\end{pmatrix},
 \qquad \boxed{\det I_N=4\delta_{\log}}.
$$

The Fisher matrix is a Gram matrix for the two scores. Its determinant measures their local linear independence. For the stipulated real square-root preparations, the pure-state quantum Fisher matrix equals this same matrix: $\partial_i\sqrt p=\sqrt p\,s_i/2$ and $E s_i=0$. At fixed lags all three entries tend to $r$, and the fixed-lag theorem gives the first nonzero order of its determinant. Clock variation and coordinate compression therefore approach the same statistical tangent. This statement compares infinitesimal changes. It does not require a Hamiltonian.

There is an inverse-information reading of $1/r$. In the Gamma family with shape $r$ and scale $a$, $Y/r$ estimates $a$ without bias and has relative variance $1/r$. The score for $\log a$ is $Y/a-r$, so the Fisher information in $\log a$ is $r$ and the Cramér–Rao bound for the scale $a$ is $a^2/r$, attained exactly by this estimator. For the exponential clock family, the limiting information in $\log N$ is likewise $r$. Both statements are dimensionless and refer to specified observables.

At every finite native clock the Fisher matrix has full rank. The density in $x$ vanishes with order $r-1\ge1$ at zero and is asymptotic to a positive constant times $e^{-(N+1)x}$ at infinity. A Gamma density matching its order at zero would have the extra factor $x^{r-1}$ at infinity at its exponential decay rate. The equality criterion therefore gives $\delta_{\log}>0$. In the chosen $(\eta,\gamma)$ coordinates the larger eigenvalue tends to $2r$. Since their product is $4\delta_{\log}$, the smaller eigenvalue is asymptotic to $2\delta_{\log}/r$. The fixed-lag theorem thus quantifies the loss of information in the direction that distinguishes clock variation from coordinate compression.

The repository previously derived a midpoint-partition overlap and the corresponding Fisher derivative for the four-pole forcing measure. Here the mixed-lag tail supplies its own partition, rank and adjacent-clock limit. [Earlier forcing-measure Hilbert transport, §§1–2](https://github.com/femboy2112/SUCC/blob/d163600946eaf646ce55a7775641f971fcca4929/research/2026-10-26/OILY_LOG_CLOCK_HILBERT_TRANSPORT.md)

The integer clocks admit a separate observable, the Hellinger affinity of two native tail measures in the same $t$ coordinate. Their overlap is exactly

$$
 H(n,n')=\frac{Z((N+N')/2)}{\sqrt{Z(N)Z(N')}}.
$$

The endpoint substitution and the same exponential domination as above give $Z(N)\sim\Gamma(r)(\prod_i k_i)N^{-r}$, also for real $N$. Thus $n'/n\to c>0$ gives $H(n,n')\to(2\sqrt c/(1+c))^r$. Resolving neighboring clocks requires more than this leading equivalent. With $f=\log Z$, differentiation gives $f''(N)=\mathrm{Var}_N(x)\sim r/N^2$ by convergence of the first two moments of $Y=Nx$. The centered second difference yields $\log H(n,n+1)=-8 f''(\xi_n)$ for some $\xi_n\in(N,N+8)$. Consequently

$$
 \boxed{\lim_{n\to\infty} n^2(1-H(n,n+1))=r/8,\qquad
 \frac{1}{8\lim_{n\to\infty}n^2(1-H(n,n+1))}=\frac1r.}
$$

This instrument recovers the limiting inverse information from adjacent integer clocks alone. Reusing a different lag list at each clock changes the experiment and does not satisfy the fixed-lag hypothesis.

The probe independently evaluates the overlap in the original rational BBP lane kernel. Write $P(t)=4-2t^3-t^4-t^5$, so $R(t)=P(t)/(16-t^8)$. Truncating the geometric expansion of its denominator after $L$ terms produces $Z_L(N)$, an exact rational number at integer exponents, with

$$
 (1-16^{-L})Z(N)\le Z_L(N)\le Z(N).
$$

Indeed the discarded integrand is $(t^8/16)^L$ times the original nonnegative integrand. Expanding the finite lag polynomial and using $\int_0^1 t^jdt=1/(j+1)$ evaluates every retained integral rationally. The probe brackets $H^2$ by rational arithmetic for the adjacent clocks and the $n$ to $2n$ overlap. Its separate quadrature of the score uses floating-point arithmetic.
