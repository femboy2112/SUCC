# PRINCIPIA CONICAE CAUSALIS
## Native inverse-square conic, transported curvature defect, Gamma finite part and global matched cancellation

2026-12-25. Research continuation of [RESOLUTIONIS NUMERATORUM](NUMERATORUM.md)
on exact parent 852f1a2a5b7f4468b201928e4f273089a3786860,
draft PR #1061. **Base-16 π normality remains OPEN.**

### Passport / steelman

A local second jet does not determine a globally traversed circle.
The strongest faithful question is whether the literal BBP source
determines one conic comparison across the *whole* chronological shell,
with phase-accurate finite corrections and a transported, identifiable
curvature defect. Distinguish the completed algebraic comparison object
from the actual one-sided path and from its analytic cofactor.

Retain the original zero origin U_0=0, b=16, α=π/16,
U_n=bU_(n−1)+r_n, T_n=b^nα−U_n, G_n=U_n+T_n;
write the new inverse-source clock as L(x), **not** T_n.
Use the literal signed r(x)=4/(8x−7)−2/(8x−4)−1/(8x−3)−1/(8x−2)
and S(x)=Σ_(j≥0)16^−j r(x+j) from RNU-2. All actual conductor H_n,
normalized angle θ_n, signed integer winding, primary births, BBP tails
and prediction receiver are RNU/APT/RP/CAP's objects, unchanged.
Use [NUMERATORUM](NUMERATORUM.md) RNU-01–08, [COFACTORIS](COFACTORIS.md)
CFN-02/06 and [CAPITALIS](CAPITALIS.md) CAP-11/13. Read-only
[OM-01–04](../../2026-12-14/principia_gammae/OILY_MACARONI.md)
provides the inverse-golden / harmonic reference and the hostile
alternative returns; do not conflate their chosen Fibonacci recurrence
with the BBP forward clock. No imported theorem or donor modified.
Here "curvature" refers to the specified analytic clock and its
second derivative, not a physical metric or a geodesic theorem of GR.

**New load-bearing results.** Exact positive inverse-square mixture
of the signed BBP lanes, all rational source moments; strict concavity
and an asymptotically unique rational hyperbolic conic (shift 9/16,
offset 73/256). The two-jet discrepancy is strictly positive and
the nonzero harmonic inverse-clock debt is 73/(512x), with a
Gamma/Euler–Mascheroni tail calibration. Phase-rigidity resolves
both conic parameters at the B^4 mission lift. Uniform squared-clock
conic fidelity forces eventual literal numerators on the exact marked
edit lattice, and adjacent tail comparisons detect sparse mutations.
A single full-shell rational conic gauge deletes an even thinner
matched band (no local polynomial seams). The actual joint
analytic–adelic carrier also cancels against ALL macroscopic quadratic
comparison phases, using one additional chronological difference.
Combine the global conic gate with RNU's mixed Gamma sieve; the
selected remaining sign is OPEN.

## CNC-01. Exact positive inverse-square source measure [PROVED LOCAL]

The four signed terms are not four independent positive processes.
Pair the positive pole with the three negative poles, with
multiplicities (2,1,1). For x>7/8,

    r(x) = (1/8) Σ_(a,w) w ∫_a^(7/8) (x-u)^−2 du,
    (a,w)=(1/2,2),(3/8,1),(1/4,1).                 (CNC-1)

This is exact by integration, including the original negative signs.
The positive measure on u has mass 15/64. Normalize it to ν_0.
Let J have mass (15/16)16^−j, j≥0 (the actual analytic tail weights,
not a sampling assumption about digits). Form the deterministic
push-forward measure ν of Y=u−J using ν_0 times that geometric law.
Total raw mass (15/64)(16/15)=1/4. Thus

    S(x) = (1/4) ∫(x-y)^−2 dν(y) = m_2(x)/4.      (CNC-2)

m_k(x)=∫(x-y)^−k dν(y). ν is a probability on y≤7/8 with finite
moments of all orders; it packages the EXACT signed source and
analytic tail. It does not replace the chronological arithmetic
by independent draws. The original lane/j marks can always be
retained in its marked measure. All derivatives are legitimate
on compact x>7/8; m_k'=-k m_(k+1).

