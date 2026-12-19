# PRINCIPIA OBSERVATORIS VOLUMETRICI
## Frame deformation, arithmetic boundary stress and the non-selection of the cubic

2026-12-16 · femboy2112/SUCC · continuation of FS-01–10, remote parent
`68224100db04d76d1e0beeebf670c3829b620cec`, draft PR #934.
No imported theorem or frozen archive modified. No zero coordinates or RH
assumption. **RH_PROVED: NO.** Neither π normality nor Collatz promoted.

### Reading and acceptance criteria

Leah's proposal: view mathematical functions as transformations of observer
frames; multiplication gives tensor/fiber volume, complement gives shared
budget, powers resolve scale and normalized phase; test whether three causal
sectors SUCC × FUCC ~ CUCC force a cubic radial window. Strongest faithful
test here: define the geometric pushforward, keep the entire signed arithmetic
source, vary dimension and aperture under multiple normalizations, and test
minimality and stationarity of the cubic. A geometry selecting exactly three
complex transverse planes would be more specific than a one-dimensional
Weil form. Do not label the arithmetic minimizer a physical observer without
a separate construction. For the sweep, smaller residual is a *candidate*
selection criterion, not a truth score or mechanism. Sign inequalities require
directed intervals. The tests distinguish geometric selection, arithmetic
energy selection, and discrimination of arithmetic source mutations.

## VO-01 — Exact geometric pushforward and fiber non-identifiability
**PROVED LOCAL** (elementary volume disintegration).

Let m=d/2, R>0 and d a positive integer. For a uniform volume measure on
B^(d+1)(R), project (x,y) -> x. The unnormalized x-density is

\[
  V_d(R^2-x^2)^{d/2}_+,\qquad V_d=\pi^{d/2}/\Gamma(d/2+1).
\]

For scale comparisons set \(b_{m,R}(x)=(1-(x/R)^2)_+^m\) for real m>0;
using the positive part makes the function zero outside [-R,R]. Its mass
is R B(1/2,m+1), squared norm R B(1/2,2m+1). Fractional m is a continuous
shape parameter; integer d is the literal Euclidean dimension. On fixed R,
multiplication of two such windows adds exponents, not ambient dimensions
of the original same x-axis; multiplication is precisely a fiber product
over that common coordinate for separately integrated fibers.

For m=3, x in (-R,R), s=R²−x²>0. Compare:
- joint six-ball fiber \(\sum_{i=1}^3|z_i|^2\le s\) (z_i complex);
- independent three disk fibers \(|z_i|^2\le s/2\) for every i.

Their volumes respectively π³s³/6 and π³s³/8, so their **normalized**
x-marginals agree exactly. All observables depending only on this marginal,
including all translations, Bessel spectra, poles, Gamma and prime contacts,
are blind to the distinction. This also holds for any m positive integer,
using m disk fibers and a 2m-ball (s^m with different prefactor).

There IS a discriminator if the internal geometry can be observed.
Write q_i=|z_i|². The polar measure of each complex plane pushes to π dq_i.
The first model has uniform q in a three-simplex of total ≤s, the second
uniform q in a box. In the simplex E q_i=s/4,
E q_iq_j=s²/20 (i≠j), by elementary beta integration; hence

\[
 \operatorname{Cov}(q_i,q_j\mid x)=-s^2/80.
\]

More generally retain the unused slack as a fourth coordinate
\(q_4=s-q_1-q_2-q_3\). For m complex planes, all m+1 normalized
coordinates (including unused slack) have uniform simplex law and sum s.
The covariance operator is exactly
\[
 \Sigma_m=\frac{s^2}{(m+1)(m+2)}
 \left(I_{m+1}-\frac{\mathbf1\mathbf1^T}{m+1}\right).
\]
Proof: each E q_i=s/(m+1), E q_i²=2s²/((m+1)(m+2)),
E q_i q_j=s²/((m+1)(m+2)) for i≠j, by the same simplex integral.
Thus its null direction is the conserved budget, its rank is m, and
each off-diagonal correlation coefficient is exactly −1/m.
For m=3, \(\Sigma_3=(s^2/20)(I_4-\mathbf1\mathbf1^T/4)\).
This gives a noncircular **selection test**: if an independently
constructed objective finite observer exhibits a full exchangeable
simplex budget with mixed correlation −1/3 (or covariance rank three),
then its volume exponent is three within this family. The law also
makes a competing prediction: independent matched-mean fibers have
zero pair correlation. The simplex hypothesis and measured rank must
come from native arithmetic incidence, not from declaring three
sectors in advance. Nonuniform simplex distributions and other
geometries can match correlations, so rank is not a universal
identification beyond the stipulated family.

