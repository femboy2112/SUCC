# ST19–ST22 · From the Gaussian vacuum to every certified hexadecimal digit

**Question.** Can one start with a Gaussian Hamiltonian having no BBP coefficients, recover $\pi$ as an energy response, and transport that same response to the actual four-pole program? Yes. Does the Gaussian law force normality of the output? The last step still needs a selected arithmetic estimate. All units, preparations and couplings below are model assumptions. There is no claim that a laboratory vacuum implements this apparatus.

## ST19 · A point contact with no programmed BBP spectrum

Use dimensionless units. Let $A=\partial_x+x$ and

$$
 H_{\rm osc}=\tfrac12 A^*A,\quad
 K=1+H_{\rm osc}=\tfrac12(-\partial_x^2+x^2+1),\qquad
 \psi_0(x)=Z^{-1/2} e^{-x^2/2},\quad Z=\int_{\mathbb R}e^{-x^2}dx .
$$

By factorization $H_{\rm osc}\ge0$ and $A\psi_0=0$. Take an auxiliary two-state label. In the lower channel use $H_{\rm osc}$, in the upper channel use $K$. Couple only the lower vacuum amplitude $a=\langle\psi_0,f_{\rm low}\rangle$ to the upper wavefunction at zero. The rest of the lower channel stays decoupled. The interacting quadratic form is

$$
 \mathcal Q_u(a,f)=\langle f,K f\rangle-2u\,\mathrm{Re}(\overline a f(0))
$$

on $\mathbb C\oplus\{f\in H^1(\mathbb R):xf\in L^2\}$. Equivalently the lower state is a single reference level of energy zero. Its normalization uses the abstract unit ket. The oscillator coefficients, contact position and strength require no numeric value of $\pi$. Each off-diagonal direction has rank one. Their symmetric sum has form rank two. Point evaluation is understood **as a form**. In one dimension $|f(0)|^2\le2\|f\|_2\|f'\|_2$ by integration and Cauchy. The form is closed and bounded below since adding a sufficiently large multiple of the norm squared makes it equivalent to $|a|^2+\langle f,K f\rangle$. The latter is the complete weighted Sobolev norm up to constants.

Let $E(u)$ be its ground energy. Then

$$
 \boxed{ E(0)=0,\qquad E''(0)=-Z,\qquad [E''(0)]^2=\pi. }
$$

Here is a direct solution. The Green representative of evaluation at zero is

$$
 g(x)=e^{x^2/2}\int_{|x|}^\infty e^{-t^2}\,dt .
$$

It belongs to the form domain by the Gaussian tail bound $\int_r^\infty e^{-t^2}dt\le e^{-r^2}/(2r)$ for $r>0$ and the derivative formula. Away from zero $g''=(1+x^2)g$, and $g'(0+)-g'(0-)=-2$. Thus $Kg=\delta_0$ weakly and $g(0)=Z/2$. For $s\ge0$ let $g_s=(K+s)^{-1}\delta_0$, $G(s)=g_s(0)$. Near zero $g_s=(I+sK^{-1})^{-1}g$ has a convergent power series in the form norm since $K\ge1$. Equivalently invert the bounded form $\langle f_1,f_2\rangle_{L^2}$ in the $K$ inner product by a geometric series. Completing the square gives

$$
 \mathcal Q_u+s(|a|^2+\|f\|^2)
 =\|f-u a g_s\|_{K+s}^2+(s-u^2G(s))|a|^2 .
$$

The implicit equation $s=u^2G(s)$ has an analytic solution near zero with $s=u^2Z/2+O(u^4)\ge0$. At that $s$ the form is nonnegative after shifting and equality is attained. Hence $E(u)=-s$. The untouched lower modes are nonnegative. This proves the curvature. As a finite-field guard, $0\le G(0)-G(s)\le sG(0)$ by comparing the $K+s$ and $K$ norms of evaluation. Thus $0\le G(0)+E(u)/u^2\le u^2G(0)^2$ on this branch for $u\ne0$.

