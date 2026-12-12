# Which crossings survive at infinity?

**ITC-1 through ITC-3 · PROVED LOCAL.** A single observer can carry one transverse Jacobi field through all its focal points. Record *where* successive crossings occur. A weighted test of these events characterizes normality even for normal tapes with long sparse locks. The construction also gives a counterexample to deciding normality by finite total affine exposure. All claims concern the prescribed classical action and acquisition rules of [IR-1/2](RAIL.md).

## ITC-1 · One field, nested frequency caps

Use one fixed real seed $s$ for the [four-pole recurrence](ARITHMETIC.md), completed initial point $a=\{\pi/16+s\}$ and completed orbit $z_n=\{16^n a\}$. The readings are the raw $x_n$ or the snapped $v_n=\lfloor H_n x_n\rfloor/H_n$ throughout. At $s=0$ the target is base-16 normality of $\pi$. Fix $\kappa,\ell,g$ as in IR-1/2, in particular $g>0$. For $B=2^j$, $j\ge4$, $L_j=\lfloor j/2\rfloor$, define

$$
E_{j,D}=\sum_{\substack{1\le h\le j\\16\nmid h}}2^{-h}
            \sum_{1\le d<D} E_d(h),\qquad 2\le D\le L_j .
$$

These are nested caps of precisely the [IB-1](BANDS.md) banks with their original clock pairs. In each log window $\tau=\log(u/(2B))\in[0,\log 2]$ execute one IR-1 cycle per cap, in increasing order, with respective widths

$$
w_D=\frac{\log 2}{D(D+1)},\qquad
\sum_{D=m}^{L}\frac1{D(D+1)}
=\frac1m-\frac1{L+1}\quad(2\le m\le L).
$$

Leave the remaining time idle except for the clock. The same input records are available for each reversible pass. In each cycle use its own parameter $t=(\tau-\tau_{\rm start})/w_D\in[0,1]$, with identical smooth profiles constant near every join. Fix a closed turn interval $J\subset(0,1)$ with nonconstant excursion $x(t)$ as in IR-1. The inverse preparation restores the apparatus to vacuum after each cell. **Never restart the Jacobi field.**

With the IR-2 metric and $R''=-VR$, take *any* nontrivial real solution, including $R(1)=R'(1)=1$. Flag the cell if $R$ has at least two distinct zeros during $J$. Put

$$
P_j=\sum_{D=2}^{L_j}\frac{\mathbf1_{\rm flagged}(j,D)}{D(D+1)}.
$$

Then, for each allowed choice of parameters and field,

$$
\boxed{\quad a\text{ is normal in base }16\quad\Longleftrightarrow\quad P_j\to0.\quad}
$$

**Optical calibration.** Write $Y=R/\sqrt u$. Differentiation in $\log u$ gives $Y_{\log u,\log u}+(u^2 V-1/4)Y=0$. Hence on the turn,

$$
Y_{tt}+q(t)Y=0,\qquad
q(t)=A E_{j,D}x'(t)^2-cw_D^2,\quad
A=\kappa g^2/(2\pi^2),\quad c=1/4-\kappa\ell^2/2>0.
$$

For any $\omega>0$, write $(Y,Y_t/\omega)=r(\sin\theta,\cos\theta)$ with continuous lifted angle. Uniqueness gives $r>0$, and
$\theta'=\omega\cos^2\theta+(q/\omega)\sin^2\theta$. Every crossing of $\pi\mathbb Z$ is forward. If $\sup_J q<\pi^2$, choose $\omega<\pi$ with $\omega^2\ge\sup_J q$. Then $\theta'\le\omega$, precluding two zeros on $J$. Conversely choose a subinterval of length $b>0$ with $|x'|\ge p>0$. Taking $\omega=3\pi/b$ forces at least two interior zeros there whenever

$$
E_{j,D}\ge H=\frac{(3\pi/b)^2+c(\log 2)^2}{A p^2},
$$

since $\theta'\ge\omega$ throughout that subinterval. Both controls are independent of incoming phase, preparation history and early focusing.

**Normal input.** Every fixed Fourier coefficient at nonzero frequency tends to zero on the shells by prefix subtraction and the vanishing completion errors. For fixed $D$, each $h$ contributes at most $2^{-h}(3^{D-1}-1)$, so $E_{j,D}\to0$. Each fixed flag therefore eventually vanishes. The telescoping tail above proves $P_j\to0$ without any convergence rate.

## ITC-2 · Quantitative converse and exposure

If the orbit is nonnormal, some fixed primitive $h>0$ has $|W_B(h)|\ge\delta>0$ on arbitrarily late dyadic shells. Indeed, vanishing for primitive modes gives all modes by a fixed clock shift. Dyadic prefix limits then give the full result by the domination argument of [MI-2](MIRROR.md).

Use [IB-1](BANDS.md) with threshold $\delta/2$ at a large **fixed** depth $L=D_0$. Choose $D_0\ge3$ such that

$$
\delta D_0\ge8,\qquad
(D_0+1)e^{-\delta^2 D_0/8}\le\delta^2/16,\qquad
2^{-h}\delta^4 e^{\delta^2 D_0/24}/128>H.
$$

