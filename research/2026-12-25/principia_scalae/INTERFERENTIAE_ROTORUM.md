# PRINCIPIA INTERFERENTIAE ROTORUM — conditional interference, causal attention and the historical horizon

2026-12-25; research-only supplement on exact DISSIPATIONIS parent
`385d3469053943dd4c6d721908901af5b5074fa8`, draft PR #1061.
**Base-16 normality of π remains OPEN.** No canonical promotion.

## 0. Steelman and native source passport

The author's insight is that a new causal observation differentiates
the *receiver's historical relationship* to its retained alternatives.
Test this with native overlapping return cribs and actual phase values,
rather than interpreting the entries of an arbitrary learned attention
matrix as physical amplitudes. Exact history, unresolved alternatives,
reference rotations, and selected chronological phase remain distinct.

Use all four signed BBP poles, α=π/16, U_0=0,
U_{n+1}=16U_n+r(n+1), T_n=16^nα-U_n; see TA/TG/DC in this
packet. Let x_n={16^nα}, A_n=floor(16^nα), F_n=floor(U_n),
ε_n=A_n-F_n, q_n=F_{n+1}-16F_n, a_n=A_{n+1}-16A_n,
z_n=q_n mod16. By DC-01, q_n∈[0,16] and
z_n=[a_n-ε_{n+1}]_16, with q directly recovered by the
17-primary critical-depth floor recurrence. There is no digit oracle.
All finite partitions use this same marked chronology. For j≥2
the full 255 crib H_j(n) is the tuple of j-1 overlapping
two-symbol raw return residues, computed from f_n(255)=F_n mod255.
For j=0,1 the crib is empty. It refines with j, has ≤17^j classes, and DC-03 gives
same H_j ⇒ ||x_n-x_m||<4·16^(-j). The complete source
and floor carry are not replaced by the crib equivalence class.

Pinned prior research read on this ancestor:
- [COGITATIONIS CO-01/02](../../2026-12-23/principia_cogitationis/COGITATIO.md):
  keep the entire conditioned fiber and unknown submeasure;
  scalar uncertainty is not a source witness.
- [FORMARUM MOBILIUM FM-01](../../2026-12-23/principia_formarum_mobilium/MOBILIUM.md):
  covariant differences, invariant rail and retained energy.
- [COHAERENTIAE CH-01/03](../../2026-12-10/principia_cohaerentiae/THEORY.md):
  equal calibrated incoming amplitudes, coherence loss from hidden
  records, reversible outgoing rails. Row weights below are classical
  averaging weights, not that physical receiver.
- [OBJECTIVITATIS OB-14](../../2026-12-15/principia_objectivitatis/EHHS.md):
  exact Green kernel and coherent pair work; metric proxy is not
  physical EHHS. We give an analogous exact conditional-energy
  ledger on the same Hilbert feature, not a new Einstein equation.
- [COMMUNIONIS CM-05--07](../../2026-12-09/principia_communionis/ECHO.md)
  and [BAND](../../2026-12-09/principia_communionis/BAND.md):
  actual terminal CRT pairing, β=15α, projected predictable part
  vs selected complementary residual.
- [INTERFERENTIAE SP-1/2](../../2026-12-09/principia_interferentiae/SPECTRUM.md):
  primary Fourier fourth moment and adaptive low-mode obstruction.
  IR-05/06 apply this inherited local paper estimate to a new
  history-dependent attention operator; not an independent reproof
  of the inherited arithmetic estimate.
- [TALISMANIS air-gap](../../2026-12-09/principia_talismanis_airgap/TRANSDUCER.md):
  references hold the other port and readout fixed. No independently
  resampled BBP history or origin.

Rivals: (i) normalizing matching scores implies truth or normality;
(ii) rank alone forces actual cancellation; (iii) a highly coherent
attentive readout implies source bias; (iv) differentiating or
shuffling the receiver destroys the historical invariant. Below
we prove an exact conditional cancellation ledger, witnessed
causal differentiation, and an authentic selected/reference
separation that refutes (ii)/(iii) on already observed history.
The new absolute future-facing arithmetic estimate remains OPEN.

## IR-01. Exact nested crib attention and historical differential [PROVED LOCAL]

