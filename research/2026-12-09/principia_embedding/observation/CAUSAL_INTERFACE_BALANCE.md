# Actual reality, local encoding, and the causal balance of distinctions

**Status:** proved finite-model statements, with classical ingredients
identified below. The adaptive three-way balance and its O/T/R application
are a new research assembly in this packet; no academic priority claim is
made. Parent: #786, `048920ba0355d5bbef4f283d35471b1eaef06540`.

## 1. The object being encoded

The carrier contains the observer O, the authenticated talisman T, and the
actual remaining systems R. A state estimate, history or reconstructed model
is stored in O. It does not become another external world and does not replace
R. The useful mathematical question is which distinctions between actual R
states can cross the declared interface, survive an intervention, and remain
recoverable from the observer's retained state.

There is a subtlety beyond ordinary observability: a system can become
perfectly predictable because an intervention resets it. The observer need
not have learned its former state. A record can also have existed in the past
and then been forgotten. Neither mechanism establishes that the observer's
present encoding contains the original world state. The results below keep
these alternatives separate exactly.

### Model and source boundary

Fix a finite field F_q, a finite horizon, a deterministic causal policy and
one authenticated T history. The source history includes its actual initial
condition, clocks, inputs and allowed source readouts. Any private controller
randomness is fixed and conditioned on; unrecorded randomness is outside this
deterministic theorem.

This fixes the authenticated readouts, not automatically every hidden
physical coordinate of T. Section 6 explicitly restores any reaction memory
that can receive state distinctions while those readouts stay fixed.

The possible initial R states form an affine family

\[
r_0=a_0+Jx,\qquad x\in\mathbb F_q^d,
\qquad \operatorname{rank}J=d. \tag{1}
\]

One particular x is the actual state. Uniform weighting of this comparison
family will be used only for optional conditional-entropy statements. The
talisman's seed is never averaged.

At time n, the retained transcript is h=(y_0,...,y_{n-1}). The policy chooses
a linear readout and known affine offset from h and T:

\[
y_n=C_n(h)r_n+c_n(h,T). \tag{2}
\]

After recording y_n it can apply an outcome-dependent affine intervention,
which includes the modeled backreaction:

\[
r_{n+1}=A_n(h,y_n)r_n+a_n(h,y_n,T). \tag{3}
\]

The readout is chosen before its outcome; the intervention may depend on the
outcome afterward. Dimensions of R may vary with n. These are explicit
finite-model couplings, not an inference that a computer evaluating a BBP
formula physically intervenes on the arithmetic source. A physical embedding
must additionally supply its actual state, Hamiltonian/action and energy
exchange. T is protected here: equations (2)--(3) read its declared data but
do not alter its source law.

## 2. OI-01: exact adaptive history fibers

**Theorem.** For every feasible transcript h of length n there are matrices
H_h, Phi_h and known vectors b_h, a_h such that the initial states producing
exactly h are

\[
F_h=\{x:H_hx=b_h\}=\bar x_h+N_h,
\qquad N_h=\ker H_h, \tag{4}
\]

and their actual current R states are

\[
r_n=\Phi_hx+a_h,
\qquad r_n(F_h)=\bar r_h+U_h,
\qquad U_h=\Phi_hN_h. \tag{5}
\]

Every current state in (5) has the same number of initial preimages in F_h.
Consequently, conditional on h, a uniform comparison family stays uniform
on the current affine fiber, even when the global adaptive map is nonlinear.

**Proof.** Initially H has no rows and Phi=J. If a branch has current affine
map Phi x+a, its next readout adds the equations

\[
C\Phi x=y-Ca-c. \tag{6}
\]

The prescribed causal policy fixes C and c on that branch. Every solution of
the old and new equations follows the same branch, because it produces the
same previous outcomes and then this y. On the extended branch, A and the
intervention offset are therefore fixed, and the new state map is
`Phi_new=A Phi`, `a_new=A a+a_intervention`. Induction proves both directions
of (4), not merely necessity. Finally the fibers of Phi restricted to N_h
are cosets of its kernel, all of equal size. QED.

