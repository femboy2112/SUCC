# The joint Green law at a polynomially closing regulator

**L1–L3 · DISCLOSED / PROVED LOCAL.** The two arithmetic places appear
in the **same** integer preparation. Their local reciprocal responses
become independent in the large-label law, even with a slowly closing
regulator. This statement uses ordinary counting, with the seed and
outgoing edge sharing a label. It makes no assertion of independence
along the future of a single seed.

Use the infinite operators of [A1](ACTION.md) and [E1](EDGE.md),
\(L=B^*B,\ E=BB^*,\ B=I-C\), exponent \(a>1\). Write
\[
 G^H_t(x)=\langle e_x,(H+tI)^{-1}e_x\rangle,\quad H=L,E,\quad t>0.
\]
Both operators use normalized coordinates and the pins \(1,2\).
Let \(X_R\) be uniform on the integers from 3 to \(R\).
For a chronological binary word \(w\) set \(j=|w|,\ s=s(w)\) and
\(A(w)=3^s/2^j\). Let \(P_w(3)\) be the affine numerator from E1.

## L1 · Statement and source law

Independently choose a fair infinite bit string \(b\) and Haar
\(Y\in\mathbb Z_3\), and define the positive series
\[
 S=\sum_{j\ge0} A(b_{[0,j)})^a,\qquad
 W=\sum_{j\ge0}\ \sum_{|w|=j}
 A(w)^a\,1_{\{\,2^jY\equiv P_w(3)\bmod 3^{s(w)}\,\}} .
\]
Empty terms equal one. A word of zero odd count has modulus one.
\(W\) sums compatible incoming words with multiplicities. Its Haar
argument is a uniformly sampled **label**, distinct from the random
affine output of [#879 CN-06](https://github.com/femboy2112/SUCC/pull/879).

Choose natural logarithms and put
\[
 q=(1+\min(a,2))/2,\quad \rho=(1+\sqrt3)/2^{3/2},\quad
 \sigma=\max\{\rho,(1+3^{q-1})/2^q\},\quad
 \delta_a=-\log(\sigma)/32>0.
\]
The second base in the maximum is below one by strict log convexity
between \(q=1\) and \(q=2\). For **every** deterministic sequence
\(t_R\to0\) with \(t_R\ge R^{-\delta_a}\) eventually, one has
\[
 \boxed{\quad (G^L_{t_R}(X_R),G^E_{t_R}(X_R))
               \ \Longrightarrow\ (S,W).\quad}             \tag{1}
\]
The same weak law holds by taking \(R\to\infty\) first at each fixed
\(t>0\), then \(t\downarrow0\). It is a joint weak limit, without
a uniform integrability conclusion. The inverse moments of the
**compressed boxes** in [GREEN.md](GREEN.md) and [INVERSE.md](INVERSE.md)
are a different object.

At \(t=0\) taken **first**, an exceptional integer component would
have \(G^L_0(x)=+\infty\) at every one of its labels, by RCX-04.
Equation (1) cannot be used with that order of limits.

## L2 · Proof by matching two tests of the same resolvent

For each \(H\) write \(H=J^*J\), \(J=I-D\), with \(D=C\) for vertices
and \(D=C^*\) for edges. At label \(x\) put
\[
  p_i=(D^*)^i e_x,\quad g_m=\sum_{i<m}p_i,\quad
  M_i=\|p_i\|^2,\quad F_m=\sum_{i<m}M_i .
\]
All coordinates are nonnegative. In either case \(M_0=1\).
The variational expression
\[
 \sqrt{G^H_t(x)}
    =\sup_{f\ne0}
       \frac{|\langle e_x,f\rangle|}
            {(\|Jf\|^2+t\|f\|^2)^{1/2}}
\]
follows from Cauchy–Schwarz with equality on the inverse column.
The identity \(J^*g_k=e_x-p_k\) gives the upper test
\[
             \sqrt{G^H_t(x)}\le\|g_k\|+\sqrt{M_k/t}.        \tag{2}
\]

**Fixed depths.** At any fixed \(m\), the joint law of the two
\(F_m\)'s at \(X_R\) converges to that of the partial series \(S_m,W_m\)
using \(j<m\). The vertex terms are the literal forward ratios raised
to \(a\), tending on each parity cylinder to \(A_j^a\).
The edge terms are sums of \((x/z)^a\) over \(T^j z=x\), tending to
the prescribed incoming weights on their output progressions.
These depend, up to vanishing error, on residues mod \(2^m\) and
\(3^m\) respectively. CRT gives the claimed joint law. This is the
fixed-depth use of [E1 and E5](EDGE.md).

Write \(r_L=1/(2a)\), \(r_E=q/a\), both in \((0,1)\).
The respective expectations of the \(r_H\) powers of the \(j\)-th
terms of \(S,W\) are at most \(\sigma^j\).
For vertices this is the fair moment of \(A_j^{1/2}\).
For edges subadditivity gives the sum of \(3^{-s}A(w)^q\) over words
of length \(j\), equal to \(((1+3^{q-1})/2^q)^j\).
Thus both series converge almost surely by summability and
subadditivity. At fixed \(j\) these estimates also hold in the
large-\(R\) limit for \(M_j^{r_H}\), since the entries are bounded
at fixed depth.

**Upper test at growing depth.** Set \(k=\lfloor(\log R)/16\rfloor\).
One can ignore \(x<\sqrt R\) at cost \(o(1)\) in probability.
For a word of length \(i\le k\) its output offset is at most
\((3/2)^i-1\) by maximizing the affine law at input zero.
In the forward direction all intermediate states exceed 2 for
large \(R\), since they are at least \(\sqrt R/2^k\).
The forward ratio is at most \(2A(w)\) since
\(3^k/\sqrt R=o(1)\). In reverse, \(T^i z=x\) implies
\(x/z\le2A(w)\) since the output offset is \(o(\sqrt R)\).
Each required input or output class has proportion at most twice its
uniform mass for large \(R\), since both moduli are at most \(3^k\).
Consequently, uniformly for \(i\le k\),
\[
      \mathbb E[1_{\{X_R\ge\sqrt R\}}M_i^{r_H}]
               \ll_a \sigma^i .                           \tag{3}
\]
For vertex \(g_k\) the supports of \(p_i\) are disjoint unless the path
repeats. For each full length-\(k\) word and pair of cuts the equality
is affine with nonzero slope difference, thus possible for at most
one starting value. For edge \(g_k\), intersecting fibers require the
target to be periodic with period at most \(k\), hence again finitely
many possibilities per word. Both exceptions together have probability
\(O((k+1)^2 2^k/R)=o(1)\).
Thus \(\|g_k\|^2=F_k\) off these exceptions. By (3) the last term in
(2) goes to zero in probability since
\(t_R^{-r_H}\sigma^k\ll_a R^{-\delta_a}\).
For any fixed \(\epsilon>0\) and \(m<k\),
\[
 \limsup_{R\to\infty}\Pr(F_k-F_m>\epsilon)
            \ll_{a,\epsilon}\sigma^m .                    \tag{4}
\]
Indeed use subadditivity, (3) and Markov's inequality.
The same upper estimates apply to fixed \(t>0\) as \(R\to\infty\).

**Lower test using the other port.** Fix \(m\) and take \(l\ge m\).
Use \(f=\sum_{i<l}D^i g_m\).
Since \(Jf=g_m-D^l g_m\) and
\(\langle e_x,f\rangle=\langle g_l,g_m\rangle\ge\|g_m\|^2\),
\[
 \sqrt{G^H_t(x)}
 \ge \frac{\|g_m\|^2}{\|g_m\|+\|D^l g_m\|+\sqrt t\,\|f\|}
 \ge \sqrt{F_m}-\|D^l g_m\|-\sqrt t\,\|f\| .                \tag{5}
\]
Here \(\|g_m\|^2\ge F_m\) by nonnegativity.
At fixed \(m,l\) the last norm is uniformly bounded by boundedness
of \(C\). For every fixed \(m\),
\[
 \lim_{l\to\infty}\limsup_{R\to\infty}
       \Pr(\|D^l g_m\|>\epsilon)=0.                       \tag{6}
\]
For the vertex test each \(p_j\) for \(j<m\) is a bounded multiple of
\(e_{T^j x}\) or zero. At fixed \(j\) the image law of \(X_R\) is
dominated by a constant depending on \(j\) times the uniform law up to
\(2^j R\), since each label has at most \(2^j\) predecessors.
Now \(\|C^l e_y\|^2\) is the edge \(M_l(y)\), whose fixed-depth
fractional moment decays exponentially in the label limit.
For the edge test, disjoint depth-\(j\) fibers give
\((C^*)^l C^j e_x=\|C^j e_x\|^2(C^*)^{l-j} e_x\) for \(l\ge j\).
The first factor is bounded at fixed \(j\), and the other norm uses the
vertex \(M_{l-j}\). Apply the same moment estimate. This proves (6).

For clarity, first choose \(m\) large in (4), then \(l\) large at that
fixed \(m\) in (6), and only then take \(R\) large with the stated
\(t_R\). Equations (2) and (5) squeeze both square roots in probability
to within arbitrarily small errors of their corresponding
\(\sqrt{F_m}\). The joint fixed-depth law and almost sure convergence
of the two partial series imply (1), for example by testing bounded
Lipschitz functions of the square roots and using continuity of squaring.
For fixed \(t>0\) existence of the inner weak limit follows by uniform
polynomial approximation to \((s+t)^{-1}\) on the common compact
spectral interval. Each polynomial diagonal has a limiting joint law.
Indeed its finitely many walks have affine labels, legality determined
eventually by congruences, and weights tending to constants on those
classes. A return equation is an affine identity or excludes all but
one input. This is the uncut counterpart of G2. In (5) now send \(t\)
to zero after that inner limit, keeping \(m,l\) fixed until the
\(\sqrt t\) term vanishes. The same squeeze proves the iterated law.

## L3 · The distinct moment thresholds

For \(p>0\),
\[
      \mathbb E S^p<\infty\ \Longleftrightarrow\ p<1/a,
      \qquad
      \mathbb E W^p<\infty\ \Longleftrightarrow\ p<2/a.
\]
For \(S\), when \(p<1/a\), subadditivity reduces finiteness to
\(\mathbb E_{\rm fair}A_1^{ap}<1\) by strict concavity.
At \(p=1/a\), stop the tilt of E1 at the first crossing of \(M\).
Under that tilt the crossing occurs almost surely since
\(\Pr_*(A_j<M)\le\sqrt M\,\rho^j\).
Its slope is at most \(3M/2\), so the fair crossing probability is
at least \(2/(3M)\) by summing the stopping words. Thus
\(\Pr(S\ge M^a)\ge2/(3M)\), which forces divergence at equality.

For \(W\), let \(W_j'\) be its depth-\(j\) term. We proved exponential
decay of \(\mathbb E (W_j')^{q/a}\) in L2.
Equation (2) of E5 gives the polynomial bound
\(\mathbb E(W_j')^{2/a}\ll_a(1+j)^{1+2/a}\).
That counting estimate uses only \(a>1\). Interpolation by Hölder
therefore gives exponential decay at every intermediate power, and
smaller positive powers follow by Jensen. Sum the terms by subadditivity
for \(p\le1\), or Minkowski for \(p>1\).
At the endpoint the peak progressions of E3 give
\(\Pr(W\ge M^a)\gg M^{-2}/\sqrt{\log M}\). Each progression is exactly
a compatible ternary mark in \(W\), without the need for continuation
after the peak. Integration of this tail shows divergence even at
\(p=2/a\). Larger moments diverge by monotonicity since \(S,W\ge1\).

**Failure boundary.** The fixed-depth controls in [action.py](action.py)
test the two telescopes, ternary multiplicities and CRT separation.
They do not test the infinite limit. At finite \(R\), the two readings
are functions of one label and can be correlated. For the mutation
\(T(3)=3\), projecting at that label detects a zero atom, while (1)
is unchanged. A path through the altered edge at depth \(k\) starts or
ends within \(O(2^k)\) labels of the origin, below the moving cutoff in
(3). The bounded-depth lower tests and the joint law therefore still
apply. A pointwise conclusion would require a bound with the label
held fixed, not further tuning of \(\delta_a\).