Let I be N distinct chronological starts. For observations H_j
(or clipped-prefix Z_j=(z_n,...,z_{n+j-1})), define

    K_j(n,m)=1{H_j(n)=H_j(m)},  s_j(n)=Σ_m K_j(n,m),
    P_j(n,m)=K_j(n,m)/s_j(n).                           (IR-1)

Every row is nonempty, including self. K_j is the Gram of
one-hot fiber labels, PSD, and K_(j+1)=K_j∘B_j where B_j
is equality of the new report, and ∘ denotes entrywise product.
On L²(I, uniform counting), P_j is the orthogonal projection
onto fiber-constant functions: block-average on each cell.
P_j is a symmetric row-stochastic conditional-expectation
matrix, a particular *hard-masked attention* operation.
It is not a generic learned attention matrix. More refined
reports mean a larger range; for j≤k, P_jP_k=P_kP_j=P_j.
Thus D_j=P_(j+1)-P_j is itself an orthogonal projection,
the new history-dependent innovation space, mutually orthogonal
for disjoint refinement steps. For EVERY vector-valued field V,

    ||P_L V||² = ||P_0 V||² + Σ_{j<L}||D_j V||²,
    ||V||² = ||P_L V||² + ||(I-P_L)V||².                (IR-2)

Here P_0 is the all-starts mean if no report known. For complex
values use Hermitian inner products. This is a conservation
of resolved and unresolved field energy, not a guarantee that
the mean vanishes, nor reconstruction from energy alone.
The raw labeled V, residual (I-P_L)V, and innovations retain
the entire field by telescoping; projecting alone loses carry.

For one row with prior conditional weights p on its parent,
let l(m)=1 if m also passes the new crib, p(l)>0. The updated
mean V'=E_p[l V]/E_p[l] has exact finite differential

    V'-E_p V = Cov_p(V,l)/E_p l.                        (IR-3)

This is the causal-historical derivative: the source field
can be unchanged as its relation to the observed history
changes. Zero denominator means no prior compatible witness,
not zero target. On the full bank self ensures positivity.
For a strict past-only bank need a genuine no-contact flag.

**ML comparison.** Dot products of one-hot symbol queries
and keys give the matching score. Concatenating features
over j symbols gives a Hamming match score; using the full
prefix one-hot feature gives K_j. A hard mask plus normalized
rows gives (IR-1); finite-temperature dot-product softmax
with score βK_j approximates it, row TV ≤
(N-s_j)e^(-β)/s_j, not exactly equal. General soft attention
does not obey nested projector laws. For a fixed row prior
p(m)>0, soft addition of a declared score l(m) amounts to

    p_λ(m)=p(m)e^(λ l(m))/Z(λ),
    d p_λ(m)/dλ=p_λ(m)(l(m)-E_{p_λ}l),
    d E_{p_λ}V/dλ=Cov_{p_λ}(V,l).                      (IR-4)

Direct differentiation proves this for finite banks and
fixed values V (if V moves, add E dV/dλ). Masking and
renormalization are not information recovery; retain the
previous weights, new report, excluded witnesses, and
partition normalizer. This is an exact finite classical
analogue of the query-key/value mechanism, not a claim about
a particular trained network or quantum attention.

For the Green feature ψ of OB-14 with kernel B₂({x-y}),
the same P_j acts coordinatewise. In (IR-2),
||ψ(x_n)||²=1/6 for each start. Consequently
||P_j ψ||² increases from J(μ_I) to at most 1/6 as history
resolves individual phase marks; each D_j term is conditional
variance of child means. The signed EHHS coherent pair work
in the global average is distinct from this REFINEMENT
energy. Zero innovation could be a fully coherent lock.
This is the exact connection to FM-01's invariant rail
and COGITATIO's unresolved conditional field.

## IR-02. Causal prequential attention, conditional Fourier cancellation [PROVED LOCAL]

Full P_j mixes keys on the whole sample, including starts
later than the query. Causal with respect to prefix coordinate
does not imply causal with respect to the actual clock.
Order I increasingly. Before revealing z_{n+j}, only use
earlier starts m<n with the same j-symbol clipped prefix.
Their next symbols z_{m+j} are already available at clock
n+j because m+j+1≤n+j. Define c_j(n)=# such earlier starts,
and the strict past attention L_j(n,m)=K_j(n,m)1_{m<n}/c_j(n)
when c_j>0, zero row otherwise (report missing history).
Here K_j is specifically clipped-prefix equality. This
row map is generally neither symmetric nor idempotent.
It does not inherit (IR-2).

