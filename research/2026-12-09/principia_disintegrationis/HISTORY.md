# The exact radix history register

**PROVED LOCAL, classical natural-extension construction applied to the
authenticated completed source.** These identities give the observer's
bookkeeping picture a literal reversible model. Capacity, temporal frequency,
and uncertainty conditional on a transcript remain different quantities.

## H-1. One visible hexadecimal digit becomes a hidden history label

Use the dyadic solenoid from #821, with its diagonal sign convention,

\[
\mathcal S_2=(\mathbb R\times\mathbb Z_2)/\{(m,m):m\in\mathbb Z\}.
\]

Every point has a unique representative `[x,z]` with `0<=x<1`, apart from
the declared half-open coordinate seam. Multiplication by `b=16` is an
automorphism. In these coordinates it is exactly

\[
d=\lfloor16x\rfloor,\qquad
(x,z)\longmapsto (16x-d,\;16z-d).                 \tag{H1}
\]

Given the new coordinates `(x',z')`, the inverse is

\[
d=[-z']_{16},\qquad x=(x'+d)/16,\qquad z=(z'+d)/16.
\]

Indeed the selected residue makes the numerator in the last expression
divisible by 16 in `Z_2`. The resulting x belongs to `[0,1)` and its digit
is d, proving both inverse identities. Thus the branch discarded by the
real factor `x -> {16x}` is retained exactly by the low four bits of the
hidden coordinate. This is a reversible deterministic map; it introduces
no random sampling or physical measurement postulate.

For an initial x and arbitrary `z_0 in Z_2`, write

\[
x_n=\{16^n x\},\quad q_n=\lfloor16^n x\rfloor,\quad
z_n=16^n z_0-q_n.
\]

The formula follows by induction from `q_(n+1)=16 q_n+d_n` and H1.
For every `1<=L<=n`,

\[
[-z_n]_{16^L}=[q_n]_{16^L}.
\tag{H2}
\]

This residue is exactly the block of L digits most recently removed from
the real tail, in chronological radix order. Its independence of z_0 is
finite and exact. An arbitrary initial hidden history does not create
uncertainty in the future real orbit; future digits are determined by x.

## H-2. Hidden history normality is a temporal statement

Let `a_1 a_2 ...` be the half-open base-16 digit expansion of x. H2 reads

\[
[-z_n]_{16^L}
=a_{n-L+1}16^{L-1}+\cdots+a_n.
\]

Consequently x is normal in base 16 if and only if, for every fixed L and
every `w in {0,...,16^L-1}`,

\[
\frac1N\#\{L\le n<L+N:[-z_n]_{16^L}=w\}
\longrightarrow16^{-L}.                         \tag{H3}
\]

This is the ordinary overlapping-block definition with an index shift,
not an additional normality assumption. The same statement can be tested
on all dyadic shells by the inherited CO-06 endpoint theorem in
`../principia_comitum/THEOREMS.md`. Telescoping first gives the dyadic
prefixes; CO-06's bounded-ratio argument also uses invariance of orbit
limit measures and the extremality of Haar to cover intermediate cutoffs.
For fixed L the entropy of the displayed finite-alphabet empirical law
converges to `L log16` exactly when its law converges to uniform: entropy is
continuous and uniquely maximized by uniform, and the probability simplex
is compact. Logs here and below are natural unless bits are explicitly used.

The register has four bits of branch *capacity* at every step for every x.
H3 requires the correct actual use of that capacity. The constant-zero
orbit has the same invertible extension and writes only zeros. A periodic
orbit writes a periodic log. Neither maximizes empirical entropy at every
block length; a periodic de Bruijn tape can maximize particular short blocks.

If an invariant limiting digit law is being considered, maximal entropy
rate `log16` forces every finite block entropy to be maximal: subadditivity
gives `h=inf_L H_L/L`, while each `H_L/L<=log16`. Hence that law is the
uniform Bernoulli law. This stationary-law reasoning cannot silently be
applied to a finite tape at growing depth.

## H-3. The unavoidable finite-sample information budget

For N observed length-L windows, the empirical law has support at most N.
Its entropy therefore satisfies

\[
H_{N,L}\le\min(L\log16,\log N),\qquad
L\log16-H_{N,L}\ge\max(0,L\log16-\log N).        \tag{H4}
\]

Proof: entropy on s points is at most log s, by nonnegativity of relative
entropy to the uniform law on that support. This applies to every tape,
including any normal tape. A register refined faster than the available
sample count can appear to have a large deficit solely because its
alphabet outgrows the observations. Fixed resolution before the long-time
limit, or a quantitatively paid diagonal schedule, is indispensable.

The entropy in H3/H4 is the law induced by choosing an observed clock
uniformly from the declared finite sample. It is not a prior on pi. If the
entire clock and a program computing the relevant digits are disclosed,
the digits are determined. More generally, for any disclosed finite record
Lambda and output word W,

\[
H(W\mid\Lambda)=H(W)-I(W;\Lambda),\qquad
0\le I(W;\Lambda)\le H(\Lambda).
\]

The precision/record cost must be paid before interpreting conditional
uncertainty as a deficit intrinsic to the carrier. Normality and general
computability are compatible; the classical incompressibility
characterization concerns lossless *finite-state* compressors, not arbitrary
growing arithmetic observers. See Becher--Heiber (2013),
https://www-2.dc.uba.ar/staff/becher/papers/becher_heiber_tcs2013.pdf,
and Kozachinskiy--Shen, https://arxiv.org/abs/1701.09060.

## H-4. Connection to the authenticated source and the blind fiber

For this packet set `x={beta}`, `beta=15 pi/16`; the completed orbit is the
one used in #822. Its phase can be certified from the actual bounded
currents by #822 G-4. H1--H3 therefore apply to this specific completed
orbit without assuming its statistics.

The history coordinate in H1 is a declared natural-extension lift. It must
not be identified without calibration with #821's raw rational source
coordinate. The raw source has its own binary forcing. TRANSFER.md records
the exact completed-source frame and that residual hidden forcing. Both
frames have the same real factor; their hidden coordinates can differ.

In #821's full solenoid the native blind fiber is
`H_2={[0,(a at 2,0 at odd primes)]:a in Z_2}`. Its image under multiplication
by 16 lies inside H_2. Hence all future real readings of two initial states
differing by H_2 coincide under the same affine forcing. Backward readings
can distinguish the hidden low bits, and the additional observation schedule
of #821 repairs that backward/full-carrier distinction. The four bits in H1
describe how the actual realized branch is recorded, not fresh independent
randomness produced by the existence of H_2.

## H-5. Accurate reconstruction preserves conditional phase power

This consequence of #822's positive current tail holds for every finite
sample of actual current indices, not merely in a limiting law. Put
`T=(D_k,...,D_(k+L-1))`, `s(T)=X_(k,L)` and
`epsilon_L=(2+tau_3)256^-L`. The completed phase is `Y={X_k}`, with
`0<X_k-s(T)<epsilon_L`. Probabilities mean uniform clock sampling.

For every integer h set `m_h(T)=E[e(hY)|T]`. The measurable unit phase
`e(h(s(T)+epsilon_L/2))` approximates e(hY) pointwise with absolute error
at most `pi |h| epsilon_L`. Orthogonal projection onto functions of T
minimizes mean-square error. Since `|e(hY)|=1`,

\[
\boxed{1-\mathbb E|m_h(T)|^2
=\mathbb E|e(hY)-m_h(T)|^2
\le\pi^2h^2\epsilon_L^2.}                     \tag{H5}
\]

Thus for every fixed h the authentic output mode becomes almost perfectly
predictable conditional on the current record. Its unconditional mean
`E m_h(T)=E e(hY)` can nevertheless be small through cancellation across
different record values. Small conditional residual and small unconditional
mean are different, simultaneously possible statements.

There is an all-mode Green version. Use the complete feature Phi with
`<Phi(x),Phi(y)>=B_2({x-y})` and `||Phi||^2=1/6`. For circle distance d,
`||Phi(x)-Phi(y)||^2=2d(1-d)`. The record-midpoint feature therefore
approximates the actual feature with squared error at most epsilon_L.
With `m_G(T)=E[Phi(Y)|T]`, define

\[
R_{K,L}=\mathbb E\|\Phi(Y)-m_G(T)\|^2,
\qquad V_{K,L}=\mathbb E\|m_G(T)-\mathbb E\Phi(Y)\|^2.
\]

The conditional and ordinary variance identities give exactly

\[
\boxed{\frac16=R_{K,L}+V_{K,L}+J_K,\qquad
0\le R_{K,L}\le\epsilon_L.}                   \tag{H6}
\]

Here J_K is the actual Green energy of the declared finite clock sample.
Its decay is compatible with almost all the feature power appearing as
variation *between* well-reconstructed records. No unproved inner limit is
needed: on the odd-clock shells of #822,

\[
\lim_{L\to\infty}\limsup_{K\to\infty}(1/6-V_{K,L})
=\limsup_{K\to\infty}J_K.
\]

Indeed the two inner limsups differ by a number in `[0,epsilon_L]`.
More strongly, for **any** schedule `L(K)->infinity`,
`V_(K,L(K))->1/6` if and only if `J_K->0`, by the same uniform error bound.
This is a continuous Green-variance statement, not the generally false
moving-depth maximal Shannon-entropy claim ruled out in H3.
Knowledge completion itself makes R small; the statistical theorem must
still control J, or equivalently the distribution across record values.
No claim is made that a real physical carrier loses or creates this energy.

At a **fixed** clock sample, extending the current record gives nested
conditional expectations. Orthogonal projection therefore proves the exact
increment identity

\[
R_{K,L}-R_{K,L+1}
=\mathbb E\|m_{G,L+1}-m_{G,L}\|^2
=V_{K,L+1}-V_{K,L}.                            \tag{H7}
\]

The empirical J_K is unchanged by this observer refinement. Starting with
the empty record gives `V_(K,0)=0`, and complete current reconstruction gives
`R_(K,L)->0`. Thus the entire resolved variance is exactly `1/6-J_K`.
Knowledge refinement transfers Green power from within-record uncertainty
to between-record distinctions; only the statistics of the actual walk
can determine whether the remaining mean mode J_K vanishes.

**Next arithmetic discriminator.** Prove a source-specific estimate on the
temporal law in H3, equivalently on #822's decoded current-block Weyl sums.
Finite history reconstruction and cofinal hidden-state observation do not
establish that estimate. The new current-conditioned chart theorem instead
shows precisely what rail correlations survive such reconstruction.
