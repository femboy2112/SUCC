# PRINCIPIA TRIANGULI: corner action, selected current and causal carry fields

**Research status: proved local identities and explicit conditional reductions;
the selected pi-normality estimate remains open.** This packet develops the
original extruded triangle, tests a literal Einstein–Hilbert extrusion, improves
the selected arithmetic reduction, and constructs an all-order finite causal
path action with its initial-state information retained.

The best current arithmetic target is the **signed, source-specific second-order
current** in WC-03. The new geometric identities give an action and a source
discriminator. The new carry action gives an exact instrument for investigating
the missing signed interaction. Neither supplies its asymptotic upper bound.

## What is new in this packet

| Result | Exact content | Boundary |
| --- | --- | --- |
| TC-03: triangle corner action | The two-dimensional Einstein–Hilbert bulk integral is an oriented four-corner rapidity difference on every admissible coordinate rectangle | Declared normalized-action Hessian metric; no unique gravitational dynamics |
| TC-05: fourth-pole discriminator | Original and three-pole-shadow rapidities differ at order `a^-2`, with a derived blind curve | Fixed grade and compact domains away from the degeneracy seam |
| EX-04: charged vacuum-lift obstruction | The Oily Gamma-limit metric cannot be the base of the specified three-dimensional circle-invariant vacuum Einstein metric, even with arbitrary radius and twist | This ansatz and vacuum equations; other matter and dimensions remain possible |
| WC-02/03: higher-order window current | Exact signed current identity; at order two, reference error improves to `B^(-2/15) log(2B)^(4/15)` | New fixed smooth window and operator; inherited primary bounds; a vanishing current bound remains unproved |
| CP-01/02: all-order carry transfer | Every signed moment has a finite chronological carry action with all boundary flux sectors | Finite exact expansion; no physical quantization or computational speedup claimed |
| CP-03--05: neutral-moment limitation | Relative forced/unforced Haar moment defect is at most `450 pi^2 h^2 k^2/(8B+1)^4` on an authentic late shell | Exact unforced radix moment, including collisions; says nothing about selected open sectors |

“New” means an extension of the recovered repository frontier. Classical
dimensional reduction and the old first radix resonances are credited, and
no world-literature priority claim is made. Proofs carry the universal
quantifiers; exact replays and mutation controls audit their implementations.

## 1. Recovering the actual triangle

For the original triangle at fixed grade `j>=0`, set

\[
 a=8(n+m-j)-7,\qquad
 \rho_j(x)=Q_4(x)(1-e^{-8x})^j,\qquad
 Q_4(x)=4-2e^{-3x}-e^{-4x}-e^{-5x},
\]
\[
 Z_j(a)=\int_0^\infty e^{-ax}\rho_j(x)\,dx,\qquad
 p_{a,j}(x)=e^{-ax}\rho_j(x)/Z_j(a).
\]

The continuous interpolation uses `a>0`; the original triangle supplies its
admissible discrete addresses. This is the old source-preserving positive
posterior, recovered from ST-01/02 and the pinned DD-05/06 donor. It is not a
new triangle fitted to the desired geometry.

Declare the affine coordinates `(a,x)` and reference measure `dx`. The Hessian
of the normalized negative log density is

\[
 g=\begin{pmatrix}A(a)&1\\1&C(x)\end{pmatrix},\qquad
 A=(\log Z_j)'',\quad C=-(\log\rho_j)'',\quad
 R=\frac{A'C'}{2(AC-1)^2}.
\]

Both diagonal coefficients are positive. On `0<AC<1` the metric is
Lorentzian. With the positive time-sign convention used in TC-03, the unit
coordinate directions have rapidity

\[
 \alpha(a,x)=\operatorname{arcosh}\frac1{\sqrt{A(a)C(x)}}.
\]

For every coordinate rectangle `D` whose closure stays in that region,

\[
 \boxed{\sqrt{-\det g}\,R=-2\partial_a\partial_x\alpha,\qquad
 \frac12\int_D\sqrt{-g}\,R\,da\,dx=-\Delta_a\Delta_x\alpha.}
\]

