# PRINCIPIA CAMPI GAUSSIANI
## One integer-square heat carrier; two inequivalent arithmetic boundaries; exact four-dimensional radial resolution

2026-12-17. Stacked on TEX (#936), authenticated parent
`6de0ff42db974dcbadd915e0fcbc5eacaa38e444`.

**Verdict:** a shared, source-authenticated Gaussian spectral carrier and an exact
positive four-dimensional *radial* representation of the BBP tail are disclosed.
Neither RH nor π normality is proved. The dimension is a heat-scaling dimension,
not a claim about physical spacetime. No nontrivial zeta zero is an input.

### 0. Provenance and normalization

The source objects are not invented Gaussian fits. On the RH rail retain the
actual positive integers, Euler factors and completed Mellin transform from
[AR](../principia_rigiditatis_adjunctae/MANUSCRIPT.md), the marked covariance
construction of [TEX](../principia_texturae_arithmeticae/MANUSCRIPT.md), and the
integer-comb restriction of [TF, read-only sibling at 3157ae35](https://github.com/femboy2112/SUCC/blob/3157ae35b8df8d0391d2b1b6e90418a90bec1d47/research/2026-12-17/principia_triadis_adjoint/MANUSCRIPT.md).
On the BBP rail retain the actual four coefficients, zero seed, and scale
of [BF-08–10](../../2026-12-12/principia_bifurcationis_bbp/SIGNED_UNIT.md),
[TD](../../2026-12-12/principia_transductionis_bbp/README.md),
[XB](../../2026-12-14/principia_reditus/bbp/MANUSCRIPT.md), and the
[selected carry proof spine](../../../docs/principia/PROOF_SPINE.md).
The classical BBP formula is imported (Bailey, Borwein, Plouffe, 1997,
*On the Rapid Computation of Various Polylogarithmic Constants*, Math.
Comp. 66, 903–913, DOI 10.1090/S0025-5718-97-00856-9); the Poisson
summation and Mellin identities below are classical, not new RH proofs.

Specifically let
```text
r(n) = 4/(8n-7) - 2/(8n-4) - 1/(8n-3) - 1/(8n-2)
U_0 = 0,   U_n = 16 U_(n-1) + r(n)
alpha = pi/16
T_N = sum_(j>=1) 16^(-j) r(N+j)
U_N + T_N = 16^N alpha.
```
Here N≥0. The tail convention retaining π rather than α is 16 T_N;
its leading coefficient is 1/(4N²), whereas the authentic T_N has
coefficient 1/(64N²). BF-10 already derives the Gamma(2) endpoint;
the exact shifted Gaussian mixture and quantitative bounds below strengthen
that result, rather than claiming its asymptotic anew.

### GCF-01 — One self-adjoint carrier, two source-marked readouts (PROVED LOCAL)

Fix the Fourier Hilbert space ℋ = ℓ²(ℤ), with orthonormal |m⟩ and
D|m⟩ = m|m⟩, A = |D|, H = πD² on their natural maximal domains.
H is self-adjoint nonnegative; exp(-uH), u>0, is trace class, while
exp(-ivH) for real v is unitary by spectral calculus. Heat evolution is
not unitary. For an even tempered distribution μ use the Gaussian
readout Φ_μ(u)=⟨μ, exp(-πu x²)⟩.

The RH boundary mark is μ_R = Σ_(m∈ℤ) δ_m, precisely the integer comb.
Thus Θ(u) = Tr exp(-uH) = Φ_R(u). With Fourier convention
Ff(y)=∫f(x)exp(-2πixy)dx, Poisson summation gives Fμ_R=μ_R and
Θ(u)=u^(-1/2) Θ(1/u). For Re s>1, termwise integration (absolute
convergence) yields

    Λ(s) = π^(-s/2) Γ(s/2) ζ(s)
         = (1/2) ∫_0^∞ [Θ(u)-1] u^(s/2) du/u.

Split at 1 and apply reciprocal closure to the part below 1:

    Λ(s) = 1/[s(s-1)]
         + (1/2) ∫_1^∞ [Θ(u)-1]
                   [u^(s/2)+u^((1-s)/2)] du/u.

The integral is entire by locally uniform exponential decay. Multiplication
by s(s-1)/2 gives ξ(s)=ξ(1-s) and real coefficients give
ξ(conjugate s)=conjugate ξ(s). On the original absolute half-plane,
unique factorization recovers ζ(s)=∏_p(1-p^(-s))^(-1) and
-ζ'/ζ=Σ_(p,k>=1) (log p)p^(-ks). These authenticate the actual
prime-power boundary; the local adjoint/Gram identity is not a replacement
for this arithmetic source. The zero-location gate remains the completed
signed Weil form, with its actual prime and archimedean data and test domain.

The BBP mark acts on the **same** H. Put c_1=4,c_4=-2,c_5=c_6=-1,
other c_j=0 for 1≤j≤8; a_(8k+j)=16^(-k)c_j for k≥0. Define the
trace-class self-adjoint diagonal mark M_B by entries a_n/2 on ±n
(n≥1) and zero at 0. Let μ_B be the corresponding finite even signed
atomic measure. Then

    B(u)=Tr(M_B exp(-uH))=Σ_(n≥1) a_n exp(-πu n²).
    Z_B(s)=Σ_(n≥1) a_n n^(-s),    Z_B(1)=π,
    T_N=(1/16)Tr[M_B (A+8N)^(-1)].

At N=0 interpret the inverse on the orthogonal complement of |0⟩,
extended by zero at zero. The determinant-free calculation of this trace
is exactly the BBP block sum, not a fit to digits. Z_B is entire by
exponential restraint of a_n. On Re s>0, B has Mellin transform
π^(-s/2) Γ(s/2) Z_B(s); in fact B cancels at the origin (GCF-02).
Moreover, each block of B(u) is positive for u>0, since the positive
term has the smallest n and balances the absolute negative coefficients.
M_B itself is indefinite.

The common-field statement is consequently precise: one fixed mode variable
n, spectrum πn² and spectral calculus; two different authenticated boundary
functionals. Within the discrete even lattice class of at most polynomial
growth, the entire heat readout is faithful: if two marks have equal
readout at all u>0, subtract, take u→∞ to determine the zero mode, then
multiply by exp(πu k²) and proceed by induction to isolate every ±k weight.
Polynomial bounds justify dominated convergence after factoring each lowest
mode. An odd source would be invisible, hence the restriction to even marks.
The construction does not derive the BBP coefficients or Euler unique
factorization from the *unmarked* H.

To expose the connection to the existing causal rails without assuming extra
geometry, use the scalar Gaussian subordination identity
(for v>0, a≥0):

    exp(-v a) = v/(2 sqrt(pi)) ∫_0^∞ q^(-3/2)
                         exp(-v²/(4q)) exp(-qa²) dq.

It follows from the elementary Gaussian integral after substitution
q=v²/(4t²) (or differentiating the Gaussian with reciprocal argument).
Spectral calculus and finite absolute BBP weight allow exchange with the
trace. Thus the linear-frequency Poisson rail exp(-vA) is obtained from
the *same* integer-square Gaussian rail exp(-(q/π)H), not by
introducing an independent spectrum. Its BBP trace is concrete:

    C(z)=4z-2z⁴-z⁵-z⁶,
    Tr(M_B exp(-vA)) = C(exp(-v))/(1-exp(-8v)/16).

### GCF-02 — Fourier mismatch and the BBP cancellation moment (PROVED LOCAL)

For the RH mark reciprocal passage is a self-sewing of a comb. For BBP,

    Fμ_B(x) = Σ_(n≥1) a_n cos(2πnx)
            = Re[C(z)/(1-z⁸/16)], z=exp(-2πix).

The geometric series converges absolutely on the unit circle and in an
annulus about it. This is a real-analytic periodic function, not a comb.
Its mean is zero and it is not identically zero (its first Fourier mode
is nonzero), so it takes both signs. Fourier transformation of Gaussians
gives the exact distinct sewing

    B(u) = u^(-1/2) ∫_ℝ Fμ_B(x) exp(-πx²/u) dx.

In particular no BBP self-dual theta identity was assumed. The signed moments
are Σ a_n=0 and Σ a_n n²=-112. Indeed Σ c_j=0,
Σ j c_j=-15, Σ j² c_j=-89 and
Σ_j c_j(8k+j)²=-240k-89. The geometric sums 16/15 and 16/225 give -112.
All absolute moments are finite, so

    Fμ_B(x) = 224π² x² + O(x⁴)    (x→0),
    B(u) = 112π u + O(u²)         (u↓0).

Taylor remainders are bounded by the fourth absolute moment; this is not
a numerical slope. Splitting the Mellin integral at 1 and subtracting
112πu extends the BBP completed Mellin transform through Re s>-4,
apart from a simple pole of residue 224π at s=-2. Thus Z_B(0)=0,
Z_B(-2)=-112. A conductor-one self-reflection s↔1-s of this completed
BBP transform is impossible: a pole at -2 would require one at 3,
where the transform is regular. This refutes the stronger claim of
identical reciprocal boundary conditions (not all imaginable modified
completions).

### GCF-03 — Exact positive shifted Gaussian mixture in dimension four (PROVED LOCAL)

The native T_N is the Laplace readout of the same subordinated BBP mark:

    T_N = ∫_0^∞ exp(-8Nv) K(v) dv,
    K(v) = C(exp(-v))/(16-exp(-8v)).

This is also exactly the BF-08 reduced signed density, not a different
completion: set z=exp(-v) and

    A_0(z)=1/[4(z²-2z+2)],
    Q(z)=(1-z)/[4(z²-2z+2)],
    P_0(z)=z/[4(2-z²)],
    g(z)=A_0(z)+Q(z)-P_0(z).

Algebra gives z g(z)=C(z)/(16-z⁸). The logarithmic change of coordinates
takes ∫_0¹ z^x g(z)dz to T(x). By comparison the native angular-only
readout ∫_0¹ z^x A_0(z)dz has logarithmic kernel z A_0(z), tending to
1/4 at v=0. It has canonical radial measure dv (2D unweighted Gaussian)
and effective dimension tending to 2: multiply the integral by x
and its negative derivative by x², substitute y=xv, then use dominated
convergence with bounded z A_0(z). The complementary signed radial
transport changes the order of vanishing from zero to one. This ties
the 2→4 scaling to the actual prior complementary construction, not
only to invented polynomial controls.

A crucial source identity (exact polynomial factorization) is

    C(z) = (1-z) (4z+4z²+4z³+2z⁴+z⁵).

Let d=(4,4,4,2,1). Since 1-exp(-v)=v∫_0^1 exp(-uv)du,

    K(v) = v L(v),      L(v)=∫ exp(-va) dν(a),

where the probability measure ν is the law of a=8G+J+U, with independent
auxiliary variables G≥0, J∈{1,2,3,4,5}, U∈[0,1]:

    P(G=k) = 15*16^(-k-1),  P(J=j)=d_j/15,
    U is uniform on [0,1].

This is an integral decomposition, not a postulate of independent physical
observers or random digits. It follows by multiplying the three Laplace
transforms; their coefficients are exactly positive and normalized. ν has
support in [1,∞) and finite moments of all orders. It is unique among
finite positive measures on [0,∞) with this transform: under t=exp(-a)
the integral at nonnegative integer v gives every polynomial moment of a
finite measure on [0,1], and polynomials are uniformly dense there.

For every real x≥0 extend the authentic tail to T(x), with T(8N)=T_N.
Tonelli and the elementary gamma integral give

    T(x) = ∫ (x+a)^(-2) dν(a)
         = ∫_ℝ⁴ [∫ exp(-(x+a)|z|²) dν(a)] d⁴z/π²
         = ∫_ℝ² |z|² exp(-x|z|²) L(|z|²) d²z/π.

Both equalities hold at every depth, including zero. Positivity pertains
to the tail kernel after cancellation, not to a signed prime form.
The 4D unweighted radial volume and 2D radially weighted volume both push
forward under v=|z|² to v dv. This is the exact geometric reason for
the Γ(2) endpoint of BF-10. No dimension was fitted to a plot. In contrast
the Gaussian H defining the integer heat trace is one circle mode,
not a 4D free field; the dimension-four representation enters at this
specific boundary map after subordination and charge cancellation.

### GCF-04 — Scaling dimension, controlled corrections, and Gamma(2) law (PROVED LOCAL)

Elementary component means/variances give

    E[G]=1/15, Var(G)=16/225,
    E[J]=37/15, Var(J)=326/225,
    E[U]=1/2, Var(U)=1/12,
    E[a]=7/2, Var(a)=73/12, E[a²]=55/3.

Jensen for a↦(x+a)^(-2) and a≥1 imply

    (x+7/2)^(-2) ≤ T(x) ≤ (x+1)^(-2).

For x>0 Taylor expansion with integral remainder of (1+y)^(-2), y≥0,
through order M has error sign (-1)^(M+1) and magnitude at most
(M+2)y^(M+1). Since all moments exist, this proves in particular

    T(x) = x^(-2) - 7 x^(-3) + 55 x^(-4) + O(x^(-5)).

More generally the next moment supplies an explicit global bound on each
truncation error. These coefficients are exact.

Define the effective radial heat-scaling dimension, not the topological
dimension of the observer sheet, by

    d_eff(x) = -2 d(log T(x))/d(log x)
             = 4 E_(ν_x)[x/(x+a)],
    dν_x(a) = (x+a)^(-2) dν(a)/T(x).

Differentiation under the integral is justified by a≥1. The decreasing
weight (x+a)^(-2) has nonpositive covariance with a (use two independent
copies and multiply their opposite-signed differences). Hence
E_(ν_x)[a]≤7/2. Jensen for a↦x/(x+a) and the support bound give

    4x/(x+7/2) ≤ d_eff(x) ≤ 4x/(x+1),  x>0.

In particular d_eff→4 as x→∞; d_eff→0 as x↓0, and differentiation of the
moment expansions (or independently expanding the third resolvent power)
yields 4-d_eff(x)=14/x+O(x^-2). Monotonicity is not required or claimed.

For x>0 take the normalized density of v proportional to exp(-xv)K(v).
The rescaled coordinate y=xv has density

    p_x(y)= y exp(-y) L(y/x)/(x² T(x)),   y≥0.

Since 0≤L≤1, it is exactly an acceptance-weighted Gamma(2,1) law, with
acceptance probability C_x=x² T(x). Decomposing that gamma law into
accepted/rejected measures bounds total variation (supremum over events):

    TV(p_x, Gamma(2,1)) ≤ 1-C_x
                      ≤ 1-(1+7/(2x))^(-2) ≤ 7/x.

This quantifies the BF-10 limit without a probabilistic assumption on the
digit chronology. Large x resolves the low-v endpoint of this kernel.

### GCF-05 — Planar angular sector is unitarily equivalent to the 4D radial sector
(PROVED LOCAL)

The weight v is also an angular channel, so no extra topological coordinates
need be asserted. Normalize Lebesgue measures as above. The radial norm in
four dimensions is ∫ 2r³|f(r)|²dr; the planar norm of e^(iθ) r f(r) is the
same. Thus Wf(r,θ)=e^(iθ) r f(r) is a surjective unitary
from radial L²(ℝ⁴,d⁴z/π²) onto the angular momentum m=1 subspace of
L²(ℝ²,d²z/π). It intertwines all radial multiplication operators,
in particular exp(-(x+a)r²). On smooth compactly supported radial profiles
in 0<r<∞, direct differentiation gives

    r[-f'' - 3f'/r] =
        [-∂²_r - (1/r)∂_r + 1/r²](rf).

The term 1/r² is precisely the m=1 angular term of the free planar
Laplacian. This is a core identity, not a new boundary condition at r=0.
For integer m≥0 the general radial identity is W_m f=e^(imθ)r^m f
from dimension 2+2m with the radial measure normalized to 2r^(2m+1)dr;
the potential becomes m²/r². The constant for general dimensions is
chosen accordingly. The special m=1 here is fixed by the first-order
BBP cancellation, not by a choice of embedding.

A complementary interpretation uses the signed loop holonomy of TEX as
a separate marked datum: a positive Gaussian radial density alone cannot
recover an oriented phase. No identity from TEX to this m=1 phase is
claimed. The Lorentzian split and classical string constraints of
[CRST, read-only sibling at 3157ae35](https://github.com/femboy2112/SUCC/blob/3157ae35b8df8d0391d2b1b6e90418a90bec1d47/research/2026-12-17/principia_filorum_causalium/MANUSCRIPT.md)
likewise remain separate. In particular the 2D positive radial Hilbert
space here is not a derived physical Lorentzian worldsheet.

### GCF-06 — Crucible: distinguish the shared carrier from a shared solution
(PROVED LOCAL countermodels; application implications remain CONJECTURED)

1. Keep H unchanged and perturb the RH comb by ε(δ₂+δ_(-2))/2,
   ε≠0. The BBP mask is zero at 2 and the BBP readout stays unchanged.
   The added Fourier term εcos(4πx) is smooth and nonzero, whereas the
   perturbation is atomic. Hence RH self-sewing breaks. Neither local
   heat positivity nor the unchanged BBP mark implies reciprocal closure.
   This is a deliberately non-Euler control, not a second zeta function.
   Even actual comb self-sewing does not imply RH: the original signed
   Weil form is still needed (see AR and TF-02). No positivity promotion.
2. Mutate the source polynomial to z, or (1-z)²z, with the same
   geometric denominator. Their kernels are positive for real v>0.
   The same subordination and factorization give leading v⁰ or v²,
   respectively, and thus scale dimensions 2 or 6. In general for
   C(e^-v)∼cv^m, c>0, m≥0, positive bounded polynomial-geometric kernels
   satisfy T(x)∼[c/(16-1)]Γ(m+1)x^(-m-1) by dominated convergence after
   y=xv, giving -2log T/log x → 2(m+1) in the leading exponent
   sense (the log-derivative has the same limit by another dominated
   integral for T'). This explicitly distinguishes source cancellation
   from universal Gaussian dimensionality.
3. Shift the BBP initial mark to U_0=b, without changing r(n). The
   virtual tail and all its Gaussian invariants are unchanged, but
   U_N+T_N=16^N(α+b); at b=-α the selected phase locks to zero.
   The seed is authentic in the actual problem, but this control refutes
   the implication from the radial weight alone to π normality.
   The actual target remains all nonzero integer h:
   lim_(M→∞) M^(-1)Σ_(N<M) exp(2πih16^N α)=0. Since the exact
   tail tends to zero at O(N^-2), the difference from the U_N phase
   is at most 2π|h|T_N, but that does not dispose of the selected orbit's
   correlations. Finite positive radial moments cannot distinguish
   the seed mutation. Retain the phase-sensitive causal boundary.

### GCF-07 — Next verdict-changing probe (OPEN)

The architecture separates the common spectral carrier from the
boundary-specific arithmetic constraint. For RH the unresolved step is to
derive the actual completed prime-power Weil test form as a positive
source-faithful factor with correct conductor, half-density, signed
archimedean and pole terms, against matched non-Euler/fake-composite tests;
neither the radial mixture nor a Gram of H proves that. For BBP the
unresolved step is to couple the radial resolution and selected digit
phase, prove the required nonzero h Cesàro decay from the authentic
zero-seeded marked chronology, and defeat source-preserving seed/routing
countermodels. TEX sewing retains marked paths; investigate a
phase-sensitive mixed Gaussian trace, not a new free parameter chosen to
force the answer. Test a genuine BBP control, wrong seed and wrong residue
mask with the same H before promoting any correlation claim.

For both goals, the desideratum is a *boundary-specific* signed or
phase-sensitive completion in the shared carrier. The present theorem is
a common Gaussian representation plus a rigorously isolated geometric
scaling mechanism, not a proof that the two outstanding conjectures
are equivalent or are consequences of the unmarked virtual field.

### Claim discipline

GCF-01–05 are disclosed under their stated operator/measure/domain
hypotheses by explicit proof. GCF-06 refutes source-blind implications
with exhibited controls; its stronger cross-boundary application remains
open. GCF-07 is conjectured as a research pathway, not a verdict.
See the exact rational certificate and validation receipt. No digit
randomness, physical 4D spacetime, string quantization or zero location
was used or established.
