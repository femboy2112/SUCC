# The exact debt of a finite BBP moment report

Can complete monotonicity rescue a normality argument from the
[IR-07 rational splice](../principia_redistributionis_informationis/README.md)?
The splice itself cannot come from a positive moment measure. Yet for
**every** prescribed exponential rate strictly between zero and one there
are periodic rivals that do come from such measures. They can match any
finite initial report. Normal rivals also exist in the same fiber.

This is an extension of [IR-00](../principia_redistributionis_informationis/POLE_CONSTRUCTION.md)
at `791075402120fa3db21282d6bb0ee67360ccbb00`. It tests a relaxation of
the actual grammar. Pole identities beyond the report are **not**
preserved. No assertion about the distribution of the literal orbit,
automatic physical measurement or originality of the quadrature methods.

## PMR-01 · The feasible interval

Index moments from zero. Push the literal positive total
$P(t)dt=(4-2t^3-t^4-t^5)dt$ forward by $x=t^8$. Its density f on (0,1)
satisfies, by concavity of $x^{d/8}$ for $d=3,4,5$,

$$
 f(x)=\frac{P(t)}{8t^7}\ge\frac{15}{64}(1-x).
$$

Write $\mu=f dx$, $m_j=\int x^j d\mu=r_{j+1}$ and
$A=\int (16-x)^{-1}d\mu=\sum_{j\ge0}16^{-j-1}m_j$.
The classical BBP identity identifies $A=\pi/16$. Keep the empty accrued
boundary. Neither a changed initial phase nor a free homogeneous solution
is used. Fix $N\ge1$, rational $0<R\le1$. Admit **all** finite positive
measures with the first N moments unchanged and with the same restriction
to $(R,1]$. Equivalently replace $\mu_R=\mu|_{[0,R]}$ by a positive
measure having its moments through degree $N-1$. Call the resulting
interval of possible totals I. For $R=1$ there is no extra restriction.

**Exact endpoints.** For the lower endpoint take $b=0$, for upper $b=1$.
Choose $a\in\{0,1\}$ so $l=(N-a-b)/2$ is an integer. Let p be monic
of degree l orthogonal to all lower powers for the weight
$x^a(R-x)^b d\mu_R$. Use $p=1$ if $l=0$. Positive definiteness gives
existence and uniqueness. All roots are simple and interior. Otherwise
multiplying p by the product over its distinct interior sign changes
would give nonzero integral of constant sign against this weight,
contradicting orthogonality.

Set $s=x^a(x-R)^bp$ and $Q=sp$. Interpolatory quadrature on the distinct
roots of s integrates every polynomial of degree below N exactly. Divide
by s and apply orthogonality to the quotient of degree below l, then
interpolate the remainder. All weights are positive. For an interior root
$u$, use $x^a(R-x)^b(p/(x-u))^2$ scaled to equal one there. For a selected
endpoint use $p^2$ times the nonnegative factor vanishing at the other
endpoint if selected, again scaled. Each polynomial has degree below N
and vanishes at the other nodes.

The polynomial $h=(1-Q(x)/Q(16))/(16-x)$ has degree $N-1$. The exact error

$$
 \frac{1}{16-x}-h(x)=\frac{Q(x)}{Q(16)(16-x)}
$$

has the sign of $(-1)^b$ on $[0,R]$ away from the quadrature nodes.
Hence the endpoint equals $\int h\,d\mu_R$ plus the common exterior
contribution. The quadrature measure attains equality and is unique
since equality forces its support and interpolation forces the weights.
Both inequalities are strict for the true source. Mixing gives every
intermediate total. This is the classical Gauss, Radau and Lobatto
construction specialized to the positive BBP source.

At $R=1$ the endpoint calculations use **only the supplied N rational
moments**. The monic polynomial s has rational coefficients and yields
a rational recurrence for all subsequent quadrature moments. The
[implementation](rivals.py) never needs approximate roots. At N=12,
the IR-02 envelope using the next literal term is between 20423 and
20424 times as wide as this interval. The IR envelope uses a different
model and one extra term. At N=1 it is narrower. A width comparison
cannot replace the declaration of admissible rivals.

## PMR-02 · Rational moments throughout the interior

For every computable total T in the open interval I there is a positive
density realization with **every moment rational**. We first construct
the local adjustment explicitly. Put $z=32/R-1$ and
$q=z-\sqrt{z^2-1}=1/(z+\sqrt{z^2-1})$. For $n\ge N$ and $y=x/R$ put

