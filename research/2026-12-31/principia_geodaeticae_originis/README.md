# PRINCIPIA GEODAETICAE ORIGINIS

## Fixed-origin stopping budget, exact source-rank rigidity, and the Borwein aperture intertwiner

2026-12-31. Additive child of #1228
(bac1065874172e1fb56140efdf92edf57d3fb34f).
Use inherited native Intertextionis/Pressurae, CA-01 bipolar
aperture theorem and AC pressure cap, with cross-stack pins retained
in SOURCE_BLOBS.txt. No sibling stack silently merged.

Leah's proposal: finite computational completeness comes from
the informational quantization of an integer realized through
the primal J*0 rail; its native budget couples to finite
Collatz realization. Moreover the global/local recursive
wavefunction should have a Borwein-like integral construction.

We derive a **finite-source stopping-budget decomposition**, an
integer gap in its primitive-coupled local observable, an exact
three-place chord slope for the signed discharge, and a phaseful
recursive sinc-product representation of the source cylinder
and zero-rank atom. We identify the actual terminal series
whose value would need to be universally one. This is a
representation and rigidity criterion, not a proof of
global stopping, Turing universality, or physical wavefunctions.

All states are positive odd integers under the accelerated map
\(T(x)=(3x+1)/2^{v_2(3x+1)}\). The raw root continues by 1→1.
Every raw source/target, occurrence mark, Gamma word, primitive
cofactor edge and original RZ debt remains present. Negative
integers are used only in explicitly labeled comparison proofs
and controls; full ordinary Collatz reduces to positive odd
origins by finitely stripping the initial powers of two.

## GO-01 — The finite J*0 origin is a rank, not an infinite source of new information

Keep the N-encoded occurrence address of x and the entire
valuation word. For its first i arrows, put
\(P_i=2^{A_i},H_i=3^i,C_i\) the native Gamma carry, so
\(P_i x_i=H_i x+C_i\). The full finite-word cylinder from MC is
\[
 r_i=(P_i-C_i)H_i^{-1}\pmod {2P_i},\qquad 1\le r_i<2P_i.
\]
CA-01 gives the canonical endpoint \(s_i=(H_ir_i+C_i)/P_i\).
In particular \(1\le s_i<2H_i\): translate the entire
word to the negative odd origin \(r_i-2P_i\); at every
prefix j<i the translation is \(2(P_i/P_j)H_j\), divisible
by \(2^{a_j+1}\), so the exact next valuation is invariant.
Negative odd states stay negative, so the terminal translation
\(s_i-2H_i\) is negative. Positive canonical endpoints
are positive by the actual map. This is a finite signed
comparison, not a claim of negative stopping.

The exact rank preserved between both apertures is
\[
 \boxed{x=r_i+2P_i q_i,\qquad x_i=s_i+2H_i q_i,\quad q_i\in\mathbb N_0.}
\]
Equivalently \(q_i=\lfloor x/(2P_i)\rfloor=\lfloor x_i/(2H_i)\rfloor\).
At the next letter a, write
\[
 d_i=q_i\bmod 2^a,\qquad q_{i+1}=\lfloor q_i/2^a\rfloor.
\]
Then the new canonical representatives obey
\[
 r_{i+1}=r_i+2P_i d_i,\qquad
 2^a s_{i+1}=3s_i+1+2H_{i+1}d_i.
\]
In particular the source purchase can be read from the
native ternary target. The digit for a proposed next valuation
a is uniquely fixed modulo \(2^a\):
\[
 d(a)=\left(\frac{2^a-3s_i-1}{2}\right)(3H_i)^{-1}
       \pmod {2^a}.
\]
Indeed \(3(s_i+2H_iq)+1\equiv2^a\bmod2^{a+1}\)
is equivalent to that congruence. The classes for all a≥1
are disjoint and cover nonnegative integral q, since the
actual positive arrow has one exact finite valuation.
After \(q_i=0\), necessarily d=0 and the only possible a
is \(v_2(3s_i+1)\). The subsequent canonical endpoint is
the genuine native T(s_i), not an externally chosen word.

