# The degree-five mirror and the BBP half-center

## The missing lanes and the one-step shift

Use the literal numerator polynomials from #707–710. A coefficient of degree
$k$ occupies denominator lane $j=k+1$. Put $x=t/\sqrt2$ and
$\rho=1/\sqrt2$. This scale moves the positive pole of the eight-lane
denominator to $x=1$. In this coordinate the numerators are

$$
p(x)=4-4\sqrt2 x^3-4x^4-4\sqrt2 x^5,\qquad
q(x)=4\sqrt2 x+4x^2+4\sqrt2 x^3-4x^6.
$$

For any polynomial of degree at most five put $R_5p(x)=x^5p(1/x)$.
The following identities hold coefficient by coefficient:

$$
q=-x R_5p,\qquad R_5^2p=p,\qquad
h_p(1/x)=-x^3h_{R_5p}(x)=x^2 h_q(x),\quad
h_f(x)=\frac{f(x)}{1-x^8}.
$$

The first identity explains both operations in the author's intuition. The
degree reversal reflects about **exponent $5/2$** and pairs exponents
$0\leftrightarrow5,1\leftrightarrow4,2\leftrightarrow3$. Its image supplies
exactly the missing first and second exponents, corresponding to lanes 2 and 3.
One further multiplication by $-x$ produces the genuine complementary chart.
Thus the actual exchange is $k\mapsto6-k$ or $j\mapsto8-j$.
Its fixed lane 4 carries opposite signs in the two charts.
The physical address reflection acts *within each octave* in this description.
A global reversal of a finite string also reverses octave order, as below.
The normalized source support and its degree-five mirror intersect at
exponents 0 and 5 and together occupy every exponent from 0 through 5.

In the physical $t$ coordinate the identity is
$Q(t)=-(t^6/8)P(2/t)$. Write $K_W(t)=W(t)/(16-t^8)$.
Then $K_P(2/t)(2/t^2)=K_Q(t)$. The reciprocal image of the physical
integration interval $(0,1]$ is $[2,\infty)$. Hence
$$
\int_0^1 K_Q(t)dt=\int_2^\infty K_P(t)dt=\pi/16.
$$
Reciprocity alone relates two different intervals. The equality of the
two interior periods additionally uses the zero-period identity of #707.

### Literal finite octaves

For $N\ge1$ let $H_{f,N}(x)=f(x)\sum_{n=0}^{N-1}x^{8n}$. Reversing
that finite geometric series gives the exact Laurent identity
$$
H_{q,N}(x)=-x^{8N-2}H_{p,N}(1/x).
$$
Thus the literal partial computation of #710 satisfies
$$
\alpha_N^Q=\frac{\sqrt2}{16}\int_0^\rho H_{q,N}(x)dx
=-\frac{\sqrt2}{16}\int_{1/\rho}^{\infty}y^{-8N}H_{p,N}(y)dy.
$$
The exterior weight depends on the cutoff. Each exterior integral converges
because the highest exterior exponent is $-3$. This finite identity does
not identify the two interior partial sums. For example the direct single-octave
values are $\alpha_1^P=47/240$ and $\alpha_1^Q=65/336$.

## A reciprocal Mellin transform with a provable simple zero at one half

For a polynomial $f=\sum_{k=0}^5 f_k x^k$, define
$M_f(s)=\mathrm{PV}\int_0^\infty x^s h_f(x)dx$ initially for
$-1<\Re s<2$. Use symmetric logarithmic excision about $x=1$.
Inverting the exterior integral gives
$$
M_f(s)=\int_0^1
\frac{x^s f(x)-x^{1-s}R_5 f(x)}{1-x^8}\,dx
=-M_{R_5 f}(1-s).
$$
The folded integrand extends continuously through $x=1$. Integrable
power-log bounds at zero on compact substrips justify holomorphy and
differentiation. The exponent $1-s=8-5-2-s$ comes from the denominator
degree, reversal degree and inversion Jacobian with the convention $x^s dx$.
For the actual pair $M_p(s)=M_q(-s)$, wherever the integrals on the two
sides exist. Changing the Mellin convention translates these coordinates.

Put $b=R_5p=-q/x$, $E=M_{p-b}$, and $O=M_{p+b}$. These linear
combinations are explicitly determined by the two authenticated charts.
They obey $E(1-s)=E(s)$ and $O(1-s)=-O(s)$. More precisely:

* $h_{p-b}=B(x)/(1+x+\cdots+x^7)>0$ for positive real $x$.
  In ascending order the coefficients of $B$ are
  $4+4\sqrt2,8+4\sqrt2,8+8\sqrt2,8+4\sqrt2,4+4\sqrt2$.
  The folded even integral has factor $x^s+x^{1-s}$. Hence $E(1/2)>0$
  and $E$ has its unique real minimum in the convergence strip at $1/2$
  by strict positivity of its second derivative.
