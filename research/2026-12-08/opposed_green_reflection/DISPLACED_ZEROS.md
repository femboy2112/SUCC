# The arithmetic continuation has displaced real zeros

Two functions in the [original evaluation family](https://github.com/femboy2112/SUCC/blob/526481f8aa46a13bb89b4f6f3c9de09849ea6ea0/research/2026-12-08/interferentia_evaluation_germ/EULER_SEAM.md) give different readings. Write \(d=(1,4,5,6)\), \(w=(4,-2,-1,-1)\), \(a_{k,i}=8k+d_i\). The geometrically weighted endpoint is \(X(s)=\sum_{k\ge0}16^{-k-1}\sum_iw_i a_{k,i}^{-s}\). Its only real zero is \(s=0\), where it is simple. Indeed in each block the smallest address has positive weight four and the three larger addresses have total weight minus four. For real \(s<0\) each block is strictly negative, for \(s>0\) strictly positive, and at zero its derivative is strictly positive. Integrality in EG-05 therefore describes loss of fractional phase at negative integers. Its genuine real zero set is already determined by order within each original block.

The unweighted function is \(R(s)=8^{-s}\sum_i w_i\zeta(s,d_i/8)\). Its possible pole at one cancels. It has a true lattice of displaced real zeros on the far left, with a source-determined offset and a first correction. All its integer values \(R(-m)\) are nonzero.

## Exact reflected sum

Put \(N=1-s\), \(C_k=\sum_iw_i\exp(2\pi i k d_i/8)\), and
\[
 H(N)=\frac12\sum_{k\ge1} k^{-N}
       \left(e^{-i\pi N/2}C_k+e^{i\pi N/2}\overline{C_k}\right).
\]
For \(\Re N>1\), absolute convergence and Hurwitz reflection give
\(R(1-N)=2\,8^{N-1}\Gamma(N)(2\pi)^{-N}H(N)\). The prefactor never vanishes there. This is a decoration of the classical Fourier expansion by the four given lane weights. [DLMF 25.11.9](https://dlmf.nist.gov/25.11.E9)

Here
\[
 C_1=2+5/\sqrt2+i(1+5/\sqrt2),\qquad C_2=-1+3i.
\]
Let \(\theta=\arg C_1\), \(\delta=2\theta/\pi=0.4369937873\ldots\). In particular both components are nonzero. The leading term is \(H_0(N)=|C_1|\cos(\pi N/2-\theta)\). For \(\sigma=\Re N>1\) and \(t=\Im N\),
\[
 |H(N)-H_0(N)|\le 8\bigl(\zeta(\sigma)-1\bigr)\cosh(\pi t/2).
\]
This follows directly from \(|C_k|\le8\).

**Integer sign theorem.** For \(m\ge0\),
\[
 \operatorname{sgn}R(-m)=(-1)^{\lfloor(m+1)/2\rfloor}.
\]
When \(N=m+1\) is even and at least two, the cosine picks out \(\Re C_k\). The magnitude of the tail is bounded by \(8(\zeta(2)-1)<5.17<\Re C_1\). When \(N\) is odd and at least three, the sine picks out \(\Im C_k\), and the tail is bounded by \(8(2^{-3}+\int_2^\infty x^{-3}dx)=2<\Im C_1\). The sign of the leading trigonometric coefficient gives the displayed formula. For \(m=0\), use \(R(0)=15/8\) directly. It follows also that there is a genuine zero in \((-1,0)\).

**Displaced-zero theorem.** For each \(j\ge1\), the infinite vertical strip
\[
 2j+\delta<\Re(1-s)<2j+2+\delta
\]
contains precisely one zero of \(R(s)\). It is real, simple, and lies in \((-2j-1,-2j)\). These roots exhaust the zero set throughout \(\Re s\le-1-\delta\).

To prove it, use the rectangular part of each strip with \(|t|\le1\) in the \(N\)-plane. On its vertical sides \(|H_0|=|C_1|\cosh(\pi t/2)\). At any \(|t|\ge1\) the identity \(|\cos(u+iv)|^2=\cos^2u+\sinh^2v\) gives \(|H_0|\ge |C_1|\tanh(\pi/2)\cosh(\pi t/2)\). For every point concerned \(\sigma\ge2\); the latter coefficient is greater than six and the tail coefficient is below 5.17. Thus Rouché's theorem counts exactly the single simple zero of \(H_0\) inside each rectangle, with multiplicities. Outside those rectangles and on their boundaries the same strict inequalities exclude all zeros in this half-plane. Conjugation symmetry forces the root in each rectangle to be real, and the integer sign theorem refines its bracket. The first interval \((-1,0)\) lies outside this half-plane and only existence there is asserted.

**Quantitative shift.** Write \(N_j=2j+1+\delta\). In the \(s\)-coordinate the zero is
\[
 s_j=-2j-\delta-
 \frac{2\,\Im(C_2\overline{C_1})}{\pi |C_1|^2}\,2^{-N_j}
 +O(3^{-N_j}) \qquad (j\longrightarrow\infty).
\]
The coefficient is \(0.2628131158\ldots>0\). Indeed the global strip already places \(1-s_j\) at distance at most one from \(N_j\). On that real interval the tail is \(O(2^{-N_j})\) and the leading cosine is bounded below in magnitude by a positive constant times distance from its root. Therefore \(u=1-s_j-N_j=O(2^{-N_j})\). Evaluate at \(N_j+u\). The leading linear term is \((-1)^{j+1}|C_1|\pi u/2\); the \(k=2\) term is \((-1)^j2^{-N_j}\Im(C_2 e^{-i\theta})+O(4^{-N_j})\). The \(k\ge3\) tail is \(O(3^{-N_j})\) by integral comparison for real \(N_j+u\). Solving yields the formula. It exhibits a period-two zero spacing from the reflected trigonometric factors and an offset determined by the original four lanes' parity mixture.

## Where zeta at minus one occurs at every order

In the shifted sum EG-08 set \(c_i=8-d_i\) and \(M_a=\sum_iw_i c_i^a\). At \(-m\), for every \(m\ge2\), grade \(j=m-1\) contributes
\[
 (-1)^{m-1}8m M_{m-1}\,\zeta(-1).
\]
This follows by substituting \(j=m-1\) in the rising-factorial coefficient. \(M_{m-1}>0\) because the largest \(c_i=7\) carries the positive mass and the negative masses total four. The grades \(j=m-2,m-4,\ldots\ge1\) vanish through actual trivial zeta zeros. The remaining grades and the residue at \(j=m+1\) give a total whose nonvanishing sign we have just proved. Thus the \(-1/12\) term recurs at every order \(m\ge2\), and its coefficient alone cannot decide where the full function vanishes. The original π digits are an occupation question at \(X(1)=\pi/16\); this reflection theorem is about \(R\).

The [probe](reflected_zeros.py) checks integer signs by two exact rational formulas, tests the missing continued grade, and compares finite Fourier root brackets. [Receipt](reflected_zeros_receipt.json)
