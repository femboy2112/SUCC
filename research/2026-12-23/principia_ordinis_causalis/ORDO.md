# PRINCIPIA ORDINIS CAUSALIS — marked order, quotient and residual

2026-12-23. Research-only additive child of PRINCIPIA RECUPERATIONIS
(#994), exact head a3d4e0a1fd28b648e241953fcb4c794cbe113cff,
tree 33046f6a8fa5e3b4e3f8ec66404200da1e65b9ae.
No change to canonical definitions, archived work or consolidation.

## 0. Hole contract and provenance

The steelman: a finite observational history has a clock-independent
part, and a lawful observer should retain every distinction not erased
by the chosen quotient. Are missing marks and uncertain orders merely
different clock coordinates? Can a final state be identifiable even when
the historical trajectory is not? Can the native Green--Shannon
correspondence quantify exactly the deficit between such observations?

Source: [RECUPERATIONIS](../principia_recuperationis/RECUPERATIO.md),
its ancillary-clock condition, fixed-target projection and order
countermodel; [RELATIONIS](../../2026-12-22/principia_relationis/RELATIO.md)
RL-01/02, the normalized Green feature and sharp conditional KL bound;
[CAMPI LATENTIS](../../2026-12-22/principia_campi_latentis/CAMPUS.md);
[CUCC](../../../docs/CUCC.md), realized common-source refinement;
[METHOD](../../../docs/METHOD.md). These are exact parent-tree dependencies,
not new assumptions of independent source contact. The derivation is
finite and local, not an identification with the native BBP carrier.

Domain: abstract, declared finite marked event records, deterministic
integer ledger transitions and finite probability measures. No network
trace reconstruction, covert signaling, packet modifications, communication
encoder, timing acquisition or carrier performance assumptions.
The physical distinction between elapsed-time information and order must
be justified by the task; quotienting is not proof that elapsed time was
irrelevant.

Rivals: clock change equals event loss; an observed precedence relation
uniquely determines its total order; endpoint equality certifies historical
identity; endpoint Green energy certifies complete source recovery. All
four are falsified below, in explicitly declared finite models.

## OR-01. Clock-orbit completeness [PROVED LOCAL]

Let E be a finite set of identified events, m:E->M their marks, and
t:E->R their timestamps. The acting group is all increasing
homeomorphisms of R, preserving IDs and marks. Define Ord(H) as the
ordered tuple of sets of marked IDs at the distinct timestamp values.
This encodes all weak-order comparisons, including equality.

For ANY two such records H,H':

    exists g increasing homeomorphism with H'=g.H
      iff Ord(H)=Ord(H').

Necessity follows from strict monotonicity. For sufficiency, list the
distinct timestamps a_1<...<a_k and b_1<...<b_k. On each consecutive
interval use the linear map joining (a_i,b_i) and (a_(i+1),b_(i+1)).
Every slope is positive. Extend both tails with slope 1. For k=1 use
translation; for k=0 use the identity. The resulting continuous map
is strictly increasing, onto R, and has continuous inverse. It maps
every event with its mark and exact tie class to the corresponding
event. Thus Ord is a complete invariant and every invariant function
factors uniquely through its image. In particular no invariant can
distinguish elapsed durations within an orbit.

This is a marked *weak temporal order*, not a claim that timestamp
precedence proves causal influence. A partial causal precedence relation
need not resolve incomparable events even when a clock does. Ties and
unknown comparisons are different data types. Strict reparameterization
cannot split ties, invert comparisons, omit events or introduce IDs.
Changing the set of allowed clock maps (e.g. only affine) changes the
quotient; this theorem does not cover all restrictions on real clocks.

Probe: exact rational marks under affine and nonlinear increasing
warps; ties, reversed order, deletion and duplicate-ID mutations.
Next discriminator: legal labeled partial-order refinements with
externally supplied precedence rather than chronology inferred from time.

## OR-02. Lawful inverse relation and CUCC refinement [PROVED LOCAL]

Let R be a finite declared set of admissible *marked* histories. Marks
can include observation masks. Let q:R->Q be a report (take Q=q(R)).
SUCC is the direct map q; FUCC here means its converse relation, not a
single-valued inverse. The realized correspondence is

    Gamma_q = {(r,q(r)): r in R},
    F_y = {r in R: q(r)=y}.

For every target theta:R->Z and report y, the exact possibility set is
theta(F_y). It contains every possible target consistent with the
declared source. If F_y is nonempty, theta is identifiable at y iff
theta(F_y) is a singleton. Global identifiability iff theta factors
uniquely as h o q: if theta is constant on every fiber, define h(y)
by that common value; conversely such a factorization is constant
on each fiber. The converse relation is a function only for injective q.
A report outside Q has an empty fiber, indicating model inconsistency,
not an estimate.

For two lawful reports q and p from the SAME r, use the realized image
(q,p)(R) rather than Q x P. Exact joint fibers are intersections:

    F_(y,z) = q^(-1)(y) intersect p^(-1)(z).

Hence refinement cannot enlarge possibility sets. Strict improvement
requires removal of a candidate with a different target, not just a
duplicate mark. Full marked-source identity, unmarked event history,
state trajectory and terminal state are distinct targets.

All lawful information here means all distinctions in these exact
sets/partitions. Nothing in this argument constructs absent marks,
infers a source law from the report, or authorizes new observations.
The temporal quotient itself can precede q when q factors through Ord.
If q or the target depends on durations, the quotient is not sufficient.

Next discriminator: change source catalogue or report and recompute
fibers; a missing admissible candidate invalidates any uniqueness
certificate. Test an inconsistent joint report rather than silently
repairing it.

## OR-03. Adjoints, order projection and Green residual [PROVED LOCAL]

For ANY probability mu on a finite R, restrict to its positive support
for probabilistic assertions. Let nu=q_*mu. On weighted Hilbert spaces
define pullback V_q:L^2(Q,nu)->L^2(R,mu), V_q h=h o q. It is an isometry:
sum_r mu(r)|h(q(r))|²=sum_y nu(y)|h(y)|². Its adjoint is

    (V_q^* f)(y) = sum_(r in F_y) mu(r) f(r) / nu(y).

This follows by grouping the weighted inner product by fibers; the
same calculation holds for Hilbert-valued f using finite sums. Thus
V_q^* V_q=I, P_q=V_q V_q^* is orthogonal projection onto functions
constant on the supported fibers, and V_q^* is conditional expectation.
Declare this FUCC as the weighted adjoint, distinct from the set-valued
converse in OR-02. It is not an inverse on the source Hilbert space.

    ||f||² - ||V_q^* f||² = ||f-P_q f||².

For arbitrary nested actual reports q0 and q1 (q0=h o q1), P0P1=P1P0=P0.
Consequently the residual decomposes by orthogonality:

    ||f-P0 f||² = ||f-P1 f||² + ||P1 f-P0 f||².

This is exact and not a heuristic measure of ambiguity. However a single
scalar target cannot distinguish all marked histories. A prior with
zero mass can also hide a set-theoretic ambiguity; OR-02 and OR-03 use
different quantifiers.

Use the inherited circle feature phi(x)_h=exp(2 pi i h x)/
(sqrt(2) pi |h|), h nonzero (RELATIONIS RL-01). If the target theta has
a declared circle chart x, let f=phi(x(theta)). On q-fibers write
mu_q=Law(x(theta)|q), M_q=E[f|q]. Let U(q)=E||f-M_q||². Then

    U(q0)-U(q1) = E||M_q1-M_q0||²
                = E J(mu_q1,mu_q0).

For a finite target with injective chart, using RL-01/02,

    I(theta;q1 | q0) = E D_KL(mu_q1 || mu_q0)
                     >= 4 [U(q0)-U(q1)]  (nats).

This comparison is chart-dependent; the conditional entropy of the
target is chart-independent under an injective chart. The sign and
constant follow from the inherited proof, not a numeric fit. Under
coarsening, the same gains appear as deficits in the reverse direction.
Green zero residual identifies the supported charted target (Fourier
uniqueness); it does not imply recovery of the complete event record.
Equality of the terminal state in a fiber is compatible with positive
entropy of the source. No information deficit for discarded clock
coordinates is measured unless a separate target retains them.

Next discriminator: use other declared full-support weights and
injective charts, or pick a different target; check tower and KL bound,
not numerical invariance under arbitrary charts.

## OR-04. Partial order versus state path [PROVED LOCAL]

Fix a finite labeled poset E with known precedence and initial state.
A compatible total order is a linear extension. With deterministic
event maps T_e, successive composition gives the path and endpoint.
For partial maps, only extensions whose full composition is defined
are admissible. Data containing a causal partial order cannot certify
which extension occurred merely because an equivalent clock can be chosen.

For every finite poset, its linear-extension graph is connected by
adjacent swaps of incomparable elements. Proof: take a target extension
and move its first element to the front of any other extension. Each
crossed element is incomparable: it cannot be a predecessor, by the
target extension, or a successor, by the original extension. Swaps
preserve all comparisons. Repeat on the remaining induced poset. This
constructs a finite path between arbitrary extensions.

If all maps are total and every allowed adjacent incomparable swap
commutes on its actual reachable common prefix state, then all
extensions have the same terminal state: after the pair the states
match, hence the common suffix preserves equality; connectivity gives
the claim. This is sufficient, not necessary. For partial maps, the
same argument needs the graph of legal extensions to be connected and
both swapped paths defined with matching states. Connectivity of the
unrestricted poset graph alone is not enough.

Countermodels from initial state 2 with A(x)=x+1, B(x)=2x, C(x)=x-1:
AC and CA have distinct prefix states 3 and 1, but endpoint 2.
AB and BA have endpoints 6 and 5. Append R(x)=0 after both and endpoints
coalesce without commuting the earlier pair. In a separate nonnegative
ledger, debit is defined only for x>0; from zero two unconstrained
credit/debit extensions exist but only credit then debit is legal.
Legality is a supplied constraint, not a consequence of unknown order.
Even common endpoints cannot identify operation history. No probability
over alternative extensions follows from the poset alone.

Next discriminator: for richer supplied grammars, distinguish connected
legal-swap invariance from accidental suffix coalescence; retain both
prefix and terminal targets. Ambiguous observations remain ambiguous.

## OR-05. Exact finite synthetic receipt [TESTED MODEL]

See probe.py, RESULTS.json, tests/test_principia_ordinis_causalis.py and
VALIDATION.md. All 27 length-three words on {A,B,C}, times three marked
deletion indices, form 81 declared rows, uniform on marked rows (not
an empirically fitted history law). Starting state 2. The observation
is a retained length-two abstract ledger word; index is first unknown,
then given; the joint report adds an independently stipulated terminal
state of the SAME row. No timestamps are needed for these synthetic
transition maps. The entire candidate set for an illustrative row is
recorded, with distinct histories separated from mask multiplicity.

For the example actual word ABC and deletion index 1 (zero-based):

| Report | Marked rows | Distinct complete words | Possible endpoints |
|---|---:|---:|---|
| AC (index unknown) | 9 | 7 | 1,3,4,5 |
| AC (index 1 given) | 3 | 3 | 1,3,5 |
| Both, plus observed endpoint 5 | 1 | 1 | 5 |

The joint endpoint observation is an extra input, not a reconstruction
performed for free. In the *whole* catalogue, the terminal-state report
is exact while 78 distinct joint cells still cover 81 rows.

The full tower averages over every source row, target terminal integer,
injective diagnostic chart (theta+1)/32 on [-1,16]. This is not a native
geometric identification of those integers. The squared Green feature
distance is exactly 2d(1-d), d=(x-y) mod 1. Exact rational pairwise
sums compute dispersion and differences of conditional laws. Floating
natural logarithms report descriptive entropy, not a proof certificate.

| Report | Cells | Exact endpoint MSE | Exact Green residual | Endpoint entropy (nats, rounded) |
|---|---:|---:|---:|---:|
| none | 1 | 10346/729 | 6137/62208 | 2.433006 |
| retained word | 9 | 146/27 | 11725/186624 | 1.501645 |
| also missing index | 27 | 434/81 | 3637/62208 | 1.047268 |
| also endpoint | 78 | 0 | 0 | 0 |
| full marked row | 81 | 0 | 0 | 0 |

Direct conditional-law Green gains equal successive residual reductions
exactly, as do scalar conditional mean squares. All conditional entropy
gains satisfy the bound numerically with stated float tolerance; analytic
proof in OR-03. Of particular importance, the last refinement has ZERO
endpoint Green gain and endpoint entropy gain while strictly refining
the partition. These are target-specific observables, not completeness
certificates. Poset recursion cross-checked against direct permutation
oracle; adjacent-swap connectedness checked on all declared small cases;
the separate tests include a held-out five-vertex order, impossible
receipt, and mutations for ties, reverse order, deletion, cycles and
duplicate identity. No exhaustive claim for arbitrary large posets
from those tests. Enumeration is for finite predeclared toy catalogues.

## Verdict and boundaries

Disclosed (local proof): OR-01--04 under stated hypotheses. Observed:
OR-05 exact finite model and descriptive entropy. Refuted as universal
statements: order ambiguity/event deletion are just clock warps; endpoint
observability equals history observability; endpoint collapse guarantees
commutation; target-specific zero Green deficit certifies full source.
Unknown: whether real marked histories satisfy ancillary-clock or chosen
grammar assumptions. Neither observation law nor source contact is
inferred. No network carrier, real-device, physical causality, BBP
normality, Collatz or RH conclusion. The new mathematical frontier is a
native admissible partial-history refinement with source-justified marks
and target-separating features, retaining unresolved carry rather than
choosing a convenient extension.
