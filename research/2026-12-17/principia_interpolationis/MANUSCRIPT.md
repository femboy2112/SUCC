# PRINCIPIA INTERPOLATIONIS — Native reflected causal geometry
## Voronoi ground state, inverse-chart stress and the reflected selected tent

2026-12-17. Research-only additive child of TD #945 at
`c27505d92a6fa10c3d7763188f39f1bc4d4f813a`.
RS #943, AS, TR and the existing main
proof spine remain upstream dependencies. No core or archive changes.

**Steelman.** The reflection at zeta(2) should retain its full
position-dependent inverse geometry, rather than carry only the trace
1/6. A continuum sewn between the observed points prices their
spatial mass imbalance; native radix chronology should then transport
that price through the reciprocal inverse charts.

**Verdict.** Prove a unique Voronoi-weight Green ground state on any
fixed circle geometry, its exact weighted graph-inverse excess action,
an explicit inverse-branch rank-current law, and a stable reconstruction
of the selected Green state from the branch contrast with an O(1/B)
authentic chronological defect. Recover the original fixed signed tent
as a second finite difference of the reflected Green kernel, with
uniform spectral equivalence to the branch energy. This closes the
algebraic and stable metric transport, NOT the independent arithmetic
upper bound. A new dense, tie-free, reflection-symmetric periodic
countermodel defeats an inference from mesh exhaustion and reciprocity.
No normality, RH, Collatz or physical headline promotion.

## IP-01 — Full reflected spatial inverse (CLASSICAL / PROVED LOCAL)

Work on the unit circle, Lebesgue probability dx, and mean-zero H^1.
H = -1/2 d²/dx². Its Green feature has signed nonzero Fourier weights
1/(sqrt(2) pi |h|). The zeta reflection evaluated at 2 yields

    zeta(2)/pi² = -2 zeta(-1) = 1/6.

The position-sensitive Hurwitz value and Fourier expansion give

    G(x) = B_2({x}) = {x}² - {x} + 1/6
         = -2 zeta(-1,{x})   (use a=1 at integral x)
         = Σ_(h≠0) e(hx)/(2pi²h²).