The box has the same mean s/4 but exactly zero mixed covariance. Thus the
complete observer needs a mixed fiber probe; even an exact cubic marginal
does not determine whether transverse sectors share one causal budget.
The simplex and box are controlled mathematical rivals, not physical models.
Next falsifier: construct an independently source-authenticated mixed probe
on SUCC and FUCC rails and prove it descends to the objective CUCC form.

**Conditional selection only.** If three complex quadratic fibers sharing
the same radial slack are structural inputs, m=3 follows. Alternatively,
if m is restricted to positive integers and the zero extension is required
to be C² across both boundaries, m≥3 and 3 is minimal: the first nonzero
one-sided boundary jet is order m, with the outside jet zero. This is a
minimal-regularity selection, not a theorem that C² is necessary or three
planes are forced by RH/SUCC. For real m any m>2 has C² zero extension.
A genuine comparison with higher m and changed apertures follows below.

## VO-02 — Exact spectral and deformation rails
**CLASSICAL / PROVED LOCAL identities** and typed interpretation.

Three frame operations are distinct:
1. For a bounded self-adjoint effect 0≤X≤I, I−X is a complementary effect,
   with expectation sum 1 on a normalized state. It is involutive as a map
   on effects. In general it is not X's adjoint, inverse, arithmetic dual
   or a projection. Scalar semantics require x∈[0,1]; for arbitrary x the
   complement need not be positive.
2. Product powers x^n can be realized as volumes of n equal intervals for
   x≥0, or as the pullback of a tensor power on a diagonal. For a scalar
   z=r e^{iθ}, z^n=r^n e^{inθ}; for a normal matrix A with polar decomposition
   A=U|A| (choose a unitary extension on the kernel), A^n=U^n|A|^n.
   Positive radial scale and phase orientation are separately transported.
   For a non-normal matrix this factorization generally fails (commutation
   is the operative hypothesis).
3. For the projected coordinate u=x/R∈[-1,1] choose θ=arccos(u).
   Ordinary powers are NOT pure unit-circle harmonics. With T_j the
   Chebyshev polynomial,

\[
 u^n=2^{-n}\sum_{k=0}^n {n\choose k}e^{i(n-2k)\theta},\quad
 u^3=(3u+T_3(u))/4.
\]

In particular the cubic volumetric window has the exact radial-angle expansion

\[
 (1-u^2)^3=\sin^6\theta
 ={10-15T_2(u)+6T_4(u)-T_6(u)\over32}.
\]

General m integer has even modes 0,2,…,2m. These are shape-angle modes;
θ is not the prime log clock, and no prime phase transport is obtained by
renaming θ. The authentic Fourier–Mellin rail, convention
hat b(t)=∫e^(−itx)b(x)dx, is

\[
 \widehat b_{m,R}(t)=R\sqrt\pi\Gamma(m+1)
       (2/|Rt|)^{m+1/2}J_{m+1/2}(|Rt|),
\]

with value R B(1/2,m+1) at t=0, from expansion of cosine and beta integrals.
One-dimensional phase contraction and tensor dimension are distinct axes.