Write C_j=N^-2 Σ K_j for empirical collision probability
of clipped j-prefixes with replacement, C_0=1. Let
b=16, χ_k(a)=exp(2π i k a/b), k=1,...,b-1,
u_{j,k}(n)=χ_k(z_{n+j}), and p_{j}(n) the past attention
probability of the subsequently revealed symbol at n,
zero for an empty row. Exact ordered-pair counting gives

    C_j=1/N+2 N^-2 Σ_n c_j(n),
    C_(j+1)=1/N+2 N^-2 Σ_n c_j(n)p_j(n).               (IR-5)

Given c_j>0, p_j(n)=(1+Σ_{k≠0} u_{j,k}(n)
conj((L_j u_{j,k})(n)))/b by finite character orthogonality.
The complex sum is real, including both signed modes.
Thus the conditional collision excess from DC-8 is precisely

    η_j=b C_(j+1)/C_j-1
       =(b-1)/(N C_j)
        +[2/(N² C_j)] Re Σ_n c_j(n)
                   Σ_{k=1}^{b-1} u_{j,k}(n)conj((L_j u_{j,k})(n)). (IR-6)

No future score used as a key: the query label is used AFTER
reveal to assess the conditional prequential forecast.
The off-diagonal term is signed, not a nonnegative
probability. Equivalent nonnegative full-bank version:

    η_j=Σ_{k=1}^{b-1} Σ_cells (|C|/N)^2
                 |mean_{n in C} u_{j,k}(n)|² / C_j.   (IR-7)

Proof: expand |sum χ|² and sum finite characters, including
k=0. This is *conditional primitive symbol interference*,
weighted by pair survival. Averaging the rows with weight
1/N instead would replace |C|² by |C| and is not the same
target. This explicitly retains the diagonal and the
unresolved alignment between selected symbol and its
causal attention prediction.

Since 0≤η_j≤b-1, η_j/b≤log(1+η_j)≤η_j. Hence DC-9
is equivalent to

    (1/T) Σ_{j<T} η_j →0.                              (IR-8)

In every schedule with b^T=o(N), the diagonal terms in
(IR-6) vanish uniformly (C_j≥b^-j); thus the target is
precisely average normalized signed causal interference
cancellation. In the ordered two-limit scheme N→∞ at
fixed T, then T→∞, the diagonal vanishes as well.
This is a new equivalent *online*, non-leaking version of
the remaining collision gate, not its arithmetic estimate.
In other schedules keep the diagonal. The actual next
symbol phases are z, not a surrogate; u_{j,k}=χ_k(a_{n+j})
χ_k(-ε_{n+j+1}). DC-04 pays the full late-window bit-path
budget; the correction multiplier cannot be erased.
An actual clipped digit lock gives η_j=15 at every step,
although its hard attention is perfectly normalized.

## IR-03. Conditional phase interference and the historical horizon [PROVED LOCAL]

For full 255 crib fibers H_T, DC-03 gives genuine phase
localization on the authentic BBP source. For integer h,
offset r≥0, and value v_r(n)=exp(2π i h x_{n+r}), any members
n,m of the same cell obey

    |v_r(n)-v_r(m)| ≤ min(2,8π|h|·16^(r-T)).           (IR-9)

Because x_{n+r}≡16^r x_n mod1, use DC-4 and the Lipschitz
bound for a character. Write δ=min(2,8π|h|16^(r-T)).
Consequently

    ||(I-P_T)v_r||² ≤ δ²/2,  ||P_T v_r||² ≥ 1-δ²/2.    (IR-10)

The first follows by cellwise variance as half the mean
squared pair difference (or use the trivial upper bound 1).
For general circle Green features, the exact OB-14 distance
2d(1-d) gives residual ≤min(1/6,4·16^(r-T)) for h-free
ψ(x_{n+r}). This is a geometrically resolved historical
aperture. For the strict chronological receiver using H_T
rather than Z_j, let r_T=#cells; at most r_T first queries
have no key. On all others the attention output differs
from v_r(n) by ≤δ. With zero fallback and explicit empty flag,

    ||v_r-L_T v_r||² ≤ r_T/N+δ².                       (IR-11)