$$
 d\sigma_n=-\frac{(1-y)\sqrt{y(1-y)}}{\pi}
 U_{n+1}(2y-1)\,dx\quad (0<x<R),
$$

zero elsewhere. Here $U_j(\cos\theta)=\sin((j+1)\theta)/\sin\theta$.
The absolute density is at most $(1-x)/(2\pi)$. First-kind and second-kind
polynomials play different roles below.

1. The first n moments vanish by second-kind orthogonality, since the
   extra linear factor raises the degree by one. More explicitly set
   $J(j,m)=[\binom{2j}{j-m}-\binom{2j}{j-m-2}]/(8\cdot4^j)$, with
   out-of-range terms zero. This is the integral of
   $y^j\sqrt{y(1-y)}U_m(2y-1)/\pi$ on the unit interval. Substitute
   $2y-1=\cos\theta$, use the product of sines, and expand
   $\cos^{2j}(\theta/2)$ by the binomial theorem. The signed moment
   is $R^{j+1}[J(j+1,n+1)-J(j,n+1)]$. At $j=n$ it equals
   $R^{n+1}/(8\cdot4^{n+1})>0$.
2. The exact increment in the completion is
   $D_n=(z-1)q^{n+2}/4>0$. In coordinates $u=2y-1$, the factor
   $(1-u)/(z-u)=1+(1-z)/(z-u)$ loses its constant term by orthogonality.
   Use $1/(z-u)=2q\sum_{j\ge0}q^j U_j(u)$ from the second-kind recurrence.
   The series converges uniformly by $|U_j|\le j+1$, and the squared
   norm under $\sqrt{1-u^2}du$ is $\pi/2$.

If $|T-A|<D_N/8$, begin with residual $h_N=T-A$ and weights
$w_n=2^{N-n}/8$. Whenever $|h_n|<w_n D_n$, choose rational $|c_n|<w_n$
sufficiently close to $h_n/D_n$ that $|h_{n+1}|=|h_n-c_nD_n|<w_{n+1}D_{n+1}$.
This uses only strict interval comparisons. For example use mesh
$w_n/\lceil512/R\rceil$ and clip one step inside the endpoints. Since
$q>R/64$, even two mesh steps fit inside the next tolerance after division
by $D_n$. Increasing precision eventually certifies the choice.
The residual tends to zero. The perturbation $\sum c_n\sigma_n$ converges
in total variation and costs at most $(1-x)/(8\pi)$ in absolute density.
It can be assigned entirely to the original positive lane. The total
remains strictly positive on the open unit interval. Moment j sees only
the finitely many terms $n\le j$, so each moment stabilizes exactly as
a rational. All mixed differences $\int x^j(1-x)^k d\mu'$ are strictly
positive, including at every finite order.

**Extension to all interior computable targets.** First reserve a
positive margin. Mix a feasible measure beyond T with $\mu_R$ so that
T is realized by $\delta\mu_R+(1-\delta)\lambda$ on the interior
region for some $\delta>0$. At $T=A$ take the unmodified source.
Approximate $(1-\delta)(\lambda-\mu_R)$ weakly by continuous compactly
supported corrections $h=(1-\delta)(b-\chi f)$ on $(0,R)$. Here b
approximates the positive measure $\lambda$ by nonnegative densities
(partition into small cells and put a continuous bump of matching mass
inside each, including cells touching endpoints), and continuous cutoffs
$0\le\chi\le1$ increase to one on the interior. Thus $f+h\ge\delta f$.

Uniformly approximate each $h/(1-x)$ extended by zero by rational
polynomials p on $[0,R]$ with errors tending to zero. Subtract the
projection onto degrees below N using the positive definite rational
Gram matrix $\int_0^R x^{i+j}(1-x)dx$. Its right-hand sides
$\int_0^R x^i(1-x)p(x)dx$ tend to zero by weak convergence and the
matched moments. The polynomial corrections therefore tend uniformly
to zero. The adjusted $(1-x)p$ has zero initial moments, every other
moment rational, and eventually $f+(1-x)p\ge2\kappa(1-x)$ for some
fixed rational $\kappa>0$. The completion tends to T.