An action chosen by the observer from h and T provides no extra independent
source equation. Counting both the outcome and its deterministic policy label
as independent information double-counts the same distinction.

## 3. OI-02: the three-way balance, including irreversible backreaction

For a feasible h define

\[
\begin{aligned}
i_h&=\operatorname{rank}H_h,\\
K_h&=N_h\cap\ker\Phi_h,\qquad k_h=\dim K_h,\\
u_h&=\dim U_h.
\end{aligned} \tag{7}
\]

Here i counts distinctions acquired in the full transcript; k counts initial
directions that are absent from both the full transcript and the modeled
current R state; u counts current R distinctions still hidden from that
transcript. The word *merger* below refers to this reduced mathematical model.
It is not a claim that complete physical information has disappeared.

**Theorem (pathwise balance).** On every feasible history,

\[
\boxed{d=i_h+k_h+u_h.} \tag{8}
\]

For one further readout C followed by intervention A, put

\[
\gamma_h=\operatorname{rank}(C|_{U_h}),\qquad
\varepsilon_{h,y}=\dim(\ker A\cap U_h\cap\ker C). \tag{9}
\]

Then, for each feasible outcome y,

\[
\boxed{
\begin{aligned}
i_{h,y}&=i_h+\gamma_h,\\
k_{h,y}&=k_h+\varepsilon_{h,y},\\
U_{h,y}&=A(U_h\cap\ker C),\\
u_{h,y}&=u_h-\gamma_h-\varepsilon_{h,y}.
\end{aligned}} \tag{10}
\]

In particular the observed drop in current ambiguity is exactly the sum of
acquired information and unrecorded merger. These cannot be identified by
looking only at that drop.

**Proof.** Apply rank-nullity to `Phi_h:N_h -> U_h`: its kernel is K_h, so
`d-i_h=k_h+u_h`. Reading C restricts N_h to `N_h intersect ker(C Phi_h)`;
the codimension is gamma_h. Its image in current-state space is exactly
`U_h intersect ker C`: every vector in that intersection has a preimage in
N_h. Its old Phi kernel is still K_h. Applying A next has kernel
`ker A intersect U_h intersect ker C`, so it removes epsilon dimensions from
the current image and adds precisely epsilon dimensions to the original
kernel. This proves (10), including the outcome-dependent A case. QED.

### Probability interpretation, only under the declared comparison family

Let X be uniform on F_q^d. For each feasible h, with logarithms in a fixed
base,

\[
\begin{aligned}
H(X\mid h,T)&=(k_h+u_h)\log q,\\
H(R_n\mid h,T)&=u_h\log q,\\
H(X\mid h,T,R_n)&=k_h\log q. \tag{11}
\end{aligned}
\]

The last equality also holds after specifying any feasible r_n. The number
`i_h log q` is the reduction from initial to branch-conditional uncertainty;
for adaptive policies it can vary by branch. Its expectation is
`I(X;H_n | T)`, not a thermodynamic energy. The new outcome, conditioned on
h, has exactly `q^gamma_h` equally likely possibilities, so its information
gain is exactly `gamma_h log q`. An intervention may then reduce current R
entropy by an additional `epsilon log q` without changing the already fixed
posterior on X. These identities use the classical Shannon chain rule [S1].

### Permanence of the missing initial directions

If two initial states differ by a nonzero v in K_h, they have the same past
transcript and the same present modeled R state. Under any further
deterministic policy using only these data and the same T, they have the same
entire future transcript. No later read of that modeled R can recover v.
Recovering it requires an additional memory/boundary channel that was absent
from this model, or a change in the admitted initial family. This follows
immediately by induction on the future steps.

## 4. OI-03: the exact amount of missing target memory

Fix a feasible h and a linear current target F r_n. Its possible values are

\[
F\bar r_h+F U_h. \tag{12}
\]

