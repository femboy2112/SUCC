# AS-5. The sharp scale for moving affine spectra

**PROVED LOCAL.** Use the lifted Koopman representation $K$, left
regular representation $\lambda$ and full finite permutation action
$P_m$ of [AS-1 and AS-2](SPECTRUM.md), with $m>1$ prime to six.
Use word length $\ell$ on $G=\mathbb Z[1/6]\rtimes\langle2,3\rangle$
in translation by one, multiplication by two and multiplication by
three, with their inverses. The metric measures **formal group**
operations. No statement about the length of a lawful Collatz history
is implicit. For $a=a^*\in\ell^1(G)$ put
$M_1(a)=\sum_g|a_g|\ell(g)$, assumed finite.

For any integer $r\ge1$, put $Q=6^{4r}$, $B=2rQ$, $D=(8r+1)^2$.
Then

$$
 m>32B(D+1)\quad\Longrightarrow\quad
 d_H(\operatorname{spec}P_m(a),\operatorname{spec}K(a))
 \le 2 M_1(a)/r .
$$

Here $d_H$ is Hausdorff distance. The proof gives $\sqrt3$ in place
of 2 when the support has radius at most $r$. An elementary alternative
with an explicit single anchor works for $m>(2BQ+1)Q+2BQ$.
See [the executable chart](../../observational_succ/spectral_window.py)
and [exact tests](../../tests/test_spectral_window.py).

This controls a *moving* family whenever $M_1(a_m)=o(\log m)$.
For example take $r=\lfloor c\log m\rfloor$ with
$0<c<1/(4\log 6)$ and $m$ sufficiently large. The scale is sharp
in the worst case. On the unit ball for this moment the supremum
error has order $1/\log m$.

## 1. Localizing the operator on the correct side

AS-1 reduces $K$ to $\lambda$ and AS-2 puts the finite spectrum
inside the regular one by amenability. It remains to approximate
each regular spectral point. First take support in the word ball
of radius $r$. For $H=r36^r$ form the finite set

$$
 F_r=\{(k/6^r,2^i3^j): |i|,|j|\le r,\ |k|\le H\}.
$$

On its coordinates use the product of the three tents
$\theta_r(i)\theta_r(j)\theta_H(k)$, with
$\theta_t(s)=(1-|s|/t)_+$. Extend by zero and normalize to a unit
vector $\phi$ in counting space. Under **right** multiplication by
a generator it changes in norm by at most $\sqrt3/r$. Indeed the
squared relative difference of a one-place shift of $\theta_t$ is
$6/(2t^2+1)$ by summing squares. Dilation shifts one exponent by
one and preserves the translation coordinate. For translation, on
every fixed slope fiber the grid shifts by the integer
$\pm 6^r 2^i3^j$ of magnitude at most $36^r$. Telescope on that
fiber, then sum squares. Outside the slope box both values are zero.

Put $\psi(g)=\phi(g^{-1})$. Now left shifts by $s$ cost at most
$\sqrt3\,\ell(s)/r$. Use all multiplication operators
$M_y v(g)=\psi(gy^{-1})v(g)$ simultaneously. For a unit vector $v$,

$$
 \sum_y\|M_y v\|^2=1,\qquad
 \sum_y\|[\lambda(s),M_y]v\|^2=\|\lambda(s)\psi-\psi\|^2.
$$

For the latter identity sum first over $y$ at fixed $g$. The
absolute square factors into $|v(s^{-1}g)|^2$ times the difference
of the two windows squared. For a real regular spectral point $t$
choose a unit $v$ with $\|(\lambda(a)-t)v\|<\epsilon$ by the spectral
theorem. The triangle inequality in the Hilbert direct sum yields

$$
 \left(\sum_y\|(\lambda(a)-t)M_yv\|^2\right)^{1/2}
 <\epsilon+\sqrt3 M_1(a)/r.
$$

Some nonzero piece has relative residual below that bound.
Normalize it and translate on the right to obtain a unit vector
$\eta$ supported on $F_r^{-1}$, since right translations commute
with the left action. Its residual lies in $F_{2r}^{-1}$.
Indeed $F_r$ times any word of length at most $r$ stays in
$F_{2r}$. On the finer translation grid, the initial numerator
has magnitude at most $6^r H$ and each step adds at most $6^{4r}$.
All slopes stay inside the doubled box. The inverse on the support
is essential to this argument.

## 2. A single anchor and a bound on exceptional addresses

For $g=(k/6^{2r},u)\in F_{2r}$ put $U=6^{2r}u$. Thus
$1\le U\le Q$, $|k|\le B$. For an address $x$ with
$A=6^{2r}x\bmod m$ we have $g^{-1}x=(A-k)/U$ in the finite ring.
A collision requires