This is an exact finite identity. Internal corners cancel under rectangular
tiling. The factor `1/2` is a declared normalization, not an inferred physical
Newton constant. A complete boundary-value action needs its boundary terms;
this formula evaluates the bulk functional. It also does not identify
arbitrary triangle edge lengths with a Regge discretization.

There is a second useful discovery. Let `Q3` be the pinned positive three-pole
shadow, `r=j+2`, and `c=r(r-1)`. Both sources have the same Gamma tangent, but

\[
 \alpha_4(a,y/a)-\alpha_3(a,y/a)
 =\frac{y^2-3(r^2-1)}{9(r-1)a^2\sqrt{1-c/y^2}}+O(a^{-3}).
\]

The estimate is uniform on fixed compact subsets of `y>sqrt(c)`. The hidden
fourth pole is visible in the subleading geometry. Its leading signal vanishes
on the explicit curve `y=sqrt(3(r^2-1))`, giving both a positive discriminator
and a calibrated blind regime. The exact source residual is retained; no pole
was discarded in obtaining the theorem.

After the declared grade interpolation `j -> eta>-2`, the genuine Fisher
metric of the posterior lives on parameter space `(a,eta)` and is positive
definite. Its pullback to the continuously interpolated labels `(n,m,j)` has rank two,
with null direction `(1,-1,0)`. The combinatorial extrusion therefore does not
automatically provide a third nondegenerate metric direction.

**Full proofs:** [TRIANGLE_CORNER_ACTION.md](geometry/TRIANGLE_CORNER_ACTION.md).

## 2. What extrusion really adds to Einstein–Hilbert

In two dimensions the Einstein tensor vanishes identically. A curvature
functional can be nonzero while its compactly supported metric variation
has no Einstein bulk equation. A nonconstant coupling is the natural next
variable to test.

Introduce an additional circle of period `ell`, radius `Phi>0`, and connection
one-form `B`, all independent of the circle coordinate. This is a declared
geometric extension, not a dimension extracted from redundant posterior labels:

\[
 G=g+\epsilon\Phi^2(d\theta+B)^2,\qquad F=dB,\quad \epsilon=\pm1.
\]

Direct Ricci contraction gives

\[
 \int\sqrt{|G|}(R[G]-2\Lambda)
 =\ell\int\sqrt{|g|}\left[
 \Phi(R[g]-2\Lambda)-\frac\epsilon4\Phi^3F^2-2\Box\Phi\right].
\]

The transverse volume supplies the dilaton coupling `Phi R`. The final
divergence is explicitly retained before considering compactly supported
bulk variations. This is classical circle reduction, derived here with
Lorentzian signs and checked by full tensor contraction. It is the precise
constructive part of the extrusion intuition.

The specified pure Einstein–Hilbert lift then fails a stronger test. For the
Oily Gamma-limit base with family parameter `r>=2` and `c=r(r-1)`, use the
static radial coordinate and curvature

\[
 \frac{dx}{dy}=\sqrt{1-c/y^2},\quad
 g=-f(x)dt^2+f(x)^{-1}dx^2,\quad f=2y-(2r-1),\quad
 R=\frac{2cy}{(y^2-c)^2}.
\]

The reduced vacuum equations force a conserved twist charge `q`. If `q=0`,
they require constant `R`, which already fails. If `q!=0`, the scalar and
traceless metric equations force `Phi=alpha x+beta` and hence require

\[
 R(x)=2\Lambda+\frac{K}{(\alpha x+\beta)^4},\qquad
 5R'R'''-6(R'')^2=0.
\]

For this Oily base, that last expression is strictly positive throughout
`y>sqrt(c)`. The proof reduces its numerator, after `z=y^2-c>0`, to

\[
 896c^4+2376c^3z+2202c^2z^2+759cz^3+36z^4>0.
\]

