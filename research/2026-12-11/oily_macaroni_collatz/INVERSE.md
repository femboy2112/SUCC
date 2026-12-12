# A gap below the summability threshold and its transfer to the pinned box

Use [GREEN](GREEN.md) conventions and write \(E_b,H_b\) for the edge form
and operator at weight \(n^{-b}\). Here we also use **unpinned** operators
on all positive integers. The same predecessor bound gives boundedness at
every \(b>0\). The inverse-tree method is related to
[Krasikov–Lagarias](https://websites.umich.edu/lagarias/doc/3x%2B1bound.pdf),
but the conclusion here is a weighted operator inequality with an explicit
transfer to the empirical spectrum. We use no predecessor growth estimate
in I1–I3.

* I1–I2, DISCLOSED / PROVED LOCAL, computer-assisted for the exponent
  \(5/6\). The unpinned operator has a uniform positive gap for
  \(0<b\le5/6\). An elementary proof below gives a smaller interval
  without computation. There is no such gap at \(b=1\).
* I3, DISCLOSED / PROVED LOCAL. For \(a>1\), the limiting spectral
  measure of the **pinned** boxes satisfies
  \[
   \nu_a([0,\lambda])\ll_a\lambda^{1/a+1/(a-5/6)}.
  \]
  In particular \(\nu_2([0,\lambda])\ll\lambda^{19/14}\).
  Together with G4b this locates the critical inverse-moment exponent
  for \(a=2\) between \(19/14\) and \(3/2\). The limiting mean inverse
  is finite. Weak convergence alone does not bound means of the
  finite-box inverses.
* I4 is a **conditional** tightening using an external statement. All
  previous bounds stand if that input fails.

## I1. An inverse contraction on odd units

Use odd positive integers coprime to 3, including 1, denoted by \(\mathcal O\).
For \(y\in\mathcal O\) retain exponents \(1\le e\le M\) for which
\(z=I_e(y)=(2^e y-1)/3\) belongs to \(\mathcal O\).
The forward path from \(z\) to \(y\) takes exactly \(e\) shortened
steps to the next odd value, with \(e=v_2(3z+1)\).
Each \(z\) has at most one pair \((y,e)\), since \(y\) is odd.

Suppose \(b>0\), \(0<c\le W\le C\) on \(\mathcal O\), and
\[
 (L_b W)(y)=\sum_{e\text{ retained}}(3/2^e)^b W(I_e y)
 \ge rW(y)\quad\text{for every }y\in\mathcal O,\qquad r>1.       \tag{I}
\]
Then there exists a constant \(C_b'\) depending also on this witness
such that for every finitely supported \(f\) on the positive integers
\[
 \sum_{x\ge1}x^{-b}|f(x)|^2\le C_b' E_b(f).                    \tag{II}
\]
This extends to the full weighted space by density and boundedness.

**Proof on odd units.** Normalize the summands of \(L_b W\) by their row
sum to form probabilities \(p(y,z)\) and write \(Pf(y)=\sum_z p(y,z)f(z)\).
With \(m(y)=y^{-b}W(y)\),
\[
 m(y)p(y,z)\le r^{-1}(z+1/3)^{-b}W(z)\le r^{-1}m(z).
\]
Jensen and the unique parent property give
\(\|P\|_{\ell^2(m)}\le r^{-1/2}\). Hence
\[
 (1-r^{-1/2})^2\|f\|_{\ell^2(m)}^2
 \le\|f-Pf\|_{\ell^2(m)}^2
 \le\sum_{y,z}m(y)p(y,z)|f(y)-f(z)|^2.
\]
On each such path Cauchy–Schwarz costs at most \(M\) times the sum
of squared edge differences. All edge sources \(n\) on this path are
at most \(2^M y\), so \(m(y)\le C2^{bM}n^{-b}\).
Every odd source on the path has accelerated parent \(y\), and every
even source has odd part \(y\). Thus two paths sharing an edge source
necessarily have the same \(y\), and for each \(y\) the probabilities
sum to one. Each source is used at most once per path, even on
the accelerated loop \(1\to2\to1\). The last sum is at most
\(CM2^{bM} E_b(f)\). This proof needs no infinite tree assumption
or exclusion of hypothetical cycles.

**Extend to all labels.** Let \(Bf(n)=f(\operatorname{oddpart}(n))\).
In the full weighted norm, \(\|B\|\le(1-2^{-b})^{-1/2}\) and
\[
 \|f-Bf\|\le (1-2^{-b/2})^{-1}E_b(f)^{1/2}.
\]
Indeed, for each odd \(u\), telescope the differences along \(2^j u\)
to \(u\) and weight by \((2^ju)^{-b/2}\). The resulting sequence is
the convolution of weighted edge differences with the one-sided kernel
\(2^{-lb/2}\), \(l\ge0\), of the stated sum. Sum the squared estimates
over \(u\). For an odd \(v\), the label
\(y=\operatorname{oddpart}(Tv)\) belongs to \(\mathcal O\).
On these odd inputs decompose
\[
 f(v)=[f(v)-f(Tv)]+[(f-Bf)(Tv)]+f(y).
\]
The first term is controlled by the form, the second by boundedness of
composition with \(T\) and the dyadic estimate. For the last one,
\(\sum_{v:\operatorname{oddpart}(Tv)=y,\ v\text{ odd}}v^{-b}
\le 6^b y^{-b}\sum_{e\ge1}2^{-eb}\)
by \(v=(2^e y-1)/3\ge2^e y/6\).
The odd-unit bound therefore controls all odd inputs. Apply the dyadic
estimate again to finish (II).

If (I) holds at \(b\), it holds for each \(0<d<b\) with
\(W^{d/b}\) and \(r^{d/b}\), since
\(\sum t_i^{d/b}\ge(\sum t_i)^{d/b}\) for nonnegative terms.
For a paper-only example take \(M=7\), \(W=1\). Among \(2\le e\le7\)
there are exactly two retained choices: powers of 2 run through all six
units modulo 9 and \(2^e y\) must be 4 or 7 modulo 9.
Thus every \(0<b<\log 2/\log(128/3)\) works.

## I2. An exact finite lift for b = 5/6 and the two boundaries

Set \(N=3^{10}\), \(M=20\), \(D=10^6\), and
\(c_e=\lfloor D(3/2^e)^{5/6}\rfloor\) by integer sixth-power comparison.
For arrays indexed modulo \(N\), take \(W_0=10^8\) on the units modulo 3,
zero on the rest. Repeat 40 times on the units \(i\), with other
entries kept zero:
\[
 W_{j+1}(i)=\left\lfloor D^{-1}
  \min_{y\in\{i,i+N,i+2N\}}\sum_{e\text{ retained mod }9}
    c_e W_j(((2^e y-1)/3)\bmod N)\right\rfloor.
\]
For the residue calculation, retain exactly \(2^e y\equiv4,7\pmod9\).
Every lift has an odd representative. A lift modulo \(3N\) determines
every resulting residue modulo \(N\).

[The exact check](inverse.py) finds that \(W_{40}\) on units ranges from
22,320,416 to 2,565,315,603, and that the smallest ratio
\[
 \frac{\sum_e c_e W_{40}(I_e(y))}{D W_{40}(y)}
 =\frac{1908612040946713}{1897155873000000}>1.001
\]
over all 118,098 unit lifts occurs at odd representative 236195.
The entries in the numerator use the periodic extension. Thus (I)
holds with \(r=1001/1000\). The recurrence is a construction aid:
the verifier independently loops over positive odd representatives,
using ordinary integer arithmetic and the actual inverse formula.
The finite lift proves (I) for every odd unit, without any assumption
on future orbits. The construction checks integer-width bounds before
vectorized sums. [Raw receipt](inverse.json) includes the coefficient
list and hash of the resulting weight. Reproduce by running
`python inverse.py` with NumPy. Replacing \(W\) by a constant fails
even with the coefficients rounded **up** on 59,049 lifts. The probe
also records shared dyadic edges, so treating inverse paths as disjoint
would be an invalid shortcut.

**Boundary tests.** At \(b=1\) the indicators of \([3,R]\) have norm
squared growing like \(\log R\), while energy stays bounded. Pin
crossings cost a fixed amount, and all outer crossings originate in
\((R/2,2R]\). At \(b=0\) use a long dyadic chain
\(3,6,12,\ldots,3\cdot2^j\): no vertex has an odd predecessor and
only its two ends cost energy. In both cases there is no uniform gap.
At \(b>1\) see G1. In particular the gain at \(5/6\) does not place
a positive gap in the original model. Infinite component constants
need not be vectors in the new space. In fact (II) forces every
component to have **infinite** total \(n^{-5/6}\) mass, or its indicator
would contradict the inequality.

**Independent consequence for ancestor cones.** Start at any odd unit
\(y\), sample the retained inverse steps with transition probabilities
\(p\) above, and take \(b=5/6\). Every length-\(j\) path ending at
\(z\) has probability at most \(r^{-j}m(z)/m(y)\).
For fixed \(j,z\) there is at most one such path by forward determinism,
even if a cycle exists. Hence the probability of still being below a
fixed \(X>y\) at time \(j\) tends to zero, since there are finitely many
labels below \(X\). The first crossing has total probability one and
lands in \([X,2^M X/3]\). Any one endpoint there has total first-crossing
probability at most \(C_1(y/X)^b\), by summing the geometric bound over
all possible lengths. Thus that annulus contains at least
\(C_1^{-1}(X/y)^b\) **distinct actual ancestors** of \(y\), uniformly in
both parameters. Their cone has infinite \(n^{-b}\) mass by summing
over disjoint annuli. This separate argument avoids assigning zero
energy to a cone with an outgoing edge. It is a lower bound for a
specified inverse tree, not a proof that the tree of 1 covers the
integers, and carries no claim to improve published counting exponents.

## I3. Transferring the gap and improving the limiting trace

Let \(a>1\) and assume (II) at \(b\in(0,1)\).
For \(f\) supported in \([3,R]\) with zero exterior, any charged edge
originates at \(n\le2R\). Thus for \(1\le X\le R\),
\[
 \sum_{x\ge X}x^{-a}|f(x)|^2
 \le X^{b-a} C_b' E_b(f)
 \le C_b' (2R/X)^{a-b}E_a(f).                              \tag{III}
\]
This controls a whole spectral subspace at once.

Let \(P\) be the projection onto eigenvalues at most \(\lambda\) of the
finite pinned compression. For sufficiently small \(\lambda>0\) set
\(u=2(2C_b'\lambda)^{1/(a-b)}<1\).
Every vector in its range has at least half its squared norm on
\(x<uR\) by (III). Intersect that range with the subspace vanishing
on \(x\le\epsilon R\), losing at most \(\epsilon R\) dimensions.
Write \(P'\) for the resulting orthogonal projection. Then
\[
 (\operatorname{rank}P-\epsilon R)/2
 \le \sum_{x<uR}\|P'e_x\|^2.
\]
For any fixed \(k\), whenever the orbit from \(x\) reaches either pin
region (including the exterior) by step \(k\), its summand is at most
\(\min(1,\lambda\sum_{j<k}(T^j x/x)^a)\).
This follows by telescoping a unit vector in the intersected subspace
up to the first pin and taking the supremum. Use 1 on the remainder.

Divide by \(R-2\), then send \(R\to\infty\), \(k\to\infty\), and
\(\epsilon\downarrow0\) in that order. The finite-period argument
in G2 applies unchanged, with a cutoff \(U<u\) independent of the
limiting fair words. Therefore
\[
 \limsup_R \nu_{a,R}([0,\lambda])
 \le 2u\,\mathbb E\min(1,\lambda\textstyle\sum_{j\ge0} A_j^a)
 \ll_a u\lambda^{1/a}
\]
by the G2 tail estimate and \(a>1\). Apply weak convergence to
\([0,2\lambda)\) in the nonnegative half-line for the bound on
\(\nu_a([0,\lambda])\). This argument never exchanges the order of
the box and time limits. It neither classifies nor controls every
fixed seed in the summable model.

## I4. Conditional sharp logarithmic exponent

An external [rStation preprint, Theorem 2](https://rstation.ai/problems/collatz/papers/10/v3)
states a joint Syracuse atom estimate. The input remains **UNVERIFIED
in this dossier**. Here is precisely the implication if its central
slice holds. For every sufficiently large \(n\), suppose every odd
unit \(y\) has at least
\(c(4/3)^n/\sqrt n\) legal inverse words of \(n\) positive exponents
totaling \(2n\), allowing the final label to be divisible by 3.
This follows from the stated joint estimate since each length-\(n\)
word of total \(2n\) has geometric mass \(2^{-2n}\), the total-slice
probability is \(2^{-2n}\binom{2n-1}{n-1}\asymp n^{-1/2}\),
and the ternary congruence is exactly integrality of the inverse
word. Indeed the expression
\(y\equiv\sum_{i=1}^n3^{i-1}2^{-(e_1+\cdots+e_i)}\pmod{3^n}\)
peels one legal exponent at a time. All intermediate labels are
units because another inverse step is possible.

Dropping the last exponent preserves distinctness because the total
is fixed. For fixed \(b<1\), \(b>0\), choose \(M=2n\). Then
\[
 L_b^{n-1}1\ \ge\ c(4/3)^n n^{-1/2}
 (3^{n-1}/2^{2n})^b
\]
uniformly, exceeding 2 for sufficiently large \(n\).
Choose \(r>1\) with \(r^{n-1}\le2\).
The bounded positive function
\(W=\sum_{j=0}^{n-2}r^{-j}L_b^j1\) then satisfies (I) by telescoping.
Consequently I3 would apply for every \(0<b<1\). Combining I3
as \(b\uparrow1\) with G4b would give
\[
 \lim_{\lambda\downarrow0}
 \frac{\log\nu_a([0,\lambda])}{\log\lambda}
 =\frac1a+\frac1{a-1}.
\]
This is conditional on the named input. It does not imply a uniform
gap at \(b=1\), any pointwise Green bound for \(a>1\), or convergence
of all Collatz trajectories. The next discriminating check is to
establish the required finite inverse contraction for exponents
approaching 1 or independently audit the central-slice lower bound.