The key's r-offset value is available by the query clock
n+T provided 0≤r≤T (we may use the authentic phase marks
as mathematical values, not promise a finite δ-free oracle).
Use absolute chronological n order, not the reversed
terminal CRT index. In a mathematical offline proof r can
be larger, but then no known-history reconstruction follows.

There is also a signed pair ledger for a FIXED value
v(n)=e(h x_{n+r}), with K_T full crib masks:

    E_T=N^-2 Σ_nm K_T(n,m) v(n)conj(v(m)),
    C_T^H=N^-2 Σ_nm K_T(n,m).

E_T is real nonnegative since it is a sum of squared cell
amplitudes. Each surviving pair has real part within
δ²/2 of 1, so

    0≤C_T^H-E_T≤(δ²/2) C_T^H,
    |(E_T-E_(T+1))-(C_T^H-C_(T+1)^H)|
                       ≤(δ²/2)(C_T^H-C_(T+1)^H).     (IR-12)

Use the same h,r for both levels; K_T-K_(T+1) is the
indicator of discarded pairs. Thus, deep in the historical
horizon, conditional coherence of surviving pairs is near
ONE, and the signed discarded interference is positive
to controlled accuracy, not intrinsically canceling.
The normalized phase deficit does dissipate unconditionally.
This is not a reduction of C_T itself. At r=T the bound is
not small, and at r>T it supplies no mixing. Therefore the
new interference test must be future-facing (IR-6) rather
than asking for cancellation of already encoded coordinates.
This is the precise operational meaning of a moving causal
aperture in this finite observer model.

## IR-04. Primitive harmonics, carry weights and a complementary origin diagnostic [PROVED LOCAL]

To connect IR-7 to prior Green/Weyl work, let
g_k(x)=exp(2π i k floor(b x)/b), 1≤k<b, on [0,1).
Its Fourier coefficients are zero unless h≡k mod b, when

    ghat_k(h)=b(1-e(-h/b))/(2π i h), e(t)=exp(2π i t).
                                                               (IR-13)

Proof: integrate each unit digit cell and sum the finite
geometric progression. No h=0 case occurs. Thus the
conditional symbol interference uses exactly the nonzero
non-b-divisible Fourier sectors, consistent with the
primitive sector of OB-14, not merely the lowest harmonic.
For clipped symbol u_{j,k} the exact extra factor is
c_{n,j,k}=χ_k(-ε_{n+j+1}). Retain the realized bits.

Hold the *actual* clipped-prefix partition and carry weights
fixed. Define a reference origin shift θ of the DIGIT readout
only (not a changed BBP source): in a cell C set

    B_{C,k}(θ)=|C|^-1 Σ_{n∈C} c_{n,j,k}g_k(x_{n+j}+θ).

Parseval on θ yields exactly

    ∫|B_{C,k}(θ)|²dθ
      = Σ_{h≡k mod b}|ghat_k(h)|²
        |mean_{n∈C} c_{n,j,k}e(h x_{n+j})|².           (IR-14)

It is lawful with fixed weights and finite sum/ordinary
L² Fourier expansion, including boundary jumps. Summing
with |C|²/N² and dividing by C_j gives a weighted spectral
diagnostic of conditional primitive energy; θ=0 is the
actual IR-7. No average-over-origin bound implies the chosen
origin bound without an additional uniformity or seam
control. The shifted carry is intentionally NOT recomputed
on a fictitious altered seed. For fixed θ,h, raw/completed
harmonic values differ pointwise by at most
2π|h|(8n+1)^(-2). If n≥B, any of the row averages
(past rows with missing flag included) transfers such
harmonic differences with error O(|h|/B²), retaining c.
This is not a uniform digit-indicator approximation at
all seam points: (IR-13) is L², not a license to erase the
unknown boundary atoms of the selected orbit.

## IR-05. Authentic primary spectral attention bound [PROVED LOCAL from SP-1]

Take the original CM-05 terminal shell S=[B+1,2B],
N_*=2B+1, R=15 U_(N_*)=A/q reduced, y_n=15 x_n mod1.
The older BAND/ECHO sources explicitly use β=15α;
do not silently identify their y with x. Write Q=Q_3 Q_5
with full 3/5-primary powers of q, E=q/Q,
c=[A E^-1]_Q, u=[A Q^-1]_E,
z=(A-c E-u Q)/q, w=[z+c Q^-1]_(16^B).
For t=1,...,B, n=N_*-t, define

    P(t)=[c16^(-t)]_Q/Q, F(t)=[w]_(16^t)/16^t,
    y_n=P(t)+F(t)+(u/E+15 T_(N_*))16^(-t) mod1.

