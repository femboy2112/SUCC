# PRINCIPIA ACTIVATIONIS MULTICLOCK
## Prime activation, exact phase transport, and a two-prime continuum Hodge certificate

2026-12-16 · continuation of CV-01–07, draft PR #934. Authenticated remote parent
`14deaad09c7d9527ab3d026e393687017fb81cd5` (tree
`efaba8c0852a5d983b251003df0d8cb0465b4fed`).
RH_PROVED: NO. No nontrivial zeta zero locations are used.

**Steelman.** The activating wavefront ought to identify new contacts
at their actual arithmetic thresholds, retain their clock phases, and
control the Hodge debt caused by their addition. A phase-erasing
commensurate mesh, a positive unsigned incidence metric, or a
prime-only quadratic form does not suffice. The acceptance test is a
certified all-test-function lower bound beyond log 3 for the *completed*
conductor-one source, plus a mathematical account of the onset
geometry and its limitations. CV-06's preceding aperture width
(35/32)log 2 ≈ 0.75813 did not reach the second prime.

### AM-01 — Factorial wavefront and exact two-clock activation geometry
**PROVED LOCAL** (source identity and support geometry).

Recall AA-01–03 from
[the analytic activation wavefront](../../2026-12-12/principia_quadraturae/ANALYTIC_ACTIVATION_WAVEFRONT.md).
For integer n≥2, the divisor fan

    Λ(n) = log n − Σ_{d|n,d<n} Λ(d)

gives precisely log p at n=p^k and zero elsewhere: for a prime factor
p^e in n the sum over its e prime powers is e log p, so induction
proves the identity, including cancellation at non-prime-powers.
The signed source attaches the half-density weight
w_{p,k}=Λ(p^k)/(p^k)^(1/2) to the two inverse translations with length
k log p. On an interval I of length L the compressed translation is
identically zero for length ≥L (endpoints of measure zero). Hence
the arithmetic activation front is exactly n<exp L for genuine
nonzero Λ(n), with an overlap strip of length L−log n. This is not
an arbitrary frequency window or a new choice of Euler coefficients.

Let a=log 2, b=log 3 and b<L<2a. Since 3a<2b (8<9),
d=L−b satisfies 0<d<c=b−a and c+d=L−a<a. Translate I to [0,L].
Cut it in order at

    0, d, c, c+d, a, a+d, b, L.

Ignoring null endpoints, the three +a contacts are cells 0→4, 1→5,
2→6 (zero-based). There is exactly one +b contact, 0→6.
There are no other genuine prime powers in this aperture.
The cell projection commutes with both compressed symmetric
translations. Subdivision of corresponding linked cells into
equal-length pieces preserves that fact. No approximation to b/a
and no invented common period was used.

On the d-length parameter fiber the contact operator is the
four-vertex path in order (4,0,6,2):

    4 —— a —— 0 —— b —— 6 —— a —— 2.

On parameter length c−d there is a two-vertex a-pair; on
length a−c−d there is an isolated interval. These are direct
integrals, not finitely many point samples. The real symmetric
prime adjacency on the four-vertex fiber has zero diagonal and
successive off-diagonals (w2,w3,w2). Its characteristic polynomial
is λ⁴−(2w2²+w3²)λ²+w2⁴, derived by the tridiagonal determinant
recursion. Thus the exact compressed prime norm is

\[
 \lambda_{\max}=\frac{w_3+\sqrt{w_3^2+4w_2^2}}2 <w_2+w_3.
\]

The new interacting sector has measurable width d. In its
four-dimensional fiber the complete 2×2 factorial contrast
of fourth traces is

\[
 \mathrm{tr}(A_2+A_3)^4-\mathrm{tr}A_2^4
       -\mathrm{tr}A_3^4+\mathrm{tr}0^4=8w_2^2w_3^2.
\]

Proof by closed length-four walks, or square the tridiagonal
matrix twice. Integrating the finite fiber trace over the new
sector gives 8d w2²w3², linear in its overlap width. This is a
finite-fiber mixed diagnostic, **not** the operator trace of the
direct integral (which is generally not trace class), and not a
physical covariance law. The four activation cells were all evaluated
independently by interval matrix multiplication in the probe.