**Theorem.** The target is determined by h iff `F U_h={0}`. If not, any
supplementary noiseless register which, together with h, determines the
target must have at least

\[
q^{\operatorname{rank}(F|_{U_h})} \tag{13}
\]

possible labels on this branch. This is sharp as an abstract encoding bound:
coordinates of the target in its affine image attain it. Full current R
needs `q^u_h` labels, whereas recovering the original X needs
`q^(k_h+u_h)` labels.

**Proof.** Distinct values in (12) must receive distinct labels. Its
cardinality is (13); storing that value attains the count. For X, the branch
fiber has `q^(d-i_h)=q^(k_h+u_h)` elements. QED.

This proves a capacity requirement, not availability of those labels: an
encoder must actually have a lawful means to obtain them. In particular the
`q^k_h` missing factor for initial-state recovery cannot be acquired from
future modeled R observations after the merger. A complete model must not
smuggle that factor into an uncounted reconstruction oracle.

For future prediction within this model, the current affine fiber
`(bar r_h,U_h)` is an exact sufficient representation of the conditional
current law if the future policy itself descends to that representation and
the same T. It need not retain the posterior on the original X. Two different
histories may give the same current law after a reset while retaining
different facts about their past. Nor is storing an arbitrary affine
subspace free: its description and the needed policy memory belong to O.

## 5. OI-04: a sharp capacity bound when the entire T state is fixed

The full-history idealization above must be reconciled with O's actual
physical memory. In this theorem the **entire final T state**, not merely its
authenticated readout coordinate, is fixed across the comparison family.
Let O start in a fixed state,
and let q^d possible initial R states evolve by an **injective complete
carrier map** into the final pair `(O_n,R_n)`. All other degrees of freedom
are included in O or R; an external unaccounted transcript is not allowed.
Suppose O_n has at most q^m possible states.

**Theorem.** With the uniform comparison family,

\[
\boxed{H(R_n\mid O_n,T)=d\log q-H(O_n\mid T)
\ \ge\ (d-m)\log q.} \tag{14}
\]

At least one observer value has at least `ceil(q^d / |O_n|)` compatible
current R states. If the final maps are affine,

\[
O_n=Gx+g,\qquad R_n=\Phi x+a,
\qquad \ker G\cap\ker\Phi=\{0\}, \tag{15}
\]

then **every feasible observer value** has exactly

\[
q^{d-\operatorname{rank}G} \tag{16}
\]

compatible current R states. The bound is sharp.

**Proof.** Injectivity makes the joint entropy of `(O_n,R_n)` exactly
`d log q`. Apply the conditional-entropy chain rule and
`H(O_n)<=log |O_n|`. Each observer fiber consists of distinct R states by
injectivity, and pigeonhole gives the maximum-fiber bound. In the affine
case the initial fiber is a coset of ker G, and Phi is injective on ker G,
giving (16). To attain the bound for `m<=d`, reversibly swap m selected R
coordinates with m initially blank observer coordinates, retaining the
other d-m R coordinates. Then O stores m independent symbols and exactly
d-m remain uncertain. QED.

**Accounting corollary.** If the full observer state is recoverable from the
retained h and T, then an injective complete carrier has `K_h={0}`. Otherwise
two initial states separated by K_h would give the same complete final
carrier. Thus a positive merger rank diagnoses either a genuinely
noninjective modeled evolution, omitted degrees of freedom, or an observer
state not actually represented by the proposed history. This is a precise
place to audit missing backreaction or discarded boundary memory. Logical
reversibility and the need to retain otherwise discarded information are
classical [S2]; equation (10) gives the step-by-step finite-field accounting
for this source-conditioned interface.

The memory capacity is a declared alphabet bound. Nothing in (14) identifies
q^m with an area, a black-hole entropy, a Hilbert-space dimension, a physical
temperature or a number of joules. Such an identification requires a further
physical source map. A one-symbol interface used d times can reveal d
symbols if O retains d symbols; a one-symbol **retained observer state**
cannot contain that full history for free.