This is CM-05's exact split. Denote unit primary a(t)=e(ℓP(t)),
complement f(t)=e(ℓF(t)), g=a f, and v(t)=e(ℓ y_n)
for FIXED nonzero integer ℓ (including lag harmonics
ℓ=h(16^d-1) at fixed d,h). Terminal transport gives

    ||v-g||² ≤ O_ℓ(1/B),                              (IR-15)

by summing the geometric squared pointwise error. Both
ports genuine, no chosen numerator. Inherit CM-05/RV-04
Q_p=Theta(B) and SP-1 proof for arbitrary unit residues:
q_*=Q/gcd(Q,ℓ)=Theta_ℓ(B²), reduced Fourier fourth moment
D_B=Σ_k |ahat(k)|⁴ <<_ℓ B^(-1/2). The SP proof allows
any unit charges on both p-power conductors, so applies
at ℓ=1 as well as at the earlier fixed lag harmonics.
This is reuse of an inherited scoped arithmetic result.
All Fourier coefficients use normalized B-point norm.

Let A be any operator on the B positions (a distinction from
the integer numerator above); it may be chosen adaptively
from the authentic crib history. Freeze A and f. Let S_s
be cyclic permutation of the finite primary vector a, a
REFERENCE rotation of this port alone. Do not rejoin the
actual chronological source. Use normalized inner product
and Fourier basis φ_k(t)=e(kt/B). Multiplication U_f is unitary.
Exact complete reference average and Cauchy-Schwarz give

    mean_s ||A U_f S_s a||² =
            Σ_k |ahat(k)|² ||A U_f φ_k||²
        ≤ √D_B · ||A||_op · ||A||_HS.                 (IR-16)

Proof: Fourier-expand translated a and average the mixed
characters, then Σ_k ||A U_f φ_k||⁴ ≤
||A||_op² Σ_k ||A U_f φ_k||². For orthogonal conditional
attention P_T of rank r_T this bounds the mean by √(r_T D_B).
For strict chronological L_T with zero empty rows, permute
rows into chronological order within each class. It is
direct sum of strictly past averaging matrices. Its squared
HS norm is Σ_cells Σ_{j=1}^{|C|-1}1/j≤r_T(1+log B);
its op norm ≤3 by Schur's test: within cell weights i^-1/2,
row weighted sum ≤2√2 times weight, column ≤3 times weight
(use integral bound on Σ_{k≥j} k^-3/2). Product square root
<3. Consequently

    mean_s ||L_T U_f S_s a||²
       ≤3√(r_T(1+log B) D_B).                          (IR-17)

This uses *actual* primary spectral spread and arbitrary
history-adaptive attention, frozen during the test. It is
a rigorous low-rank/low-HS reference conditional cancellation;
Markov also bounds the fraction of relative rotations with
energy≥ε by the RHS/ε. It is not selection of a rotation
by the genuine observer. Changing the weights after shifting
would invalidate the ledger (cf. TALISMANIS air-gap).
Rank alone cannot suppress the unshifted response: for
a coherent complement f=conj(a), even rank one responds
with energy one, regardless of primary flatness. The next
theorem gives a stronger *authentic*, not mutated, contrast.

## IR-06. Native selected/reference separation at subcritical attention rank [PROVED LOCAL]

Take T=T_B=floor(γ log_17 B), any fixed 0<γ<1/2.
Use the full 255 crib partition on chronological starts n
in S, with length T (eventually ≥2). Then r_T≤17^T≤B^γ.
Although t is the reversed index in IR-05, L_T is constructed
with the increasing original n clock. At every completed
query crib the key crib and the phase value y_m at the
previous start have already occurred. Phase value is the
actual mathematical harmonic from the native source,
not a claim of a finite exact real-valued oracle.