Connection to CV-03: for the *specified* native current ensemble,
the exact whitened mixed block in the grounded incidence Hodge
projector is −√(w2w3) B2 M⁻¹ B3*, where B2,B3 denote the oriented
contact incidence maps. It is not generally diagonal or of one sign.
The phase of each translation is fixed by its original mark;
aggregation of the four path's edge bundles cannot delete the
orthogonal residual contrast sector (CV-03b). The internal four-site
path has no intrinsic cycle, so a phase around a loop cannot be
inferred from it; the full Gamma-grounded graph has other channels.

**Hostile boundary.** No finite interval partition can commute with all
compressed individual +/-a and +/-b shifts on [0,a+b]. On that
interval the map x→x+a for x<b and x→x−b otherwise is an irrational
rotation on a circle of circumference a+b. Irrationality follows
from unique factorization (2^r≠3^s for positive integers).
An invariant finite interval partition under the compressed shifts
must include the image a of the zero boundary (support truncation).
Its interior boundary orbit under the displayed local rotation stays
in [0,a+b] and must remain in the boundary set; irrationality implies
that orbit is infinite. This argument also applies to every longer
aperture containing [0,a+b]. This refutes indefinite finite common-cell alignment as
a general exact algorithm. It does not rule out measurable or
spectral representations.

### AM-02 — The wavefront is energy-continuous, not norm-continuous
**PROVED LOCAL**.

At L=b the new compressed b-shift is zero. Immediately thereafter
its self-adjoint adjacency T_b+T_b* exchanges two disjoint
positive-measure strips, and has norm one; zero extension to a
common larger interval leaves this norm unchanged. Therefore the
new signed source contact has norm w3 for every d>0, despite d→0.
A perturbation argument that uses strip width as an operator-norm
bound is refuted (take equal normalized indicator amplitudes in the
two strips).

But constrain the Gamma energy. On a fixed containing torus of
period P, with coefficients f_n in the orthonormal Fourier basis,
define E(f)=Σ_n log(2+|n|)|f_n|². The completed Gamma multiplier
grows like log(2+|t|), so this is equivalent to its form norm up
to additive/multiplicative constants (also follows by splitting the
positive rung sum at a_n≈|t| and comparing harmonic sums).
For a strip J of width d and any integer N≥1, split the Fourier
series at |n|≤N. Cauchy–Schwarz pointwise on the low bank and
Parseval on the other give

\[
 \|1_J f\|\le
 \sqrt{(2N+1)d/P}\,\|f\|
 +\sqrt{E(f)/\log(2+N)}.
\]

Because a contact is the inner product between translated
amplitudes on the two strips, its absolute quadratic contribution
is at most 2w times the square of this bound. Taking
N=⌊d^(−1/2)⌋ for 0<d<1, the contact vanishes uniformly on
bounded energy sets. The same argument works for each individual
new winding at any finite aperture. More elementarily, both
strips vanish strongly on any fixed L² amplitude by absolute
continuity of its integral.

Thus activation has a real form-continuous, energy-constrained
meaning, while its bare bounded-operator norm jumps. This is a
precise form of causal-information shrinkwrapping for the newborn
contact, not a claim that activation itself forces global
positivity. An old gap might shrink faster than this bound.

### AM-03 — Common Fourier carrier with exact prime phases and pole images
**PROVED LOCAL** for *any* fixed finite L, with P>2L.

Use the exact CV-01/FS-03 source normalization on I=[−L/2,L/2].
Let f be a smooth compactly supported test, extended by zero to
the full line and a torus of period P. Translation of I does not
change the form. Write a_j=2j+1/2 and

\[
 \gamma(t)=c_0+\sum_{j\ge0}\frac{2}{a_j}
                  \frac{t^2}{a_j^2+t^2},\quad
 c_0=-\gamma_E-\pi/2-3\log2-\log\pi.
\]

