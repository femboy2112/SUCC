# Two local low-energy laws for the infinite pinned operator

**E1–E5 · DISCLOSED / PROVED LOCAL.** The vertex port of the reciprocal
carrier and its edge port have different low-energy weights when observed
at ordinary integer labels. Their nonzero spectra agree by polar
decomposition. Their coordinate averages need not agree. No termination
hypothesis is imposed.

Take the shortened \(T\), the pins \(1,2\), exponent \(a>1\) and normalized
incidence of [A1](ACTION.md). Identify vertex and outgoing edge coordinates
by label. Thus \(C f(x)=(Tx/x)^{a/2}f(Tx)\), omitting pin values,
\(B=I-C\), \(L=B^*B\), \(E=BB^*\). For \(H=L,E\) write

\[
 d_H(I;R)=R^{-1}\sum_{3\le y\le R}\langle e_y,1_I(H)e_y\rangle ,
 \qquad d_H^-(I)=\liminf_{R\to\infty} d_H(I;R),
 \quad d_H^+(I)=\limsup_{R\to\infty} d_H(I;R).
\]

**Theorem.** Put \(\ell=\log(1/\lambda)\) for sufficiently small
\(\lambda>0\). With constants depending only on \(a\),

\[
 \frac{\lambda^{1/a}}{\ell^{a+5/2}}
 \ll_a d_L^-((0,\lambda])\le d_L^+([0,\lambda])
 \ll_a\lambda^{1/a},
\]
\[
 \frac{\lambda^{2/a}}{\sqrt{\ell}}
 \ll_a d_E^-((0,\lambda])\le d_E^+([0,\lambda])
 \ll_a
 \begin{cases}
 \lambda^{2/a}&a>2,\\
 \lambda\ell&a=2,\\
 \lambda^{2/a}\ell^{1+6/a}&1<a<2 .
 \end{cases}
\]

Thus the logarithmic exponents (log of either bound on density divided by
\(\log\lambda\), in the limit) are \(1/a\) for vertices and \(2/a\) for
edges for every \(a>1\). In particular at \(a=2\) they are \(1/2\) and \(1\).
Both averaged zero atoms vanish. This does **not** exclude individual atoms.
Here we project the infinite operator first and then average coordinates.
[Green G2](GREEN.md) instead cuts off the graph first, charging the exterior
edges, then measures eigenvalues of the compressed vertex operator.
Even the exponents for vertices need not carry over. In fact for \(a=2\)
the upper bound in G2 rules out the vertex rate above for its measure.

## E1 · Two counting measures and one tilt