* The coefficients of $c=p+b$ are
  $4-4\sqrt2,-4,-4\sqrt2,-4\sqrt2,-4,4-4\sqrt2$, all strictly negative.
  The folded odd integral has factor $x^s-x^{1-s}$. In particular
  $O'(1/2)=2\int_0^1 x^{1/2}\log(x) h_c(x)dx>0$.
  The half-center is a simple zero with an authenticated orientation.

**Full zero geometry of the odd observable.** Its meromorphic continuation is
$$
O(s)=\frac{\pi}{8}\sum_{k=0}^5 c_k
  \cot\left(\frac{\pi(s+k+1)}8\right).
$$
Substitute $u=x^8$ in each monomial and apply the classical principal-value
Mellin transform of $1/(1-u)$. Equivalently, expand the folded denominator
and sum the two absolutely paired reciprocal arithmetic progressions using
the cotangent partial fraction formula. For $v>0$,
$\Im\cot(u+iv)=-\sinh(2v)/(\cosh(2v)-\cos(2u))<0$. Each $c_k<0$
so $O$ has strictly positive imaginary part in the upper half-plane and
strictly negative imaginary part in the lower half-plane. Every zero is real.
At each real regular point its derivative is a sum of strictly positive
multiples of squared cosecants. Its simple poles at $s=8n-1-k$, with
$n\in\mathbb Z,0\le k\le5$, have negative residues and disjoint locations
modulo eight. On each gap between consecutive poles it rises from
$-\infty$ to $+\infty$, yielding exactly one simple zero. In the full
vertical strip $-1<\Re s<2$ that zero is $1/2$.

**Complete factorization of the even observable.** Write
$\omega=e^{i\pi/4}$, $z=e^{i\pi s/4}$, and
$D(z)=\prod_{m=1}^6(z-\omega^{-m})$. The same cotangent formula
with coefficients $a_k=(p-b)_k$ gives

$$
E(s)=\frac{\pi i}{8}\,
\frac{-32(\omega^3+\omega^2)\,z\,(z^2+z+1)(z^2+\omega z+\omega^2)}{D(z)}.
$$

For a direct coefficient proof, substitute
$\cot(\pi(s+m)/8)=i(z+\omega^{-m})/(z-\omega^{-m})$.
The numerator after clearing $D$ and removing the factor $\pi i/8$ is
$\sum_{k=0}^5 a_k(z+\omega^{-k-1})\prod_{1\le m\le6,\ m\ne k+1}(z-\omega^{-m})$.
Using $\sqrt2=\omega-\omega^3$ and $\omega^4=-1$, its ascending coefficient
list, divided by $-32(\omega^3+\omega^2)$, is
$0,\omega^2,\omega+\omega^2,1+\omega+\omega^2,1+\omega,1,0$,
which is the displayed product. The companion probe checks the full
polynomial identity in $\mathbb Z[\omega,z]/(\omega^4+1)$.

Since $z\ne0$, the zero condition is exactly that **either $z$ or
$z/\omega$ is a nontrivial cube root of unity**. These four simple roots
lie on the unit circle and none is an eighth root. The analytically continued
zeros in the $s$ coordinate are all real and are precisely

$$
s\equiv \frac83,\;-\frac83,\;1+\frac83,\;1-\frac83\pmod8.
$$

Each comes from the exponent phase or its one-unit shift. None lies
inside the convergence strip. This gives a source-specific occurrence of
order three in the degree-five reciprocal calculation. The denominator
divisibility operator of #710 acts on a different variable.

This gives an exact arithmetic-source example of a $1-s$ reflection with
completely determined zero geometry. The odd observable uses $q/x$,
reciprocal completion past the physical cutoff, and the selected Mellin
convention. Its nonreal zero set is empty. In particular this reflection
yields no nontrivial zeta zeros and contains no dependence on the BBP seed
or chronological arrivals. Its forced center holds for every degree-five
mirror construction. The coefficient signs are what establish simplicity,
the orientation and the global interlacing for the present one.

Classical Mellin kernel source: [NIST DLMF, Table 1.14.5](https://dlmf.nist.gov/1.14#T5).

## A geometric factor of three with its cutoffs visible

Direct cancellation gives $h_{p+q}(x)=4/(x^2-\sqrt2 x+1)$ with the
removable singularity filled. A primitive is $4\sqrt2\arctan(\sqrt2x-1)$.
At $x=0,\rho,1/\rho,\infty$ the arctangents are $-\pi/4,0,\pi/4,\pi/2$.
Thus the angular integral has mass $\sqrt2\pi$ on each of the interior,
intermediate and exterior intervals. In physical units each contributes
$\pi/8$ for $P+Q$. Inversion exchanges the end intervals and preserves the
intermediate interval as a set. This factor of three counts equal angle
increments. The address filter $3\mid m$ selects denominator terms and sends
the radius to $-\rho^3$ in #710. The two identities have different domains
and neither derivation equates their operators.

Provenance: [parent #710 at 0100f32](https://github.com/femboy2112/SUCC/blob/0100f326f081a580890dac1f583115f59f086078/research/2026-12-06/interferentia_sparse_lane_gamma/THEOREMS.md).
The new equations are analytic or algebraic deductions from its taps.