This is Re ψ(1/4+it/2)−log π; equivalently it is the original
positive Gamma-resolvent ladder plus its constant. The real line
jth term is (2/a_j)I minus convolution by exp(−a_j|x|).
On the torus the periodic image sum of that kernel has Fourier
multiplier 2a_j/(a_j²+t_n²), t_n=2πn/P. For x,y in I the
image difference is exactly

\[
 \sum_{m\ne0}e^{-a|x-y+mP|}
    =\frac{2e^{-aP}}{1-e^{-aP}}\cosh(a(x-y)).
\]

The original line Gamma term is the torus term PLUS this image
kernel. For the a=1/2 rung it is proportional to the original
two-pole kernel 2 cosh((x−y)/2)=u(x)u(y)−v(x)v(y),
u=√2 cosh(x/2), v=√2 sinh(x/2). Combining them gives the
exact identity

\[
 Q(f,f)=\sum_{n\in\mathbb Z}D_n|\hat f_n|^2
      +c_P(|\langle u,f\rangle|^2-|\langle v,f\rangle|^2)
      +\langle f,R_P f\rangle,
\]
\[
 D_n=\gamma(t_n)-2\sum_{k\log p<L}
       \frac{\log p}{p^{k/2}}\cos(t_n k\log p),
 \quad c_P=(1-e^{-P/2})^{-1}.
\]

Here \hat f_n is the orthonormal length-P torus coefficient
of the zero extension, not a sampled value of the line function.
Each prime phase is exact, and the prime shift cannot wrap into
I because P>2L and the active length is <L. Inactive marks are
not periodized: their original line contacts are zero. This
restriction is essential; periodizing an unbounded source bank
would create spurious contacts. The shift sign convention is
T_a f(x)=f(x−a); its torus eigenvalue is exp(−it_n a).

The remainder R_P is the sum of image kernels for a_j≥5/2.
Schur's integral norm bound using cosh(a(x−y))≤exp(aL) gives

\[
 \|R_P\|\le
 \frac{2L e^{-(5/2)(P-L)}}
 {(1-e^{-(5/2)P})(1-e^{-2(P-L)})}.
\]

Absolute convergence justifies its summation; the positive Gamma
rung series justifies summing the original form for smooth tests.
The higher images are not assumed positive: each cosh difference
kernel has both signs. They are bounded in norm.
This transport retains interacting prime phases even after the
finite partition of AM-01 ceases to exist. It does not collapse
the clocks to one arithmetic period: the containing torus is a
computational extension only.

### AM-04 — Finite spectral deficit reduction controlling all modes
**PROVED LOCAL** for any fixed finite L and P>2L.

Choose α>0 and let W be the sum of active half-density weights.
Since γ is even, increasing in |t| by its positive ladder, and
unbounded, choose integer N so γ(t_N)−2W≥α. Then D_n≥α for
|n|≥N. Let d_n≥max(0,α−D_n), chosen by outward intervals,
symmetrically in n; set d_n=0 beyond the cutoff. We have

\[
 Q\succeq (\alpha-\eta)I-\sum_{|n|<N}d_n|e_n^I\rangle\langle e_n^I|
   +c_P(uu^*-vv^*),
\]

where η bounds the remainder and e_n^I is a restricted,
normalized torus exponential. Parseval is on the zero extension;
there is no projection of f onto a finite Fourier span. The
unresolved high frequencies carry a certified positive background.

Let ε>0 and A=α−η−ε>0. On the even sector use restricted
normalized cosines c_n(x)=B_n cos(t_n x), B_0=1/√P,
B_n=√(2/P) for n>0. On the odd sector use s_n(x)=B_n sin(t_n x),
n>0. Only positive deficits participate. Relative to the positive
base A I+c_P uu*, the even negative bank is dominated precisely
when the finite Schur matrix

\[
 S_e= I-A^{-1}\sqrt{D}
       \left(G_e-\frac{c_P zz^*}{A+c_P\|u\|^2}\right)\sqrt{D}
       \succeq0,
\]

