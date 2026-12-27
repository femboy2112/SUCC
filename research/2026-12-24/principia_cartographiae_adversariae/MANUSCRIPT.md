# PRINCIPIA CARTOGRAPHIAE ADVERSARIAE
## Gaussian's demon, finite causal origination and observer-relative charts

Research-only child of [GEOMETRIAE IGNOTI #1029](https://github.com/femboy2112/SUCC/pull/1029)
at 994c93f38714582482b9338c780f06d8dffb51f6.
[Leah's original gedanken](GEDANKEN.md) is preserved separately.
No changes to imported theorems, source, formal archives or canonical
theorem registry. No claim of literature priority for finite recurrence,
finite group search, observability or elementary combinatorics.

## 0. Recover the object and audit the prior frontier

The desired conclusion is a finite *lawful policy*, starting without
absolute coordinates, that solves any fixed finite legal colour cube
against an adversary in the initial choice of slice. It is stronger
than the existence of an inverse word given a known scramble. It is
not an assertion of omniscience about the past.

| Pinned ancestry (in parent tree) | What it already supplies |
|---|---|
| [TP-01–03](../../2026-12-10/principia_transportis/TRANSPORT.md) | transport of mark-labelled apertures, nested Hilbert ledger, native four-pole 2-adic/odd CRT reference scan |
| [HB](../../2026-12-07/interferentia_horizon/HORIZON.md), [LD](../../2026-12-06/interferentia_latent_defect/README.md) | future observation fibres, archived source vs forgotten state, unresolved predictive debt |
| [RDD](../principia_realizationis_diagonalis/MANUSCRIPT.md) | inverse-limit reports vs realized source, marked vs escaped completion |
| [GI-01/02](../principia_geometriae_ignoti/MANUSCRIPT.md) | pulled-back ports, exact moving sibling resolution, horizontal deck alias |
| [CUCC](../../../docs/CUCC.md) | realized SUCC chronology, declared reciprocal FUCC chart and joint CUCC source conditions |

The integrated [CURRENT_FRONTIER](../../../docs/integration/main_xxxii/CURRENT_FRONTIER.md)
and [CLAIM_AUDIT](../../../docs/integration/main_xxxii/CLAIM_AUDIT.md)
remain authoritative for existing flagship claims. This packet proves
a constructive finite *bootstrap* before a calibrated port is available,
and uses it to exhibit a finite-prefix/nonrealizer obstruction and a
native reference-clock application. It does not promote earlier work.

## CA-01 — Explicit causal carrier and legal ports

Fix an integer N>=2 (unknown to the observer, fixed before play).
The surface site set X_N consists of pairs (p,u), where
p∈{0,...,N-1}³ is a lattice cubie coordinate and u is an outward
unit coordinate normal on a boundary of that cubie. |X_N|=6N²;
corners have three separate facelets, edges two. The front is
F={u=+e_z}. A horizontal row is a y-slice, a vertical column an
x-slice. Quarter turns are permutations of X_N, rotating both p
and u. A legal colouring is in the orbit of a solved colouring
under slice rotations. N=1 is trivial. No uniform scramble law
or unique labelled-sticker identity is assumed.

At a reference time let c:X_N→C be the colour signal, U_t a
permutation carrying initial positions to current positions, and
M_t⊂X_N a material mark set (reference labels, not colours).
Initially U_0=id, M_0=∅. Action a_t picks a slice whose front strip
is S(a_t)⊂F and sign, with quarter-turn permutation g(a_t). Set

    M_(t+1) = M_t ∪ U_t^(-1) S(a_t)
    U_(t+1) = g(a_t) U_t.
    o_t = {(q,c(U_t^(-1)q)): q∈F, U_t^(-1)q∈M_t}.

Touch marks the outgoing front strip *before* the turn. Marks
follow material reference labels monotonically; a colour is visible
only after its own material facelet has been touched and is again on
the front. The observer sees the visible geometric positions and
their colours, not labels, hidden values, total mark count or U_t.
Returning the cube undoes permutation, NOT historical contact.

Legal interfaces used in the proof:
* Before any report the observer chooses axis and sign, and the demon
  chooses any valid slice index on that axis, adaptively and with
  complete state access. No fairness, randomness or index disclosure.
* At the first nonempty report the demon relinquishes slice choice.
  A slice intersecting a marked front cell or adjacent to such an
  indexed slice on the same axis can be addressed; the observer can
  see alignment, order and gaps of visible cells on its square plane.
  A full strip displays all its N cell positions, from end to end.
  Relative addressing, counting and journalling are allowed; global
  colour data, external cube rotation or hidden-state oracles are not.
  If the first row's absolute height is not exposed, use a perpendicular
  column through a visible cell and its inverse (retaining another
  visible cell); the returned full column supplies the vertical
  endpoints and calibrates the row's height. The simulator represents
  such geometric positions by integer coordinates, not hidden colours.
* All later chosen moves are executed faithfully. Perfect visibility,
  memory, finite computation and the ability to invert a known turn
  are declared. “Solved” means each face monochrome in a valid solved
  orientation, not recovery of the physical identity of same-colour
  stickers or a shuffle log.

These assumptions select one strong, faithful interpretation of the
open conventions in GEDANKEN.md. If touch meant an entire position
slice or included arriving stickers, disclosure could be earlier. If
marks evaporate, direction/axis is not respected, size can change,
or the demon keeps overriding addressed moves, this proof does not
cover those games. CA-06 supplies falsifiers rather than hand-waving.

## CA-02 — Sharp blind-potential and actual first-contact theorem

Policy: while o_t=∅ ask for a horizontal +90-degree turn. The N
horizontal slices are disjoint. Their four side strips circulate
in cycles of length four. Turning an outer slice also permutes its
cap; that never affects the front strips of another y-slice. A row
with k prior turns has returned a marked strip to the front exactly
when k≥4 (for the first report). Its first, second and third turns
send previously untouched strips away and bring unmarked material
to the front. Its fourth brings the first touched strip back.
Nothing depends on the colours, the actual scramble or the demon's
knowledge.

Let k_i(t) be the number of requests executed on row i until the
first report. Before that report all 0≤k_i≤3, and

    B_t = Σ_i(3−k_i(t)) = 3N−t.
    B_(t+1)=B_t−1  on every still-blind transition.

This is a strict integer ranking function in the *carrier*, not a
quantity the observer needs to know. If t=3N+1 and all reports were
blank, Σ k_i=t would contradict k_i≤3. The first report is a complete
N-cell row. Conversely the demon may give each row three turns, in
any order, yielding precisely 3N blank turns; the next forces
disclosure. Therefore the within-policy worst case is exactly 3N+1
turns. This is NOT a minimax optimality claim over all possible
mixed-axis policies.

Generalization: for a family of disjoint oriented cycles with lengths
q_i≥2, a fixed port on each, a persistent mark-on-departure law
and an adversary assigning forward steps, the exact analogous bound
is 1+Σ_i(q_i−1). First-contact proof and saturating schedule identical.
Neither a finite permutation without a lawful common axis nor arbitrary
adversarial permutations have this guarantee.

The full blind index-word count at length t for fixed N is

    A_N(t)= t! [z^t] (1+z+z²/2!+z³/3!)^N.

Indeed the words with count vector k sum t and multiplicity
t!/∏k_i!, and blindness iff all k_i≤3. A_N(t)>0 iff 0≤t≤3N;
at t=3N it equals (3N)!/(3!)^N. This is a count of admissible
histories, NOT a probability distribution on the demon's choices.
The exact count DP in probe.py is independent of permutation geometry.

## CA-03 — Constructive chart bootstrap and reversible full scan

At first disclosure name that row y=0 relative to the observer.
Its visible ordered cells label all x-slices, hence N. For each
column turn + then −. During the intervening turn at most one of
the original row's N visible cells leaves the front; for N≥2 an
anchor remains. The missing column is adjacent to a surviving visible
column, so its inverse is addressable. Its previously outgoing
front strip returns marked. The original row returns with its
colour and positional alignment. The first such returned column
calibrates the complete vertical extent and corrects the initial
relative origin. Repeat for all N columns: after 2N turns the
entire front is marked and the carrier colour permutation is exactly
as it was at first disclosure.

Now for each horizontal slice make eight forward quarter turns.
During that sweep every other front row remains marked. If the
active row is wholly dark, an adjacent marked row makes it
addressable (N≥2). The first four turns mark all four circulating
strips, return the colour permutation and restore the front row.
The next four display every strip in that slice and return again.
Their union over horizontal slices covers the front, back, left,
right faces. Repeat the same plan for vertical slices: the first
four mark and next four read each ring containing front, back,
top, bottom. All 6N² surface facelets have now been read. Total
post-anchor scanning turns ≤2N+8N+8N=18N. Including the blind
phase, full reconstruction takes ≤21N+1 turns, before the solve.
This is a conservative bound, not a lower bound or optimal policy.

The observer journals accepted turns g_s after first disclosure,
with T_0=id and T_(s+1)=g_s T_s. For each visible current site q the
anchor-time address is T_s^(-1)q. Store the colour in this chart,
checking equality at repeated addresses. Each full scan word is the
identity permutation, so the cube is returned to the anchor-time
colour configuration and its chart is now fully visible on every face
when carried to the front. Marks persist even though permutation
closes. No pre-anchor actual turn is assumed known.

Solving now needs only reachability, not a fast cube solver. The
finite permutation group generated by these row and column turns
also contains global quarter rotations (product of all parallel
slices). Conjugating by these realizes the third axis' slice
rotations. These global rotations are implemented by legal slice
moves, not by extra external controls. Thus the legal initial
scramble is in this generated group for the standard slice model.
Breadth-first enumeration of reachable colourings from the fully
reconstructed anchor state reaches a monochrome colouring in
finite time. Execute the recorded word. Every facelet is marked,
so all front slots remain visible and the addressed actions stay
legal. The expert premise is unnecessary for this existence proof.

This certifies solve-ability for every fixed finite N and legal
initial colouring under CA-01, independent of adversary strategy.
Computational control tests the geometric scan with exact facelet
permutations, not a speedcubing implementation or a physical cube.
The proof, not finite tests, supplies the universal statement.

## CA-04 — All unknown-unknown carry as a history fibre, not a postulated law

For a transcript τ at depth t define the compatibility object

    H_t(τ) = {(N,c,a_0,...,a_(t-1)):
              N≥2, c legal, actual moves allowed by policy,
              generated reports equal τ}.

M_t and U_t are computed from each candidate; retain them as
dependent coordinates if desired. A refinement appends an allowed
move and filters on the actual report. Its truncation π maps
H_(t+1) into H_t; π is generally not surjective, injective or
a selected-section choice. Retain the actual history as a candidate,
never select a convenient representative or average unknown histories
as though they were independent observations. An observed exact
current colouring is a *quotient* of this refined fibre. One may
store all earlier compatible witnesses symbolically; omitted or
out-of-model physics is not assigned zero probability. At fixed N
and t the candidate set is finite; without N it is a countable
union of such fibres, not an explicitly enumerated finite list.

The report map r_t and current marked-state map k_t are different.
For two histories with exactly the same current marker/colour state
and report, all future faithful queries give the same reports under
the same policy. They remain distinct in H_t. In the N=2 model,
the two first-contact row words

    w = (0,0,0,1,1,0),   w'=(1,0,1,0,0,0)

have equal counts, both first contact at step six, and the same
current permutation and mark set for the same initial colour.
Commutation of disjoint rows and equality of per-row visited
material strips prove this; cap rotations are disjoint too.
Their earlier reports are all empty. Their order differs.
Thus even complete colour reconstruction plus the final full mark
set cannot reconstruct the actual old word. This refutes the
strong claim “full current observability recovers all history”.
It does not refute the solution theorem.

CUCC reading: SUCC stores the realized, ordered marked word;
FUCC is the inverse chart T_s^(-1) for the declared post-anchor
scan; CUCC is their common relation on the actual marked source
plus the observational compatibility constraints. When the blind
word is unavailable the observer retains the whole compatible
history fibre, not a fabricated marked SUCC record. These are
typed maps in this model, not a proof of an unconditional
SUCC×FUCC equivalence for arbitrary observers.

### CA-04b — Hilbert reconstruction certificate (not physical stress)

For a fixed anchor and declared real/complex facelet signal
f∈ℓ²(X_N), write P_s for coordinate projection onto the currently
visible positions (mask independent of f) and A_s=P_s T_s.
The permutation's linear extension is unitary. The pulled-back
Gram G=Σ_s A_s* A_s is diagonal in the anchor-site chart; its
entries g_x count observations of site x. For covered set D,
ker G=ℓ²(X_N\D), and nonzero eigenvalues are integers ≥1.
If B_s is the set of newly covered sites at time s, then

    ||f||² = Σ_s ||1_(B_s) f||² + ||1_(X_N\D) f||².

At termination G≥I and the linear reconstruction
f=G^(-1)Σ_s A_s* y_s is exact. For arbitrary additive report noise
on the stacked readout, the reconstruction error in ℓ² is at most
its stacked norm since the least singular value is ≥1. Equal colour
labels are not distinct physical identities; the linear signal
space is a declared relaxation, not a hidden quantum state.

This realizes TP/GI's common-reference Gram by an actual legal
finite schedule. Before the anchor the U_t are *candidate-dependent*,
not a known common unitary; stacking guessed pullbacks would silently
erase the blind history. Full rank is current-signal identifiability,
not a probability or cancellation certificate. A general kinetic form
Q has cross term 2 Re Q(f_D,f_dark); it need not commute with coordinate
projections. The GI-01 EHHS cross-term firewall remains.

## CA-05 — The infinite blind report and the fixed-carrier paradox

For each finite t, choose N≥max(2,ceil(t/3)); CA-02 provides a
realizable all-blank prefix of length t. The compatible report
prefixes therefore admit a coherent inverse-limit report
(∅,∅,...). But no single fixed finite N realizes that report under
the all-row policy. Written as quantifiers:

    ∀t ∃N ∃w  blind-prefix(t,N,w),
    ¬∃N ∃infinite w ∀t blind-prefix(t,N,w|t).

The inverse limit of the *all-blank report singleton* systems has
a point. The inverse limit of their marked fixed-carrier history
systems is empty: compatible truncation would preserve the same
N at depth zero; CA-02 contradicts remaining blind. Mapping the
marked system to reports and then completing does not preserve
realizability. No compactness inference from finite nonempty
fibres is valid because the initial possible sizes form an
unbounded discrete family. The boundary is concrete: a sequence
of ever larger finite witnesses is not one fixed carrier.

For a countable family of independent rows (an abstract cycle
carrier, not a conventional finite-sided Rubik's cube), a demon
can always assign a fresh row. Then the infinite blank report
is actually realized. If a supposed demon is allowed to change
the cube size between prefix witnesses, it too may extend every
blank report but violates the original fixed-carrier contract.
With fixed N, the all-row maximum waiting is finite.

**Stronger universal-policy lower bound.** In the square-cube
model, for any mixed-axis/sign policy (including adaptive and
randomized policies with realized choices), the demon can keep
the first N−2 turns blank by assigning a previously unused
*interior* slice of the requested axis. Every newly touched
row strip moves to an x-boundary face, and every newly touched
column strip moves to a y-boundary face. A different row of the
same axis cannot touch the former strip because its y-coordinate
is unchanged. An interior perpendicular column cannot touch it
because its x-coordinate is on the boundary. The column case
is symmetric. Inductively no previously touched material is
ever moved during this prefix, and each new touched strip goes
off front. Each axis has N−2 fresh interior slices, so the demon
can always execute the strategy for N−2 requests total, regardless
of the chosen axes and signs. This lower bound does not require
the observer to use the all-row policy.

For N≥3, writing T*(N) for optimal worst-case first-disclosure
time at size N under CA-01 (policies need not know N),

    N−1 ≤ T*(N) ≤ 3N+1.

Consequently there is no uniform finite discovery bound over all
sizes for ANY permitted policy. The order Θ(N) is sharp even
though the exact mixed-axis minimax constant is not known here.
The finite report/nonrealizer result above used the all-row policy;
the new lower bound supplies arbitrary finite blank prefixes for
every policy, but not nonrealizability for every policy (e.g. some
policies can themselves induce blind locks).

This gives RDD's report-vs-source distinction a literal finite
experimental semantics. It is NOT a proof that every infinite
carrier is unobservable, or that an actual BBP history escapes
its known source.

## CA-06 — Hostile game variants and the exact missing condition

The bound needs monotonically retained material marks and a
lawful advancing family. If only the latest outgoing front
strip is marked (previous marks erased before each move),
then after the move all its material lies off the front; no
report ever appears under row/column quarter turns. This is
an explicit negative model even at N=2. Continuing control
after disclosure could deny selected chart-building operations;
the theorem's stopping rule is essential. A port that co-moves
with the same material without changing its pulled-back kernel
likewise fails to add independent readouts (TP/GI).

General finite test: for a fixed finite hypothesis-state space
including current marks, a belief B is the set of states
consistent with the report history. For action a and possible
next observation o, let B_(a,o) contain all compatible successors.
For desired B in goal set W_0, define

    W_(k+1)=W_k ∪ {B: ∃a ∀o with B_(a,o)≠∅, B_(a,o)∈W_k}.

This standard finite reachability recursion is exact for a
uniformly bounded observation policy against an adversary
(induction on k). Finite stabilization leaves a losing
adversary choice outside the fixed point. This finite belief
quotient is sufficient only if future legal actions and goal
depend on that Markov state; the full history fibre is still
retained for retrospective questions. For unbounded N, treating
every compatible next report as if the demon could freely choose
a new witness at every step creates the spurious infinite blank
path of CA-05; fixed actual-carrier realization must be checked.

## CA-07 — Native source-clock relative chart, with the arithmetic carry intact

The analogy has a real native finite instrument, but it is not
lawful to replace the selected BBP trajectory with a virtual
ensemble. Use TP-02's authenticated reference clock, not a new
phase sampler. With its literal four-pole force

    g(t)=15[4/(8t−7)−2/(8t−4)−1/(8t−3)−1/(8t−2)]
        =15[4/(8t−7)−1/(8t−3)−(3t−1)/((2t−1)(4t−1))]
    F_+(t)=Σ_(j≥0)16^j g(t−j) in Z_2,

inherit F_+(0)=0 and its exact 2-adic isometry (TP-02, DSI).
At nonnegative t this is the same 15 U_t with U_0=0 and actual
BBP recurrence. For R=2^a B, B odd positive, label

    λ_R(t)=(F_+(t) mod 2^a, t mod B).

By the isometry, the first coordinate is a bijection on residues
mod 2^a; CRT gives a bijection Z/R→Z/(2^a)×Z/B. No assumption
of statistical independence of the actual binary/odd history.
On an R-port fixed instrument scanned by consecutive clock ticks
with unknown initial integer offset t0, declare a gate: mark each
visited port and emit its labelled readout only on a later visit.
This is a new *instrument contract*, not derived native physical
electronics or a granted port on the selected π phase.

Every R consecutive ticks visits all labels once. Thus if no label
has been previously marked, exactly the first R visits are blank,
the next visit is the first disclosure, the next R visits (starting
with that first disclosure) read all ports. If the period was
unknown, the next recurrence of the first distinct label identifies
R from the elapsed relative ticks at visit 2R+1. If labels expose
their absolute binary/odd residues, inversion of λ_R at the first
report determines t0 mod R (the return is t0+R). If labels are only
relative distinguishable names, it establishes period and relative
chart but not this absolute clock origin. Even absolute labels
leave t0+kR indistinguishable from t0 for all integer k consistent
with other evidence. Keep winding and all earlier prime/real
history. For a stride d instead of one, only R/gcd(d,R) labels are
ever visited, by the same bijection; this is a negative control.
The raw source histories and their exact chronological clocks,
all odd/prime forces and real phase/tail remain outside the finite
label quotient. This is a finite causal reference reconstruction,
not an estimator of the selected phase.

Compare GI-02's authentic mature critical-diagonal binary chart:
d'=d+e, e∈{0,1}, R'=[16^e R+mG]_(16^(d+e)), with G the exact
inherited Gamma force increment (zero for e=0). On a declared
marked sibling family R_l=R+l16^(d−1) the relative tag l∈Z/16
transports to the new tag unchanged; absolute digits can twist.
With a known actual edge, inverse chart is exact:

    R = [(R'−mG)/16^e]_(16^d)

where take a representative of the residue difference divisible
by 16^e (odd denominators are inverted in the stated ring).
Changing representatives changes the quotient by a multiple of
16^d. For a word of known actual edges, compose in actual order;
without that edge word retain the candidate histories rather than
assign the inverse by guessing. This reconstructs the declared
binary coordinate, not odd/deck/wrap. Those must remain marked,
as in GI/RDD's horizontal alias. The actual selected label is not
a random sibling.

GI's low-bit port at depth d_s and aperture L_s yields
r_s=min(4,max(0,L_s−4(d_s−1))) bits of the relative tag.
For any schedule its joint rank is 2^(max_s r_s), and full
resolution occurs iff some L_s≥4d_s. A fixed low aperture and
ever-deepening carrier therefore supply no analogue of the cube's
strict blind-potential decrement. Under the *declared* native
clock-gated instrument, coverage of the reference ports is
guaranteed, but coverage of the selected critical-diagonal branch
contrasts requires a lawful comparison of ports on the SAME
source and mark chart. Do not silently identify these two spaces.

### CA-07b — Native plateau payment at exactly radix speed

There is a more specific positive result than simply demanding an
aperture that outruns the carrier. Fix i and a mature actual GI row
j0 with D_(j0)−i≥2, then follow vertical steps j≥j0. Inherit GI-05's
exact cut law e_j=D_(j+1)−D_j∈{0,1}, with b=16 and fixed m=b^k−1.
Write P_j=j−D_j; it increments by one exactly on a plateau.
GI-05 proves D_j≥max(0,j−ceil(2 log_b(8j+6))) and
δ_D≤b^(−D)/(8D+1)^2. The latter and the defining cut inequality give

    1 ≤ m b^j δ_(D_j) ≤ m b^(j−D_j)/(8D_j+1)^2,
    P_j ≥ 2 log_b(8D_j+1) − log_b m.

As D_j=j−O_m(log j), this lower bound and GI's upper bound yield
P_j=2 log_b j+O_m(1) as j→∞. Thus plateau density tends to zero,
yet their total number is infinite. This matters for an observer
whose aperture can increase by exactly one radix digit per outer
chronological step, a DECLARED legal port schedule

    L_j = L_0 + 4(j−j0).
    h_j = 4(D_j−i)−L_j
        = h_0 − 4(P_j−P_(j0)).

Here h_j is the signed aperture debt; positive h_j means part of
the 4-bit sibling tag remains hidden. On every strict cut advance,
debt stays constant. On each plateau the debt drops exactly four.
Full relative-tag rank is attained at the first j satisfying

    P_j−P_(j0) ≥ max(0,ceil(h_0/4)).

For every finite nonnegative initial L_0 this time is finite
since P_j tends to infinity. Once attained, full rank persists.
This is a source-derived waiting-time certificate *conditional on
availability of that growing bit port*; nothing grants the observer
a full odd/deck port or physical measurement resource. Unlike the
adversarial e_j=1 forever control, which preserves any positive
initial debt at radix speed, the native cut cannot lock that debt
forever. If L increments at least five bits per outer step, then
even all-strict adversarial steps pay one bit per step (conditional
on that higher-bandwidth instrument). At zero growth the moving
tag can simply escape. Exact rational cut fixtures in probe.py
test the four-bit debt formula and first-hit criterion without
fitting phases; these check arithmetic, not the limiting proof.

This is a subtle warning for the selected-statistics program:
plateaus are negligible in asymptotic pair mass (GI-05), but can
be the ENTIRE payment mechanism for relative chart observability
at radix-speed aperture. One cannot erase them from the causal
journal just because their normalized contribution to a different
statistic vanishes. Keep the strict/plateau word with the source.

**Next lamp:** construct a source-derived admissible aperture
selector with a well-founded rank decrement for the authentic
moving sibling/odd/deck chart (or prove a counterexample on the
same full source). And separately pay GI-06/VS's selected signed
moment estimate. Neither carrier reconstruction nor reference
port coverage implies typicality: assign an arbitrary constant
nonzero phase signal to a completely covered reference bank and
its selected mean stays nonzero. That toy signal is a control,
not a modification of the BBP recurrence. Perfect information
about a particular orbit is not equidistribution of that orbit.

No π normality, RH, Collatz, quantum measurement, physical
Einstein stress or universal termination result is implied.