Define the intrinsic paid source units \(\sigma_i=2P_i d_i\).
Telescoping from \(r_0=1\) gives
\[
 \boxed{\sum_{j<i}\sigma_j+x-r_i=x-1.}
\]
For a fixed positive x, exhaustion occurs by clock
\(\lfloor\log_2 x\rfloor\) since \(A_i\ge i\) and
\(2P_i>x\) then (at x=1 it occurs at clock 0).
Afterward every additional independent source purchase is zero.
There may still be arbitrarily many raw operations. For
27 the source is exhausted at clock 3, with endpoint 47;
its first hit of 1 is clock 41. Both are exact finite computations.

Conversely, for **any** proposed infinite positive valuation
word, finite cylinders are nonempty, nested, and canonical
r_i are nondecreasing. There exists a fixed positive integer
realizing every prefix iff r_i are bounded, iff eventually
constant, iff \(\sum_i\sigma_i<\infty\), iff eventually
all d_i=0. Proof: positive integer purchase units give
monotone r_i; bounded r_i stabilizes to a positive r
lying in every cylinder. A fixed origin bounds r_i above.
This is an exact infinite *origin* criterion, not a finite
decision procedure: eventual zero digits are a statement
about all future clocks. No claim of computational completeness
as universal Turing programmability.

## GO-02 — The stopping budget separates exactly into unspent source and canonical discharge

Let \(Q_i=P_i/H_i\), \(W_i=Q_i x_i=x+C_i/H_i\) and
\(p_i=Q_i/3\), as in PI. The native centered minus rail is
\[
 B_i=Q_i(x_i-1)=W_i-Q_i.
\]
The primal source and its canonical endpoint decompose it
without an independent degree of freedom:
\[
 \boxed{B_i=\underbrace{x-r_i}_{U_i=2P_iq_i}
       +\underbrace{Q_i(s_i-1)}_{b_i}.}
\]
Each term is nonnegative. In exact integer units
\[
 B_i/(2Q_i)=(x_i-1)/2=(s_i-1)/2+H_iq_i.
\]
Thus the original source itself supplies a lower roof
\(B_i\ge U_i\). The canonical budget b is pinned to the
same source rank, not an alternative orbit.
The inherited Chebyshev centered drive and the rank purchase
give
\[
 B_{i+1}-B_i=p_i(4-2^{a_i}),\quad
 b_{i+1}-b_i=\sigma_i+p_i(4-2^{a_i}),\quad
 U_{i+1}-U_i=-\sigma_i.
\]
The integer source budget x−1 moves between an unspent roof
and paid canonical budget; after exhaustion only the endogenous
signed drive remains. Source purchase and dynamical recharge
are explicitly different quantities.

Write R_A=sum of \(2p_i\) on a=1 and D=sum of
\((2^{a_i}-4)p_i\) on a≥3 over a finite prefix.
V(a=2) and the raw root S have zero minus drive.
Both D chiral orientations kept separately in the marked rows.
Then
\[
 B_n=x-1+R_A-D,\qquad b_n=\sum_{i<n}\sigma_i+R_A-D.
\]
Consequently the following finite conditions are equivalent:
\[
 \boxed{x_n=1\ \Longleftrightarrow\
 q_n=0,\ s_n=1\ \Longleftrightarrow\
 B_n=0\ \Longleftrightarrow\ D-R_A=x-1.}
\]
In particular exhaustion alone is insufficient. For a
fixed word, the terminal fiber is either empty (s≠1) or
exactly its least positive representative r (s=1).
The root source x=1, empty word, is included. For n≥1,
x_n is coprime to 6, hence is 1 or at least 5.
There is an exact stopping aperture/gap:
\[
 B_n=0\quad\text{or}\quad B_n\ge4Q_n,\qquad
 x_n=1\ \Longleftrightarrow\ 5Q_n>W_n.
\]
At initial time a nonroot may be 3; the corresponding
gap is ≥2Q₀, so the factor-five test must not be used at i=0.