where G_e is the restricted cosine Gram, z_i=<c_i,u>, and D
is the diagonal bank of nonnegative deficits. This follows from
the rank-one inverse and comparing the nonzero spectra of HH*
and H*H for the preconditioned bank H. On the odd side add v
to the restricted sine bank, with coefficient c_P, and require

\[
 S_o= I-A^{-1}\sqrt{D'}G_o\sqrt{D'}\succeq0.
\]

These conditions suffice for Q≥εI on the whole form domain.
Real parity decomposition also applies to complex tests, since
the kernels are real and reflection-invariant. Crucially the
finite bank uses **exact phases** and does not assert the
restricted exponentials are orthogonal. Their Gram records the
arithmetic-continuum coupling.

### AM-05 — Certified continuum theorem past the second prime
**PROVED LOCAL**, numerical interval certificate with analytic all-mode reduction.

\[
 \boxed{L=111/100,\quad R=L/2=111/200,\qquad
 Q(f,f)\ge10^{-9}\|f\|_2^2.}
\]

For every f∈C_c^∞ on an interval of length ≤111/100.
Here log 3<L<2 log 2; both genuine first windings (2,1),(3,1)
are present and no other prime-power is present. Set P=12,
α=3, η=10^(-11), ε=10^(-9), N=2500. The bound on the omitted
images is <3.332×10^(-12), and γ(t_N)−2W>3.090312992087.
There are 436 nonnegative n with a positive deficit; the even
Schur matrix has dimension 436, as does the odd bank after
dropping n=0 and inserting v.

**Exact entries.** Write R=L/2, a=1/2 and F(t)=sin(tR)/t
with F(0)=R. Cosine/sine Gram entries are respectively
B_i B_j(F(t_i−t_j)±F(t_i+t_j)).
The even and odd pole overlaps are

\[
 z_{e,n}=\frac{2\sqrt2 B_n[a\sinh(aR)\cos(t_nR)
                  +t_n\cosh(aR)\sin(t_nR)]}{a^2+t_n^2},
\]
\[
 z_{o,n}=\frac{2\sqrt2 B_n[a\cosh(aR)\sin(t_nR)
                  -t_n\sinh(aR)\cos(t_nR)]}{a^2+t_n^2}.
\]

Also ||u||²=2(sinh R+R), ||v||²=2(sinh R−R). All follow
by elementary integration over I. All evaluated by directed
96-bit dyadic intervals. Phase computation reduces by an exact
integer number of turns, not by a nearest mesh clock; on the
resulting angle |x|≤4, Taylor polynomials through degree 49
have rigorous error ≤4^50/50! for either sine or cosine.

**Gamma tail.** For the first K=64 rungs evaluate explicitly;
let a=2K+1/2 and
F_t(s)=2/s−1/(s+it)−1/(s−it).
Euler–Maclaurin with spacing 2 and B2 through B8 gives the tail

\[
 \frac12\log(1+t^2/a^2)+\frac12F_t(a)
 -\sum_{r=1}^{4}\frac{2^{2r-1}B_{2r}}{(2r)!}
              F_t^{(2r-1)}(a)+\mathcal R.
\]