For moment order k the exact rational formula is

    E u^k = [Σ_(a,w) w ((7/8)^(k+1)-a^(k+1))/(k+1)] / (15/8),
    E J^k = (15/16) (z d/dz)^k(1/(1-z)) at z=1/16,
    E Y^k = Σ_(i=0)^k binom(k,i) E u^i (-1)^(k-i) E J^(k-i).

In particular

    E Y = μ = 9/16,
    E Y² = 79/192,  E Y³ = 525/2048,  E Y⁴ = 4591/20480.
    Var(Y) = σ² = 73/768;
    E(Y-μ)³ = −21/256;  E(Y-μ)⁴ = 42001/327680.   (CNC-3)

These are source coefficients, not fitted data.
They can alternatively be recovered by expansion of the four signed
rational functions and geometric summation (independent algebraic
check in the probe). The nonzero variance is the obstacle to selecting
one literal pole as the whole source.

Define L(x)=(4S(x))^−1/2>0, X=x−μ, for x≥1. Then

    L'=m_3/m_2^(3/2)>1,
    L''=3(m_3²−m_2 m_4)/m_2^(5/2)<0.              (CNC-4)

Strict Jensen for the nonconstant positive (x−Y)^−2 proves the
first strict inequality; strict Cauchy-Schwarz proves the second.
Jensen on y↦(x-y)^−2 gives L<X (X>0). In particular the exact
inverse-clock debt δ(x)=X−L(x) is positive, decreasing and convex.
Equivalently the original two-jet defect satisfies

    2SS''−3(S')² = (3/4)(m_2 m_4−m_3²)>0,
    m_2 m_4−m_3² =
      (1/2) ∬ [ (x-y)^−1 (x-z)^−2
                    −(x-z)^−1 (x-y)^−2 ]² dν(y)dν(z).

A point measure (single shifted inverse-square pole) has identically
zero defect. This pair identity retains orientation within the square,
and is a positive *source curvature* diagnostic, not a sign of the
selected interference current.

## CNC-02. Authentic asymptotic conic and its nonzero transported defect [PROVED LOCAL]

Put V=Y−μ. For x→∞, Taylor expand (1−V/X)^−2. Since
V≤5/16 and its negative tail has all absolute moments, the
finite Taylor remainder is bounded by a constant times
E|V|^(k+1)/X^(k+1) at each fixed order: derivatives of (1-z)^−2
are uniformly bounded along the segment z from 0 to V/X
for X≥1. The same argument for m_l and derivatives makes
the expansions differentiable a fixed number of times with
the respective differentiated remainder orders. In particular

    m_2 = X^−2 (1+D/X² + 4 E V³/X³ + O(X^−4)),
    D=3σ²=73/256,
    L²=X²-D+21/(64X)+O(X^−2),
    L=X−κ/X+21/(128X²)+O(X^−3),
    κ=D/2=73/512.                                  (CNC-5)

Hence the actual path (X,L) is ASYMPTOTICALLY on the rational conic

    X²−Y_c²=D,    Y_c>0, X>sqrt(D).                (CNC-6)

It is not exactly on that conic: its squared discrepancy has a
nonzero 1/X coefficient, and the uncorrected line X=L misses a
nonzero accumulated harmonic debt. We have

    δ=κ/x+O(x^−2), δ'=−κ/x²+O(x^−3),
    δ''=2κ/x³+O(x^−4).

These statements concern the exact mixture (CNC-2), not just a
generic second jet. The two-jet expression in CNC-01 admits the
same differentiated asymptotic control.

An explicit error for the integer tail: for x≥5, X≥4 and X≥7x/8.
Write v=X²m_2−1≥0 by Jensen. Fourth-order Taylor with positive
fourth moment gives

    |v−D/X²−4 E V³/X³| ≤ 2/X⁴

because 5(64/59)^6 E V⁴<2. Consequently
0≤v≤(D+21/256+1/8)/X²<1/(2X²).
Since 0≤v/2−(1−(1+v)^−1/2)≤3v²/8,

    |δ−κ/X| ≤ (21/128)/X² + (1+3/32)/X³
              ≤ (7/16)/X²,
    |δ−κ/x| ≤ [(7/16)(8/7)² + κ μ (8/7)]/x²
             < 1/x².                              (CNC-7)

This bound is deliberately conservative, useful for a certified
Gamma tail. No cutoff approximation to the actual source is used
in the selected calculation.

### Conic completion versus a traversed circle

The projective completion X²−Y_c²=D Z² is a nonsingular rational
conic (D>0). In homogeneous parameter [u:v] use

    [X:Y_c:Z] = [u²+Dv² : u²−Dv² : 2uv].

For finite w=u/v≠0 the affine point is
((w+D/w)/2,(w−D/w)/2). The inverse parameter is w=X+Y_c
on the affine chart; the exceptional two points are the two
points at infinity. The map is one-to-one on RP¹, including
w=0,∞ (direct evaluation); rational parameter points are dense.
The real projective conic is thus continuously identified with
a circle by the rational-circle parametrization

    [u:v] ↦ [u²−v² : 2uv : u²+v²].

This is an exact algebraic completion (not a Euclidean isometry) and needs no supplied π,
but it is NOT an assertion that the actual positive-integer
observer visits that circle densely. It approaches
one end of the positive hyperbolic branch, X→∞. The negative
branches and the added projective points are a formal completion,
not new observations. A quadratic jet by itself would also fit
nonconic perturbations, e.g. y=x²+εx³ near x=0.
The derived moment law and all transported error orders, not the
word "quadratic," force the asymptotic conic here.

## CNC-03. The genuine Euler–Mascheroni tail [PROVED LOCAL]

The ordinary zero-origin accumulated inverse-clock deficit has
the finite part

    Σ_(n=1)^N δ(n)−κ log(N+1)
      → κ γ + Σ_(n≥1) [δ(n)−κ/n].                 (CNC-8)

The second term is a source-dependent, absolutely convergent
correction. Do not pretend the whole finite part is κ γ.
The ordinary origin is the literal n=1 following U_0=0, in
accord with OM-01. There is also a genuine *moving tail limit*
that isolates γ without discarding this correction.

For integer dilation A≥5 (renamed A here, not phasor A_h) of the
analytic source clock, not a substitution for the selected observer
or an assumption of sampling-independence, define

    f_A(n) = A δ(An)/κ.

CNC-7 gives the exact error bound

    |f_A(n)−1/n| ≤ 1/(κ A n²).

Hence, simultaneously in arbitrary A,N,

    Σ_(n=1)^N f_A(n)−log(N+1)
          = H_N−log(N+1)+E_(A,N),
    |E_(A,N)|≤2/(κ A).                            (CNC-9)

The error is the actual retained debt, not renormalized samples;
as A,N→∞ along ANY joint path, the limit is γ. The proof of
H_N−log(N+1)→γ uses the positive integral differences from OM-01.
The omitted harmonic tail is bounded by 1/(2N). The normalization
κ is supplied by literal BBP variance rather than tuned to γ.
If one alters the log unit cN, the finite part shifts by −log c;
the native unit here is the inherited count starting at 1.

More: for real z≥0 on each bounded interval,

    N^−z Π_(n=1)^N (1+z f_A(n)) → 1/Γ(1+z).     (CNC-10)

Indeed f_A>0 and log(1+z t) is z-Lipschitz on t≥0, so the log
difference from the harmonic product is bounded by 2z/(κ A).
For the harmonic product use
B(1+z,N)=(N−1)!/Π_(n=1)^N(z+n) (integration by parts);
after t=s/N in its beta integral,
N^(z+1)B(1+z,N)→∫_0^∞ s^z e^−s ds=Γ(1+z) by dominated
convergence (for N≥2, (1−s/N)^(N−1)≤e^−s/2).
Thus the normalized harmonic product is its inverse.
The derivative at z=0 is exactly the finite part with log N
rather than log(N+1), and converges to γ by CNC-9.
This is a new BBP-source route into the classical Euler Gamma
product, NOT a proof that the VI-06 chronological attention
weights equal this product. Both Gamma constructions are kept
with their own marks. The two limits are formal convergence,
not an observer waiting infinite elapsed time.

### Oily-Macaroni: one rail derived, one not yet selected

OM-02 obtains inverse φ as the fixed point of the chosen
Fibonacci projective map r↦1/(1+r). We have now recovered
the other rail γ from the native nonzero conic defect.
Do not add a chosen golden return to get a headline identity.
The actual forward conic clock X↦X+1 on its positive branch
has parameter w=X+sqrt(X²−D), with

    w'+D/w' = w+D/w+2,  w,w'>sqrt(D).
    w'=w+2+O(w^−2), so v=1/w ↦ v−2v²+O(v³).

This is parabolic (derivative 1 at v=0). The actual inverse-clock
curve using w=X+L has the same asymptote by CNC-5.
The Fibonacci return has derivative −φ^−2 at its fixed point;
no differentiable local change of coordinate with nonzero derivative
conjugates these returns (different multipliers). Thus a direct
identification of THIS forward tail return with the golden
recurrence is REFUTED. This does not rule out another genuinely
derived two-coordinate return on the coupled Talisman; it names
the missing arrow. OM-04 also permits r_k=1/(k+r_k), k≥1,
which all share the same Gamma tangent and give different
signed defects. Only if a native independent map selects k=1
and the same unit can the paired OM difference be identified.
No fit to inverse φ or claim of physical temperature.

## CNC-04. Exact full-shell conic phase and parameter rigidity [PROVED LOCAL]

At RNU-2's harmonic q=h b^(d_h), |q|∈[B⁴,bB⁴),
x=n=t−J_receiver−d_h. Define the rational conic comparator

    S_c(x;a,d)=1/[4((x-a)²−d)],
    S_C(x)=S_c(x;μ,D).                             (CNC-11)

Use x≈B, all large B (the specified denominator is positive).
CNC-5 and exact inverse-square readout give

    S(x)−S_C(x)=O(B^−5), and fixed derivatives of order k
                  are O_k(B^−5−k).

The actual source phase A_h of RNU-3 consequently satisfies

    ||A_h − e(q S_C(n))||_∞=O(B^−1)+exp.error.     (CNC-12)

This spans the *entire* shell. The conic phase includes the
nonzero D term (dropping it incurs order-one turns at this lift).
It is rational at integer n, not a fit to observed digit phases.
The true S and its tail remain in RNU-3; (CNC-12) pays their
difference, including angle. In particular, no hidden seed or
source numerator has been changed.

**Phase identifiability even modulo a common turn.**
Take any bounded sequences of real parameters a_B,d_B and
the above actual q/B⁴ with either sign. Let

    M_B = |B^−1 Σ_(t∈I_B) e(q[S(n)−S_c(n;a_B,d_B)])|.

Then

    M_B→1  iff  B(a_B−μ)→0 AND d_B→D.             (CNC-13)

Proof: put u=n/B, u∈[1−o(1),2], λ_B=B(a_B−μ),
and β_B=q/B⁴ (1≤|β_B|≤16). Literal expansion gives, uniformly
with fixed differentiated orders in u,

    q[S−S_c]=β_B[−λ_B/(2u³)
        + (3μ²+D−3a_B²−d_B)/(4u⁴)+O(B^−1)].

If |λ_B|→∞ on a subsequence, its second derivative in t is
comparable to |λ_B|/B² with fixed sign (bounded parameters,
uniform errors); RNU-6 gives normalized sum
O(sqrt(|λ_B|)/B+1/sqrt(|λ_B|))→0 since |λ_B|=O(B).
Thus M_B→1 forces λ_B bounded. On each convergent subsequence
of λ_B,d_B,β_B, Riemann sums converge to the modulus of
∫_1^2 e(β[−λ/(2u³)+(D−d)/(4u⁴)]) du.
A continuous unit function has integral of modulus one only
if constant (equality in the triangle inequality or squared
distance to its mean). Differentiation forces λ=0,d=D.
Every subsequential limit must have these values.
Conversely the same uniform expansion proves M_B→1.
This is a quantified transport-identification statement for
the fixed normalized conic family, not a claim that arbitrary
curves are uniquely identifiable by a phase. The actual
RNU-3 low mission harmonic is unchanged.

## CNC-05. Numerator-lattice susceptibility of the squared clock [PROVED LOCAL]

The conic defect can detect literal edits written on the unknown
carry rail. Let a rival r̃_n have the literal denominator lattice
(δr_n=r̃_n−r_n∈(1/Q_n)Z, Q_n=den r_n≤C n⁴ by CFN-02),
zero-origin rational recurrence as before, and its own analytic
endpoint α̃=Σ_(n≥1)b^−n r̃_n (assume absolute convergence and
S̃_n=Σ_(j≥0)b^−j r̃_(n+j) exists). Require S̃_n>0 and comparable
to n^−2 for all sufficiently large n when using L̃_n=(4S̃_n)^−1/2.
The source is not replaced by its edited version in the selected proof.

Put ε_n=S̃_n−S(n) and E_n=L̃_n²−L(n)². The exact identities are

    E_n=−ε_n/(4 S̃_n S(n)),
    δr_n=ε_n−b^−1 ε_(n+1).                       (CNC-14)

The inverse is equally exact via the convergent marked source tail.
All past carry remains: writing ΔU_n=bΔU_(n−1)+δr_n and
ΔG_n=b^n(α̃−α) gives ΔG_n=ΔU_n+ΔT_n,
ΔT_n=ε_n−δr_n=b^−1 ε_(n+1).
Thus at the high q mission lift, ε_n accounts for the analytic
force plus current edit, while bΔU_(n−1) pays the past; no
independent error-model substitution. (If a rival has matching
θ,H marks, the integer and CRT comparator of RNU-1 also
holds exactly.)

Since S̃_n S(n)≈n^−4, the magnitude of E_n is comparable to
n⁴|ε_n|. If δr_n≠0, then |δr_n|≥1/Q_n≥c/n⁴, hence

    max(|E_n|,|E_(n+1)|) ≥ c' >0                 (CNC-15)

uniformly beyond the stated comparison threshold. This is the
two-clock cancellation-resistant detector: future edits cannot
hide the numerator at BOTH adjacent conic observations.
It uses the unwrapped squared clock, not an aliased phase
modulo 1. The uniformity constants depend on the lattice and the
rival source-comparability bounds.

**Rigidity corollary.** If the rival obeys

    L̃_n² = (n−μ)²−D+o(1)   (uniform chronological tail),

then E_n→0 by CNC-5, hence δr_n=0 for ALL sufficiently large n.
This is eventual literal equality, not just relative
force equality, and does not follow from a density-one
comparison. A finite prefix must still be authenticated
separately; the two analytic endpoints can differ by that
rational prefix. The CFN-06 infinite nonnormal shadow makes
infinitely many nonzero lattice edits; if its S̃ eventually
has the same size/positivity, it fails the uniform conic
asymptote on an infinite subsequence. If it has different
size/positivity, it already fails the conic condition. No
claim of eliminating every source with the same conic
statistics: sparse defects can have vanishing prevalence.
In particular exact source authentication does not establish
normality of that source.

## CNC-06. Direct cancellation against arbitrary global quadratic locks [PROVED LOCAL]

The analytic conic is NOT a quadratic polynomial of chronological
t; its transported third derivative is of size 1/B. This difference
can be used, instead of discarding it as a local approximation
error. Use RNU-04 actual born deep primary bank P^*, fixed set
of s≥1 odd primes, λ=log(2+B), P_h=e(qb P^*_(n−1)),
Z_h=A_h P_h as before. On each genuine deep arrival epoch
and any subinterval I, the sequence (up to exponentially small
angle) equals e(q S(n)) times the actual product of
p-power periodic phases, each conductor ≤CB. For every real
quadratic polynomial p_2(t) (coefficients may depend on B,
epoch, h, and all arithmetic marks), we prove

    |Σ_(t∈I) Z_h(t)e(p_2(t))|
      ≤ C_P B^(1−η_s/2)                           (CNC-16)

where η_s=1/(4s·2^(s+1)). This is a uniform, selected frequency
estimate on the ACTUAL source bank, not a product of independently
averaged arithmetic and analytic factors.

Proof: apply the RNU-9 zero-extended Cauchy difference bound
first with UNIT stride and K_0=floor(B^(1/16)).
First lag a∈[1,K_0) leaves overlapping contiguous support within
the epoch. The quadratic twist becomes a linear twist (and a
constant), so RNU-04a applies once we extend its lag range.
In its leaf calculation use a≤B^(1/16), instead of polylog M.
Exactly the same s different prime-power stride arguments give
phase curvature between c a B^−5/4 and C a B^−9/8,
still small. The completed Fourier bound in RNU-04a is
O(sqrt(a) B^(9/16)+B^(3/4)/sqrt(a))=O(B^(3/4))
for this enlarged range. All constants independent of the
quadratic twist (linear after first difference). Thus RNU-8
continues to hold, with the same η_s. The new initial step
gives (normalized by B²) O(B^−1/16+B^−η_s).
Since η_s≤1/16, take the square root to obtain CNC-16.
There is no need to freeze the literal numerator.
For s=0 use the same initial step, and direct curvature
bound O(sqrt(aB)+sqrt(B/a)) for its first differences,
giving B^(1−1/32).

Sum over O_P(λ) deep arrival epochs on any chronological
interval inside the shell (no periodization of arithmetic);
seams cost finitely many endpoints. In particular

    sup_(p_2) |E_B Z_h e(p_2)| ≪_P λ B^−η_s/2.    (CNC-17)

For s=0 the bound above needs no prime epochs.
By CNC-12 one can equally replace A_h by the genuine rational
conic phase, at operator error O(B^−1)+exp.error.

**Quadratic dictionary test.** For ANY global quadratic template
p_2 and chirped Fourier span e(−p_2) times |k|≤K, projection
of Z_h onto that span has squared norm at most
C_P (2K+1) λ² B^−η_s. Thus for K=floor(B^(η_s/2)) it vanishes.
Also a receiver Y made of any sum of (possibly adaptively chosen)
quadratic template characters, with coefficient ℓ¹ norm
≤B^(η_s/4), has |E Z_h Y|=o(1) uniformly. The bound includes
any L²-vanishing residual by Cauchy. It forbids an entire
family of macroscopic quadratic locks without assuming their
parameters independent of the source. No claim of uniform
orthogonality on short B^(1/4) ridge windows, nor of a growing
prime count. A dictionary with arbitrary ill-conditioned
unbounded coefficients is NOT covered.
In particular an observer using a single globally continued
quadratic phase cannot track the true joint source. A varying
conic chirp can, so this is a genuine but restricted selected
receiver exclusion; no assertion that the actual remaining
receiver has the excluded form.

## CNC-07. Global conic matched ridge and same-current Gamma sieve [PROVED LOCAL / GATE]

Use RNU-05's actual split F_h=P_h C_h up to exp.error,
C_hi=(I−V_K) C_h, K=floor(B/λ^(5/6)); its low primary
deletion is already paid with the fast joint Z_h. The selected
CAP/RP receiver c_h has ||c_h||∞≤1+E, var(c_h)=O(B/λ);
harmonic count H_harm=ceil(λ^.01), M=floor(λ^(2/3)).
Keep exactly the same low-complement projection BEFORE any
conic gauge. The parent estimate is

    R_p(B)=Re Σ_h E_B c_h A_h P_h C_hi+o(1).

Now write D_h^C=e(q S_C(n)) on the ENTIRE shell.
Set K_C=floor(B/λ^(11/12)), and use the original B-grid
cyclic Fourier projection onto |k|≤2K_C (eventually <B/2).
The single full-shell matched projector is

    R_h^C = M_(overline D_h^C) Π_(|k|≤2K_C) M_(D_h^C).
                                                           (CNC-18)

Orthogonal, rank ≤4K_C+1=O(B/λ^(11/12)).
In contrast to RNU-13, there are no B^(1/4) polynomial
block interfaces; the native conic approximates all these
jets simultaneously. The exact A gauge would give a formal
tautological projection; CNC-11 is an explicit two-parameter
rational approximation with a calibrated nonzero curvature
defect. For any F vector on the grid,

    |E c_h A_h (I−R_h^C)F|
       ≤ C [λ^−1/24+B^−1+exp.error] ||F||₂.       (CNC-19)

Indeed replace A_h by D_h^C with CNC-12; replace receiver
with V_(K_C)c_h. CAP-11 gives squared L² error
≤C var(c_h)/K_C=O(λ^−1/12) (cyclic seam paid by path
variation); the resulting bilinear mean is exactly zero by
opposite Fourier support. Sum over H_harm (λ^.01 times
λ^−1/24→0), with ||P_h C_hi||₂≤1. This is a new
thinner global matched deletion; it need not be a subspace
of the old local projector. Do not commute the two filters.

Define the same surviving response

    Xi_h^C=overline P_h R_h^C[P_h C_hi],
    Y_h^C=c_h Xi_h^C,  Z_h=A_h P_h.

Then R_p=Re Σ_h E_B Z_h Y_h^C+o(1), and ||Xi_h^C||₂≤1.
Use the RNU-07 Gram on macro-windows length ≥B^(1−η_s/2),
actual shared Gamma ages, original valid row masks at both
short spans, and age centering D=I−|sqrt w><sqrt w|.
With U_h e_j=sqrt(w_j)g_h conjugate(S_grid^j Z_h),
V_h e_j=sqrt(w_j)g_h S_grid^j Y_h^C, put U_c=U_hD,V_c=V_hD.
As in RNU-07, factored response costs O(sqrt(1/M+epsilon_B)),
and the bad mass costs sqrt(ρ)||Y_h^C||₂, not O(ρ)
(no unjustified sup bound after projection).
For each macro-window, any adaptive orthogonal row or age
projection Q_l,h of rank ≤floor(M/λ^1/6) drops out by
the same U_c norm O(M^−1/2) and weighted V_c Hilbert-Schmidt
bound (all on original normalized masses). Hence

    R_p(B)= Re Σ_h Σ_l |I_l|/B
                       Tr_(I_l)(U_c* (I−Q_l,h)V_c)+o(1),
    B^−1 log K_live ≤ the same real sum +o(1).    (CNC-20)

For age projection put I−Q at the right.
The V_c here retains the *global conic* high-primary ridge
of the authentic cofactor. CNC-17 further excludes
macroscopically quadratic low-complexity receiver locks
if the actual receiver is approximable as specified there.
Neither projection nor dictionary exclusion proves that
approximation. The signed CNC-20 bound limsup≤0, sufficient
for PV-C and base-16 normality, remains OPEN.

## CNC-08. Crucible and next discriminator

* A single inverse-square pole reproduces the leading
  1/(4x²) but variance and tail debt vanish identically. It
  fails the authentic moment and phase-conic tests.
* Dropping the offset D changes the macroscopic B⁴-scale
  phase by a nonconstant order-one profile. Wrong shift
  produces rapidly rotating difference; CNC-13 gives a
  uniform discriminator within bounded parameter families.
* CFN-06 sparse edits: the robust local paired conic
  detector is exact (CNC-14–15), but density-one tests
  cannot exclude sparse edits. The rival's analytic
  endpoint and all inherited carry must be recomputed.
* The conjugate global conic comparator is an exact
  matched-ridge vector. And the abstract receiver
  Y=conjugate Z_h passes the mixed Gram while E Z_hY=1.
  These typed operator controls are not claimed jointly
  admissible actual cofactor configurations. They block
  a rank/dispersion-only inference. In particular they
  distinguish true source uniqueness from selected
  normality or from physical energy dissipation.
* At the source-selected conic tail the direct forward
  return is parabolic, so the inverse-golden term still
  needs its own authentic source-coupled projective return.
  Do not use a golden fixed point as an added parameter.

Next: quantitative selected response to the TWO adjacent unwrapped
conic discrepancies. CNC-15 is a pointwise susceptibility. Need a
bound on cumulative signed transport into the actual global-ridge
receiver, even under sparse marked defects and fully coupled prime
history. Alternatively prove that the actual cofactor cannot
sustain the source-matched nonlinear phase after all the paid
rank and low-primary deletions. This is the remaining arithmetic
obstruction, not an issue of geometric fitting.

PROVED LOCAL: CNC-01–07 under stated hypotheses, with CNC-06/07
selected subspace deletions and explicit limits. OPEN: selected sign
CNC-20 / RNU-16 / APT-15 / CFN-12 / RP-14 / CAP-13 / PV-C /
G0 / TARGET PS. No RH, Collatz, physical curvature or heat,
universal inference, or π normality claim.

The finite probe uses rational moments from direct marked
integration and geometric sums, exact rational tails and integer
square-root brackets, arithmetic conic phase checks, finite
Gamma-product/finite-part diagnostics, authenticated shadow edit
comparisons and full-shell Fourier receipts. Approximate complex
calculations are calibration only; fixed small horizons do not
separate the asymptotic differencing strides, harmonic schedules
or Gram windows. No external digit oracle.