## GO-03 — Three-place slope of intrinsic discharge

For actual clocks i<j, let local Gamma be (P,H,c),
H=3^{j-i}. The parent chord is
\[
 D_{ij}=W_j-W_i=Q_i c/H,\quad
 |D_{ij}|_\infty|D_{ij}|_2|D_{ij}|_3=c .
\]
Its slope in stopping-budget space is exactly
\[
 \boxed{\frac{B_j-B_i}{D_{ij}}=1-\frac{P-H}{c}.}
\]
Indeed \(Q_j-Q_i=Q_i(P-H)/H\). The canonical difference
adds \(r_j-r_i=\sum_{i\le k<j}\sigma_k\), all source
purchase carry, not a new free shift.
If the endpoint of this chord is the root then
\(P=Hx_i+c\) and \(B_j-B_i=-B_i\).
For a first hit n>0 the normalized valuation excess obeys
\[
 A_n-n\log_2 3=\log_2 W_n=\log_2(x+L_n) .
\]
AC/PI distinct-prefix pressure bounds
\(x<W_n<2^{40}x\), so the terminal excess lies in the
origin-dependent open band \((\log_2 x,\log_2 x+40)\).
The band is coarse and is not a root criterion on its own.
The precise condition is the intersection with the
quantized gap of GO-02. The underlying chord retains
the full integer c, exponent and chronology; the slope
alone does not represent the source.

## GO-04 — Primitive admittance gives a bounded local stopping discriminator and a new raw fate channel

Use the inherited two-clock primitive maximum \(\mathcal P_i\)
of xᵢ±1 and xᵢ₊₁±1, and \(Y_i=1/\mathcal P_i\).
Lookahead at the last target is paid and retained by PI.
Let
\[
 E_i=B_iY_i,\qquad R_i=E_i/Q_i=(x_i-1)/\mathcal P_i .
\]
CP gives \((x_i-1)/8\le\mathcal P_i\le3(x_i+1)/4\).
At any nonroot, therefore
\[
 (4/3)\frac{x_i-1}{x_i+1}\le R_i\le8 .
\]
In particular \(R_i\ge2/3\) for x_i≥3,
and \(R_i\ge8/9\) at i≥1 on the nonroot branch.
At root R=E=0; raw Y need not be zero. Indeed 1 and
5 both have Y=1; primitive admittance alone cannot test
the root. R separates it by a fixed local gap, with full
primitive/cofactor data, no selected residue or physical claim.
E is comparable to Q on every live nonroot source and is
zero on the raw terminal suffix.

Combined with the inherited AC pressure theorem, the two
raw series have an exact fate classification:

| Actual fate | sum Q | sum E |
|---|---|---|
| reaches 1 | diverges | finite (finite support) |
| other eventual cycle | diverges | diverges |
| infinite nonrepeat (hypothetical) | finite | finite |

Proof: on a cycle the Gamma multiplier P/H>1 since
(P−H)y=c>0, so Q grows geometrically, while E is comparable
to it on nonroot. On escape AC proves finite total Q;
comparison gives finite E. Further on escape Q→0,
xᵢ→∞, \(W_i\to W_\infty>x\), hence
\[
 B_i\to W_\infty>0,\qquad E_i\to0 .
\]
A vanishing primitive-weighted residual is therefore *not*
proof of discharge of the unweighted stopping budget.
The real and dyadic limits remain distinct: B tends to 0
in Q₂ on every raw trajectory since v₂(Q) grows and x−1
is integral. On an escape the real limit remains W∞.
A theorem identifying these two limits diagonally would
exclude escape; it is not supplied by the bounded local
ratio or by the original source digit exhaustion. General
nontrivial cycle exclusion remains separate.