## 6. OI-05: protected source coordinates can hide necessary reaction memory

Protecting the talisman's authenticated coordinate does not freeze its
conjugate variables or other reaction degrees of freedom. Write tau for the
fixed authenticated source history and Z for the remaining final T reaction
register. This distinction is necessary when applying a protected-coordinate
Hamiltonian or cotangent completion. Assume O and Z start in fixed states,
there are q^d possible initial R states, and the complete final map to
`(O_n,Z_n,R_n)` is injective at fixed tau.

**Theorem (exact source-reaction correction).** Under the same uniform
comparison weighting,

\[
\boxed{H(R_n\mid O_n,\tau)
=d\log q-H(O_n\mid\tau)-H(Z_n\mid O_n,R_n,\tau).} \tag{18}
\]

If O has at most q^m states and Z at most q^ell states, then

\[
H(R_n\mid O_n,\tau)\ge(d-m-\ell)\log q. \tag{19}
\]

For affine final maps `O=Gx+g`, `R=Phi x+a`, `Z=Lambda x+z`, define

\[
K=\ker G\cap\ker\Phi,\quad k=\dim K,\quad
i=\operatorname{rank}G,\quad u=\operatorname{rank}(\Phi|_{\ker G}).
\]

Then `d=i+k+u` and complete injectivity is equivalent to Lambda being
injective on K. In particular, conditional on any feasible pair `(O,R)`,
Z takes exactly q^k possible values. The apparent missing k symbols in the
O/R description reside in T's reaction register. They have not disappeared
from the three-sector carrier.

**Minimal completion.** For any specified affine O/R map, exactly k extra
finite-field coordinates are necessary and sufficient to complete it to an
injective map on the initial family. Choose k rows of Lambda that extend a
row basis of `[G;Phi]` to a basis of the d-dimensional dual space. Then
`[G;Phi;Lambda]` has full column rank; fewer than k rows cannot do so.
This is an abstract finite-state completion, not a derivation of its physical
Hamiltonian or positive energy.

**Proof.** Injectivity gives `H(O,Z,R | tau)=d log q`. Expand that joint
entropy as `H(O | tau)+H(R | O,tau)+H(Z | O,R,tau)` to obtain (18), and use
the two alphabet bounds for (19). In the affine case the initial fiber over
`(O,R)` is a coset of K. The joint map is injective exactly when Lambda has
zero kernel on K. Thus its image has dimension k, and the conditional uniform
law has q^k states. Rank-nullity gives `d=i+k+u`, while row-basis completion
proves the sharp minimal register statement. QED.

**Sharp physical-state accounting control.** Over F_q, start with O=0,
Z=0, and actual R=(x,z). Reversibly swap x with O and z with Z. The final
state is `O=x, Z=z, R=(0,0)`. The current R is completely known from O, even
though O has only one symbol and the initial R had two. The false bound
obtained by freezing all of T would demand one hidden R symbol. Equation
(18) gives the correct `0=2 log q-log q-log q`. The authenticated coordinate
tau can stay fixed throughout. This is a reversible coordinate permutation;
the missing state is an actual talisman reaction register, not a new world
created by the observer.

An even smaller control keeps O fixed, starts one reaction coordinate Z at
zero and one R coordinate at x, then swaps Z and R. The current R is zero,
O has acquired nothing, and Z carries the entire original x. This reaches
`d=1,m=0,ell=1` in (19). Swapping Z back into R later makes x observable;
a reduced model that silently dropped Z would falsely predict that recovery
is impossible. The probe includes both controls.

If Z later couples back to R, distinctions that were merged in the reduced
O/R model can become observable again. That does not contradict OI-02's
permanence statement: it adds precisely the boundary channel excluded by
that statement. In a three-sector application, the existence and capacity
of this channel must be checked before claiming that k directions are
physically irrecoverable.