Search rational p and $\kappa$ for these moment equalities, a strict
margin above $\kappa(1-x)$ and residual below $\kappa D_N$. For the
margin, multiply by $8t^7$ and divide by $1-t$ using the polynomial
factorization of P. Check strict positivity of the resulting rational
polynomial on $[0,R^{1/8}]$ including its continuous endpoint values.
This is decidable by real root isolation. Dovetail interval tests for
the strict residual. The approximation argument guarantees success
without needing an oracle for $\lambda$. Finish by the previous induction
with weights $\kappa 2^{N-n}$. The additional density cost is at most
$\kappa(1-x)/\pi$. This existence argument is separate from the local
executable generator.

**Sharp order for fixed R.** The diameter of I is at least $D_N/4$ by
the local construction and density of computable targets. In the error
identity of PMR-01 replace Q by $T_N(2x/R-1)$, the first-kind Chebyshev
polynomial. Its absolute value is at most one on the support and
$T_N(z)=(q^{-N}+q^N)/2$. Both measures integrate the degree $N-1$
approximant identically. With $M=\mu_R([0,R])$, the diameter is at most
$4M q^N/(16-R)$. Thus it has order $q^N$. This measures uncertainty
about a scalar under a finite moment report. It does not measure
discrepancy of the literal chronology.

## PMR-03 · What the rate excludes

Let $\eta$ be a finite signed difference on the unit interval, with
moments $e_j$. For $0\le R<1$, the condition
$\limsup |e_j|^{1/j}\le R$ is equivalent to support in $[0,R]$.
The easy direction is the total variation bound. Conversely
$\sum e_j/z^{j+1}$ extends the Cauchy transform across $(R,\infty)$
with real values there. Equality in the upper half-plane outside the
radius follows by analytic continuation from $|z|>1$. Against any
continuous test function compactly supported in $(R,\infty)$ the
negative imaginary part at height y divided by $\pi$ tends to zero.
It also integrates to the measure applied to the Poisson smoothing of
the test, which converges uniformly to that test. Hence there is no
mass on this open ray, including at 1.

At R=0 only a multiple of the atom at zero remains. The matching zeroth
moment removes it. Thus the superexponentially close distinct splice of
IR-07 **cannot** be the moments of any finite signed measure on this
domain. In contrast, the density construction works for **each** positive
rational R below one, giving $|e_j|=O(R^j)$ and matching all polynomial
asymptotic orders. For any requested positive rate one can take a smaller
rational radius.

For the local construction and $T\ne A$ the root limit actually equals R.
The series $S(y)=\sum c_n U_{n+1}(2y-1)$ is analytic near the closed
interval. On an ellipse $2y-1=(w+1/w)/2$ with $1<|w|<2$, the
second-kind polynomial is a sum of $n+2$ Laurent monomials bounded by
$|w|^{n+1}$. Use the maximum principle and geometric coefficient decay.
Since S is nonzero, write $S(y)=c(1-y)^h+O((1-y)^{h+1})$ near 1 with
$c\ne0$. The beta integral and its fixed-shift Gamma ratio give

$$
 e_j\sim-\frac{c R^{j+1}\Gamma(h+5/2)}{\pi j^{h+5/2}}.
$$

## PMR-04 · Falsifying the normality bridge

Every open neighborhood of A contains both a terminating hexadecimal
number and a computable base-16 normal number. For the second choose
a hexadecimal cylinder inside the neighborhood and concatenate the
base-16 expansions of successive positive integers after its prefix
(the base-16 Champernowne theorem, also covered by Copeland–Erdős).
Both targets can share any prescribed finite initial digits with A
since A is irrational. Apply PMR-02 locally. The resulting forces
are rational, have the same empty accrued origin and finite moment
report, and obey every strict Hausdorff inequality. The completed
trajectory is $16^n T$ by the exact exchange identity. One orbit is
eventually zero modulo one and the other equidistributed. The construction
uses a changed measure, with future coefficients chosen using the target.
It supplies no witness against the unique literal four-pole source.
The full grammar still fixes the source. The missing source-specific
cancellation estimate remains open.

## PMR-05 · A sharp denominator barrier for the perturbation

What extra information actually excludes these rational completions?
Keep the measure and support hypotheses of PMR-03. Suppose for a fixed
positive rational D and integers $M_L\ge1$ with $\log M_L=o(L)$ that

$$
 M_L D^j e_j\in\mathbb Z\qquad(0\le j\le L).
$$

This is an assumption on the **difference** moments with a common
multiplier for the entire prefix. Separate small denominators do not
imply it. The threshold is $DR=4$.