The native RZ extension keeps the original marked pair
row (with original raw signed lag, block lag, masks and
pressure/chord/primitive terms). For each report lane with
before/after I,I′ and J=I′−I, use
\(u=E_iE_j,v=E_{i+1}E_{j+1}\) and retain
\[
 vI'-uI=uJ+(v-u)I'.
\]
The separate diagonal has before Eᵢ², after Eᵢ₊₁²,
indicator current 0 but transport may be nonzero.
Any original lag filter can be applied to both terms;
raw vs coarse lag difference is the same inherited roof
identity with the new weights. We retain each new exact
unfiltered pair and inherited filtered spectra, not claim
an independently produced new full lag-aggregated table.
On hypothetical escape its absolute unlagged current mass
is ≤(sum E)² and total change ≤2(sum E)²; any
nonnegative lag exponent is dominated by this. A bound
on weighted changes is not selected unweighted Fourier
rigidity.

## GO-05 — The recursive Borwein aperture construction

This is a literal Fourier/box-convolution model of finite
source information, not a quantum wavefunction.

Encode the odd source by \(z=(x-1)/2\in\mathbb N_0\),
with terminating binary digits \(z=\sum_{k\ge0}z_k2^k\).
Let the real digit-reversal chart
\[
 \zeta(z)=\sum_{k\ge0}z_k2^{-k-1}
\]
use trailing zero digits for every natural z. For a word w
of n letters and total valuation A, put
\(\rho=(r-1)/2,\ \lambda=1/P=2^{-A}\) and
\(\ell=\sum_{k<A}\rho_k2^{-k-1}\).
The exact word cylinder is represented by the half-open
interval \(I_w=[\ell,\ell+\lambda)\). The proof is
elementary binary digits: congruence z ≡ ρ mod P fixes
the first A digits of ζ, and the remaining terminating
binary tail is <λ. Nested prefixes give nested intervals.
Given the word and the source bit depth \(d=\operatorname{bitlength}(z)\)
(with d=0 at z=0), pay a common grid width
\[
 \epsilon=2^{-\max(A,d)}.
\]
Both ζ and ell lie on that grid. Retain the absolute phase,
not merely the wavelength of each interval. Define
\[
 \lambda_i=1/P_i,\quad
 \delta_i=\epsilon(\lambda_i-\lambda_{i+1})\ (0\le i<n),
 \quad\delta_n=\epsilon\lambda_n .
\]
All widths positive and telescope to ε≤λ. This is the
recursive width/carry structure of the Gamma dyadic
aperture. In the empty word use only δ₀=ε.

Use \(S(t)=\sin(\pi t)/(\pi t)\), extended at 0,
so the Fourier transform of the normalized centered
uniform box of width b is \(S(bt)\) with transform
convention \(e^{-2\pi i t u}\). For h=λ or h=ε set
\(c_h=\ell+h/2\) and \(m=\zeta+\epsilon/2\). Define the
phaseful Borwein selector
\[
 \boxed{\mathcal I_h(z,w)=
 h\int_{\mathbb R} e^{2\pi i(m-c_h)t}
       S(ht)\prod_{j=0}^{n} S(\delta_j t)\,dt.}
\]
This integral is absolutely convergent: at least two
positive sinc factors and each is O(1/|t|) away from 0.
For proof, convolve normalized centered uniforms of the
δ widths; their sum U is symmetric, supported on
[−ε/2,ε/2]. The variable m+U is a continuous
distribution supported exactly on [ζ,ζ+ε].
Fourier inversion for the h-box convolved with that
density gives the above integral equal to the probability
that m+U lies in [ell,ell+h]; boundary points have zero
mass. The compact continuous convolution has an integrable
Fourier transform, so inversion applies at every point.
Equivalently use the independent exact CDF in GO-06.
Grid alignment makes each support either contained in
the window or disjoint except endpoints. Thus
\[
 \boxed{\mathcal I_\lambda=
   \mathbf1_{z\equiv\rho\ (\mathrm{mod}\ P)},\qquad
 \mathcal I_\epsilon=\mathbf1_{z=\rho}.}
\]
The first is the exact cylinder selector. The second is
a rank-zero atom selector at the *paid source resolution*.
It is not one fixed-width interval isolating a dyadic
rational from all other natural sources: ε depends on
the supplied integer's depth. This is the arithmetic
information required by the quantization.
The one-sided smoothing is essential at a lower interval
boundary; symmetric smoothing centered at ζ itself would
assign half-weight there.

