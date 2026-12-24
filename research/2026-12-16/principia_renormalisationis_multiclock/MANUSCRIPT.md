# PRINCIPIA RENORMALISATIONIS MULTICLOCK
## Recursive aperture stress, the second binary winding, and affine Collatz holonomy

2026-12-16 · continuation of AM-01–06 at authenticated draft PR #934
head `9d13057bbcd873ec7576dab6d8c04ea8ce2aa432` (tree
`c9620745fc01484ea7b373682020d786f84dd2b9`).
RH_PROVED: NO. COLLATZ_PROVED: NO. No nontrivial zero locations used.

### Steelman and frontier

The old program controls the completed conductor-one form Q on
a fixed test support, with exact marked prime translations, full
Gamma and both poles, via finite deficit banks. AM-05 proves
Q≥10^-9 ||f||² for length L≤1.11, including log2 and log3.
The residual is a growing-aperture, not a UV-discretization,
problem: clipping can lose positive reserve across changes in the
active source; a fixed positive certificate does not control its
future debt. The new goal is a recursive update law on the actual
phase-preserving Schur object, a certificate beyond log4, and a
discriminating transfer to the Collatz arithmetic carrier.
Dependencies: [AM](../principia_activationis_multiclock/MANUSCRIPT.md),
[CV](../principia_causalis_variationalis/MANUSCRIPT.md),
[PY](../../2026-12-14/principia_pyramidis/THEOREMS.md), especially
PY-02/03 on slope, parity cylinders and offset differences.
Sources are not independent witnesses merely because their algebra
is repeated here. No archive or prior theorem status changed.

The alternative branches of the attack are (i) physical nested
support Schur elimination, (ii) exact spectral boundary flow,
(iii) signed Fourier reserve transport, (iv) affine phase holonomy
on the Collatz carrier. (i) is useful but generically non-small in
operator norm across a thin strip; (ii) gives an explicit finite
rank derivative; (iii) opens the source-activation seam rather
than pretending successive clipped forms are the same; (iv) gives
a new adversarial discriminator independent of RH. We choose
(ii)+(iii) for the theorem and (iv) for the independent stress test.

## RM-01 — Exact aperture-stress renormalization between activations
**PROVED LOCAL**, on a fixed bank and positive base.

Use a centered interval I_L=[-L/2,L/2], fixed containing torus
period P>2 L_max, fixed positive scalar A, and finitely many
continuous positive and negative bank functions of definite
common parity (all even or all odd). Include the square roots of
their nonnegative coefficients in the functions. Let U_L and
V_L synthesize the positive and negative banks restricted to I_L.
The bounded lower model is

    F_L = A I + U_L U_L* - V_L V_L*.

All source-dependent coefficients must be fixed while L changes
within the current activation era; use a common worst-case
omitted-tail bound on that era when appropriate.
Define G_++=U*U, G_--=V*V, G_-+=V*U, K=A I+G_++.
The negative-bank Schur matrix is

\[
 S_L=I-\frac1A
 (G_{--}-G_{-+}K^{-1}G_{+-}).
\]

Woodbury and the nonzero spectra of BB* and B*B establish
F_L≥0 iff S_L≥0. Strict S_L>0 implies a positive lower
bound on F_L; the earlier chosen gap has already been subtracted
from A. This is the CV-04/AM-04 capacity test with all positive
image rungs and any retained positive Fourier reserve included.

Differentiate the Gram integrals with respect to total width L,
not radius. Each endpoint contributes one half; common parity
gives equal products at ±L/2. Thus each derivative is the outer
product of endpoint vectors g_+(L),g_-(L) at L/2.
Differentiating the inverse, (K^{-1})'=-K^{-1}K'K^{-1}, and
expanding proves

\[
 \boxed{\frac{dS_L}{dL}=-\frac1A h_Lh_L^*,\qquad
 h_L=g_-(L)-G_{-+}(L)K(L)^{-1}g_+(L).}
\]