Thus **no radius or circle twist makes this base a three-dimensional vacuum
Einstein solution within the stated ansatz**. The result permits initially
arbitrary two-coordinate fields and does not assume a static radius until
the field equations force it. Positive charged-vacuum controls pass the same
test and all Einstein components, so the obstruction is not an instrument
that rejects every metric.

A source-derived matter action or a different higher-dimensional construction
could change the verdict. A free potential chosen to fit the metric does not
establish that arithmetic derived those dynamics. Nothing here rules out
four-dimensional GR in a separately specified model.

**Full proof and signs:** [EINSTEIN_HILBERT_EXTRUSION.md](uplift/EINSTEIN_HILBERT_EXTRUSION.md).

## 3. Places, boundaries, horizons and singularities

The parent already distinguishes an actual regular Killing horizon from a
curvature seam in the declared Gamma-limit metric:

\[
 y_H=r-\tfrac12,\qquad y_s=\sqrt{r(r-1)},\qquad
 y_H^2-y_s^2=\tfrac14.
\]

The determinant is nonzero and curvature finite at `y_H`. At `y_s`, the
metric degenerates and its curvature diverges. These statements are
inherited GH-01/02, not new claims of this packet. Sibling #783 further
specifies the observer-relative causal-past boundary. That sibling is a
read-only donor, not silently merged into this branch.

| Proposed identification | Earned interpretation | Missing specification |
| --- | --- | --- |
| A prime place | A valuation/completion and arithmetic resolution channel | A spacetime metric, causal relation and observer before asserting a horizon |
| The infinite place of `Q` | The Archimedean absolute-value class | A physical infinity or causal boundary is additional structure |
| The origin `0` | Here, a selected initial condition/source boundary | It is not an extra place of `Q`; a zero-place valuation in a function field is another object |
| A horizon | A causal accessibility boundary; the declared metric has a proved regular Killing example | A global spacetime and escape/observer prescription for a global event-horizon claim |
| A singularity | A diagnosed obstruction of a specified geometric structure; this metric has a curvature seam | A generic change of boundary conditions alone is insufficient |
| Charge | An arithmetic label, or a conserved quantity after an action and symmetry are given | Equality between a valuation label and the twist's Maxwell charge has not been derived |
| Entropy | A specified observer entropy, or a local Noether/Wald functional from a specified gravitational action | Their equality and any physical microstate or radiation interpretation require additional results |

The standard place terminology is supported by
[Sharifi's algebraic number theory notes, chapter 5](https://www.math.ucla.edu/~sharifi/notes/algnum-ch05.html).
The exact local horizon/singularity calculations and their limits are in the
parent [HORIZON.md](../principia_influence/geometry/HORIZON.md). Those
distinctions preserve the useful causal analogy while leaving its unproved
identifications available for actual tests.

The parent's explicitly chosen dilaton theory already has a conserved scalar
charge and, with its stated normalization, the local Wald functional
`S_W=2 pi Phi_H`. Its differential first-law identity is proved in
[DG-03/04](../principia_influence/dilaton/DILATON_COMPLETION.md). This is a
real result of that specified theory. It has not been identified with a prime
valuation, the observer's lost information, a microscopic state count or
thermal emission. EX-04 above tests a more restrictive action derived from
vacuum circle reduction and does not negate the parent's inverse construction.

## 4. The strongest present shot at the selected arithmetic estimate

Retain the literal recurrence

\[
 R_0=0,\quad R_n=16R_{n-1}+15r(n),\quad
 r(n)=\frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2}.
\]

On the donor's terminal-depth chart `t=N-n`, factor the actual phase into its
extracted primary part `A_t` and literal complementary word `F_t`. For a fixed
smooth interior window `w`, define

\[
 I_w(d)=\frac1B\sum_t w(t/B)A_{t+d}(F_{t+d}-F_t).
\]

The second-order signed kernel is `2K_(H,1)-K_(H,2)`. Its first window moment
cancels, making the envelope error quadratic in `H/B`. All shifts are forward
in the declared terminal-depth comparison coordinate; this is not a physical
claim of propagation forward in source time.

