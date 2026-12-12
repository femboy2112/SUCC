# Green susceptibility in the vacuum basin and in large boxes

**Scope.** G1–G4b below are DISCLOSED / PROVED LOCAL by the arguments here.
They address the two different quantifiers in
[RCX-03–05, PR 880](https://github.com/femboy2112/SUCC/blob/9944b5bb396dfef93661979e68b57800a9ef9b15/research/2026-12-11/principia_reciproca_collatz/README.md).
The continuous spectral obstruction already occurs **inside the actual basin of 1**.
Low-energy modes also occupy a quantitatively bounded portion of the
large-box spectrum. Neither assertion presumes coverage of all integers by that basin.

Use the shortened forward map \(T(n)=(3^b n+b)/2\), \(b=n\bmod 2\), and
\(\mu(n)=n^{-a}\) for fixed \(a>1\). Pin 1 and 2 to zero. In weighted
\(\ell^2(\mu)\) use the bounded positive operator \(H\) with form

\[
  E(f)=\sum_{n\ge1}\mu(n)|f(n)-f(Tn)|^2.
\]

The predecessors of \(y\) are \(2y\) and, for \(y=2\bmod 3\), \((2y-1)/3\).
Their total weight is at most \((2^{-a}+3^a)\mu(y)\). Thus
\(\|H\|\le M_a=(1+\sqrt{2^{-a}+3^a})^2\).
For \(R\ge3\) an integer, \(H_R\) is the compression to \(3,\dots,R\),
with **all** exterior edges charged on zero-extended functions.
It is positive definite since every vertex has a doubling path out of the box.
The empirical measure \(\nu_{a,R}\) assigns weight \(1/(R-2)\) to each
eigenvalue including multiplicity. Write \(e_x=1_{\{x\}}/\sqrt{\mu(x)}\).

## G1. Forced large susceptibility on a terminating rail

For each \(m\ge1\), put
\[
 j_m=(3^m+1)/2,\quad y_m=V_{j_m}=(4^{j_m}-1)/3,\quad
 x_m=2^m(y_m+1)/3^m-1.
\]
Then \(x_m\) is a positive integer above 2. Its first \(m\) steps are odd
and end at \(y_m\). From there it reaches \(2^{3^m}\) and halves down to 2.

Indeed, \(y_m+1=2(2^{3^m}+1)/3\) has 3-adic valuation \(m\).
For \(u=-1\bmod3\), the factor \(u^2-u+1\) is 3 modulo 9, so
cubing \(u\) raises \(v_3(u+1)\) by exactly one, starting from \(u=2\).
The odd-step rule multiplies the shifted coordinate \(x+1\) by \(3/2\),
proving all parity assertions. In particular \(x_m+1\ge2^{m+1}\).

For this selected family the diagonal susceptibility
\(G_a(x)=\lim_{s\downarrow0}\langle e_x,(H+sI)^{-1}e_x\rangle\)
satisfies
\[
 G_a(x_m)>(3/2)^{am},\qquad
 \lim_{m\to\infty}\frac{G_a(x_m)}{(3/2)^{am}}
 =\frac{1}{1-(2/3)^a}+\frac{3^a}{2^a-1}.
\]

For completeness, on any path hitting the pins, telescoping and weighted
Cauchy–Schwarz give minimum energy \(1/\sum_{n\text{ on path}}n^a\)
at value one on its starting vertex, excluding the pins from the sum.
The minimizer drops proportionally to \(n^a\) and is extended constantly
to all side branches by first join, zero elsewhere. This belongs to the
Hilbert space by summability. The inverse diagonal of \(H+sI\) is
\(\mu(x)\) divided by the corresponding minimum of
\(E+s\|\cdot\|^2\), by Cauchy–Schwarz and the inverse column.
Testing the bounded minimizer gives the claimed limit formula for the
path sum as \(s\downarrow0\). Here \(y_m/x_m>(3/2)^m\).
In units of \(y_m^a\) the rising part including the peak \(y_m\)
has terms \((((2/3)^i(y_m+1)-1)/y_m)^a\) for \(0\le i\le m\),
bounded by \((2/3)^{ia}\) and converging termwise to that bound.
The subsequent halving part contributes
\(\sum_{h=2}^{3^m}2^{ha}/y_m^a\to3^a/(2^a-1)\).
Finally \(y_m/[x_m(3/2)^m]\to1\).

**Spectral corollary.** Restrict \(H\) to the reducing subspace of
vertices eventually hitting the pins. Its kernel is zero, yet for **every**
\(\lambda>0\) its projection onto \((0,\lambda]\) has infinite rank.
Indeed, the ancestor sets \(C_m=\{n:T^i n=y_m\text{ for some }i\ge0\}\)
are pairwise disjoint since each \(y_m\) goes only to powers of two
and the pins thereafter. Each indicator pays only the outgoing
\(y_m\) edge, with destination outside all these sets. Hence the
tail span for \(m\ge m_0\) has Rayleigh quotient at most
\(\sup_{m\ge m_0}(x_m/y_m)^a\le(2/3)^{a m_0}\).
Intersect with the orthogonal complement of any putative finite-rank
low projection to obtain a contradiction. Zero energy forces constancy
along forward edges to the pins, hence injectivity on this subspace.
Consequently zero belongs to its continuous and essential spectrum,
even if a disconnected component contributes a zero eigenvalue to the
full operator. This does not assert absolutely continuous spectrum.

## G2. A trace limit with a quantitative upper bound

The measures \(\nu_{a,R}\) converge weakly to a probability \(\nu_a\).
For a fair word let \(A_j=3^{b_0+\cdots+b_{j-1}}2^{-j}\), \(A_0=1\).
Let \(U\) be uniform on \((0,1)\) independent of the word. Then for every
\(s>0\),
\[
 \int\frac{d\nu_a(t)}{t+s}
 \le \mathbb E\min\left\{s^{-1},\frac{2^a U^{-a}}{1-2^{-a}},
                   \sum_{j\ge0} A_j^a\right\}.                    \tag{1}
\]
In particular, as \(\lambda\downarrow0\),
\[
 \nu_a([0,\lambda])\ll_a
 \begin{cases}
 \lambda^{2/a}&a>2,\\
 \lambda\log(1/\lambda)&a=2,
 \end{cases}
 \qquad
 1<a<2:\quad \int t^{-1}d\nu_a(t)<\infty,\quad
 \nu_a([0,\lambda])=o(\lambda).
\]
There is no limiting atom at zero. An exceptional component, if present,
cannot be excluded by this fact.

**Existence.** In normalized coordinates the diagonal at \(n\) is
\(1+\sum_{Ty=n}\mu(y)/\mu(n)\), with exterior predecessors included.
An internal edge from \(y\) to \(Ty\) has off-diagonal entries
\(-\sqrt{\mu(y)/\mu(Ty)}\). Expand each fixed normalized trace
moment of order \(k\) as a sum over closed walks, allowing stays.
There are finitely many walk types. Along one type all labels are affine
rational functions of the initial label \(n\), with denominators dividing
\(6^{k+1}\) including the diagonal predecessor checks. Legality of
all parity and predecessor choices is fixed on residue classes modulo
\(6^{k+2}\). Return is either an affine identity or occurs for at most one
integer, whose normalized contribution vanishes. For fixed \(n/R\to u>0\)
away from finitely many cutoff boundaries the box tests stabilize and
each weight tends to a finite limit. Bounded Riemann sums on each
progression therefore converge, with the segment \(u\le\delta\) negligible
as \(\delta\downarrow0\). All moments converge on the common compact
interval \([0,M_a]\), proving weak convergence by polynomial approximation.

**Resolvent.** Temporarily pin every label up to \(\epsilon R\) as well.
For fixed \(s>0\), interlacing changes the normalized resolvent trace by
at most \(\lfloor\epsilon R\rfloor/((R-2)s)\), keeping denominator \(R-2\).
At each remaining vertex the diagonal is at most \(s^{-1}\). Telescoping
along successive doubles until the first outside label gives the second
bound in (1), with \(U=x/R\), by summing the edge resistances
\((2^i x)^a\) and multiplying by \(x^{-a}\).
Independently, if within \(k\) forward steps the path hits any pin or exits,
the diagonal is at most \(\sum_{j<k}(T^j x/x)^a\) by the same argument
on the path before first exit. No vertex repeats before such an exit.

For fixed \(k\), the parity words occur once each modulo \(2^k\).
Indeed, lifting the start by \(2^j\) preserves the first \(j\) bits and
changes the next state by an odd power of 3. Thus the normalized counts
jointly with \(x/R\) converge to the product of fair bits and \(U\).
For \(x/R\ge\epsilon\) the ratios converge to the \(A_j\), uniformly
for fixed \(k\), and cutoff ties have limiting measure zero. First send
\(R\to\infty\), then \(k\to\infty\). The finite exit test succeeds
almost surely in this limit: \(\mathbb E\sqrt{A_k}=\rho^k\) with
\(\rho=(\sqrt{3/2}+\sqrt{1/2})/2<1\), so the chance that
\(U A_k>\epsilon\) tends to zero. Use the bound \(s^{-1}\) for failed
tests. Finally send \(\epsilon\downarrow0\). This proves (1), without
asserting even one unbounded-time transfer for a selected seed.

**Tail calculation.** For \(v\ge1\), the fair nonnegative martingale
\(A_j\) crosses \(v\) with probability at most \(1/v\), by stopping at
the first crossing or a finite horizon and then increasing that horizon.
On a length-\(j\) cylinder the tilted law with independent odd probability
\(3/4\) has density \(A_j\) relative to fair bits. Under this tilted law
\(\mathbb E_* A_j^{-1/2}=\rho^j\). The tilted expected number of visits
of \(\log A_j\) to **any** interval of length one is at most
\(e^{1/2}/(1-\rho)\): after first entrance, a visit \(l\) steps later
requires an independent log increment at most one, of probability
at most \(e^{1/2}\rho^l\). Therefore
\[
 \mathbb E\sum_{j:A_j\le v} A_j^a
 =\mathbb E_*\sum_{j:A_j\le v} A_j^{a-1}
 \ll_a v^{a-1}
\]
by dividing the log range downwards from \(\log v\) into unit intervals.
Markov and the crossing bound give
\(\Pr(\sum A_j^a>v^a)\ll_a 1/v\).
Independence of \(U\) now gives an \(O_a(t^{-2/a})\) tail for the
minimum of the last two terms of (1). Integrate this tail up to
\(1/s\) and use \(\nu_a([0,s])\le2s\int(t+s)^{-1}d\nu_a(t)\).
For \(1<a<2\) monotone convergence gives a finite inverse moment and
\(\nu_a([0,s])/s\le\int_{[0,s]}t^{-1}d\nu_a(t)\to0\).

## G3. First crossings with controlled coalescence

For sufficiently large real \(Q\), let
\[
 L=\log Q,\quad h=\tfrac34\log3-\log2>0,\quad
 \sigma^2=3(\log3)^2/16,\quad N=\lceil2L/h\rceil,\quad
 D=4\sigma\sqrt N,\quad B=65536.
\]
Require \(D\le L\), and take any real \(X\ge\max(4B,8\cdot2^N)\).
There are at least \(X/(24Q)\) distinct positive integer starts
\(x\in[X,5X/4]\) with a first actual crossing
\(z=T^i x\ge QX\) by step \(N\). One can select this many with
\(z\le 2QX\) and with **each** terminal label shared by at most
\[
 K=(B+1)\left(1+\left\lceil\frac{2D+\log(9/4)}h\right\rceil\right)
 =O(\sqrt{\log Q})
\]
selected starts.

**Proof.** Write the positive affine law
\[
 T^j x=A_j(x+\beta_j),\qquad
 \beta_j=\sum_{i<j}\frac{b_i}{3A_i}.
\]
Use the tilted word law above only for counting cylinders. Then
\(\log A_j-jh\) is a centered sum of independent increments of variance
\(\sigma^2\) each. Its absolute maximum through \(N\) exceeds \(D\)
with probability at most \(N\sigma^2/D^2=1/16\):
partition by the first such time, on which the conditional expected
final square is at least \(D^2\). Also
\[
 \mathbb E_*\sqrt{\beta_N}
 \le \frac1{\sqrt3}\sum_{i<N}\rho^i<20
\]
using \(\rho<97/100\), so \(\beta_N>B\) has probability below
\(20/256\). Thus with tilted probability greater than half, the first
crossing \(A_m\ge Q\) occurs by \(N\), since \(Nh-D\ge L\),
and the two good bounds hold through \(m\). Keep the prefix-free list
of all first crossings satisfying the two bounds **through the crossing**.
Since \(A_m<3Q/2\), the list has fair probability at least \(1/(3Q)\).
There are at least \(X/(8\cdot2^N)\) complete periods of length
\(2^N\) in the interval, and each realizes exactly the fair counts.
This proves the asserted lower count of literal starts.

For any such start the actual crossing is no later than \(m\), and its
label is below \(3QX/2+1/2\). At its time \(i\),
\(2Q/3\le A_i<3Q/2\), using \(x+\beta_i\le3X/2\).
Thus \(ih\) lies in an interval of length \(2D+\log(9/4)\).
For fixed \(i\) the possible multipliers differ by factors of 3, so
there is at most one in this range. Given \(z\) and \(i\), the start
is in \([z/A_i-B,z/A_i]\). This proves the multiplicity bound, a step
that mere count of good words would miss.

## G4. Many small eigenvalues despite full exterior leakage

Put
\[
 d_a=\min\{1/4,(24C_a)^{-1/(a-1)}\},\qquad
 C_a=3^{a-1}/(a-1),\qquad X=d_a R Q^{-(a+1)/(a-1)}.
\]
Take \(Q,X\) as in G3. With \(\Lambda_Q=16(5/4)^a Q^{-a}\),
\[
 \#\{\lambda_i(H_R)\le \Lambda_Q\}\ \ge\ \frac{X}{48QK}.        \tag{2}
\]
The scale condition requires only polynomially large \(R\) in \(Q\)
for fixed \(a\). In particular,
\[
 \boxed{\displaystyle
 \nu_a([0,\lambda])\ \gg_a\
 \frac{\lambda^{2/(a-1)}}{\sqrt{\log(1/\lambda)}}}
 \qquad(0<\lambda\text{ sufficiently small}).
\]
Thus \(\int t^{-p}d\nu_a(t)=\infty\) for \(p\ge 2/(a-1)\)
by integrating \(p\lambda^{-p-1}\nu_a([0,\lambda])\) near zero.
The upper and lower rates leave a real exponent gap.

**Proof.** Let \(S\) be the number of selected starts in G3 and \(Z\)
their set of crossing labels, all in the box since \(2QX\le R\).
To each \(z\in Z\) assign the cell \(F_z\) of vertices in \([3,R]\)
whose first hit of \(Z\), allowing time zero, is \(z\) before leaving
the box or hitting the pins. Vertices with no such hit remain unassigned.
The cells are disjoint. Each selected start lies in the required cell
because its entire earlier path is below \(QX\) and cannot have reached
the pins. Write \(s_z\) for its cell's selected count,
\(1\le s_z\le K\). For \(f_z=1_{F_z}\),
\[
 \|f_z\|^2\ge s_z(5X/4)^{-a},\qquad
 \sum_z E(f_z)\le 2\left[S(QX)^{-a}+C_a R^{1-a}\right]
 \le 4S(QX)^{-a}.
\]
Indeed, changes on internal edges can originate only at \(Z\), by
first-hit assignment. Every edge crossing the outer boundary has
source \(n>R/2\), so its total weight is at most
\(\lfloor R/2\rfloor^{1-a}/(a-1)\le C_a R^{1-a}\).
Pin edges below the box cost zero. Each edge contributes to at most
two cell energies. For the last inequality use
\(C_a R^{1-a}\le X^{1-a}/(24 Q^{a+1})\le S(QX)^{-a}\).
Keeping only the cells with
\(E(f_z)\le8s_z(QX)^{-a}\) retains at least half the selected starts,
hence at least \(S/(2K)\) cells. Each retained indicator has Rayleigh
quotient at most \(8(5/4)^a Q^{-a}\). For a linear combination, each
edge has at most two nonzero terms, so its energy is bounded by twice
the coefficient-square weighted sum of these energies. Orthogonality
and the min–max principle give (2). At fixed \(Q\) send \(R\to\infty\)
using weak convergence on the closed set \([0,\Lambda_Q]\), then solve
\(\lambda=\Lambda_Q\) for \(Q\). No exchange with the exit-time limit
of an individual orbit has been used.

## G4b. Stronger bound from the inverse ternary register

G4 charged the entire exterior to the selected cells. A reverse-word
sieve improves the power at the cost of logarithms. For fixed \(a>1\),
\[
 \boxed{\displaystyle
 \nu_a([0,\lambda])\gg_a
 \lambda^{(2a-1)/(a(a-1))}
 [\log(1/\lambda)]^{-1/2-9/(4(a-1))}}.                 \tag{3}
\]
In particular the inverse moments diverge whenever
\(p>(2a-1)/(a(a-1))\). At \(a=2\) this is the bound
\(\lambda^{3/2}/[\log(1/\lambda)]^{11/4}\) up to a constant.
The endpoint of this improved moment test is left open.

**Parameters.** Retain \(Q,N,K,\rho\) of G2–G3. Set
\[
 H_*=32 Q\sqrt K,\qquad k=\lceil c_a\log Q\rceil,\qquad
 J=(8k^2 H_*)^{1/(a-1)},\qquad Y=R/J,\quad X=Y/Q.
\]
Choose the fixed constant \(c_a\) large enough that \(k\ge N\) and
\((2J)^{3/2}\rho^k\le H_*^{-2}\) for all sufficiently large \(Q\).
This is possible since \(K=O(\sqrt{\log Q})\) and it suffices that
\(c_a>2/h\) and \(c_a|\log\rho|>2+3/(2(a-1))\).
Require \(J\ge2\), \(Y\ge 3^k\) and the G3 lower bound for \(X\).
Again \(R\) can be polynomially large in \(Q\).

**Cull terminal labels by suffixes.** G3 gives at least
\(Y/(24Q^2 K)\) distinct crossing labels in \([Y,2Y]\).
A word \(w\) of length \(t\le k\) and odd count \(u\) can end
only in a single residue class modulo \(3^u\), by
\(2^t y=3^u n+P_w(3)\). Consequently it can end at at most
\(2Y3^{-u}\) labels in this interval. Write \(A_w=3^u/2^t\).

1. Remove labels admitting any incoming word of length at most \(k\)
   with \(A_w>H_*\). Reading backwards, stop at first excess. The
   resulting reversed list is prefix-free, with product weights
   \(3^{-u}A_w^2=3^u/4^t\) summing to at most one. The number removed
   is at most \(2Y H_*^{-2}\). Overlaps of terminal cosets can only
   decrease this union bound.
2. Remove labels admitting an incoming word of length exactly \(k\)
   with \(A_w\ge1/(2J)\). Since
   \(\sum_{|w|=k}3^{-u}A_w^{3/2}=((1+\sqrt3)/2^{3/2})^k=\rho^k\),
   this removes at most \(2Y(2J)^{3/2}\rho^k\le2Y H_*^{-2}\).

At least \(Y/(48Q^2 K)\) crossing labels remain. Neither removal
assumes uniformity of selected targets in their ternary classes.

**Exterior cost per surviving target.** Form first-hit cells using only
the remaining targets. If an edge from \(n>R\) enters one such cell
for \(y\), let \(t\) count the steps from \(n\) through first hit of
\(y\). Necessarily \(n\le2R\). If \(t>k\), the last \(k\) steps
start in the box and hence satisfy
\[
 y\le A_w R + (3/2)^k-1.
\]
The offset bound follows by taking all odd steps from affine input
zero. As \(Y\ge3^k\), this forces \(A_w\ge1/(2J)\), already excluded.
Thus \(1\le t\le k\). The same argument using \(n\le2R\)
and positivity of the offset gives
\(1/(4J)\le A_w\le2/J\). There are at most two such slopes at each
length, since successive slopes at fixed length differ by a factor of 3.

Crucially, every suffix ending at \(y\) has slope at most \(H_*\).
The offset is the sum over odd letters of one half times the slope of
the subsequent suffix, including the empty suffix. It is in
\([0,kH_*/2]\). For each length and slope, all possible incoming
sources \(n\) therefore lie within a single interval of length at most
\(2kH_*J\). Counting integers gives at most \(6k^2H_*J\) exterior
edges per surviving cell. Their weight is at most
\[
 6k^2H_*J R^{-a}=6k^2H_*J^{1-a}Y^{-a}\le Y^{-a}.
\]
This is where ordering of the additive convolution matters.

Every surviving cell contains its selected start of size at most
\(5X/4\). Summed over cells, internal edges cost at most
\(2Y^{-a}\) per cell on average, and exterior edges at most
\(Y^{-a}\) apiece in total per cell. At least half the cells have
energy at most \(6Y^{-a}\). Their span, by the same edge inequality
as G4, has Rayleigh quotient at most \(12(5/4)^a Q^{-a}\).
The rank is at least \(R/(96JQ^2 K)\). Since
\(J\ll_a[Q(\log Q)^{9/4}]^{1/(a-1)}\), passage to the trace limit
as in G4 proves (3). This argument uses the reverse-suffix construction
suggested during the companion action calculation.

## G5. Falsifiers, provenance and remaining dependency

* **REFUTED.** Removing the zero eigenvectors would restore a positive gap.
  G1 constructs disjoint low modes wholly inside the pinned basin.
* **REFUTED.** One can count every good source as a separate target cell.
  The first crossings of 512 from 263, 274, 284, 285 and 310 all land
  on 593 within 20 steps, as recorded by the probe. G3 uses
  the measured affine offset and the possible hitting times to pay for
  coalescence. The tilted law is a counting device only.
* **REFUTED.** Strict positivity of each finite compression certifies
  connection. Changing \(T(3)\) to 3 creates a disconnected component.
  The doubling path still proves finite positivity for every box.
  The trace limit even stays identical since only one edge form changes.
* **OPEN.** A pointwise bound for a specified unclassified seed requires
  control of that seed's spectral measure down to zero. G2 takes the
  large-box limit first at fixed positive regulator. G4 counts many
  vulnerable modes, with no guarantee about their overlap at that seed.
  Tighten the gap by estimating first-hit multiplicities across
  **different** word lengths and exterior flux into the same cells.
  A proposed improvement must survive the self-loop mutation, or exhibit
  exactly which arithmetic step invalidates it.
* **Origins.** The parity bijection is classical, see
  [Bernstein–Lagarias](https://doi.org/10.4153/CJM-1996-060-x).
  The affine law and the variance rail come from
  [PR 879](https://github.com/femboy2112/SUCC/blob/c4c3efe097f2517ab7e2dd1dd51975fd1c7eedfe/research/2026-12-11/principia_convolutionis/README.md).
  The graph form and the single-path formula are from RCX. The results
  here combine them with elementary finite change of measure, variational
  estimates and trace limits. No claim of literature priority.
  [Tao's first-passage work](https://doi.org/10.1017/fmp.2022.8)
  concerns a different almost-all problem. No ternary mixing theorem
  is invoked. [Probe](green.py) and [receipt](green.json) are finite
  controls, including reduced-scale cell tests. They do not instantiate
  the very large asymptotic cutoff in G3.