For complex banks use the endpoint evaluation vectors with the
conjugations matching the Gram convention. This is not a
statement that the *source itself* has rank-one variation.
It is the derivative of the **preconditioned finite Schur capacity**
as the support expands with coefficients held fixed. The term
h_L is precisely the uncompensated boundary amplitude after the
positive bank has responded.

For L_1>L_0 in the same era, exact integration yields

\[
 S_{L_1}=S_{L_0}-J_{L_0,L_1},\quad
 J_{L_0,L_1}=A^{-1}\int_{L_0}^{L_1}h_Lh_L^*dL\succeq0.
\]

If S_{L_0}>0, define the inherited-stress transport

\[
 T=S_{L_0}^{-1/2}J_{L_0,L_1}S_{L_0}^{-1/2}.
\]

Then S_{L_1}>0 iff ||T||<1; the nonstrict iff uses ≤1.
Moreover S_{L_1}≥(1−||T||)S_{L_0}. This is a genuine
recursive, basis-preserving criterion; relative stresses rather
than raw widths determine how much old rigidity survives.
While S is positive,

\[
 (S^{-1})'=A^{-1}S^{-1}hh^*S^{-1},\qquad
 (\log\det S)'=-A^{-1}h^*S^{-1}h.
\]

The inverse and determinant statements follow by differentiation.
As S approaches singularity, a small endpoint amplitude can
consume a large **whitened** stress budget. Repeated factors
(1-||T_j||) would give a sufficient lower bound only if the
changes of bank and aperture are correctly identified; this
section alone does not authorize multiplying them across
source activations.

Calibration: transport_probe.py independently differentiates
exact polynomial gram entries with a positive rank-one bank
at rational aperture 6/7; both components are nonzero and all
four entries equal h_i h_j. This verifies the algebra in a
nontrivial small control; the general proof is the derivative above.

## RM-02 — The source seam and the retained spectral reserve
**PROVED LOCAL**; a uniform cofinal estimate is OPEN.

At a new length l=k log p, weight w=log p / p^(k/2),
the exact torus diagonal changes by

\[
 D_n^{new}-D_n^{old}=-2w\cos(t_n l).
\]

At L=l the original compressed contact vanishes on every test:
the supports just touch in a null set. Because P>2L, no wrapped
contact enters. Consequently

\[
 \sum_{n\in\mathbb Z}(D_n^{new}-D_n^{old})|\widehat f_n|^2=0
 \quad (\operatorname{supp} f\subset I_l).
\]

This is an exact cancellation between signed phase sectors, not
pointwise vanishing of the diagonal. With any fixed finite cutoff
N, the absolute low-bank remainder at this seam is at most

\[
 2w\sum_{|n|\ge N}|\widehat f_n|^2
 \le\frac{2wE(f)}{\log(2+N)},\qquad
 E(f)=\sum_n\log(2+|n|)|\widehat f_n|^2.
\]

The first inequality is the exact cancellation and |cos|≤1;
the second is the positive spectral tail. After activation,
add the actual newborn strip contribution bounded as in AM-02.
Thus the seam is controlled on bounded Gamma-energy sets without
assigning an artificial continuous norm to the compressed shift.

For a fixed floor α>0 write the exact signed diagonal

\[
 D_n=\alpha +r_n-d_n,\qquad
 r_n=(D_n-\alpha)_+,\quad d_n=(\alpha-D_n)_+.
\]

In a finite signed bank one may retain r_n as positive columns
and d_n as negative columns; all higher D_n≥α are accounted
for analytically by the tail. Both r and d can change at a
source activation. Dropping r is lawful for a *one-sided lower
bound at a fixed L*, but cannot be interpreted as the exact
stress of the source. In particular, a finite deficit-only model
need not share the exact cancellation at L=l even as its deficit
bank is fully enumerated. The proof above bounds the seam of a
**signed**, not a clipped, truncation.