Ground energy at zero field has no sampling variance in the vacuum. A position measurement of each freshly prepared lower oscillator instead has density $e^{-x^2}/Z$. Its sign is fair. Product preparations give actual independent samples in this model. Reusing a measured state is an additional dynamical assumption.

## ST20 · The response measure itself splits into BBP layers

The product of two copies of the **value at zero** of the Green representative is a pair of half-line integrals

$$
 G(0)^2=\int_{X,Y>0}\exp(-X^2-Y^2)\,dX\,dY .
$$

Record the ordering, let $M=\max(X,Y)$, $x=1-\min(X,Y)/M$, $z=X^2+Y^2$. Each triangle has Jacobian $M$ in $(M,x)$. Summing the two orders gives

$$
 e^{-z}q(x)\,dx\,dz,\qquad q(x)=\frac1{1+(1-x)^2}.
$$

The integral is $\int_0^1 q(x)dx=\arctan(1)=\pi/4$, proving the remaining identity of ST19 and the Gaussian integral without assuming its normalization. Set $u=q(x)e^{-z}$. This carries the unnormalized positive measure exactly onto **Lebesgue measure below the disk graph** $0<u<q(x)$. The ordering is an auxiliary fair bit. Applied to absolute values of two normalized vacuum readings, this produces the corresponding conditional probability law. The missing mass factor $G(0)^2$ is supplied by the response. A probability sampler alone cannot recover the absolute normalization by declaring every input a hit.

Now use the rational strip exchange of [ST1](FOLD.md) on this very graph, then mark the height by ST2. Denote the pulled-back region of layer $k$ by $\mathcal A_k$. Every definition of this partition is independent of $Z$ and of digits of $\pi$. The following identity holds for **every bounded complex sequence** $(\lambda_k)$:

$$
 \boxed{\displaystyle
 \frac14\int_{X,Y>0} e^{-X^2-Y^2}
       \sum_{k\ge0}\lambda_k1_{\mathcal A_k}(X,Y)\,dX\,dY
 =\sum_{k\ge0}\lambda_k\,16^{-k-1}t_k .}
$$

Here $t_k=4/(8k+1)-2/(8k+4)-1/(8k+5)-1/(8k+6)$. This follows by change of variables and integration of $16^{-k}t^{8k}(1-t^3/2-t^4/4-t^5/4)$ on each layer. Absolute convergence follows from the finite Gaussian mass. The masks can select one layer, a prefix, or a signed perturbation. The location of the BBP structure is explicit. The oscillator supplies the Gaussian response. The readout supplies the rational mirror and the choice of radix.

**Causal intervention.** Use a nonnegative bounded multiplicative weight in the last integral, piecewise constant $\lambda_k$ in the marked regions. Changing one weight from 1 to 0 suppresses precisely $16^{-k-1}t_k$ in the response readout. The weight acts on the pair of paths, downstream of the Green calculation. It is not generally the square of a filter on a single oscillator. In [VC1–3](VACUUM.md) an independent discrete realization places these same factors in the gaps and forcing amplitudes. Disabling rows there really does change the Hamiltonian. Both readouts agree for all nonnegative bounded masks by scaling the discrete amplitudes by $\sqrt{\lambda_k}$. Signed masks follow by subtraction. These two realizations share the BBP arithmetic, so agreement is a check on the maps and units.

## ST21 · A finite certificate for every requested digit

Use the prefix mask $k<n$. Its value is $S_n=b^{-n}U_n$, $b=16$, exactly the integer-arithmetic recurrence in ST4. Thus

$$
 S_n < \alpha=\frac{[E''(0)]^2}{16}=\frac{\pi}{16}
 < S_n+\frac{b^{-n}}{(8n+1)^2}.
$$