With the actual completed phase `beta=15 pi/16` and
`H=floor(B^(14/15) log(2B)^(2/15))`, the proved reduction is

\[
 \boxed{
 \frac1B\sum_{t=1}^B w(t/B)e(h16^{2B+1-t}\beta)
 =\frac1H\sum_{j<H}[2I_w(j)-I_w(2j)]
 +O_{h,w}\!\left(B^{-2/15}\log(2B)^{4/15}+\frac{\log(2B)}B\right).}
\]

This improves the paid reference error over the parent's sharp-window
`B^(-1/9)` rate. It does not improve the old observable without changing its
window/operator, and does not bound the displayed new current. The primary
cancellation is inherited; the new boundary identity and optimization are
proved here with the required support and finite-survival conditions.

The current is the explicit selected commutator

\[
 \mathcal I^{(2)}=\langle u,D_A[D_F,2K_{H,1}-K_{H,2}]D_wu\rangle.
\]

This is a concrete interaction between the primary reference and the selected
complement. A single-channel estimate cannot replace it. Under the hostile
changed-complement control `F=conj(A)`, the current retains the nonzero window
mass; the instrument correctly refuses to prove cancellation for that lock.

For each fixed nonzero `h` and each member of the stated countable flat-top
window family, vanishing of this current on dyadic shells is equivalent to
the full normality target. WC-04 pays the upgrade from dyadic prefixes to
arbitrary prefixes using invariance of the completed radix orbit. This is an
equivalent criterion, not a proof that its hypothesis holds.

**Full statement, general fixed order, stride alternative and controls:**
[CAUSAL_WINDOW_CURRENT.md](arithmetic/CAUSAL_WINDOW_CURRENT.md).

## 5. Causal path integrals with the missing boundary retained

The finite recurrence already supplies the dynamics. To represent a signed
moment of `W(s)=sum_n e(h x_n(s))`, expand into positive occupation counts on
the forward branch and conjugate counts on the other branch. Their difference
`c_n` has unique Euclidean carry coordinates

\[
 c_n+u_{n-1}=d_n+b u_n,\qquad u_{-1}=0,\quad 0\le d_n<b.
\]

The action and flux telescope exactly:

\[
 Q=\sum_n d_n b^n+b^{L+1}u_L,\qquad
 P=\sum_n d_n x_n^0-\sum_{n<L}u_ng_{n+1}+bu_Lx_L^0.
\]

CP-02 constructs the transfer matrix, its factorial occupation weights and
terminal factor. The internal carry couples locally to the actual source
through `-u_n g_(n+1)`. At every fixed moment order the carry register is
bounded independently of the number of clocks. This is an exact finite
oscillatory path sum; it is not a new probability law or continuum integral.

Its Laurent boundary polynomial `sum_Q C_Q Z^Q` exposes the decisive choice:

| Preparation/readout | Operation |
| --- | --- |
| Actual selected initial state `s=0` | Set `Z=1`, retaining `sum_Q C_Q` |
| Uniformly average a changed initial seed | Extract `C_0` |

Even with zero forcing, four selected zero phases give a second moment of
`16`; the neutral seed-averaged sector gives `4`. The discrepancy is exactly
the boundary sectors, not a missing normalization to tune away.

There is also a new all-order limitation theorem, sharpened during the
adversarial review. In a balanced neutral moment of order `2k`, the carry
field satisfies

\[
 \sum u_n=0,\qquad (b-1)\sum|u_n|\le2k,\qquad
 |P|\le\frac{k\,\operatorname{osc}(g)}{b-1}.
\]

If the carry field is nonzero, it must exit both a positive run and a negative
run. The exact reverse-triangle slack at those exits is at least four:

\[
 \sum|c_n|\ge(b-1)\sum|u_n|+4.
\]

Consequently the sharper constant is

\[
 K_b(k)=\max\left(0,\left\lfloor\frac{k-2}{b-1}\right\rfloor\right),
 \qquad |P|\le K_b(k)\operatorname{osc}(g).
\]