Hostile control (exact): if D_old=α±z on two equal-norm
orthogonal frequency components, D_new interchanges the two
values, the signed total on their equal-amplitude superposition
is unchanged. Retaining only deficits on one component and
removing positive reserve changes the quadratic form on either
individual component; changing which components are retained or
making the shifts unequal can create an apparent jump despite
cancellation on a given test. For a direct false-seam witness
take D_old−α=(2,−1), D_new−α=(1,0), equal amplitudes:
the sums equal 1, but total deficits change from 1 to 0.
Hence the map x↦x_- does not commute with zero net physical
channel updates.

A practical recursive schedule: hold period, cutoff and floor fixed
on an era; evolve by RM-01; at activation transport the signed
finite diagonal with its exact phase and control its tail; build
the new positive/negative bank and compare the corrected Schur
form. When P or cutoff changes an independent error-aware
identification is required. These steps are an exact local
transport architecture, not a uniform bound on the accumulated
relative stresses.

## RM-03 — Second winding closes a genuine arithmetic triangle
**PROVED LOCAL**, for L=139/100 (and a neighborhood with the same
strictly ordered endpoint inequalities).

Put a=log2, b=log3, d=L-2a>0. Exact closure of endpoints
under ±a, ±b, ±2a gives the ordered list

    0, L−2a, 2a−b, L−b, b−a, L−3a+b,
    a, L−a, 3a−b, L+a−b, b, L−2a+b, 2a, L.

All inequalities are certified by source-log intervals; equality
of translated endpoints is checked in the formal (a,b,L) basis.
The cells are indexed 0..12. On the d-length fiber the seven
vertices are 0,2,4,6,8,10,12, with edges:

    first a: 0–6, 6–12, 2–8, 4–10
    first b: 0–10, 12–2
    second a: 0–12

This is a triangle with two length-two tails. All other fibers
are a four-vertex path and a two-vertex pair. Translation between
linked equal-length cells preserves the full fiber amplitude;
this is a direct integral, not seven sampled values.

The triangle phase around 0→6→12→0 is
exp(−it a) exp(−it a) exp(+it 2a)=1. The new winding is an
actual source-authenticated parallel route, no independent phase
clock. Its weight w4=log2/2 is distinct from w2² and is not
derived from graph positivity. Mixed trace diagnostics on this
finite fiber are

\[
 \mathrm{tr}(C)^3=6w_2^2w_4,
\]
\[
 \sum_{J\subset\{2,3,4\}}(-1)^{3-|J|}
     \mathrm{tr}(C_J)^5=20w_2^2w_3^2w_4.
\]

Here C_J retains exactly the indicated marked edge types.
For the cubic trace, the only length-three closed walks are
the two orientations and three cyclic starts of the triangle.
A fifth walk involving all three marks must traverse the triangle
and backtrack one of the two incident b-edges. The two b-edges,
two orientations and five cyclic starts give 20.
The independent exact walk enumeration covers all eight
factorial cells; their unit-weight fifth traces are
0,0,0,0,0,30,0,50 (lexicographic masks 000..111).
Integrating the finite-fiber contrast gives
20 d w2²w3²w4. This is a mixed finite-fiber trace diagnostic,
not a trace of the direct-integral operator or a physical
probability. The cycle space of this prime-only connected fiber
has dimension one (7 edges−7 vertices+1); it does not include
the Gamma-grounded additional edge channels in CV-03.

## RM-04 — Multi-image parity theorem: keep the actual repair modes
**PROVED LOCAL**, on every fixed finite aperture of AM-03.

For each Gamma image rung a_j=2j+1/2 let
u_j=√2 cosh(a_j x), v_j=√2 sinh(a_j x) on the observer.
With c_0=(1-e^{-P/2})^-1 (the original poles combined with
the first image), and c_j=e^{-a_j P}/(1-e^{-a_j P}) for j≥1,
AM-03 yields, with the source diagonal unchanged,