As an additional discrete check, the global cylinder
projector also has the finite character expression
\[
 P^{-1}\sum_{k=0}^{P-1}e^{2\pi i k(z-\rho)/P}.
\]
It restricts under every radix digit by the corresponding
conditional quotient projector of width b=2^a.
These are commuting nested multiplication idempotents on
the source encoding; acting on a chosen natural source,
only the actual word has eigenvalue one at each depth.
Their finite support e.g. on [0,P−1] gives rank one.
There is no choice of arbitrary word on a fixed x.

### GO-05b — Global/local equivalence has a ternary rank carry

Split a word as uv. Write \(H_u=3^{|u|}\), and let r_uv
be the canonical composite source. At the split,
\(t=T_u(r_{uv})\) is in the v cylinder. The signed
translation argument of GO-01 applied at this intermediate
clock gives \(1\le t<2H_uP_v\), hence
\[
 t=r_v+2P_v e(u,v),\qquad 0\le e(u,v)<H_u .
\]
For any full source \(x=r_{uv}+2P_uP_v q\), the
actual local source y=T_u(x) has rank
\[
 \boxed{q_v(y)=e(u,v)+H_u q.}
\]
The cylinder selector intertwines directly:
\[
 \mathcal I_{\lambda_{uv}}(x,uv)=
 \mathcal I_{\lambda_u}(x,u)\mathcal I_{\lambda_v}(T_u(x),v),
\]
where selectors are evaluated at each integer's radical chart
and the second factor is only needed on the first factor's
support. But the global atom equals the head cylinder,
tail cylinder, and tail rank **e**, not the product of the
two canonical atom selectors. For example u=v=(1), x=7
is the global canonical source, its intermediate y=11
has local source rank 2 in the v-cylinder r_v=3, P_v=2.
Local zero-rank selection would discard the genuine composite.

The carry is not freely supplied: the composite endpoint
satisfies \(s_{uv}=s_v+2H_v e(u,v)\). In particular it
equals 1 iff \(s_v=1\) and \(e(u,v)=0\).
For three successive words, apply the rank identity twice to
the canonical source of uvw to obtain the exact ternary radix
coherence law
\[
 \boxed{e(uv,w)=e(v,w)+H_v e(u,vw).}
\]
Both factorizations operate on the same globally canonical
source; this is the mixed-radix carry of the intermediate
observer, not a failure of Gamma associativity. It respects
the prior three-place geodesic and removes the incorrect
assumption that projection to local canonical atoms is
composition-compatible. Exact finite independent carry
and composition checks are supplied in the test module.

## GO-06 — Exact calibration and the hidden phase

No oscillatory quadrature is used as a proof. Besides the
support argument, for an independent finite calibration
evaluate the exact CDF of X=sum of independent one-sided
uniforms of widths δ_j. Inclusion-exclusion on the simplex
in the box gives, with k=n+1,
\[
 F_X(t)=\frac{1}{k!\prod\delta_j}
   \sum_{S\subseteq\{0,\dots,n\}}(-1)^{|S|}
      \left(t-\sum_{j\in S}\delta_j\right)_+^k.
\]
This follows by scaling box density to a uniform
Lebesgue density and translating each overrun constraint.
The selector integral is precisely
\(F_X(\ell+h-\zeta)-F_X(\ell-\zeta)\).
We test exact rational values against the support method;
known two-equal-width triangular CDF and off-support
nulls guard the independent implementation.