**Pisot realization (conditional arithmetic model).** For real Pisot
algebraic integer α>1, nonprincipal conjugates α_j satisfy |α_j|≤ρ<1.
Integer trace of α^n gives
\[
 \left|\alpha^n-\operatorname{Tr}_{K/\mathbb Q}(\alpha^n)\right|
 \le ([K:\mathbb Q]-1)\rho^n,
 \qquad K=\mathbb Q(\alpha).
\]
The companion representation diagonalizes over C (separable roots);
α^(−n)C^n converges to the principal spectral projector, with conjugate
components bounded by a fixed condition number times (ρ/α)^n. For φ,
\(\phi^n+(-\phi^{-1})^n=L_n\in\mathbb Z\), verified by the same Fibonacci
recursion initialized at 2,1. This is a rigorous scale plus contracting
conjugate-mode decomposition, not the same as a pure unitary phase.
The normal polar example, cosine harmonic example and Pisot example have
different hypotheses. Generic x has no justified Pisot encoding; e.g.
transcendentals cannot be Pisot, and 3/2 is not an algebraic integer.
Next lamp: identify a source-defined intertwiner between the shape
harmonics and the native phase/log-length rail, or a suitable companion
matrix on authenticated arithmetic states. Without one, no phase claim.

### Native prime-clock realization of the scale/phase split (VO-02b)

There IS an already authenticated arithmetic instance, distinct from
the unproved shape-to-prime intertwiner. In the earlier FS clock,
let ℓ_p=log p and \(z_p(t)=p^{-1/2}e^{it\ell_p}\).
The k-fold prime signal is literally a contracted unit-circle power:
\[
 p^{-k/2}e^{ikt\ell_p}=z_p(t)^k.
\]
Thus the primitive-source coefficient is ℓ_p times this power. On each
individual prime circle the sum converges for real t,
\[
 \sum_{k\ge1}\ell_p z_p^k=\ell_p z_p/(1-z_p).
\]
Including the conjugate gives the Poisson-kernel contact symbol of FS-06;
the sum over *all* primes is a distribution on compact tests, not a
convergent Euler product at the critical line. This is the genuine
scale/phase transport with native log length, unlike θ=arccos(x/R).

Even for σ not 1/2, the two scalar factors corresponding to the reflection
s↔1−s are
\[
 p^{-k(\sigma+it)},\quad p^{-k(1-\sigma-it)}.
\]
They have opposite phases, product p^(−k); their moduli have ratio
\(p^{k(1-2\sigma)}\), equal iff σ=1/2. This is an exact per-place
balanced-radius condition, not RH: the global functional equation is
not the assertion of equality of these local factors. Nor do the
Euler products on both sides converge throughout the strip.
This sharpens the meaning of “coherent coupling dual” but leaves the
global Hodge-index arrow open.

## VO-03 — Closed normalized arithmetic stress
**PROVED LOCAL** (direct integration; independently constructed polynomial
certificates and independent floating Fourier–Bessel check).

Normalize to unit L²: f=b/||b||. Define C_m(v)=<f|T_(2Rv)|f> for v≥0.
Outside 0≤v≤1 it vanishes; C_m(0)=1. Center the overlap at -Rv and put
y=R(1-v)t. The integrand is proportional to
\(((1-v)^2-y^2/R^2)^m((1+v)^2-y^2/R^2)^m\).
Beta integration gives

\[
 C_m(v)=\frac{B(1/2,m+1)}{B(1/2,2m+1)}
 (1-v)^{2m+1}(1+v)^{2m}
 {}_2F_1\left(-m,\tfrac12;m+\tfrac32;
             \left(\frac{1-v}{1+v}\right)^2\right).
\]

For integer m expand both factors in y²: C_m is exactly a polynomial of
degree ≤4m+1 on [0,1], with rational coefficients. Near v=1 it vanishes to
order 2m+1, with a positive leading coefficient.

Write c(u)=C_m(u/(2R)); change variables in the completed FS form. For
\(K(u)=2e^{-u/2}/(1-e^{-2u})\), c0=ψ(1/4)−log π, direct summation of
the ladder (all c(0)−c(u)≥0 by Cauchy–Schwarz) yields