For a length-\(j\) word \(w\) with \(s\) ones let
\(A=A(w)=3^s/2^j,\ A_i=A(w_{[0,i)})\), with \(A_0=1\). Direct composition
gives
\[
 T^j x=A(x+\beta_w),\quad
 \beta_w=P_w(3)/3^s=\sum_{i<j} b_i/(3A_i).
\]
The word has one input class mod \(2^j\) since adding \(2^i\) leaves
the first \(i\) bits fixed but flips the next parity. Its outputs are
therefore eventually one residue class mod \(3^s\), with exactly one
predecessor in that word. The forward density for the word is \(2^{-j}\).
The reverse density is \(3^{-s}\), counted **with multiplicity** over
words. These are fixed-depth limits of ordinary counts, from
[#879 CN-01](https://github.com/femboy2112/SUCC/pull/879) and the
[classical parity correspondence](https://doi.org/10.4153/CJM-1996-060-x).

The key equality is
\[
                2^{-j} A=3^{-s}A^2=:\mathbb P_*(w).
\]
These probabilities are product weights with odd probability \(3/4\),
valid also in reverse order. Under them
\(\mathbb E_* A_j^{-1/2}=\rho^j\) where
\(\rho=(\sqrt{3/2}+\sqrt{1/2})/2<1\).
For each interval of length one in log slope the expected total number
of visits is bounded by \(e^{1/2}/(1-\rho)\). Indeed, after first entrance
a visit \(i\) steps later requires a fresh log increment at most one,
of probability at most \(e^{1/2}\rho^i\). The same argument is used in
G2. In particular for \(b>0\) and \(M\ge2\),
\[
 \mathbb E_*\sum_{j\ge0} A_j^b 1_{A_j\le M}\ll_b M^b,
 \qquad
 \mathbb E_*\sum_{j\ge0}1_{A_j\le M}\ll1+\log M.
\]
For the second estimate sum the bounded occupation over \([0,\log M]\)
and use \(\rho^j\) for the negative half-line. For \(1<a<2\),
\(\mathbb E_* A_j^{a-2}=r_a^j\) with \(r_a<1\) by strict convexity
between the exponents \(-1,0\) where the single-step moment equals one.

Through any fixed depth \(k\), the density of labels admitting **some**
reverse path with slope at least \(M\) is at most \(M^{-2}\). Sum the
output densities \(3^{-s}\) over first crossings, read in reverse.
Their reversed words form a prefix-free list, so the tilted masses sum
to at most one. The forward analogue is \(M^{-1}\).
All uses of these estimates below send the label cutoff to infinity
**at fixed depth** first. Nothing here generates fresh bits for a single
selected start.

## E2 · Upper bounds by two incidence tests

Set \(M=\lambda^{-1/a}\). For vertices use
\[
 B^*\sum_{j<k}(C^*)^j e_x=e_x-(C^*)^k e_x .
\]
Before the pins, \((C^*)^j e_x=(T^j x/x)^{a/2}e_{T^j x}\).
For fixed \(k\), repeated labels involve only finitely many starting
values since a nonempty word has slope different from one.
Project onto \([0,\lambda]\) for \(L\), use
\(\|1_{[0,\lambda]}(L)B^*\|\le\sqrt\lambda\) by the spectral theorem,
and square with \((u+v)^2\le2u^2+2v^2\).
Discard the forward crossings at cost \(M^{-1}\). For each remaining
word the actual ratios tend to \(A_j\) at large input. The averaged
sum term costs at most
\[
 2\lambda\mathbb E_*\sum_{j<k} A_j^{a-1}1_{A_j\le M}
 \ll_a\lambda M^{a-1}.
\]
The remainder costs at most \(2\mathbb E_* A_k^{a-1}1_{A_k\le M}\),
tending to zero by the occupation estimate. This proves the vertex upper.

For edges take
\[
 f_{k,y}=\sum_{j<k} C^j e_y,\qquad B f_{k,y}=e_y-C^k e_y .
\]
The coordinates of \(C^j e_y\) at \(x\) with \(T^j x=y\) are
\((y/x)^{a/2}\). Ancestor sets at distinct depths through \(k\) are
disjoint except if \(y\) is periodic with period at most \(k\), a finite
exception. Each reverse word contributes asymptotic squared weight
\(3^{-s}A^a\) to the coordinate average. Discard reverse crossings at
cost \(M^{-2}\). As before the remaining terms cost at most
\[
 2\lambda\mathbb E_*\sum_{j<k} A_j^{a-2}1_{A_j\le M}
       +2\mathbb E_* A_k^{a-2}1_{A_k\le M}.
\]
E1 bounds the first term and kills the second as \(k\to\infty\).
This gives the edge upper bounds for \(a\ge2\) and a preliminary
\(O_a(\lambda)\) bound for \(1<a<2\), sharpened in E5. By taking \(\lambda\) arbitrarily
small, both zero-atom densities are zero. Hence subtracting the zero
atom leaves the same limsup and liminf at each fixed positive \(\lambda\).

## E3 · Many integer peaks with two controlled slopes

For every large \(M\) choose \(m=4n\) and \(s=3n\) with
\(n=\lceil\log M/\log(27/16)\rceil\). Put \(A=(27/16)^n\), so
\(M\le A<2M\). There are
\[
                 \gg 2^m/(M\sqrt m)
\]
length-\(m\) words with \(s\) ones for which **every prefix and every
suffix** of length \(i\) has slope at least \(c e^{d i}\), for some
absolute \(c,d>0\).

To verify this, the \(\mathbb P_*\)-probability of \(s\) ones is
\(\asymp m^{-1/2}\) by Stirling. The maximum binomial mass at any
length \(l\) is \(O((l+1)^{-1/2})\) by the consecutive probability
ratio and Stirling at the mode. Thus conditioning on this total
multiplies probabilities of events in the first \(i\) bits by at most
\(C\sqrt{m/(m-i+1)}\le C\sqrt{i+1}\), by the remaining binomial mass.
The same holds for the last \(i\) bits. Choose \(d>0\) with
\(\rho e^{d/2}<1\). The conditional union bound for any failure is
\(\le 2C\sqrt c\sum_{i\ge1}\sqrt{i+1}(\rho e^{d/2})^i\), less than
half for small \(c>0\). Each retained word has tilted mass \(2^{-m}A\).
This proves the assertion.

For these words \(\beta_w\le C_0=\sum_{i\ge0} e^{-di}/(3c)\).
At a common output \(y\) each starting integer lies in
\([y/A-C_0,y/A]\), so there are at most \(1+\lfloor C_0\rfloor\)
realizations. Distinct input words have distinct inputs. Therefore the
union of the output progressions has natural density
\[
       \gg \frac{2^m}{M\sqrt m}\,3^{-s}
       \gg M^{-2}/\sqrt{\log M}.                             \tag{1}
\]
This **uses both places**. Discarding the offset could merge too many
progressions to justify the lower bound. These peaks use a fixed
length, unlike the stopping construction of G3.

For the edge lower bound require a further length \(l=O(\log M)\)
of literal continuation from \(y\), with every forward slope
\(A_i'\le C_1 e^{-di}\) and \(A_l'\le M^{-1}\). Under the fair weights
\(\mathbb E\sqrt{A_i'}=\rho^i\). Choose \(C_1\) large so the union bound
\(\sum_{i\ge1}C_1^{-1/2}(\rho e^{d/2})^i\) is less than half and take
\(l=\lceil\log(C_1 M)/d\rceil\).
This retains at least half the density in (1), by CRT between \(3^s\)
for the peak and \(2^l\) for the continuation. Nobody imposes a new
random law on a frozen label.

Apply the A3 edge tangent \(\eta=\sum_{i<m+l}u_{T^i x}\) on each such
path, \(T^m x=y\). For fixed \(M\) and all sufficiently large \(y\)
the finite path is simple and avoids the pins by the same affine
argument as E2. Its first part satisfies
\(T^{m-i}x/y\le c^{-1}e^{-di}\) by its suffix slopes and positivity
of offsets. For the second part \(T^i y/y\le2 C_1 e^{-di}\) since the
finite offsets at fixed \(M\) become negligible, and \(T^l y/y\le2/M\).
Thus
\[
 |\langle e_y,\eta\rangle|=y^{a/2},\quad
 \|\eta\|^2\le C_a y^a,\quad
 \langle\eta,E\eta\rangle=\|v_x-v_{T^l y}\|^2
 \le (1+2^a)y^a M^{-a}.
\]
With \(Q=1_{[0,\lambda]}(E)\), the high part
\(\|(1-Q)\eta\|\) is at most \(y^{a/2}/2\) if
\(\lambda=4(1+2^a)M^{-a}\). Hence
\(\|Qe_y\|\ge 1/(2\sqrt{C_a})\) by Cauchy–Schwarz.
Average over (1), then remove the zero atom using E2. Since \(M\)
was arbitrary large, this proves the stated edge lower bound.

## E4 · Returning to the same selected starting vertices

The polar correspondence alone does not locate vertex mass. Take
the peaks (1), set \(M'=M\log M\) and choose
\(k=\lceil C_a'\log M\rceil>m\) with \(C_a'\) sufficiently large.
Remove labels admitting a reverse crossing \(M'\) through depth \(k\).
Also remove those with \(\|C^k e_y\|^2>1\). The first loss has upper
density at most \(M'^{-2}\). On the noncrossing set the second has
upper density at most
\[
 \mathbb E_* A_k^{a-2}1_{A_k\le M'}
 \le
 \begin{cases}
 (M')^{a-3/2}\rho^k & a\ge 3/2,\\
 r_a^k & 1<a<3/2 .
 \end{cases}
\]
This follows just as in E2. Increase \(C_a'\) to make it \(O_a(M^{-3})\).
Both losses together are \(o(M^{-2}/\sqrt{\log M})\).

For each surviving large \(y\), \(\|B f_{k,y}\|\le2\).
Every reverse word \(v\) of length \(j<k\) leading to \(y\) has slope
\(A_v\le M'\), and each suffix slope is at most \(M'\).
Consequently
\(\beta_v=\sum b_i/(3A_i)\le jM'/(3A_v)\), since \(A_v/A_i\) is
a suffix slope. For a fixed \(j\) and odd count at most
\(1+jM'/(3A_v)\) integer inputs can reach this \(y\).
At fixed \(M\) and all large \(y\), their ratios \(y/x\le2A_v\).
Summing the squared coordinates for this \(j\) uses a geometric series
over the slopes \(3^s/2^j\), giving
\[
 \|C^j e_y\|^2\le
 2^a\sum_{s:\ 3^s/2^j\le M'}
       (A_v^a+jM'A_v^{a-1}/3)\ll_a(1+j)(M')^a.
\]
Here \(s\) ranges from zero to \(j\), and the positive exponent \(a-1\)
is essential. The disjoint depth supports give
\(\|f_{k,y}\|^2\ll_a k^2(M')^a\).

Choose one original rising input \(x\) per such \(y\).
They are distinct because the length \(m\) is fixed.
The coordinate \(\langle e_x,f_{k,y}\rangle=(y/x)^{a/2}\ge M^{a/2}\).
For \(P=1_{[0,16M^{-a}]}(L)\) the high part of \(f_{k,y}\) has norm
at most \(M^{a/2}/2\) by its energy. Therefore
\[
         \|P e_x\|^2 \gg_a M^a/(k^2(M')^a)
                    \gg_a(\log M)^{-a-2}.
\]
Every retained \(y\le MR\) has \(x\le R\), giving lower density
\(\gg M^{-1}/\sqrt{\log M}\) on the input side. This proves E4
after averaging, removing the zero atom and changing variables.

## E5 · Closing the smaller-exponent gap by using both ports

For \(1<a<2\) one incidence estimate costs only \(O_a(\lambda)\).
A second one gives the missing power. Below, \(\mathcal A_y\) denotes
the ordinary label average in the limit \(R\to\infty\) at fixed
finite depths, or its upper limit if necessary.

Set \(m_j(y)=\|C^j e_y\|^2\), and let \(S_j(y)\ge1\) be the largest
reverse slope for paths ending at \(y\) through depth \(j\), including
the empty word. The pointwise counting argument of E4, with the actual
cap \(S_j(y)\), gives
\[
 m_j(y)\ll_a(1+j)S_j(y)^a
\]
for all sufficiently large \(y\) at fixed \(j\). By E1 the upper tail
of \(S_j\) costs at most \(u^{-2}\) at \(u\ge1\), and its largest possible
value is \((3/2)^j\). Summing over dyadic ranges of \(S_j\) yields
\[
       \mathcal A_y m_j(y)^{2/a}\ll_a(1+j)^{1+2/a}.       \tag{2}
\]
At a fixed depth \(j\), \(m_j(y)\) equals a bounded function of
\(y\bmod3^j\) up to \(o(1)\) as \(y\to\infty\). Indeed each word
appears eventually on its output progression and contributes \(A^a+o(1)\).
Thus (2) also holds, with the **same** limiting average, conditional
on any fixed forward word of \(y\), by CRT. This order of limits matters.

For \(i,j\ge0\) let \(h_{ij}(y)=(C^*)^i C^j e_y\). We claim
\[
    \mathcal A_y\|h_{ij}(y)\|^{2/a}
              \ll_a(1+i+j)^{1+2/a}.                      \tag{3}
\]
If \(i\ge j\), then
\(h_{ij}=m_j(y)(C^*)^{i-j}e_y\) since inverse fibers at equal depth
are disjoint. Apply (2) and CRT. The remaining forward weight averages
to \(\mathbb E_{\rm fair} A_{i-j}=1\).
For \(i<j\) set \(d=j-i\). The same disjointness gives coordinates
\((y/z)^{a/2}m_i(z)\) at \(z\) with \(T^d z=y\). By subadditivity of
the power \(1/a\),
\[
 \|h_{ij}(y)\|^{2/a}
       \le \sum_{T^d z=y}(y/z)m_i(z)^{2/a}.
\]
For a given word \(w\) from \(z\) to \(y\), \(z\) ranges up to
\(R/A(w)-\beta_w\) in its prescribed class mod \(2^d\) when \(y\le R\).
Its factor \(y/z\) tends to \(A(w)\), canceling the change in counting
range. Thus this word's contribution to the upper average is at most
\(2^{-d}\mathcal A_z m_i(z)^{2/a}\), again by CRT. Summation proves (3).

To see the resulting gain let
\[
 f=f_{k,y},\qquad h=\sum_{i<2k}(C^*)^i f
                    =\sum_{i<2k,\,j<k} h_{ij}(y).
\]
Two exact telescopes give
\[
         e_y=E h+B(C^*)^{2k} f+C^k e_y.
\]
Projection by \(Q=1_{[0,\lambda]}(E)\) bounds the three norms by
\(\lambda\|h\|,\sqrt\lambda\|(C^*)^{2k} f\|,\|C^k e_y\|\).
Since \(\|Q e_y\|\le1\), its square is bounded by three times the sum
of their squares each capped at one. For the first term use
\(\min(1,t^2)\le t^{2/a}\). The triangle inequality to power
\(2/a>1\), with at most \(2k^2\) summands, and (3) bound its average by
\[
              O_a\!\left(\lambda^{2/a} k^{1+6/a}\right).
\]
For the second term use the smaller power \(1/a<1\).
For each \(j<k\) the formula for \(h_{2k,j}\) and CRT give
\[
 \mathcal A_y \|h_{2k,j}(y)\|^{1/a}
  \le (\mathcal A_y m_j(y)^{2/a})^{1/2}
                      \mathbb E_{\rm fair} A_{2k-j}^{1/2}
  \ll_a (1+k)^{1/2+1/a}\rho^k.
\]
Thus the second capped square averages
\(O_a(\lambda^{1/(2a)} k^{3/2+1/a}\rho^k)\).
For the third use \(\mathcal A_y m_k(y)=r_a^k\) directly from E1 and
the reverse word count. Take \(k=\lceil C_a\ell\rceil\) with \(C_a\)
large enough that both exponential remainders are \(O_a(\lambda^{2/a})\).
This proves the strengthened upper bound.

**Crucible and scope.** The separate \(O(\lambda)\) estimate lost a power
for \(1<a<2\) by ignoring the second port. The repair uses fixed-depth
CRT independence and the change of counting range in (3), not a claim
that the graph carries an invariant uniform probability. All depth
choices may depend on the spectral scale. They stay fixed through the
integer-density limit. Altering a single edge, for instance \(T(3)=3\),
produces a disconnected component and a zero atom on that component,
yet all fixed-depth density arguments survive. Indeed the changed finite
paths meet a finite neighborhood at each fixed depth. This refutes atom
exclusion by these averages. The proof does pay for a genuinely selected
overlap on the indicated families. It supplies no effectiveness for a
prescribed small label. The next probe is to sharpen the slowly varying
factors and control the joint residence of the same label at decreasing
spectral scales. Finite controls are in [action.py](action.py) and
[action.json](action.json). No precedence claim is made.