Both endpoints are rational. In SUCC the instruction advances $U_{n+1}=bU_n+t_n$. In FUCC this reads the partial Green mass. CUCC can store the numerator, denominator, clock, and target as unbounded integer registers and compare by cross multiplication. These operations need only loops, copying with scratch space, increment, and guarded decrement as in [#892](https://github.com/femboy2112/SUCC/pull/892). This is a mathematical program. Fixed hardware capacity and a bound on physical measurement precision are additional constraints.

For a requested $m\ge1$, multiply both endpoints by $b^m$. When their floors agree, return that integer in hexadecimal, zero-padded to $m$ places. It gives the leading 3 and $m-1$ fractional hex digits of $\pi$. Otherwise advance $n$. For each fixed $m$ this halts because the interval shrinks to a point off the grid. For completeness, if $\pi=a/d$ were rational, the polynomial $f(x)=x^r(a-dx)^r/r!$ has integer derivatives at 0 and at $\pi$ by expansion and symmetry. Put $F=f-f''+f^{(4)}-\cdots$ through termination. Integrating $(F'\sin x-F\cos x)'=f\sin x$ from 0 to $\pi$ gives a positive integer $F(0)+F(\pi)$ bounded by $\pi(a^2/(4d))^r/r!\to0$, impossible. This is [Niven's classical irrationality argument](https://doi.org/10.1090/S0002-9904-1947-08821-2).

Thus the quantifiers are $\forall m\ \exists n(m)<\infty$. The proof never assumes any digit frequencies, an executed infinite computation, or infinitely accurate experimental data. An alternative using actual independent vacuum signs as the input to [LM1–3](LAMINA.md) has the same conclusion. Its signed tape approximation $M_n$ lies within $b^{-n}(1+(8n+1)^{-2})$ of $\alpha$ for every seed, so test the floors of the enlarged interval. Each finite read terminates almost surely. Countable intersection gives one probability-one event on which **all** requested digits eventually certify. The radix clock and sparse corrections are essential. The iid input by itself does not select the digits.

[gaussian.py](gaussian.py) implements the rational interval program and the common-seed tape formula. A second certificate integrates the **original half-line Gaussian** by rational Taylor bounds on a finite interval with rigorous tails. It compares floors and response intervals without using any stored digits, trigonometric constants, or a second copy of the BBP series.

## ST22 · Where an attempted normality proof changes quantifiers

A regulated family exhibits the selection issue even with the very same oscillator. Replace the point coupling $u$ by $c u$, $1<c<2$. Then the curvature is $-c^2 Z$ and the scaled susceptibility is $a(c)=c^4\pi/16$. The first $m$ digits of $a(c)$ can all be made specific by calculating $c$ accurately enough away from endpoints. For Lebesgue almost every $c$ the fractional part is normal. Indeed under uniform circle measure the probability of each length-$m$ digit cylinder is $16^{-m}$, so digits are iid. Splitting starting positions by residue modulo block length and applying the bounded strong law proves all block frequencies simultaneously. The strictly positive derivative of $a$ on this interval gives a Lipschitz inverse and pulls back the exceptional null set to a null set, splitting at integer crossings. Yet in every such interval there are also gains giving terminating outputs, by continuity and density. This is an ensemble statement. The gain $c=1$ was specified before the experiment.

To connect the oscillator to the continuation experiment, take signs of fresh independent position measurements, group by fours and feed the split ST11 circuit. Use independent continuations in different cells. Its noise has a Gaussian local law at **every** large depth by [ST15–16](RESONANCE.md). The equality of accepted masses in ST20 alone would not transport this conditional law, as ST13 demonstrates. At the nonzero reciprocal lattice points its centered characteristic function equals the selected phase. ST17 controls the shape of each peak while leaving the average of its complex phase open. ST18 supplies terminating and normal controls with the same Gaussian limit. Any claimed last step must distinguish these controls by exploiting the unmodified coefficients. Neither the coupling nor the ability to compute every digit makes that step automatic.