Sources: NIST DLMF [25.4.1](https://dlmf.nist.gov/25.4.E1),
[25.11.14](https://dlmf.nist.gov/25.11.E14),
[24.8](https://dlmf.nist.gov/24.8). The Fourier identity also follows
by integrating B_2 twice; its derivative jumps by -2 at the seam.
Thus H G=delta_0-1 and the constant mode is removed. Reflection
x→-x preserves G and reverses its differentiated signed current.
The spectral s→1-s identity is not itself point-map dynamics,
self-adjointness of a prime operator, or a proof of RH.

For a finite circle probability μ=Σ_i p_i delta_(x_i) with distinct
ordered support x_i, merge all repeated clock atoms and retain their
masses. Let D_μ be the unique mean-zero periodic primitive

    D'_μ=μ-dx,   D_μ(x)= μ([0,x])-x-(1/2-Σ_i p_i x_i)

with x in [0,1); take right-continuous representatives. All equalities
of L² functions ignore isolated endpoints; derivative is distributional.
Then, by Fourier coefficients or H G=delta-1,

    J(μ)=||barΨ(μ)||²=∫∫G(x-y)dμ(x)dμ(y)=2||D_μ||².

For differences of probabilities define D by linearity. This also
recovers the signed rank/Green identities upstream IT-01 and TR-RANK;
the new decomposition is the spatial gap dual, not a priority claim.

## IP-02 — Unique fixed-geometry ground state (PROVED LOCAL)

Write cyclic gaps ℓ_i=x_(i+1)-x_i mod 1, positive, sum 1 (one
support point has a single length-1 loop). Let a_i be the mean of
D_μ in gap i. On that gap, D_μ is affine with slope -1, so

    a_(i+1)-a_i = p_(i+1) - (ℓ_i+ℓ_(i+1))/2,
    Σ_i ℓ_i a_i=0,
    ∫_gap D_μ² = ℓ_i a_i² + ℓ_i³/12.

Define p_i*= (ℓ_(i-1)+ℓ_i)/2, the Voronoi probability; write
δp_i=p_i-p_i*. In a weighted Euclidean vertex space define the
matrix L_ℓ by u^T L_ℓ u=Σ_i (u_(i+1)-u_i)²/(2ℓ_i).
It is the exact Dirichlet-to-Neumann Schur complement: holding
vertex values fixed, minimizing 1/2∫|u'|² over continuous
piecewise H^1 interpolants yields the linear function in each
gap, with exactly this energy (Cauchy–Schwarz, equality iff
constant slope). For one vertex L=0; there is no imbalance.
For two vertices retain BOTH parallel edges.

For μ*=Σ p_i* delta_(x_i), the gap means all vanish; its primitive
is the zero-mean local ramp D_* on each gap. The primitive of
μ-μ* is the piecewise constant a_i, orthogonal to D_*.
Solve u_(i+1)-u_i=-2ℓ_i a_i; periodic sewing follows from
Σ ℓ_i a_i=0. At vertex i, (L_ℓ u)_i=a_i-a_(i-1)=δp_i.
Consequently the exact Green Pythagoras identity is

    J(μ) = J(μ*) + ||barΨ(μ)-barΨ(μ*)||²
         = Σ_i ℓ_i³/6 + 2Σ_i ℓ_i a_i²
         = Σ_i ℓ_i³/6 + δp^T L_ℓ^+ δp.                (IP-GAP)

The plus is the Moore–Penrose inverse in ordinary vertex
coordinates; p_i are masses, not densities. No complex-conjugate
ambiguity (all spatial variables real). Ground state is unique
because L has only the constant kernel on a connected cycle.
In particular for M distinct points J≥1/(6M²) by Jensen and
equality iff equal gaps and equal weights. For a grid of M points
this is the exact Green atom floor. The mesh term goes to zero
iff max ℓ_i→0, since max ℓ³≤Σℓ³≤(max ℓ)². The bulk term is a
separate obligation. No upper bound follows from many distinct
points or small mesh; IP-06 is a hostile countermodel.

These two terms describe a fixed point-geometry optimal mass
problem, not a claim that the empirical p_i of the selected
clock may be freely replaced by p_i*. Changing those weights
would change the observation, precisely the missing selection law.
The local 1/12 and 1/6 here are exact integrated ramp moments,
not inferred physical constants.

## IP-03 — The reciprocal chart operator and exact branch imbalance

(PROVED LOCAL.) For integer b≥2 set T(x)={b x}. U f=f∘T is an
isometry in Haar L²; U* f(y)=b⁻¹ Σ_(j=0)^(b-1) f((j+y)/b).
It is not generally unitary on the circle. P=UU* is the
orthogonal projection onto harmonics divisible by b.
Distributional differentiation, or Fourier coefficients, gives

    D_(T_*μ)=b U* D_μ.
    R_μ=(I-P)D_μ, β(μ)=2||R_μ||².
    J(μ)=β(μ)+b⁻² J(T_* μ).                           (IP-CHART)

In chart coordinates y∈[0,1), let
    r_j(y) = D_μ((j+y)/b) - b⁻¹Σ_k D_μ((k+y)/b).
Then Σ_j r_j=0 and

    β(μ) = (2/b) Σ_j ∫_0^1 r_j(y)² dy.

All charts share slope -1/b between atomic images, so r_j
is piecewise constant, i.e. an exact finite rank-current vector.
Retain chronological marks j_n=floor(b v_n), y_n={b v_n}.
For a generic atomic cloud mark its atoms analogously. Set
m_j=Σ_(atoms in chart j) p_i, M_<j=Σ_(k<j)m_k,
F_j(y)=Σ_(chart j, image≤y) p_i, F=Σ_j F_j. Then

    r_j(y)=α_j+F_j(y)-F(y)/b,
    α_j=M_<j-b⁻¹Σ_k M_<k - [j-(b-1)/2]/b.             (IP-CURRENT)

Derivation: at (j+y)/b the CDF is exactly M_<j+F_j(y);
subtract its mean across charts, including -x. At an image
y∈(0,1) the current jumps by
Σ_(atoms at image y) p_i (e_(j_i)-1_vector/b).
Images at y=0 are included in F_j(0) and hence the initial
state; do not discard seam jumps. Ties are summed. Formula holds
even if the next chronological source perturbation changes
spatial ordering. All quantities are native weights and rank
marks, not a stochastic law on the source. This gives a concrete
selected branch balance test: the joint child-mark ranks must
cancel the prefix offsets in L². Equal marginal m_j or balanced
chronology alone does not force this.

## IP-04 — Stable reconstruction on the literal CUCC chronology

(PROVED LOCAL.) Use upstream LC/TR-01/AS-08/TD-04: b=16,
γ_1=2/15, γ_n=r_P(n) for n≥2, V_n=bV_(n-1)+γ_n, V_0=0,
H_n=lcm_(t≤n) lcm(3,2t-1), C_n=floor(H_n V_n)/H_n,
v_n={C_n}, q_n=C_n-b C_(n-1)=O(n^-2).
This is the genuine selected source; q_n includes rounding,
not an independent random phase. On shell [B,2B), let
μ_B=B^-1 Σ delta_(v_n) and δ_B=||barΨ(T_*μ_B)-barΨ(μ_B)||.
The exact orientation law v_(n+1)={b v_n+q_(n+1)} gives

    δ_B ≤ sqrt(2 max_(B<t≤2B)|q_t|) + 1/(sqrt(2)B)
         = O(B^-1).                                    (IP-SEAM)

Indeed pair child with actual next clock, pay the feature
distance sqrt(2d(1-d)), then delete one endpoint and insert
one endpoint. This pays wrap crossings without treating
hard digit cells as Lipschitz. Source action AS-08 supplies
the q bound directly; alternatively q_n=γ_n+b a_(n-1)-a_n,
0≤a_n<1/H_n, γ_n=O(n^-2).

Stronger amplitude-level transport: for D=D_μ,
R=R_μ, Z=D_(T_*μ)-D_μ, the exact identity
D=R+b⁻¹ U D+b⁻¹ U Z yields the convergent inverse sewing law

    D = Σ_(j≥0) b^(-j) U^j R
        + Σ_(j≥0) b^(-j-1) U^(j+1) Z.                 (IP-INV)

Proof: ||b^-1 U||=1/b<1, Neumann inverse. Distinct U^j R
are orthogonal because U*R=0, hence

    | sqrt(J(μ)) - sqrt(β(μ)/(1-b^-2)) |
       ≤ ||sqrt(2) Z||/(b-1).

On actual shells the right side is δ_B/(b-1); in particular

    | sqrt(J(μ_B)) - sqrt(256 β(μ_B)/255) |
       ≤ δ_B/15 = O(B^-1).                             (IP-STABLE)

Not merely an asymptotic expansion of energy or assumption of
stationarity; this reconstructs the full feature in the
primitive-derivative Hilbert coordinates with paid source drift.
For cyclic endpoint winding words of TD-04, Z=0 exactly;
for the literal open chronology the estimate pays the seam.
Neither δ_B→0 nor T invariance implies R→0.

By TR-04 every-shell J(μ_B)→0 iff base-16 π normality. Thus
the selected upper bound is equivalent to β(μ_B)→0 (or to
vanishing all the explicit chart rank currents in IP-CURRENT).
This is a reduced target plus stable algebraic transport,
not its independent proof. The literal q bound controls only Z.

## IP-05 — Recover the original fixed signed tent (PROVED LOCAL)

Write a=1/b, d=||x||_circle. On both sides of the seam, the
piecewise polynomial G gives the exact central difference

    G(x)-[G(x+a)+G(x-a)]/2 = (a-d)_+ - a².
    K_b(x)=b(1-b d)_+-1 = b² times that difference.

The full primitive reflected kernel is
G_pr(x)=G(x)-b^-2 G(bx), since averaging G(x+j/b) deletes
all except b-divisible harmonics. In particular G_pr is
piecewise affine (the quadratic terms cancel), and
β(μ)=∫∫G_pr(x-y)dμ(x)dμ(y). Both β and the tent pair
energy K(μ)=∫∫K_b(x-y)dμ(x)dμ(y) are nonnegative globally.
Pointwise signed tent values are not nonnegative.

The Fourier weights of K are those of G multiplied by
b²(1-cos(2pi h/b)), vanishing exactly at b|h. For all
probability clouds,

    2 b² sin²(pi/b) β ≤ K ≤ 2 b² β.                    (IP-TENT)

In particular 8 β≤K≤2b²β, using sin(pi/b)≥2/b for b≥2.
This is the original PS fixed-width signed tent with ALL
pair marks, including diagonal. The PS-04 far mask is a
separate chronological restriction: only if the omitted
pair mass is o(B²) does deleting it change normalized K
by o(1), by |K_b|≤b-1. Do not identify arbitrary signed masks
with a PSD kernel or assume positivity survives far deletion.

This recovers the original selected pair observable directly
from the reflected continuum Green geometry and branch-current
stress, with uniform constants. It removes the transport
ambiguity between these three observables. It does not pay
the original fixed-width sign bound or identify a Weil form.
SP1's shrinking-tip exact collision bound and SP2's moving-center
analysis cannot bound this fixed-width primitive field without
further information. This agrees with TR-RANK and TD-GREEN
without treating their shared source assumptions as new evidence.

## IP-06 — New hostile dense and reflection-symmetric cycle

(PROVED LOCAL counterexample family.) At any radix b≥2 and
order k, select a cyclic de Bruijn word D_k of length b^k
(standard Euler cycle in the b-ary (k-1)-word graph).
Linearize it by appending its first k-1 digits; call the
result d_k, length n_k=b^k+k-1. Let L_k=n_k+k, and form

    h_k=0^(L_k) d_k,   w_k=h_k complement(h_k),

where complement sends digit j to b-1-j. Take equally weighted
phase points of the cyclic rotations, encoded by denominator
b^|w_k|-1. Then:
- T permutes the rotations and x→1-x sends each to the rotation
  shifted by |h_k|, because complementation is that shift.
- The word is primitive: one cyclic zero run has length at least
  L_k, whereas every other zero run is confined to one data
  block of length n_k<L_k (the other long run is all b-1).
  A nontrivial repetition would repeat the unique longest run.
  All rotation phases distinct; no all-zero/all-max degeneracy.
- Every k-digit cell is met; largest gap ≤2b^-k. Thus the
  interpolation floor tends to zero and exact ties are absent.
- For each fixed r, the de Bruijn parts have asymptotically
  uniform r-digit statistics, apart from O(k+r) edge/padding
  positions. The two long constant blocks contribute almost
  only zero or maximal prefixes, which in the circle phase
  limit both converge to the same point 0. Their asymptotic
  combined fraction is 1/2.

Therefore the weak limit of these clouds is
μ_∞=(dx+delta_0)/2. One can see weak convergence directly
by discarding finitely many edge positions per fixed aperture
and uniform continuity of test functions. G is continuous,
so J(μ_k)→J(μ_∞)=1/24; the entire nonzero limit is bulk.
By exact stationarity β=(1-b^-2)J, hence nonzero branch
stress remains. Complement symmetry holds at every finite k,
not just the limit. This is an exact no-go for density +
absence of ties + stationary reciprocal sewing + phase
reflection implying Green decay. It satisfies neither the
literal zero-origin BBP winding passport nor the literal force;
it is not an alternative solution of the literal recurrence.

Independent earlier controls: SP3's wrong-seed trajectory with
exact four-pole force, TR-06 and AS-07 fixed infinite envelope
mutants with authentic finite prefixes and common null, TD-02
single digit cycle. The new family separates tiny interpolation
floor and maximal geometric resolution from persistent bulk
stress, even with exact symmetry, rather than merely locking
all points or preserving an arbitrary finite prefix.

## IP-07 — Selected current research frontier and verdict

We have switched from aperture-response accumulation to the
spatial graph inverse and inverse-chart rank flow; the new
object is meaningful without TD's action calibration. The
full geometry and stable transport recover the old signed
tent with no fitted scale. Rival predictions before testing:
(A) dense stationary reflected point geometry forces the
Green field to zero; (B) the Voronoi floor vanishes while
native branch imbalance can remain. IP-06 disproves A under
its stated hypotheses and supports B. The finite checks are
not the proof of the asymptotic example.

The surviving literal target is

    β(μ_B)=(2/16) Σ_(j=0)^15 ∫
      |α_j+F_j(y)-F(y)/16|² dy → 0.                   (TARGET IP)

This is selected, source-sensitive, rank-chart compensation:
the prefix offsets must be paid by CHILD MARKED ranks
at fixed width. It is not enough to price instantaneous
denominator arithmetic, tiny source edits, no ties, or
point-to-continuum interpolation alone. Authentic zero seed
and full literal numerators must enter a new estimate.
One possible next attack is to derive joint chart counts
from chronological prime-birth cuts using LC/TR and SP2
moving centers, retaining signed carries/endpoint; requiring
only the upper bound at a randomly varied conductor label
would fail TR-06. A fixed-source uniform-in-threshold estimate
of the rank currents, or their genuinely weaker integrated
square bound, would close IP-STABLE; a proof of nonpositive
limsup for the actual original signed tent with paid mask
would also suffice. Those are open, not additional established
bounds. No RH/normality result is obtained from reflection alone.

| ID | Status | Boundary |
|---|---|---|
| IP-01 | CLASSICAL / PROVED LOCAL | Reflected Bernoulli Green and centered primitive. |
| IP-02 | PROVED LOCAL | Unique Voronoi mass ground state and exact cycle-inverse stress, merged ties and full sewing. |
| IP-03 | PROVED LOCAL | Exact marked inverse-chart rank current and primitive Green split. |
| IP-04 | PROVED LOCAL / OPEN upper bound | Full stable inverse sewing on literal cofactor, paid O(B^-1) drift; selected branch decay not established. |
| IP-05 | PROVED LOCAL | Reflected kernel central difference equals fixed signed tent; full unmasked spectral equivalence. |
| IP-06 | REFUTED shortcut / PROVED LOCAL family | Dense distinct reflection-symmetric stationary clouds need not have vanishing bulk. |
| IP-07 | OPEN | Independent selected rank-current upper bound, all headline gates unchanged. |

Provenance: [TD](../principia_tenacitatis/MANUSCRIPT.md),
[AS](../principia_actionis_stressus/MANUSCRIPT.md),
[TR](../principia_rigiditatis_transversae/MANUSCRIPT.md),
[RS](../principia_rigiditatis_reciprocae/MANUSCRIPT.md),
[SP](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md).
All formulas classical or derived with explicit hypotheses.
Exact test routes: pair Bernoulli vs integrated spatial gap;
piecewise linear graph energy vs signed vertex work;
direct branch chart integration vs pair primitive kernel;
direct tent vs finite difference and independent Fourier inequality.
See validation. Shared source provenance not independent
asymptotic evidence.