The unshifted Borwein plateau is automatic whenever
sum δ≤h: the centered smoothing support lies inside the
centered h-box. Its value is one for *every word*, no
matter whether that word is admissible for the chosen
source. Dropping the phase is therefore a decisive
countermodel (not just a heuristic concern). For word (1),
x=3 is admissible, x=5 is not, yet centered plateaus are
identically one. A nonzero shift locates the actual
source's cell; membership alone does not tell whether
its unpaid quotient has reached zero. Source aliases
r and r+2P both select the cylinder but only r selects
the atom. Once the actual source has exhausted, both
selectors are one at *all subsequent clocks*, whether
the Collatz stopping budget is zero or not.

A particularly sharp boundary mutant: the negative odd
origin −3 follows the infinite word (3,1,1,…), reaching −1
then looping. This word is positive-realizable at each
finite prefix, but canonical r=2P−3 diverges. Its rank
digits in z=(x−1)/2=−2 are 0 followed by infinite ones;
finite real radical inverses are 1/2−1/P, converging
to 1/2, the very same real coordinate as positive z=1
(x=3), whose digits terminate in zeros. Their entire
dyadic paths and actual phases differ. Thus a real
dyadic limit alone is not an origin certificate: keep the
two binary boundary orientations and the exact cylinder.
The inherited sparse moving-positive-origin language also
has summable real Gamma pressure but infinitely many
nonzero purchases. All of its finite centered sinc
plateaus equal one. Neither is an escaping fixed-positive
Collatz counterexample.

## GO-07 — Recursive integer reconstruction and the actual terminal series

For an actual finite source the mixed radix reconstruction is
\[
 x=1+2\sum_{i\ge0}P_i d_i
\]
with finitely many nonzero digits, as proved in GO-01.
Each digit can be identified by the child cylinder
selector (the unique matching branch among all a≥1)
and the source/endpoint digit law. Equivalently one can
use binary prefix cylinder projectors on z, not a new
information source. This is an exact recursive integral
realization of the primal integer rail. It does not
supply a termination time.

Let \(\mathcal H\) be the set of finite first-hit words:
a word for which s=1 at its canonical source r, and for
which the actual trajectory from r did not hit 1 at any
earlier clock of that word. Include the empty word (r=1).
Determine this finite predicate using the original exact
Gamma endpoint and the canonical path. For these words
no positive source of nonzero rank can end at 1, by
GO-01. Thus define the pointwise nonnegative series
\[
 \mathcal F(x)=\sum_{w\in\mathcal H}\mathcal I_\epsilon((x-1)/2,w).
\]
Different first-hit words have disjoint atom sources:
the deterministic map has a unique first-hit history.
For a fixed x each partial sum over length≤N is either
0 or 1, exactly the indicator that its trajectory has
hit the root by clock N. Existence of the pointwise limit
follows; its value is the indicator of eventual root hit.
The difference of successive partial sums is the first-hit
projector, a telescoping history of exact integrals. If all
raw post-hit words were included without this predicate
the root suffix would overcount, even for x=1.
Consequently **the requested universal integral collapse is
equivalent to proving \(\mathcal F(x)=1\) for every positive
odd x**, not a consequence of the Borwein normalization.
For an actual first-hit word the terminal value is exactly
1; otherwise the representation faithfully leaves the
stopping question open.

The strongest established coupling is now:
finite source information ↔ eventual zero purchases;
finite stopping ↔ zero canonical budget after exhaustion
↔ precisely one terminal atom in the first-hit integral sum.
The unshifted continuous normalization and even the exact
phaseful source atom can saturate strictly before stopping.
No unconditional finite discharge has been derived.

**Next lamp:** derive a fixed-positive-origin restriction on
the *zero-purchase* ternary endpoint dynamics that forces the
remaining signed budget to zero, or excludes both the
escape limit \(B_\infty>0\) and positive periodic residuals.
Any proposed analytic normalization must separate the
negative boundary alias, the moving-source sparse language,
same-word nonzero rank aliases and the 27 post-exhaustion
nonzero residual. A proof of terminal series completeness
would pay precisely that debt. Do not infer it from ordinary
integer realization or from a universal sinc plateau.

See CLAIMS.md, VALIDATION.md and RECEIPT.json for scope,
finite tests and exact source/carry records.