\[
 Q=\sum_n D_n|\hat f_n|^2+
       \sum_{j\ge0}c_j(u_j u_j^*-v_j v_j^*).
\]

Convergence on I follows from the same absolute kernel estimate
as AM-03. Parity is crucial: **all** higher image corrections
are positive on even tests, negative on odd tests. Retain the
first J rungs with their actual coefficients. Even may discard
the remaining positive images without an error debit. Odd must
pay

\[
 \eta_J\ge\frac{2L\exp[-a_J(P-L)]}
 {(1-e^{-a_J P})(1-e^{-2(P-L)})}.
\]

In the even Schur matrix apply RM-01 with positive bank
√c_j u_j and negative deficit cosines. Odd uses the deficit sines
and √c_j v_j together as its negative bank. This preserves
all the original poles and Gamma data, in contrast to treating
the image correction as one unsigned norm. Additional positive
rungs can strictly improve the sufficient lower model, even
though their coefficients are small.

## RM-05 — Certified continuum Hodge rigidity across log4
**PROVED LOCAL**, all test functions within the aperture.

\[
 \boxed{L=139/100,\quad Q(f,f)\ge10^{-14}\|f\|_2^2.}
\]

Use P=6, α=13/4, ε=10^-14, J=4, η_even=0,
η_odd=10^-16, and N=3300. The active prime marks are (2,1),
(3,1), (2,2), retaining exact phase. The cutoff γ(t_N)−2W
is >3.3679447495138746>α. The four image rungs shown in
RM-04 leave a norm tail <10^-16; monotonicity of the Gamma
ladder controls all Fourier modes beyond the cutoff.
The deficit bank contains 337 nonnegative indices; parity
dimensions are 337 even and 340 odd (remove n=0 and add four
odd image functions). No projection/truncation of actual test
functions is made. Hence a finite Schur lower certificate
proves a continuum lower bound including the entire tail.

**Gram formulas.** For each image a use the AM-05 overlaps
with its a instead of 1/2 and multiply by √c_a. With
H_R(t)=sinh(tR)/t, H_R(0)=R, image Gram entries are
2√(c_a c_b)[H_R(a+b)±H_R(a−b)], plus sign even, minus odd.
The cosine/sine Gram formulas are unchanged. Invert the 4×4
positive base A I+G_++ by outward interval Gauss–Jordan,
checking every pivot. Exact restricted trigonometric overlaps
retain all phase and nonorthogonality.