IR-9 at r=0 applied to y=15x gives within-cell
|v(t)-v(t')|≤120π|ℓ|16^(-T) (or cap at 2).
IR-10, IR-11 and IR-15 yield

    ||P_T U_f a||² →1,
    ||L_T U_f a||² →1.                               (IR-18)

For P use orthogonal projection contractivity and variance;
for L use ||L||≤3 and missing fraction r_T/B→0.
The same two actual receivers, frozen with f, satisfy

    mean_s ||P_T U_f S_s a||² << B^(γ/2-1/4)→0,
    mean_s ||L_T U_f S_s a||²
                        << B^(γ/2-1/4)√(1+log B)→0.  (IR-19)

This proves a selected-vs-reference gap approaching one
on the **literal zero-origin history**, at fixed nonzero
ℓ and growing subcritical crib rank, without assuming
normality OR nonnormality. The low-rank readout recovers
already encoded phase; reference shifts erase its lawful
alignment. Therefore a general claim that authenticated
low-rank conditional attention decorrelates its selected
input is REFUTED. Nor is the selected norm evidence of
persistent source bias: conditioning on near-identical
histories correctly predicts their already encoded phases.
The previous air-gap countermodel used altered/locked
sources; this separation needs no altered source. The
arithmetic smallness is exactly the reference average and
the phase reconstruction residual, not the selected mean.

The same result differentiates the historical receiver itself.
For the nested full-bank projectors of IR-01, let P_0 be the
constant projector and D_j=P_(j+1)-P_j. On the same actual
g=U_f a (unit pointwise), IR-2 and IR-18 give

    Σ_{j<T} ||D_j g||² = 1-|mean g|²-o(1),

where the subtracted o(1) is the actual nonnegative terminal
reconstruction error. In the fixed reference ensemble the
corresponding sum is bounded above by the mean_s ||P_T U_f S_s a||²
of IR-19, which vanishes. This is a native historical-differential
energy budget: the selected invariant mean remains explicitly in
its own rail, neither differentiated away nor inferred small.
It is the finite conditional counterpart of FM-01's preserved
invariant and OB-14's signed work ledger. Exhaustion of the selected
innovation budget to one, for every fixed nonzero harmonic, would
give the absolute mean estimate, but is not proved by the reference
budget. In particular the two budgets cannot be silently identified.

A matching high-bandwidth consequence: V_T=U_f^* ran(P_T)
with projection Q_T, then ||Q_T a||=||P_T U_f a||→1.
Let w_T=Q_T a/||Q_T a||. For ANY K-element temporal
Fourier set S (possibly selected after the actual data),
SP-1/Cauchy gives

    |<a, Π_S w_T>| ≤ (K D_B)^(1/4),
    ||(I-Π_S)w_T|| ≥ ||Q_T a||-(K D_B)^(1/4).         (IR-20)

Write <a,w_T>=||Q_T a|| and split. Thus a near-faithful
demodulated attention readout cannot be approximated by
o(√B) Fourier lines, despite its originating from a
rank ≤B^γ receiver. Rank of an epistemic report and temporal
bandwidth of its transported phase are different quantities.
Likewise a selected suppression theorem restricted to any
Q with ||Q(I-Π_S)||_op≤δ follows:
||Q a||≤(K D_B)^(1/4)+δ. Its Fourier-tail premise fails
for the genuine reconstructed phase at subcritical K by
(IR-20). This is an explicit aperture restriction, not
a generic "attention removes interference" assertion.

## 7. Verdict and next arithmetic lamp

Survives: exact nested conditional projectors, covariance
historical derivative, online signed collision ledger,
phase reconstruction aperture, primitive spectral readout,
and native reference/selected separation. The actual
future-facing gate IR-8 remains OPEN, as does TG-11.
To advance it, predict the next as-yet-unseen z using only
its earlier clipped or crib-conditioned history; prove an
estimate for the pair-weighted conditional nonzero-symbol
characters (or their signed prequential average) without
feeding the next label into the query. Crib-localized
past reconstructions, generic softmax, phase-rotation
reference averages and normalized confidence are not
legitimate substitutes.

Controls: constant symbols give perfect historical
predictability and maximal IR-7; the finite sparse
irrational control of DC-03 still passes finite separation.
An arbitrary rank-one selected coherent response defeats
the rank-only inference (IR-16), and IR-18 shows the
stronger actual example. Future keys invalidate online
prediction but are allowed in a labeled retrospective
projector. All discarded source marks and raw/selected
phase values are retained or separately identified. No
claim that a trained transformer implements π, that these
weights are Born probabilities, or that arithmetic geometry
already satisfies physical EHHS. Classical finite attention
is only the declared operator on information.