**Below threshold.** Scale the signed difference measure by pushing
forward under $x\mapsto Dx$. Let the linear functional
$\mathcal L$ integrate polynomials against the scaled measure. Its
moments are $D^je_j$. For the leading n by n moment determinant
$H_n=\det[\mathcal L(x^{i+j})]_{0\le i,j<n}$ the number
$M_{2n}^n H_n$ is integral. Changing the monomial basis on both sides
to monic first-kind Chebyshev polynomials on $[0,DR]$ preserves the
determinant. Their suprema are at most $2(DR/4)^j$, including the
constant. The permutation formula thus gives

$$
 |M_{2n}^n H_n|\le M_{2n}^n n! (4\|\eta\|_{TV})^n
                  (DR/4)^{n(n-1)}\longrightarrow0
$$

for $DR<4$. All sufficiently large leading determinants vanish.

For clarity this forces finite support **even for signed measures**.
Take the largest r with nonzero determinant, allowing $H_0=1$.
Solve for the monic rational polynomial p of degree r orthogonal to
lower powers. If $\mathcal L(x^{r+s}p)$ is the first subsequent
nonzero value, change the basis through degree $r+s$ to the lower r
monomials followed by $p,xp,\ldots,x^sp$. Cross terms vanish by the
first-nonzero choice. The last block is zero below index sum s and has
the same nonzero value along index sum s by monicity. Its determinant
is nonzero, contradicting maximality. Thus p annihilates the functional
on all polynomials. Density shows the scaled measure is supported on
the roots of p. This includes the zero-measure case.

The rational recurrence transfers back under the rational scaling.
The power series of differences is rational over the rationals and
analytic at $1/16$, so the resolvent difference is rational. Consequently
**no rational completion** can arise from the irrational literal A in this
regime. This excludes one type of rival. It does not prove normality.

**At threshold.** For any rational $R=a/b$ take $D=4/R$. Use new weights
$w_n=2^{-3-2\lfloor\log_2(n-N+1)\rfloor}$. They sum to $1/4$,
start at $1/8$ and consecutive ratios are at least $1/4$. With
$M=\lceil512/R\rceil$ choose $c_n=w_n k_n/M$, $|k_n|<M$,
by the same strict residual test. Two steps of the grid fit inside
$q w_n/4$, so this realizes every computable target in the original
local window. By PMR-02 each scaled moment $D^j\int x^j d\sigma_n$
is R times an integer divided by 32. Thus for $L\ge N$ one can take
$M_L=32 b M/w_L=O(L^2)$, and 1 before N. In particular a terminating
radix target is possible at equality. Its difference has root limsup R,
since a smaller support radius would contradict the strict theorem.
The analytic ellipse argument above uses the earlier geometric weights
and is not needed here.

The determinant estimate uses the classical small-capacity argument
for integral moments. The equality construction is given explicitly
so that the multiplier growth and the strict versus non-strict
hypotheses can be audited separately.

## Claim ledger and reproduction

| ID | Verdict | Control or next falsifier |
|---|---|---|
| PMR-01 | DISCLOSED · PROVED LOCAL for the positive moment fiber | Check the support interpolation and the first N input guard. Changing the mass or dropping positivity invalidates the endpoints. |
| PMR-02 | DISCLOSED · PROVED LOCAL for computable interior totals | Independent beta moments and rational enclosures test the Chebyshev normalization. A missed strict coefficient budget breaks the induction. Nonunit radius endpoints are a separate arithmetic question. |
| PMR-03 | DISCLOSED · PROVED LOCAL for finite signed measures | An atom at zero refutes the conclusion without the mass check. Test the eventual sign by independent high-order evaluation. |
| PMR-04 | REFUTED as a sufficient normality criterion | Matching all orders of strict positivity and any finite forcing report still permits both outcomes. Exact prime and pole constraints beyond the prefix remain available as discriminators. |
| PMR-05 | DISCLOSED · PROVED LOCAL for a common prefix multiplier | Test the signed Hankel step and the strict threshold. The critical construction is a counterexample to extending the rational exclusion to equality. |

Run `python -B -m unittest tests.test_positive_moment_rivals -v`.
[Controls](../../../tests/test_positive_moment_rivals.py) compare Chebyshev
moments against the polynomial recurrence and beta integrals, test exact
periodic splices and check both quadratures through N=13. The resolvent
comparison uses 38 series terms. An initial 192-bit square-root enclosure
was too wide for the radius 1/8 remainder. The 384-bit enclosure is tested
against the same tolerance, including a doubled-response mutation.
The finite controls share the parent source and do not verify infinite
claims independently. No operative status or historical source has changed.