**Interval accuracy.** The AM Euler–Maclaurin proof extends to
B12 (see [NIST DLMF §2.10(i)](https://dlmf.nist.gov/2.10.i)). The sum of absolute coefficients of B12(x) is
213631/2730<128. For the Gamma tail starting at a=128.5,
the formula of AM-05 through Bernoulli order 12 has
remainder ≤2^13·128/(12 a^12), since
|F_t^(12)(s)|≤4·12!/s^13. For the Euler constant evaluate
H_256−8 log2−1/(2·256)+Σ B_m/(m·256^m), m=2,4,...,12.
Euler–Maclaurin on the harmonic tail gives remainder
≤128/(12·256^12), by integrating |(1/x)^(12)|.
All other elementary functions retain the AM outward dyadic
96-bit enclosures. Compare the older order-eight donor
Gamma intervals at the same frequencies (old period 12,
index 2n) for n=0,1,7,50,3300; all overlap.

**Residual verifier.** Subtract δ=5×10^-14 I from each
Schur interval matrix. A floating Cholesky supplies an
untrusted candidate factor rounded to integers C/2^54.
Three base-2^18 signed/unsigned limbs allow six exact
int64 matrix products with a checked per-dot overflow bound.
Reconstruct all entries of CC* in Python integers on the
common 2^108 grid; check four independent scalar dot products.
On that grid subtract the entire directed Schur interval
(including δ enclosure) and bound the maximum absolute
residual row sum. Verified results:

| parity | dimension | upper row residual | reserved δ |
|---|---:|---:|---:|
| even | 337 | <5.063×10^-15 | 5×10^-14 |
| odd | 340 | <6.070×10^-15 | 5×10^-14 |

The residual norm is bounded by row sum because the true
matrix is self-adjoint. Thus both Schur matrices are positive
definite, with all uncertainties paid. The zero-factor
mutations are rejected. The original one-image even lower
model has a certified negative Schur Rayleigh vector at this
choice of P and α; the floating eigenvector is merely a
candidate, rounded to rationals, and its quadratic value is
checked by directed intervals. This refutes the adequacy of
that lower model here, not positivity of the actual Q.

Source controls: fake6 is a null control in this aperture,
enters in a larger fake registry but not the factorial fan.
Wrong half-density changes all three genuine weights.
The donor matched conductor-25 Euler/non-Euler cubic test is
rerun at its declared radius 1 (null contact5, nonzero composite6).
Rounding log2 to 1/16 before doubling gives 11/8, falsely
activating the second winding at L=69/50<log4. Exact phase
intervals obey cos(2θ)=2 cos²θ−1 at independent test indices.
The theorem is local, not an RH proof. By FS-05 the formal
hyperbolic extension has exactly one positive direction on
each finite test span within this larger aperture.

## RM-06 — Collatz: flat winding phase versus affine holonomy
**PROVED LOCAL**; the shared clock structure does not identify
the Weil form with Collatz energy.

Use the shortcut Collatz map T_0(x)=x/2 on even x,
T_1(x)=(3x+1)/2 on odd x. As affine maps on the rationals
first ignore domain selection, then reimpose every parity gate.
For a chronological word w of length n and k ones, PY-03 gives

\[
 T_w(x)=\frac{3^k x+c_w}{2^n},\quad
 c_w=\sum_{j:w_j=1}2^j3^{\#\{i>j:w_i=1\}}.
\]

The homogeneous real phase is exp(it(k log3−n log2)).
The actual positive trajectory also carries the additive
defect sum log(1+1/(3x_j)) over odd steps (PY-02).
By contrast, the Euler triangle in RM-03 is phase-flat
because the underlying actions are pure translations.

The two affine compositions obey

\[
 T_1\circ T_0(x)=\frac{3x+2}{4},\qquad
 T_0\circ T_1(x)=\frac{3x+1}{4}.
\]

Their commutator (T_1∘T_0)∘(T_0∘T_1)^(-1) is translation
by 1/4 on the rational affine carrier. It has nonzero
additive holonomy even though the homogeneous log winding
around this loop vanishes. This is a statement about affine
extensions, **not** a freely traversable loop of positive
integer Collatz states.

For an adjacent chronological 10→01 swap starting at bit
j (zero-based), with s odd steps following the pair, the
PY-03 offset difference is exactly Δc=2^j3^s. Therefore the
two-place valuation pair of the mixed holonomy is (j,s).
On the finite numerator CRT carrier q=2^h3^r, additive
characters retain both rails. Equality of complete character
phase banks is equivalent to Δc≡0 mod q, i.e.

\[
 \boxed{\text{swap invisible}\iff h\le j\quad\text{and}\quad r\le s.}
\]

This is a precise phase-resolution wavefront. Either h=j+1
or r=s+1 activates the appropriate phase difference.
For all adjacent swaps of words of length n, h+r>n−2
is a sufficient condition for detection (since j+s≤n−2).
It is sharp for unrestricted words: when h+r≤n−2, use
w=0^h10 1^r followed by n−h−r−2 zeros and its swapped
partner. The difference is 2^h3^r and both rails are blind.
This does not assert the same threshold separates arbitrary
nonadjacent word pairs; those involve sums of mixed holonomies.
The already-known injectivity mod2^n in a fixed PY-03 node
does separate all words.

On an odd modulus q coprime to 6, the affine maps T0,T1
act as permutations; their pullbacks on characters have
a frequency permutation and additive character phase
χ_r(2^-n c_w) (frequency 3^k2^-n r). The modular
commutator acts by the unit translation 4^-1.
The commutator Dirichlet operator (I-U)^*(I-U) has spectrum
4 sin²(π r/q), r=0,...,q−1, up to permutation. Its least
positive eigenvalue is 4 sin²(π/q)≤4π²/q²→0 along q=5^m.
Thus finite spectral rigidity of this phase-sensitive loop
does **not** give a uniform positive gap under observer
refinement. This is a demonstrated obstruction to transferring
a fixed Weil positivity gap into a Collatz global coercivity
claim. On a 3-power modulus the affine slope is nonunit:
do not pretend the same permutation representation exists.
The numerator CRT detector remains valid there.

**Strong hostile example, actual positive integer gates.**
At (n,k)=(8,5) consider the legal words and paths

| word | c | source | end |
|---|---:|---:|---:|
| 01101101 | 638 | 6390 | 6068 |
| 01011101 | 746 | 18 | 20 |

They differ by the adjacent swap at j=2 with s=3, Δc=108.
Both have slope 243/256, source residue 18 mod108,
output residue 20 mod108, and offset residue 98 mod108.
The first descends; the second rises. The full parity gate
is verified at every chronological step by explicit integer
iteration. Thus the fixed two/three phase bank h=2,r=3
together with winding counts and **both endpoint residue
records** cannot decide even this block descent predicate.
Both examples ultimately may reach 1; no claim of a
counterexample to Collatz. General finite phase blindness is
proved above, while opposite descent is established only
for this explicit audited example.

Actual block descent requires
2^n>3^k and x>c_w/(2^n−3^k), a direct rearrangement of
the affine equation. This explains the lost archimedean
selection: no finite residue record determines that inequality.
A route to Collatz would need a source-selected, cofinal
bound on normalized affine offset vs available integer slack
(or another proof of some descending prefix for every x>1).
The flat Euler loop and the affine Collatz loop are not the
same geometry; their difference is the new load-bearing
phase-retention test.

## Claim ledger and red-pill ladder

| Claim | Verdict | Boundary / decisive next test |
|---|---|---|
| RM-01 finite aperture rank-one Schur flow | PROVED LOCAL | fixed bank and base only; certify a nontrivial era update in inherited metric |
| RM-02 signed activation seam cancellation + energy-tail bound | PROVED LOCAL | prove effective uniform reserve across growing source and changing period |
| RM-03 seven-site fiber, triangle and mixed fifth trace | PROVED LOCAL | next threshold log5; exact cell closure may fail |
| RM-04 multi-image parity lower form | PROVED LOCAL | pay high odd images; positive even repair not replaceable by arbitrary rank weights |
| RM-05 full Q≥10^-14 for L≤1.39 | PROVED LOCAL | exact matrix replay; no assertion past log5 |
| RM-06 affine mixed holonomy and sharp adjacent-swap detector | PROVED LOCAL | nonadjacent holonomy cancellation; anchored positive-integer slack |
| Finite phase/winding bank alone decides Collatz block descent | REFUTED at h=2,r=3 | explicit opposite descent with same source/target residues |
| Uniform bare commutator spectral gap under odd-modulus refinement | REFUTED | exact eigenvalues tend to zero |
| Uniform cofinal complete Hodge stress bound / Collatz descent | OPEN | phase-preserving recursive positivity plus retained archimedean anchor |

The spectral bank route dominates the previous one-image lower
model at L=1.39 in the verified matrix-probe scope, not as a
global proof. The local boundary flow is not itself a global
renormalization invariant; in particular, a new activation can
require a new bank and a worse background bound. Collatz transfer
has exposed a discriminator that count-only winding erases, but
it has not paid the source-selected drift debt.