## 7. Calibrated countermodels and source-sensitive checks

### A. Certain current reality, completely unknown original reality

Take no readout and `r_1=0` on R=F_q^d. Then `(i,k,u)=(0,d,0)`.
The current state is known exactly; no initial distinction was acquired.
Calling this an injective complete O/T/R evolution is false: all q^d
initial states have merged. A reversible swap into an accounted blank
observer/boundary register repairs injectivity by retaining those states
there. If that register is omitted, the repair has not been modeled.

### B. A record acquired and then forgotten

On R=F_q^2, read x and then z while leaving R fixed. The full transcript
identifies R. If the actual observer keeps only the last outcome z, then q
current R states remain compatible with its memory. Replacing the actual
one-symbol register by the two-symbol past history changes the instrument.
To realize forgetting reversibly, another accounted state must retain the
discarded x distinction. Keeping R unchanged does so, but it does not make x
accessible to the final one-symbol observer without another interaction.

### C. Hidden initial condition, retarded readout, complete factorial

Let `r_0=(0,z)`, and let the declared intervention be

\[
A_\lambda=\begin{pmatrix}1&\lambda\\0&1\end{pmatrix}.
\]

The delayed readout is `y_1=beta (1,0) A_lambda r_0=beta lambda z`,
where beta and lambda are independently set to 0 or 1. Its complete table is

| Read beta | Coupling lambda | Delayed report |
|---|---|---|
| 0 | 0 | 0 |
| 1 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 1 | z |

The signed factorial contrast is z. The initial direct read sees zero in
every case, but the actual hidden initial state becomes observable through
the coupling. Setting the hidden homogeneous term to zero or replacing A_1
by the identity predicts the wrong final cell whenever z is nonzero. This
is a causal finite-model interaction and a declared algebraic sign; it is
not evidence of quantum amplitudes or particle fields.

### D. Exact T calibration and a rank-blind source mutation

The probe uses the inherited original rational lanes

\[
g_n=15\left(\frac4{8n-7}-\frac2{8n-4}
-\frac1{8n-3}-\frac1{8n-2}\right),\qquad
T_n=16T_{n-1}+g_n,\quad T_0=0. \tag{17}
\]

At the finite tested clocks every denominator is nonzero modulo the declared
prime. Reduction is therefore a well-defined ring map on the localization
`Z[S^(-1)]`, where S is generated by those tested denominators; it is not a
ring map from all of Q to F_q. These T readouts
enter the known affine offsets in (2)--(3). A different offset produces
different source-conditioned reports while leaving all ranks unchanged in
the fixed-policy control. Thus interface rank cannot authenticate the
talisman's source or its distinguished boundary. Equation (17), its zero
initial state and actual offsets must remain in the receipt. This finite
control proves no digit-frequency or normality claim.

### E. Frame, bandwidth and branch controls

Invertible changes of R coordinates and output basis transport C, A, Phi
and their offsets and preserve i, k, u, gamma and epsilon. The probe compares
these transported predictions with raw ones. Changing an interface's rank,
deleting an earlier record, selecting an action before its prerequisite
outcome, or erasing an affine source offset is not such a gauge change.
Adaptive history fibers must be reconstructed separately; stacking equations
from mutually exclusive branches fabricates information that no observer
received.

## 8. Provenance, what is extended, and what remains open

The repository already proved simple factor-through/quotient criteria,
source-aware behavioral equivalence, minimal observable Krylov realization,
Schur/retarded memory and finite observation-rank tests. This packet does not
claim these as new. Relevant predecessors are:

- `research/2026-10-19/MINIMAL_REPAIR_AND_ACQUISITION.md`: beliefs carrying
  original and current state, including destructive acquisition.
- `research/2026-10-22/SPECTRAL_BOUNDARY_SOURCE_RIGIDITY.md`: minimal
  observable realization, not recovery of a full hidden physical graph.
- `research/2026-10-23/SOURCE_FAITHFUL_OBSERVERS.md`: behavioral quotient,
  strong lumpability and source/observer authority.