$$
 (U'-U)A=U'k-Uk'\pmod m.
$$

Take $A=2BQ+1$. The stated single-anchor threshold excludes wrapping
in the difference, and a nonzero left side has magnitude larger
than the right side. Equal slopes then force identical translations.
The equivariant linear map $\delta_h\mapsto\delta_{h x}$ on finite
sums is therefore isometric on both the localized vector and its
residual. The finite spectral theorem bounds the distance from $t$
by the residual. Take $\epsilon$ to zero.

One can also bound the **number** of bad addresses. For $m>2B$,
cancel the common factor of $U,U'$ to leave coprime factors $p,q$.
Both are units modulo $m$. For $p\ne q$, the congruence for $A$
now has right side bounded by $B(p+q)$. With $d=\gcd(m,p-q)$,
at most $2B(p+q)+d$ addresses are lost, by counting multiples of
$d$ in this interval and charging $d$ solutions each. Sum
$(2B+1)(p+q)$ over slope differences $(i,j)$ in $[-4r,4r]^2$
up to simultaneous sign. Each pair of opposite differences contributes
the sum of the corresponding positive parts
$2^{\max(i,0)}3^{\max(j,0)}$. Thus a bound, allowing the zero pair
as extra, is

$$
 (2B+1)(4r+2^{4r+1}-1)(4r+(3^{4r+1}-1)/2).
$$

For $m\le2B$ this bound is vacuous. Even the number of usable
addresses says nothing about the admission of a specific observation.

## 3. Reducing the required bank with Fourier weights

We only need an isometry into a sum of copies of $P_m$. Write
$\chi_j(z)=\exp(2\pi i j z/m)$, using normalized counting measure.
For each frequency $a'$ use the equivariant map
$T_{a'}\delta_h=P_m(h)\chi_{6^{2r}a'}$. For our inverse box,

$$
 T_{a'}\delta_{g^{-1}}=\exp(2\pi i a'k/m)\chi_{a'U}.
$$

Keep $a'$ only if all the frequencies $a'U$ for distinct slopes
are distinct. Each forbidden progression $(p-q)a'=0\bmod m$
has spacing at least $m/Q$. There are at most $D$ such
progressions by the exponent differences. Under the smaller
threshold $m>32B(D+1)$, each run of $D+1$ consecutive residues
therefore has a good point. On the unit circle the maximum gap
between good points $a'/m$ is at most $\delta=(D+1)/m$.

There are probability weights on good points integrating all
trigonometric polynomials of degree at most $2B$ exactly as Haar
does. Otherwise the origin lies outside the convex hull of the
vectors of nonconstant sine and cosine values through degree $2B$.
Strict separation gives a nonzero real mean-zero trigonometric
polynomial $p$ positive on every good point. Integrating the
fundamental theorem of calculus from the previous good point on
each arc and using the classical Bernstein inequality for
trigonometric polynomials in $L^1$ (circle of circumference one),

$$
 \tfrac12\|p\|_1=\|p_-\|_1\le\delta\|p'\|_1
 \le4\pi B\delta\|p\|_1<\tfrac12\|p\|_1,
$$

a contradiction. This is positive quadrature on the full
mathematical bank. It assumes access to the full representation.

Combine the $T_{a'}$ with square roots of those weights in a direct
sum. Distinct slopes are orthogonal at every retained frequency.
At equal slopes with different translations the cross term averages
to zero by quadrature since $0<|k-k'|\le2B$. Hence this map too
preserves the residual norm and the vector norm. A finite direct sum
of copies has the same spectrum, proving the short-support assertion.

**Prime-power refinement.** If $m=p^j$ the smaller condition
$m>4B+Q$ already suffices. Let $L$ be the largest power of $p$ at
most $Q$, allowing 1. Every forbidden $a'/m$ has reduced denominator
dividing $L$, since that denominator divides a nonzero slope
difference of magnitude at most $Q$. Take $c$ the first positive
multiple of $L$ strictly above $2B$. Then $2B<c<m-2B$. The explicit
weights

$$
 w_{a'}=(1-\cos(2\pi c a'/m))/m
$$

vanish at all forbidden points. They are nonnegative, sum to one and
integrate every frequency of absolute value at most $2B$ exactly by
finite character orthogonality. At $c=2B$ the last property fails at
frequency $2B$ since a constant term survives. This calculation uses
a mathematical frequency bank, with no assertion of free historical
access to its members.

## 4. The first moment and sharpness

Truncate to $\ell\le r$, preserving self-adjointness. The omitted
part has operator norm at most $\sum_{\ell(g)>r}|a_g|$ on each side.
For self-adjoint operators Hausdorff spectral distance is bounded
by norm distance, by the resolvent bound and Neumann series. Twice
the tail norm plus $\sqrt3/r$ times the retained first moment is
at most $2M_1(a)/r$. This proves the assertion including infinite
sums of finite first moment.

Conversely let $b_m$ be translation by $m$. Reading the binary
digits of $m$ from the top, conjugate the current translation by
dilation by two and add one for each digit one. The length is
at most $3(1+\lfloor\log_2 m\rfloor)$. The self-adjoint average
of $b_m$ and its inverse acts as identity on the bank while its
regular spectrum is $[-1,1]$ by bilateral shifts on the infinite
cyclic cosets. The distance is two. Divide the average by the
displayed length bound to obtain first moment at most one and
error of order at least $1/\log m$. The norm of the unscaled
average happens to agree on both sides. The failure is spectral.

**Next test.** The finite chart allows unrestricted words in the
group. Quantify which localized vectors survive source conditioning
or a prescribed conductor birth schedule. Even a small Hausdorff
error does not control the least nonzero eigenvalue after removing
an invariant subspace.