See [NIST DLMF §2.10(i)](https://dlmf.nist.gov/2.10.i)
for the Euler–Maclaurin formula. The integral is evaluated
exactly by an antiderivative. The derivative at integer order m is
(−1)^m m![2/a^(m+1)−2 Re(a+it)^(-m-1)].
Since |B8(x)|≤16 on [0,1] by its polynomial coefficient sum
and |F_t^(8)(s)|≤4·8!/s^9, the absolute remainder is bounded by
1024/a^8. This bound is independent of t. The complex reciprocal
powers are computed as real interval pairs. The Euler constant
is enclosed by H_m−log m−1/(2m) and
H_m−log m−1/(2(m+1)), m=2^20: bound each integral
∫_k^(k+1)(1/x−1/(k+1))dx between 1/[2(k+1)^2]
and 1/[2k(k+1)] and sum. Machin's identity, an alternating atan
series and a positive atanh log series enclose π and log π.

**Matrix certificate.** Subtract δ=10^(-9) I from each Schur
matrix. A floating-point Cholesky factor of its midpoint
proposes a rational factor C/2^46, with C an integer matrix.
No float sign is accepted. Compute every entry of CC* exactly
by splitting C into signed high and unsigned low base-2^23
limbs; verify dimension times maximum limb squared <2^63
before integer matrix multiplication. Reconstruct each product
entry in arbitrary-precision integers and check independent
scalar dots at four entries. On the 96-bit grid, compute
the maximum absolute residual row sum against the full interval
matrix, including diagonal uncertainties. The verified sums are
<1.625×10^(-12) even, <2.050×10^(-12) odd, both <δ.
Since the residual is symmetric, its operator norm is bounded
by the row sum, so S_e,S_o are positive definite. The finite-bank
certification controls the complete lower form, not just a
finite numerical approximation to Q. Setting C=0 is rejected
in both blocks.

The theorem also implies that the FS-05 formal hyperbolic
extension has precisely one positive direction on every finite
test span in this aperture (1+n_-(Q)=1). This is the prior
formal Hodge-index statement at a genuinely interacting source.
It does not establish an arithmetic algebraic-curve intersection
pairing or a motivic realization of the infinite prime carrier.

### AM-06 — Crucible and remaining arrows

- AM-01 exact divisor fan and point-free cell links: independently
  check formal coordinates, directed interval order, and the four
  factorial trace cells. Counterexample to arbitrary global
  finite common-cell alignment: irrational rotation.
- AM-02 counterexample to norm-small activation: normalized
  packet in arbitrarily thin strips. Energy bound is conditional
  on a bounded Gamma form norm, not a naked L² bound.
- Fake primitive 6 is correctly absent in this aperture; its
  absence is a **null control**, not a negative discrimination
  test. At L=9/5 it would enter whereas the divisor fan excludes
  it. Wrong half-density changes both present weights strictly.
  Rounding log3 to a 1/16 log mesh yields 9/8>L and falsely
  deactivates the prime; at frequency index 7 the rounded and
  exact cosine phase intervals are disjoint.
  The donor conductor-25 matched Euler/non-Euler cubic comparison
  is rerun at its declared radius 1, with null contact 5 and
  nonzero counterfeit composite-6 term. It is not evidence that
  the shorter two-prime positivity alone authenticates the source.
- AM-03–05 exact pole-image correction and no wrapping; the
  Fourier clipping certifies all high modes analytically, not
  truncated trigonometric trial pins. Wrong witness mutation is
  rejected. A smaller observed float gap is not a proof of its
  sign; only the row-residual inequality is used.
- **Next mountain:** reach L≥2log2 (the second winding of prime 2),
  then log5, with a repeatable aperture schedule. The exact
  common spectral carrier works for each finite window, but
  its required bank size and determinant margin can deteriorate.
  Neither the wavefront nor AM-05 prevents a persistent negative
  direction at an arbitrarily large L. Need a uniform,
  source-derived Hodge deficit inequality or an authenticated
  cofinal lower-bound schedule. The full arithmetic observer map
  and cubic selection are still open.

| Claim | Status | Verdict-changing test |
|---|---|---|
| AM-01 factorial wavefront, finite two-clock direct integral, mixed trace | PROVED LOCAL | check exact higher-winding fibers, not mesh matching |
| AM-02 norm discontinuity and bounded-energy continuity | PROVED LOCAL | require uniform control of growing-aperture gap |
| AM-03 common exact-phase Fourier/pole transport | PROVED LOCAL | audit wrap condition and Gamma normalization at larger L |
| AM-04 all-mode finite deficit reduction | PROVED LOCAL | a failed finite Schur test is inconclusive for Q |
| AM-05 complete continuum positivity and formal Hodge index L≤111/100 | PROVED LOCAL | replay exact residual certificate; larger aperture not claimed |
| Uniform cofinal/actual motivic Hodge geometry | OPEN | derive uniform bound or construct authenticated geometric correspondence |
