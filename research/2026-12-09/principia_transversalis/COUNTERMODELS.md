# What a persistent trapped mode can look like

These are controls on proposed proof mechanisms. They change the source or
the coupling as explicitly stated. None is a counterexample to pi normality
or to a theorem that has actually proved an authenticated-source hypothesis.

## M-1. A stationary mode can be diffuse, mixing, and have full support

**PROVED LOCAL; elementary invariant-measure model.** Let base-16 digits be
independent with probabilities

\[
 p_0=2/17,\qquad p_j=1/17\quad(1\le j\le15).
\]

Let mu be their image on the circle under the radix expansion. Every finite
word has positive probability, so mu has full support. A cylinder of length
L has mass at most `(2/17)^L`, so mu has no atoms. Shifting the iid digit
tape proves invariance under `T(x)=16x mod1`. Separated cylinder events
are independent, giving mixing by approximation with cylinders. Its entropy
is positive, `log17-(2/17)log2`. In particular no finite periodic orbit can
carry this measure.

Nevertheless it is not Haar: the first digit zero occurs with probability
2/17, rather than 1/16. There is a quantitative nonzero Green/DC witness.
Define `phi(t)=sum_j p_j e(jt)`. Independence and uniform convergence of
the radix series give

\[
 \widehat\mu(1)=\prod_{k\ge1}\phi(16^{-k}).
\]

The first factor is exactly `1/17`, because the sixteen roots of unity
sum to zero. For k>=2, the inequality `cos u>=1-u^2/2` gives

\[
 |\phi(16^{-k})|\ge\operatorname{Re}\phi(16^{-k})
 \ge1-450\pi^2 16^{-2k}.
\]

All these lower factors are positive. The elementary finite-product
inequality `product(1-a_k)>=1-sum a_k`, followed by a limit, and `pi^2<10`
therefore imply

\[
 |\widehat\mu(1)|
 \ge\frac1{17}\left(1-\frac{4500}{65280}\right)
 =\frac{1013}{18496}>0.
\]

Both conjugate h=1 Fourier modes contribute to Green energy. Consequently

\[
 \left\|\int\Phi\,d\mu\right\|^2
 \ge\frac{|\widehat\mu(1)|^2}{\pi^2}
 >\frac1{10}\left(\frac{1013}{18496}\right)^2.
\]

CM-03's invariant-factor inequality shows that the temporal Green spectrum
has an atom of at least this size at frequency zero. The motion itself is
mixing; the surviving mean feature is nonzero. Thus excluding eventual
periodicity, a finite attractor, or missing words does not exclude every
statistical trapped mode.

This is a probability-law countermodel, not an asserted probability law of
the BBP orbit. It exposes the stronger arithmetic property the actual source
would need: selection of Haar, rather than mere absence of a simple trap.

## M-2. Two complete Haar marginals can still have this biased sum

On the product probability space take U Haar on the circle and Y with law
mu from M-1, independently. Put V=Y-U modulo one. Both U and V are Haar,
whereas U+V has law mu. The joint law is invariant under simultaneous
multiplication by 16, since the laws of U and Y are invariant and the
addition map commutes with that multiplication.

For every nonzero h,

\[
 \mathbb E e(hU)=\mathbb E e(hV)=0,
 \qquad
 \mathbb E[e(hU)e(hV)]=\widehat\mu(h).
\]

Thus even full marginal normality at every finite digit resolution leaves
the signed coupling undetermined. This is a transparent realization of the
older joining obstruction, not a new claim that marginal independence has
been disproved for the actual source. The construction demonstrates why an
independence or conditional-information premise must be paid rather than
inferred from marginal tests.

## M-3. Flat spectra with one exceptional registration

RG-04 proves an exact finite control: for even B,
`A_t=e(t^2/(2B))`, `F_t=conjugate(A_t)` have perfectly flat marginal
Fourier powers, yet `r_0=1` and every other relative registration is zero.
The rare-registration census is sharp and does not remove its exceptional
member. This control tests phase retention directly.

## M-4. Aperiodic authenticated-shaped current algebra

GLUING.md constructs a different current from the Thue–Morse digit tape.
It is bounded, not eventually periodic, and satisfies the moving-modulus
screen recursion and sharp finite-forgetting law. Its decoded real has
only hexadecimal digits zero and one. The same finite propagation algebra
therefore supports a nonnormal output when the actual arithmetic current
is replaced. The current's original `e_n=u_n/E_n` content is essential.

## M-5. Literal same-primary moving lock

The reciprocal lock preserves each shell's actual primary register but
sets its decharged screen to zero. Its error against the actual transition
is exactly `[-D_B] mod16^(B+1)` for B>=2. The authentic current cannot
be eventually periodic, so this lock cannot form an eventual source-correct
chain. This eliminates the freedom to choose unrelated locked words at
each scale **while calling the current authentic**. It does not show that
every biased diffuse orbit must be such a zero screen.

The new probe found no zero among the first 512 actual D values. That is a
finite observation; the proof establishes non-eventual-periodicity, not a
positive density of nonzero currents or an asymptotic mixing rate.

## The surviving obligation

The general controls have different failures: M-1 lacks Haar selection,
M-2 retains a nontrivial joining, M-3 retains one exceptional registration,
M-4 changes the arithmetic current, and M-5 violates cross-scale source
gluing. A proposed proof must identify which **actual source theorem**
excludes each relevant rival. Passing generic network stability or topology
tests is not such a theorem. T-CURRENT is the explicit remaining estimate.