This phase bound is sharp over arbitrary finite windows and real sources:
take `m` carries equal to `+1`, then `m` equal to `-1`, then the terminal zero;
its minimal balanced occupation budget is `k=(b-1)m+2`. A source equal to
zero on the positive carries and one on the negative carries attains phase
`m`. Common occupation padding handles budgets between thresholds. This
also proves directly that every neutral balanced phase vanishes for `k<=b`.
Sharpness here concerns the individual phase budget, not the aggregate
moment-defect coefficient.

Pairing conjugate occupations proves, on the authentic base-16 late shell,

\[
 \boxed{0\le1-\frac{M_{B,g}(2k)}{M_{B,0}(2k)}
 \le\min\left\{1,\frac{450\pi^2h^2k^2}{(8B+1)^4}\right\}.}
\]

Using the sharp budget improves its displayed upper term to
`101250 pi^2 h^2 K_16(k)^2/(8B+1)^4`, which is exactly zero through `k=16`.

Here `M_(B,0)` is the complete unforced radix moment including all additive
collisions, not an independent-phase approximation. For fixed `h` and any
`k(B)=o(B^2)`, these seed-averaged moments become relatively indistinguishable
from that reference. Increasing neutral moment order through that regime
does not resolve the actual selected open-sector problem.

The particle-field intuition suggests a useful question: what internal
coupling converts retained source structure into the observed signed value?
The carry action and selected commutator now answer that question at an exact
combinatorial level. A carry field has not been identified with a gluon,
quark or Higgs field; such an identification would need its own action,
symmetries and correspondence theorem. The current exact formulas are the
objects an additional model must reproduce.

**Full all-order construction and proof:**
[CAUSAL_CARRY_ACTION.md](paths/CAUSAL_CARRY_ACTION.md).

## 6. The next verdict-changing theorem

The arithmetic target is to prove, for the literal zero-seed source and every
fixed nonzero `h` and fixed window in WC-04,

\[
 \frac1H\sum_{j<H}\bigl[2I_w(j)-I_w(2j)\bigr]=o(1)
\]

at the specified schedule, or to prove a source-specific open-flux estimate
that implies it. The candidate must retain the original complement, signed
weights, chronology and zero boundary. Bounding each term by its absolute
size or discarding nonzero flux cannot supply this theorem. The new carry
action is a promising instrument for constructing and testing such a bound;
no transport from its neutral inequality to this current is assumed.

The geometric target is separately to derive a matter/size-field action from
the source, then check all its equations and the map to the selected observable.
The exact corner identity and charged vacuum obstruction constrain that search.
A fitted potential, a regular horizon or the hidden fourth pole's rapidity
signal alone cannot settle the arithmetic theorem.

## Provenance, review and reproduction

- Direct parent: #782, `9e61c4f724dad640d4f0995f168385ee68168d43`.
- Inherited curved geometry and conductor paths: #780,
  `fdc7f652c4d60dbba12591d37e44595e3620fa6d`.
- Read-only triangle donor: #760,
  `6578d74d3fba4998d4dae30e40403003f7865d96`.
- Read-only parallel horizon/coupling donor: #783,
  `cb46296c49670990eadbfa1249b7b3167e8915b8`.
- `main` at recovery: `a050f794e65363fd52d619068240e853390bd98a`.

Three parallel investigators developed geometry, arithmetic and paths; the
principal investigator derived and checked the circle-lift obstruction,
recovered the donor history and replayed the probes. Cross-reviews tested
the carry inequality, current algebra, dyadic upgrade and vacuum obstruction.
These are same-model collaborators, not independent referees. Source pins,
different algebraic implementations and hostile controls make the remaining
shared assumptions visible.

[HOLE_CONTRACTS.md](HOLE_CONTRACTS.md) records the research contracts and
falsifiers. [VALIDATION.md](VALIDATION.md) records executed repository gates,
probe receipts, implementation hashes and limitations. No archival source,
canonical result or existing theorem has been overwritten.