\[
 E(m,R)=Q(f,f)
 =4\int_0^\infty\cosh(u/2)c(u)du
 +c_0+\int_0^\infty K(u)(1-c(u))du
 -2\sum_{p,k\ge1}\frac{\log p}{p^{k/2}}c(k\log p).
\]

The first term is both pole charges, not a fit; the second and third are
the full conductor-one Gamma form. All genuine contacts up to p^k<exp(2R)
are included (boundary equality has zero contact). For m>1/2, f∈H¹, and
the form is the limit of its smooth mollifications at fixed enlarged
support. For m=.5 used in the exploratory sweep, Hölder regularity yields
1−c(u)=||T_uf−f||²/2=O(u), still integrable against K~1/u;
mollification converges by dominated convergence, with a uniform Hölder
bound and fixed enlarged support. This extends to every m>0. No statement
about the sign of E follows from c being positive definite.

The tail integral on u>2R is exactly
\(2[\operatorname{atanh}(e^{-R})+\arctan(e^{-R})]\).
Hence each evaluation needs only a finite arithmetic bank and a finite
real-space integral with this exact tail; the Fourier formulation uses
the Bessel intensity times Re ψ(1/4+it/2)−log π, divided by 2π.

### Arithmetic aperture stress (actual derivative, not an analogy)
Let D=R∂_R at fixed m, and \(d(u)=-(u/(2R)) C'_m(u/(2R))\) inside
the support, zero outside. Since C_m is even and nonincreasing for
u≥0 (convolution of symmetric decreasing functions, e.g. layer cake of
overlapping intervals), d≥0. For m≥1, differentiation under the finite
contact sum and absolutely convergent integral is valid locally in R;
new contacts enter continuously with vanishing derivative, because of
boundary order 2m+1.

\[
 \boxed{\mathcal S_R =
 4\int_0^{2R}\cosh(u/2)d(u)du
 -\int_0^{2R}K(u)d(u)du
 -2\sum_{p,k}\frac{\log p}{p^{k/2}}d(k\log p).}
\]

Pole stress expands positive, Archimedean stress contracts negative,
prime stress contracts negative in E. Their cancellation is collective,
not placewise. In Hilbert language ∂_(log R)|f>=−(1/2+x∂_x)|f>,
so \(\mathcal S_R=2\Re Q(f,-(1/2+x\partial_x)f)\) for m>3/2
(the derivative is H¹ on that domain). The independent shape variation
at fixed R has tangent
\[
 \partial_m f=\left[\log(1-x^2/R^2)
       -\langle\log(1-x^2/R^2)\rangle_{|f|^2}\right]f.
\]
For m>1/2 this tangent is H¹; ∂_m E=2 Re Q(f,∂_m f).
These are directional sensitivities of a specified arithmetic functional,
not a physical stress tensor or energy minimization axiom.

## VO-04 — Resolution budget and Gaussian holdout family
**PROVED LOCAL** analytic bounds.

Under L¹ normalization Var(x)=R²/(2m+3); under L² probability,
σ²=R²/(4m+3), distinct from each other. For m>1/2,
\[
 E_1=\|f'\|^2={m(4m+1)\over2(2m-1)R^2},
 \quad \sigma^2E_1={m(4m+1)\over2(2m-1)(4m+3)}\to1/4.
\]
Direct beta calculation or −c''(0) proves E1. Cauchy–Schwarz on
Fourier or translation proves |c''(u)|≤E1 globally for H¹. Thus the
FS-10 two-neighbor marked interpolation transport contributes an
absolute error ≤(h²/4) E1 Σ_{p^k≤exp(2R+h)} log p / p^(k/2)
(choose the contact horizon with one mesh margin). This is a source
bound, not the total signed compiler error. It explains how larger m
at fixed aperture increases sensitivity to a mesh. No positive sign
follows from absolute error control without a genuine lower bound.

Fix σ>0 and choose R_m=σ sqrt(4m+3). Then normalized f_m tends to the
L²-normalized Gaussian proportional to exp(−x²/(4σ²)).
For all m≥2, \((1-x^2/R_m^2)_+^m\le\exp(-m x^2/R_m^2)\),
with m/R_m² bounded below by a positive constant. Its derivative has
uniform polynomial times Gaussian majorant using (m−1)/R_m²; squared
norm approaches the Gaussian norm by domination. This proves H¹
convergence. The autocorrelations are dominated by a fixed Gaussian
in u (complete the square under convolution); poles and all prime
terms converge absolutely by domination, using Λ(n)≤log n and
Gaussian decay in log n. Gamma convergence follows from the bounded
H¹ sesquilinear form. Therefore E(m,R_m) converges to the exact
Gaussian Weil form, without using zero locations. The fixed-width
sweep is a genuine different regime, not a comparison of shrinking
variance at fixed aperture. Constant σ²=1/15 matches the original
cubic. No theorem here evaluates the sign or force of the Gaussian
endpoint or implies universal positivity. The normal product uncertainty
bound is geometric, not a proof of RH.

## VO-05 — Certified rejection of cubic energy selection
**PROVED LOCAL interval comparisons; REFUTED candidate energy criteria.**

See certificate.json for exact directed dyadic enclosures. Four rational primary points
have all original contacts, both poles and full Gamma. For E normalized
to unit L², the decisive values are:

| m | R | E (rigorous enclosure) | S_R (rigorous enclosure) |
|---|---|---|---|
|2|1|[0.000081790532,0.000081790737]|[−0.001046856047,−0.001046855871]|
|3|1|[0.000003588222,0.000003588453]|[0.000169027310,0.000169027538]|
|6|1|[0.000000012908,0.000000013224]|[−0.000005050588,−0.000005050190]|
|3|39/40|[0.000000427440,0.000000427677]|[0.000057616100,0.000057616339]|

The cubic m=3 at R=1 is not a stationary aperture, is not minimal within
its own aperture branch, and is not the minimum among positive integer
m at R=1. The m=6 observer is about 275 times closer to zero with
**certified positive** E. This refutes both minimization of E and
minimization of |E| on those stated families at that point. The
cubic might still win a distinct independently justified objective
(mixed contact, minimal smoothness/complexity, authenticated geometry).
Do not post-fit such objective and call it a derivation.

**Equal-width hostile control, also certified.** For m=6, set
R*=sqrt(9/5) so its L² variance is exactly 1/15, equal to the cubic at
R=1. Its value lies in [0.000000055630,0.000000056098],
still positive and >63 times smaller than the original cubic. The probe
uses R0=1.34164078649987 and verifies |R0−R*|<1e−14 by squaring rational
endpoints. On R∈[1,1.5], E1<7, d(u)≤7u² (c'(0)=0), u≤3.
Pole stress ≤4·3·7·9·3=2268, Gamma stress ≤7∫_0^3(u+2u²)du<158
using e^(2u)≥1+2u, and prime stress ≤2·25·3·63=9450 because
exp(3)<27, each integer n=2..26 can give at most one prime-power
contact, and log n<3 for those in support. Thus |∂_R E|≤|S_R|<12000
and energy transport error <1.2e−10. The exact comparison therefore
survives control for L² spread, not just support aperture.

The stress decomposition at (3,1) is pole +2.660059840984…,
Gamma −1.26429509786…, prime subtraction −1.395595715701….
All three are large relative to net +0.0001690274; neither the near-zero
energy nor the small stress is automatic local positivity.

**Certificate method.** Independent centered polynomial expansion and
moments ∫v^j C(v)dv rational. For t<16 integrate Taylor with remainder
≤sum|c_j| t^(N+1)/(N+1)! (exp(−tv) derivatives bounded). For t≥16 use
exact incomplete exponential integrals, grouping the rational
constant and exponential coefficient before interval rounding:
∫v^j e^(−tv)dv=j!t^(−j−1)(1−e^(−t) Σ_{r=0}^j t^r/r!).
Poles integrated via cosh positive Taylor series with geometric tail.
Both c and dilation polynomial −v C'_m are included; bound absolute
coefficient norm for derivative integrals. Use imported FS-03 interval
primitives read-only, Machin pi, n=65536 elementary harmonic gamma
enclosure, certified prime logs and inverse square roots. K=2048
Gamma terms, E2=||f''||²=c''''(0) (m≥2). With a=a_K, monotone integral
bounds on Σ a_n^(−j) between a^(1−j)/(2(j−1)) and that + a^(−j).
For tail use E1/a_n²−E2/a_n⁴ ≤ <L/(L+a_n²)> ≤ E1/a_n².
For aperture derivative each term −4 a_n λ/(λ+a_n²)^2, λ=t²,
between −4λ/a_n³ and −4λ/a_n³+8λ²/a_n⁵; integrate and sum.
These give rigorous signed enclosures for E and S_R, no subtraction of
divergent integrals. m=6 sign now separated from zero by refining
constants and tails. Initial wider interval intentionally gave no sign.

**Exploratory, not proof:** sweep.json retains 182 shape/aperture
cells and 13 matched-width shapes (m from 1/2 to 16, R from .5 to 3).
Five Fourier–Bessel Gamma quadratures agree within 7e−13 with real-space
quadrature, corroborating the formula on those points, not certifying
tiny signs. At fixed width m=4 ≈1.25e−6, m=6 ≈5.59e−8, m=8 ≈2.90e−9,
m=12 ≈1.54e−11, m=16 ≈1.09e−14; the smallest are near cancellation/
precision limits. The exact certificate is an independent calculation,
not a blinded data holdout (points were explored). No globally optimized
minimum, uniqueness or asymptotic numerical sign claim.

## VO-06 — Authenticity versus smoothing and matched source controls
**PROVED LOCAL** contact statements.

The fake atom at log6 changes E by −2 log(6)/sqrt(6) C_m(log6/(2R)).
For R≤log6/2 the fake atom is invisible. At fixed R>log6/2, it still
becomes exponentially invisible as m→∞: the overlap formula gives
product of the two slack factors maximized at centered x and bounded
by (1−v²)^2, so normalized C_m(v)≤2(1−v)(1−v²)^(2m)/B(1/2,2m+1).
The beta reciprocal grows O(sqrt m) (or lower bound the beta integral
on |x|≤1/sqrt(4m) by a fixed positive constant times m^(−1/2)).
Thus low residual is not unqualified source sensitivity. Certified
fake6 deltas at R=1: m=3 −1.2070255e−5; m=6 −7.31e−10.
The latter is many orders smaller in absolute discrimination despite
its smaller genuine energy. The wrong half-density 1/p^k instead of
1/sqrt(p^k) is also separately changed and strictly increases E.

The matched FS-09 conductor-25 Euler E and non-Euler M completions
have identical Gamma and conductor and no poles. At R=1 exactly
n=2..7 can contribute. For κ=tan(arg ε/2)>0 with κ²=(1−Re ε)/(1+Re ε),
the log coefficients of M−E at 2,3,4,5,6,7 are
(2κ,−2κ,−1−κ²,0,2(1+κ²),2κ), by formal Dirichlet logarithm and the
odd mod-5 character values. Multiply each by −2 log n/sqrt n times
C_m(log n/2). The entire matched difference on cubic is certified
in [−0.148687295754,−0.148687295753], with nonzero composite-six
and null multiple-of-five controls. Conductor and Gamma cancel here
*because* analytically matched, not by omission of source terms.
No separate sign or off-axis zeros of either function asserted.
The selection criterion must penalize erased authentic distinctions.
Next lamp: retain marked contacts in source-space rather than collapse
to one energy, and establish uniform transport of mixed fiber probes.

## VO-07 — A fixed cubic can generate the entire Weil observer test space
**PROVED LOCAL conditional reduction**, not a positivity theorem.

Choose any m>1/2 (in particular m=3), and mass-normalize k_R=b/∫b.
Compact smooth g is approximated in H¹ by g*k_R as R→0, by
translation continuity and approximate identity. For fixed R the
convolution is an H¹ Bochner integral of translated k_R; Riemann
sums \(g_{R,h}=\sum_j h g(jh) T_{jh}k_R\) converge in H¹ as h→0
on a fixed support enlargement. A quantitative sufficient diagonal
schedule is h=o(R^(5/2)): the integrand derivative in y is
g'(y)T_y k_R−g(y)T_y k'_R, with H¹ norm O(R^(−5/2)) for m>3/2
and bounded g,g'. (For general m>1/2 choose h adaptively by
translation continuity instead.) The coefficient ℓ¹ norm is
bounded by a Riemann approximation of ∫|g|. Fixed-support Q is
continuous on H¹: poles bounded by finite support, Gamma by c0 and
the summable E1 ladder bound, and prime contacts finite and bounded
translations. Consequently Q(g_{R,h},g_{R,h})→Q(g,g).

A sufficient RH target is therefore **matrix** positivity up to vanishing
error of the Gram on all these translated bumps, with bound
\[
 \sum_{ij}\bar a_i a_j Q(T_i k_R,T_j k_R)
 \ge -\epsilon_R\big(\sum_j|a_j|\big)^2,\qquad \epsilon_R\to0,
\]
for all coefficients on each cofinal grid (all fixed compact support
horizons). Finite approximants may replace Q if their per-entry error
is uniformly o(1) on those grids; ℓ¹ controls the accumulated error.
This is enough to prove Weil positivity on C_c^∞ by the convergence
above. Conversely true Weil positivity extends to these compact H¹
bumps. **Diagonal values alone do not suffice.** A 2×2 Gram with diagonal
1 and off-diagonal 2 has a negative direction; differing dimensions
or apertures cannot replace polarization on a dense linear span.

This is a meaningful role for the cubic even though it loses the
energy competition. It is one convenient minimal C² atomic frame
generating the full test space, not uniquely necessary. Under L¹
mass normalization ||k'_R||²=O(R^(−3)). For compact origin/translate
horizons the interpolated prime-source entry error is O(h_source² R^(−3))
by Cauchy–Schwarz on correlation second derivatives; continuum
Gamma truncation is O(K^(−2)R^(−3)) from FS-03. Sufficient respective
schedules h_source=o(R^(3/2)), K R^(3/2)→∞. Lattice Gamma, pole
quadrature, and signature must separately be controlled uniformly;
neither exact source compiler convergence on fixed tests nor these
two channel bounds pays that debt. The primary next theorem is the
collective lower bound on this dense translated frame, not low
single-window energy. No zero coordinates used.

## Claim ledger / verdict

| ID | Status, scope | Hostile control / next discriminator |
|---|---|---|
| VO-01 | PROVED LOCAL exact volume; conditional cubic; REFUTED reconstruction of joint fiber from marginal | normalized box vs simplex, conserved-budget covariance rank m and pair correlation −1/m; source-defined fiber probe required |
| VO-02 | CLASSICAL/PROVED LOCAL radial/unitary, Chebyshev and Pisot decompositions | X outside effects, nonnormal polar factors, no arbitrary Pisot; intertwiner OPEN |
| VO-03 | PROVED LOCAL full signed E and stress formulas | original source, normalization, independent Bessel check |
| VO-04 | PROVED LOCAL variance, interpolation error and Gaussian limit | fixed width vs fixed R; no sign claim |
| VO-05 | PROVED LOCAL four primary interval witnesses and a certified equal-variance rival; REFUTED minimum/stationary criterion for cubic (3,1) | m=6 & narrower m=3; sweep precision firewall |
| VO-06 | PROVED LOCAL original/fake/half-density/matched-source contrast and smoothing blindness | null at n=5 and aperture exclusion; compare retained marked contacts |
| VO-07 | PROVED LOCAL density/lower-bound sufficiency; HYPOTHESIS actual lower bound | polarization counterexample; cofinal uniform estimates OPEN |

No direct program-level identification of SUCC × FUCC ~ CUCC with
a seven-dimensional ball is proved. No mathematical frontier promoted.
