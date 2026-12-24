# Finite chronological Mellin–Gamma tomography on a sparse band

**Question.** The jet calculation CT-07 recovers a sparse law from exact
derivatives at an accumulation point. Can actual observations at integer
times suffice? Yes under an a priori common compact band and sparsity cap.
We give a sufficient sampling inequality, a weak stability bound with a
sharp exponent, and a collision test. Conditioning can be extremely poor.

## Source and scope

Base [#1015](https://github.com/femboy2112/SUCC/pull/1015) at
5a17cdb3b5329a893b0893d7d247f900a2609e97.
Use [RG-01/02](../../2026-12-23/principia_reciprocitatis_geometricae/MANUSCRIPT.md)
and [CT-06 through CT-08](../principia_consensus_tomographiae/README.md).
Fix integers \(k,g\ge1\), preparation, phase convention and generator
normalization \(D/\log16\). The probability law of \(c=8j+u+v\) is the
normalized rectangle mixture on \(0\le j<g,\ 0\le u\le d,\ 0\le v\le8k\)
with density proportional to \(w16^{g-1-j}\) for
\((d,w)=(3,2),(4,1),(5,1)\). Thus \(0\le c\le C=8(g-1)+5+8k\) and
\(m_i=E c^i\ge (4k)^i>0\) by Jensen for integer \(i\ge1\), with \(m_0=1\).

With \(x=\mathrm i\omega,\ z_n=(8n+1)^{-1}\), write

\[
 A(z,x)=E(1+cz)^{-3-x},\quad L(z)=A(z,0),\quad
 G(\omega)=\Gamma(3+\mathrm i\omega)/2,\quad
 R_n(\rho)=\int G(\omega)A(z_n,\mathrm i\omega)/L(z_n)\,d\rho.
\]

The observation is the complete complex scalar \(R_n\). Assume \(s,B\)
are positive integers. Each competing measure is supported on
at most \(s\) points, all lying in \([-B,B]\), with no other component.
Merely counting atoms inside the band would allow a continuous component.
For any finite list of \(M\) samples, take \(2M+2\) disjoint subintervals
inside the band with normalized uniform densities. Their mass and complex
responses give \(2M+1\) real constraints. A nonzero real null vector has
both signs by the mass row. Normalizing its two parts yields distinct
absolutely continuous probabilities with identical samples. The uniqueness statement permits complex weights.
A prepared spectral probability has nonnegative weights even when its
frequencies have both signs. Sparsity is a hypothesis to be checked separately.
In particular the regular translation model can have continuous spectral type.

## SCG-01 · Sufficient finite sample theorem

Take any \(2s\) distinct nonnegative chronological indices. Set
\(r=2s-1,\ u=C\max z_n\). For an integer scale \(H\ge1\), require

\[
 p=3+B+r+H,\qquad 1-pu>0,\qquad
 q=\frac{\prod_{a=0}^{r-1}(1+(3+B+a)/H)}{1-pu}-1<1.
\]

Then the samples uniquely identify the measure within this class. There is
no minimum frequency separation. The gate is attainable. Double \(H\)
until the product is at most \(3/2\), then choose \(8n+1>4pC\) throughout.
For \(k=g=B=1,\ s=2\), the implementation chooses \(H=64\), any four
distinct indices at least 462. At minimum index 462, \(q=60881903/90898432\).
Failure of the sufficient test gives no verdict about uniqueness.

**Proof.** Subtract two laws. Let \(m\le2s\) be the number of distinct nodes
in the union. The empty case is immediate. Use the first \(m\) observations,
in any chosen order. The response matrix factors as the square matrix
\(A_{ab}=A(z_a,x_b)\) times nonzero column factors \(G(\omega_b)\) and
positive row factors \(1/L(z_a)\). Here subscripts on \(z\) enumerate the
chosen samples. Apply ordinary Newton divided differences in both variables.
Let \(P\) take the divided difference at \(z_0,\ldots,z_i\) in row \(i\)
times \((-1)^i i!/(m_iH^i)\). Let right multiplication by \(T\) take the
divided difference at \(x_0,\ldots,x_j\) in column \(j\) times \(H^j\).
These triangular transformations are invertible at distinct nodes.

The absolutely convergent expansion at the sample points is

\[
 A(z,x)=\sum_{\ell\ge0}(-1)^\ell m_\ell z^\ell(3+x)_\ell/\ell!
\]

with rising factorial. The order-\(i\) divided difference of \(z^\ell\)
vanishes below \(i\), equals 1 at \(i\), and is bounded for \(\ell=i+t\)
by \(\binom{i+t}{i}(\max z)^t\). Indeed it is the complete homogeneous
polynomial of degree \(t\) on the \(i+1\) nodes, by the divided-difference
recursion. The same identity for the complex \(x\) nodes bounds the absolute
order-\(j\) difference of \((3+x)_\ell\) by
\([h^j](3+B+h)_\ell\), using nonnegative polynomial coefficients.
Differences at fixed distinct nodes are finite linear combinations, so the
series can be transformed termwise.

For row \(i\) the term \(\ell=i\) gives a lower triangular contribution
with diagonal 1 by monicity. The sum of absolute bounds in that row,
including this exact unit, is at most \((3+B+H)_i/H^i\). For all
\(\ell=i+t\), use \(m_{i+t}\le C^t m_i\). Summing the bounds over
columns and over \(t\ge0\) gives

\[
 \sum_{t\ge0}\frac{u^t(3+B+H)_{i+t}}{H^i t!}
 =\frac{(3+B+H)_i}{H^i}(1-u)^{-3-B-H-i}.
\]

Subtract the exact leading unit in the diagonal bound and use Bernoulli's
inequality to obtain \(\|PAT-I\|_\infty\le q<1\) in maximum absolute row
sum. Hence \(PAT\) has inverse norm at most \(1/(1-q)\) by the geometric
series. This proves the assertion. For arbitrary complex weights the count
is optimal in general. With fewer rows any \(2s\) distinct nodes yield a
nonzero null vector that splits into two laws of at most \(s\) nodes each.
This last dimension argument does not give optimality for probabilities.

## SCG-02 · A quantitative weak stability estimate

For probabilities let \(\epsilon=\max_n |R_n(\rho)-R_n(\sigma)|\) on
the selected design. Order the union by frequency. For \(m=1\) the laws
are equal. For \(2\le m\le2s\) define

\[
 U_m=\max_{0\le i<m}\frac{i!}{(4kH)^i}
 \sum_{a=0}^{i}\prod_{0\le b\le i,\ b\ne a}|z_a-z_b|^{-1},\quad
 D=2(B+4)3^{B+4+(B+4)^2},\quad
 K_m=\frac{mD(2BH)^{m-1}U_m}{1-q}.
\]
Then \(W_1(\rho,\sigma)\le(m-1)(K_m\epsilon)^{1/(m-1)}\).
One can take the maximum of these bounds over \(2\le m\le 2s\) and
cap at \(2B\). The constants are conservative. Closely spaced late indices
can greatly increase \(U_m\). If two fits are within \(\eta\) of the same
data, use \(2\eta\) for their pairwise tolerance.

**Proof.** Write \(w_j=G(\omega_j)(\rho-\sigma)\{\omega_j\}\).
Since \(0<L\le1\), \(\|Aw\|_\infty\le\epsilon\). The divided-difference
weight formula and the moment bound give \(\|P\|_\infty\le U_m\).
For a gap \(d\) between adjacent union nodes use the vector \(h_j\) equal
to \(1/G(\omega_j)\) to the left and zero to the right. The signed cumulative
mass difference is \(h^\top w=h^\top T(PAT)^{-1}PAw\).

On complex unit disks centered on the real band, \(|1/G|\le D\).
Indeed, for \(y=3+\mathrm i\omega,\ |y|\le B+4\), the classical
Weierstrass product for \(1/\Gamma(y)\) gives
\(|1/G|\le2|y|\exp(|y|+|y|^2)\) using
\(|1+v|e^{-\Re v}\le e^{|v|^2/2}\), Euler's constant in \((0,1)\)
and \(\sum_{j\ge1}j^{-2}\le2\).
Cauchy's derivative estimate and the simplex integral formula for divided
differences bound every order of divided difference wholly on one side
by \(D\). The simplex formula follows by iterating the fundamental theorem
of calculus and integrates the order-\(j\) derivative over a simplex of
volume \(1/j!\). Changing nodes from \(\omega\) to \(\mathrm i\omega\)
preserves the modulus. A difference straddling the gap has denominator
of magnitude at least \(d\) in the recursion. Thus by induction the order-\(j\)
bound is \(D(2B/d)^j\) since \(B\ge1,\ d\le2B\). Consequently
\(\|h^\top T\|_1\le mD(2BH/d)^{m-1}\).
The cumulative difference across this gap is bounded by both 1
and \(K_m\epsilon/d^{m-1}\). In one dimension the transport cost is
the sum over gaps of distance times absolute cumulative imbalance
(by monotone matching). Each gap contributes at most
\((K_m\epsilon)^{1/(m-1)}\), proving the estimate.

## SCG-03 · Collision control and limits

For \(r=2s-1\) place signed masses
\((-1)^j\binom rj/2^{r-1}\) at \(j t\) for \(0\le j\le r\) and
\(0<t<B/r\). Positive and negative parts are two disjoint \(s\)-atomic
probabilities. Alternating partial sums give \(W_1=t\) and their total
variation distance (supremum over sets) is 1. Every fixed observed response
difference is an order-\(r\) finite difference of a smooth multiplier and is
\(O(t^r)\) by repeated integration of its bounded derivative on the band.
The estimate is uniform over **all** \(n\). Indeed \(0<z_n\le1\), and
\(A(z_n,\mathrm i\omega)/L(z_n)\) averages
\(\exp(-\mathrm i\omega\log(1+cz_n))\) under a probability law tilted by
\((1+cz_n)^{-3}\), independent of frequency. Derivatives of order \(j\)
have modulus at most \(\log(1+C)^j\). Apply the product rule with the
bounded derivatives of \(G\) on this compact band. Thus even sup-norm
errors over the entire sequence rule out a uniform exponent larger than
\(1/(2s-1)\) and any modulus tending to zero for total variation distance.
Removing phase also fails. Opposite point masses give conjugate responses,
hence identical magnitudes and identical real parts.

## Claim ledger and reproduction

| Local ID | Verdict | Falsification and debt |
|---|---|---|
| SCG-01 | DISCLOSED / PROVED LOCAL under band, sparsity, fixed calibration and exact complex observations | A singular response matrix passing the gate would refute it. Check the row normalization and double divided differences independently. |
| SCG-02 | DISCLOSED / PROVED LOCAL for probabilities | A gap exceeding the cumulative bound breaks the proof. Tighter constants and noisy inversion remain open. |
| SCG-03 | REFUTED for larger uniform exponent, TV recovery or phase loss | Binomial pair above and sign reflection. Separation constraints change the class. |
| Implementation | OBSERVED for tested schedules and collision identities | Rational gates and independent rising-polynomial checks. The 115-digit rectangle check is a diagnostic. |

Run `python -m unittest discover -s tests -p 'test_sparse_chronological_gamma.py' -v` from the root.
The [certificate](certificate.py) uses rational arithmetic for the gate
and constants. The [tests](../../../tests/test_sparse_chronological_gamma.py)
also use the parent antiderivative. No new distribution theorem for BBP,
physical preparation, operator on an invisible subspace, proof of native
sparsity, or priority claim follows. CT-08 still applies to unrestricted laws.
A next experiment should optimize the integer schedule against the bound on
a fixed band and compare independent interval enclosures on held-out nodes.
