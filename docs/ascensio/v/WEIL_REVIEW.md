# Ascensio V · Signed-form and RM-05 review

This review uses Ascensio IV commit `52ae61d28721afcf42dc6316aaab008d1ef2da91` and the Ascensio V intake at `9ed5bf31c3c5568067e5f455978c0e50a924e8f6`. The finite statements apply to declared signed forms. The analytic certificate addresses the conductor-one form on a fixed full support length and on shorter supports by containment. [Ascensio V Weil workstream](https://github.com/femboy2112/SUCC/blob/9ed5bf31c3c5568067e5f455978c0e50a924e8f6/docs/ascensio/v/WEIL.md)

## Finite signed reports

Let $W$ be a real symmetric or complex Hermitian form, and let $q:V\to Y$ be linear. For $h\in\ker q$, the inputs $x$ and $x+th$ give the same report at every scalar $t$. Constancy of $W(x+th,x+th)$ in real $t$ gives $W(h,h)=0$ and $\Re W(x,h)=0$. In the complex case use $ih$ as well to get the imaginary part. Thus quadratic energy descends exactly when $\ker q\subseteq\operatorname{rad}W$. When this holds, the bilinear or sesquilinear form also descends uniquely on $q(V)$. Vanishing self-energy of every hidden input tests the invisible block. Polarization against arbitrary $x$ tests the mixed terms.

For a Hermitian matrix $\begin{pmatrix}K&B\\ B^*&D\end{pmatrix}$, positivity implies $K\succeq0$ by restriction. If $u\in\ker K$ and $u^*Bv\ne0$, scaling and rephasing $u$ at fixed $v$ makes the quadratic value arbitrarily negative. Hence positivity also requires $\operatorname{ran} B\subseteq\operatorname{ran} K$. When this holds, solve $KX=B$ and set $S=D-B^*X$. Different solutions differ by a map into $\ker K$, annihilated by $B^*$, so they give the same $S$. Exact square completion gives

$$
Q(x,y)=(x+Xy)^*K(x+Xy)+y^*Sy .
$$

The three gates $K\succeq0$, $\operatorname{ran}B\subseteq\operatorname{ran}K$ and $S\succeq0$ are equivalent to full positivity. This identifies $S$ with the pseudoinverse expression and allows exact rational verification through the solution $X$.

The source-tagged rational implementation emits an equal-report pair with different energies, a ray for an unbounded fiber, or a rational range solution with the exact Schur matrix. The adapter exercises these entry points on the first-coordinate observer. In hidden-first convention $K=0,B=1,D=1$, the inputs $(-1,1)$ and $(0,1)$ give the same report and values $-1$ and $1$. Dropping the mixed entry changes both descent and positivity verdicts. With $K=\operatorname{diag}(2,0)$ and $B=(2,0)^\top$, taking $D=3$ or $D=1$ gives valid range in both cases and Schur values $1$ and $-1$ respectively. [Observer Schur implementation at its origin](https://github.com/femboy2112/SUCC/blob/a50d939f7ad7b21b88b2b75085d1b39b9eb93365/observational_succ/observer_schur.py)

## RM-05 analytic lift

Use $L=139/100$ for full length, $I=[-L/2,L/2]$, torus period $P=6$, and half-density weights $w_{p,k}=\log(p)p^{-k/2}$. The exact active prime powers are $2,3,4$, since $\log 4<L<\log 5$. The line shifts and their torus versions have equal quadratic values on the isometric zero extension because $P>2L$ and active lengths are smaller than $L$. The inactive shifts are zero on the actual support and are omitted before periodization. The $6$ mutation lies outside this aperture and is active at $9/5$. The $p^{-k}$ half-density mutation strictly reduces every weight.

Write $a_j=2j+1/2$. The positive Gamma rung on the line is $(2/a_j)I$ minus convolution by $\exp(-a_j|x|)$. The periodic version has multiplier $2t_n^2/[a_j(a_j^2+t_n^2)]$ at $t_n=2\pi n/P$. For $x,y\in I$, the periodic exponential kernel adds

$$
\frac{2e^{-a_jP}}{1-e^{-a_jP}}\cosh(a_j(x-y)).
$$

The rung subtracts the exponential kernel, so the line form equals the torus form plus this image term. The sum of the two pole products has kernel $2\cosh((x-y)/2)$, which combines with the $j=0$ image. With $u_j=\sqrt 2\cosh(a_jx)$ and $v_j=\sqrt 2\sinh(a_jx)$, the resulting bank contains $u_j u_j^*-v_j v_j^*$ with first coefficient $(1-e^{-P/2})^{-1}$ and subsequent coefficients $e^{-a_jP}/(1-e^{-a_jP})$. The constant term in the Gamma multiplier is $-\gamma_E-\pi/2-3\log 2-\log\pi$.

The image series is absolutely summable in operator norm on $L^2(I)$ by bounding each kernel by $2e^{-a_j(P-L)}/(1-e^{-a_jP})$. For any supported $L^2$ input, the partial sums of the two positive Gamma ladders increase and differ by a convergent bounded image expression. They define the same finite-energy domain under zero extension, and their form identity follows by monotone convergence directly on that domain. Smooth supported tests belong to this domain. Reflection commutes with the full form. The remaining even images after the first four are positive. The omitted odd images require a negative operator-norm debit. On the two-moment-zero tests in the campaign, the pole products vanish in the original line expression. [FS-03](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/research/2026-12-16/principia_frobenii_scaling_site/MANUSCRIPT.md) · [AM-03/04](https://github.com/femboy2112/SUCC/blob/9d13057bbcd873ec7576dab6d8c04ea8ce2aa432/research/2026-12-16/principia_activationis_multiclock/MANUSCRIPT.md)

The signed Fourier diagonal is

$$
D_n=\gamma(t_n)-2\sum_{p,k}w_{p,k}\cos(t_n k\log p).
$$

For $|n|\ge3300$, monotonicity of the ladder gives $D_n\ge\gamma(t_{3300})-2\sum w_{p,k}>13/4$. At the remaining indices choose outward upper enclosures of $(13/4-D_n)_+$. Parseval on the entire zero extension bounds the diagonal below by $(13/4)I$ minus this finite deficit bank. Restricted cosines and sines have their actual nonorthogonal Gram entries. With $\eta_{\mathrm{even}}=0$, $\eta_{\mathrm{odd}}=10^{-16}$, $g=10^{-14}$, and $A=13/4-\eta-g$, the lower form is

$$
Q(f,f)-g\|f\|_2^2\ \ge\ \langle f,(H-VV^*)f\rangle,\qquad H=AI+UU^* .
$$

Here $U,V$ synthesize the retained positive and negative banks in the corresponding parity. Woodbury gives $S=I-V^*H^{-1}V$ in the finite negative-bank coordinates. This is the interval Schur matrix checked in RM-05. [RM-01/04/05 at the source commit](https://github.com/femboy2112/SUCC/blob/9969708741c8dc1da95605161d5696464e7faa7e/research/2026-12-16/principia_renormalisationis_multiclock/MANUSCRIPT.md)

## Independent arithmetic checks

- The rational tail calculation imports no repository code. It uses alternating Machin bounds for $\pi$, positive atanh sums with geometric tail bounds for logarithms and $H_{32}-\log 32-1/66$ as an upper bound on $\gamma_E$. It evaluates the first 64 Gamma rungs from below at rational frequency 3455, below $1100\pi$. The positive decreasing summand at $a=257/2$ bounds the remaining ladder from below by half of its integral, $\tfrac12\log(1+3455^2/a^2)$. This gives $\gamma(t_{3300})-2\sum w_{p,k}>167/50>13/4$, using $1/\sqrt 2<71/100$ and $1/\sqrt 3<58/100$.
- The omitted image norm is bounded above by $139/3696640000000000000<10^{-16}$. The first omitted exponent satisfies $a_4(P-L)>39$. The degree-eight exponential partial sum gives $e^3>20$, and each denominator factor in the geometric bound exceeds $19/20$.
- The residual recomputation uses the donor's directed intervals and a fresh NumPy factor proposal, followed by direct Python integer scalar dot products for every matrix entry and exact integer row sums. The successful test used Python 3.12.14, NumPy 2.3.5, and one OpenBLAS thread. The scalar dots give an implementation independent of the donor's limb multiplication. This verifier shares the donor interval generator. Both zero factors fail by a diagonal entry alone. The source interval construction uses outward dyadic arithmetic, positive pivot enclosures, trigonometric Taylor remainder bounds, and Euler–Maclaurin control. [Pinned checker](https://github.com/femboy2112/SUCC/blob/9969708741c8dc1da95605161d5696464e7faa7e/research/2026-12-16/principia_renormalisationis_multiclock/certificate.py) · [Pinned receipt](https://github.com/femboy2112/SUCC/blob/9969708741c8dc1da95605161d5696464e7faa7e/research/2026-12-16/principia_renormalisationis_multiclock/certificate.json)

| Parity | Dimension | Independently recovered exact residual bound |
|---|---:|---:|
| Even | 337 | $1642772058695916427/324518553658426726783156020576256$ |
| Odd | 340 | $246192446310316695/40564819207303340847894502572032$ |

The certificate receipt has SHA-256 `a03198458ea4ce474e26048bfe6bea0ec60e43e85efef114cb12dd3c6f0e104b`. The one-image even negative Rayleigh witness in that receipt rejects the one-image lower model. The four-image certificate has a separate matrix. The matched non-Euler result in the receipt concerns the donor cubic radius-one control, a separate aperture.

## Fixed-aperture reserve

The reserved matrix margin is $\delta=5\cdot10^{-14}$. If $\rho$ is the certified maximum residual row sum, self-adjointness gives $S\succeq(\delta-\rho)I$. The two exact residuals give $S\succeq sI$ with $s=439/10^{16}=4.39\cdot10^{-14}$. Write $C=H^{-1/2}V$. Then $C^*C=I-S\preceq (1-s)I$, so $\|C^*z\|^2\le(1-s)\|z\|^2$ on the full supported parity space. Consequently,

$$
H-VV^*\succeq sH\succeq sA I .
$$

Both choices of $A$ exceed $16/5$. Thus on the RM-05 finite Gamma-energy domain of full length $139/100$ the certificate proves

$$
Q(f,f)\ \ge\bigl(g+(16/5)s\bigr)\|f\|_2^2
\ \ge\ (1.5\cdot10^{-13})\|f\|_2^2 .
$$

Every shorter translated interval is included by containment. Translation preserves the Gamma and prime parts and multiplies the two pole charges by reciprocal factors. A [fresh directed certificate](WEIL_APERTURE.md) certifies length $7/5$ with the same lower bound and length $147/100$ with lower bound $1.31\cdot10^{-14}\lVert f\rVert_2^2$. The reduced-gap check reaches $3/2$ with lower bound $2.55\cdot10^{-16}\lVert f\rVert_2^2$ and retains an exact failure of the original-gap lower model there. Changing the active bank still requires new signed source estimates. Cofinal positivity remains open.

From an installed clean checkout run the finite signed-form controls, rational tail calculation and direct residual recomputation. Use `--match-recorded` with the recorded NumPy configuration to request exact agreement with the saved residual fractions. A new factor proposal is assessed by the same exact row-sum margin.

~~~sh
python docs/integration/ascensio_v/signed_weil.py
python docs/integration/ascensio_v/weil_tail.py
OPENBLAS_NUM_THREADS=1 python docs/integration/ascensio_v/weil_residual.py
~~~