Such a choice is possible with
$D_0=O(\delta^{-2}[1+h+\log(1/\delta)+\log_+ H])$
by increasing the absolute multiplier, where $\log_+ H=\max(0,\log H)$. The transport and shift errors vanish at this fixed depth. On all sufficiently late witnesses the IB-1 left side is at least $r=\delta^2/8$ and every $\lambda_d\ge\delta^2 D_0/24$. At least one span has $\sqrt{2E_d}e^{-\lambda_d/2}\ge r$ since the placement weights sum to less than $1/2$. Thus $E_{j,D_0}>H$. Every larger cap in the same window also triggers. Along these witnesses,

$$
P_j\ge 1/D_0-1/(L_j+1),\qquad \limsup_j P_j\ge1/D_0 .
$$

**Finite affine exposure for every tape.** The bound $E_{j,D}\le3^{D-1}-1$ uses only unit phasors. On each cycle the ray stress satisfies $Q_{\tau\tau}\le C(1+E_{j,D})/w_D^2$ by IR-1 including every preparation and reversal. As $du=u\,d\tau$ and $Q_{uu}=Q_{\tau\tau}/u^2$,

$$
\int_{2B}^{4B} V\,du
\le \frac{C'}{B}\left(1+\sum_{D=2}^{L_j}\frac{3^{D-1}}{w_D}\right)
\ll 2^{-j}(1+j^2\,3^{\lfloor j/2\rfloor}).
$$

The series converges since $\sqrt3<2$. This proves finite integrated null stress along the central ray and, by constant affine rescaling of $u$, on every future ray crossing these windows. Constant-$u$ tangents have zero null-field contraction. Each bounded interval contains finitely many smooth cycles, so IR-2 still proves completeness. The plane fronts have infinite transverse extent. Gate synthesis, acquisition and precision remain external assumptions.

The lock $s=-\pi/16$ passes this exposure bound and triggers persistent flags. The [IB-3 sparse-patch normal tape](BANDS.md) has vanishing flag mass, even though its deepest caps force repeated crossings on exceptional shells. The discriminator measures the weighted distribution of crossings across resolutions.

## ITC-3 · Why eventual absence alone cannot work universally

For context, Ki and Linton proved the stronger descriptive classification of fixed-base normality as $\Pi^0_3$-complete, summarized by [Becher, final slide](https://staff.dc.uba.ar/becher/talks/dm.pdf). Here is a direct argument for the obstruction needed here.

Give hexadecimal tapes the finite-prefix topology, optionally deleting any countable exceptional set. Consider a nontrivial scalar Jacobi solution varying continuously with the tape at each finite time, with continuous ODE coefficients in time. Having finitely many future zeros is equivalent to

$$
\exists n\in\mathbb N,\ \sigma\in\{-1,1\}\quad
\forall t\in\mathbb Q,\ t\ge n:\quad \sigma R(t)\ge0 .
$$

Zeros are isolated and simple by uniqueness. This event is $F_\sigma$, a countable union of relatively closed sets. Allowing an existential gain $0<g\le1$ preserves this conclusion under joint continuity by projecting closed conditions over compact intervals $[1/m,1]$. The hypothesis concerns the actual chosen paths. Snapping alone has only countably many threshold tapes because each finite clock has finitely many preimages of its grid boundaries. Other discontinuous control choices need their own check.

Suppose normal tapes in the remaining domain formed $\bigcup_n C_n$ with each $C_n$ relatively closed. Fix a normal baseline. Such tapes exist by taking independent uniform digits and applying the strong law on each disjoint alignment of every finite word. At stage $n\ge1$, extend the current prefix using the baseline positions, forcing zeros at multiples of $n+1$ and allowing arbitrary digits at positions $1\bmod(n+1)$. There are uncountably many tentative extensions, all nonnormal since a run of $n+1$ ones is eventually impossible. Choose one outside the exceptional set. Keep a strictly longer finite prefix of length at least $n^2$ excluding $C_n$ within the domain and excluding the next exceptional tape, if any.

The limiting tape lies in the domain and avoids every $C_n$. Yet after any fixed stage $k$, the changes through position $m$ number at most $2m/(k+1)+2(\sqrt m+1)$ beyond the fixed prefix, by counting two residue classes per subsequent segment. Their density is zero on sending $k$ to infinity. Each edit affects at most the word length many starts, so normality survives. This contradiction proves the claim.

**Checking the hypothesis for these gates.** For clock $n$ the identity $U_n(s)=U_n(0)+16^n s$ gives exactly $16^n H_n$ snapping thresholds modulo one, the solutions to $16^n H_n s\equiv-H_n U_n(0)\pmod 1$. Here $H_n$ is the odd lcm of IA-1. Away from their countable union every finite snapped program is locally constant if its interpolation depends only on its finite records. For raw readings use principal phase representatives in the diagonal input stage and fixed logarithms for the record-independent steps. Each phase cut $\sigma k x_n\equiv1/2\pmod1$ likewise removes only finitely many seeds per label. The remaining finite-time transfer matrices are continuous by the integral equation for the linear ODE. Each exceptional real has at most two digit representations. Deleting these tapes is for the topological obstruction only. ITC-1 and ITC-2 hold on the thresholds themselves with the declared rounding.

The obstruction applies to universal continuous scalar tests. It leaves open a source-specific bound for the original seed. A decisive next estimate would force the flag mass to vanish there while retaining the actual signed pair in every factor.