- `research/2026-11-16/defect_window_tomography/README.md`: ordinary linear
  observability, signed correction and identical-shadow countermodels.
- `research/2026-11-18/null_memory_control/THEOREMS.md`: retained-memory and
  intervention laws must be preserved in a genuine null control.
- `research/2026-11-20/observer_headed_yoneda_gps/THEOREMS.md`: joint head
  rank, target descent and declared observation frames.
- `research/2026-12-06/interferentia_actio/INFORMATION_ACTION.md`: the fixed
  target information chain explicitly excludes moving carriers, forgotten
  evidence and interventions from its simple conservation reading.
- `research/2026-12-09/principia_influence/paths/INFLUENCE_AND_MEMORY.md`:
  exact projected dynamics with its necessary hidden initial term.

The extension here is the **pathwise adaptive split** of a changing current
state's ambiguity into acquired rank, permanently unrecorded initial merger,
and remaining current ambiguity, with the exact update (10), supplementary
register cost (13), complete-carrier capacity audit (14)--(16), and necessary
source-reaction register correction and minimal completion (18)--(19). It makes
the earlier fixed-target restriction explicit rather than identifying a
changing R target with its initial state.

| Claim | Status and scope | Next verdict-changing test |
|---|---|---|
| OI-01 | PROVED LOCAL; causal affine fibers, not an arbitrary nonlinear inverse theorem | A proposed adaptive source map violating a branch equation |
| OI-02 | PROVED LOCAL; exact rank/nullity balance and permanent merger under the declared interface | An omitted state/channel that makes K recoverable |
| OI-03 | CLASSICAL COUNTING / PROVED LOCAL specialization; sharp abstract labels, no acquisition oracle | Construct lawful target readouts meeting the lower bound |
| OI-04 | CLASSICAL ENTROPY / PROVED LOCAL specialization; injective complete carrier and declared finite memory | Account every physical degree, then test the actual memory bound |
| OI-05 | PROVED LOCAL from classical chain rule and rank completion; protected readout does not freeze reaction memory | Identify and measure the actual T reaction channel; omit it and the sharp swap control fails |
| Resetting current R proves original-state acquisition | REFUTED in the specified finite model | No-read/reset example A |
| A past full transcript equals an arbitrarily small retained register | REFUTED in the specified finite model | Two-read/last-register example B |
| Rank alone authenticates the T source offsets | REFUTED in the specified finite model | Exact source-offset mutant D |
| A protected T readout implies no T reaction memory | REFUTED in the specified finite model | The reversible O/Z/R swap in OI-05 |
| This finite interface yields a gravitational area law or pi normality | UNVERIFIED; no such inference is supplied | A physical capacity-to-area source map, or a selected-source arithmetic estimate |

The finite field gives exact cardinalities and avoids uncalibrated numerical
rank. It does not establish robustness under noise, a continuum metric,
physical laws or source identification outside the declared family. The next
constructive target is a physically specified, source-authenticated interface
whose retained record, reversible completion and independently measured
coupling determine these ranks or a stable analogue. That would connect
operational encoding to an actual carrier rather than fit one after the fact.

### Primary references

[S1] C. E. Shannon, *A Mathematical Theory of Communication*, Bell System
Technical Journal 27 (1948), 379--423 and 623--656, especially discrete
conditional entropy and its chain rule. Publisher DOI:
https://doi.org/10.1002/j.1538-7305.1948.tb01338.x . Original-paper scan:
https://academicweb.nd.edu/~powers/ame.20231/shannon1948a.pdf .

[S2] C. H. Bennett, *Logical Reversibility of Computation*, IBM Journal of
Research and Development 17 (1973), 525--532.
https://doi.org/10.1147/rd.176.0525 . Publisher record:
https://ieeexplore.ieee.org/abstract/document/5391327 . We use the classical
logical-reversibility distinction, not a thermodynamic work bound.
