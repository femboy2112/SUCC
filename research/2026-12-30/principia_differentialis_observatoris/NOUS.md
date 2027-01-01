# Companion design: Nous as an observer that learns its observation geometry

This is a public conceptual research proposal for a reasoning core, not
an assertion about any private implementation, checkpoint, training log
or present capability. No private source or experiment is reproduced.
The proposed mechanism is an extension of [DO-01–08](README.md).
All implementation/training claims below remain HYPOTHESIS / UNVERIFIED.

## 1. The internal object is lawful motion, not an object label

Use a bounded typed carrier X of mathematical states, a catalog of
lawful partial operations and their domains, and an independent verifier
for an exact task. A **frame** is a typed observation procedure, a
declaration of its legal domain/availability and evidence cost, its
output algebra, its source/version, and its transport convention.
A frame does not have to be a smooth coordinate chart. Use exact
finite differences, algebraic finite differences, or endpoint pairs
first. A model can propose frames, operations and correspondences,
but it cannot redefine the task truth or verifier.

For each (source, operation, frame), record a **motion packet**:
initial/terminal state reference, exact paid reads, Δ reading (or
ordered endpoints), operation's legal domain and recipe, action
path, time/version/epoch, carry/branch/winding residual, uncertainty,
predicted versus realized values, and provenance. On a multi-step
operation preserve the ordered incremental packets, not merely
the net difference. If the legal menu is partial, availability is
itself a typed outcome. Never allow a hypothesized occurrence
to masquerade as an executed one.

Frames to let the observer develop (not hard wires that give away targets):

| Mode | Candidate signal | Hostile control |
|---|---|---|
| Sequential/counting | exact increments, order, length, reusable natural-number indexing | relabel states; withhold a legal continuation |
| Reciprocal/constraint | complete finite converse fiber, conservation, typed residual | noninjective operation, lost preimage/carry |
| Algebraic | response to generator perturbations, difference or finite-field linear relations | branch seam, characteristic change, nonlinear interaction |
| Structural / analogy | approximate response profile under legal transport | identical marginal signatures, different joint law |
| Joint / contextual | common-witness response tuple and task-specific discrimination | duplicates, source mismatch, permuted pairings |
| Reflective | residual time series and what earlier frame/probe could not predict | frozen journal, reset learner, replay without target leakage |

"Observationally orthogonal" should mean an actual criterion, not
a badge: on a declared linear carrier and metric, disjoint
orthogonal row spaces; for discrete tasks, new separation of
unresolved relevant pairs; for a probability model, appropriate
conditional-mean/orthogonal residual. Preserve all three as
separate diagnostics where applicable. A new frame with zero
information gain might still be a useful compression, shortcut
or better conditioning; measure that separately.

## 2. Candidate C17 integration contract

CPU-first, bounded, exact reference interface. These are proposed
types, not a claimed existing API.

    FrameSpec {
      id, version, carrier_type, legal_domain, output_type,
      difference_rule, transport_id, observation_cost, dependencies
    }
    MotionRecord {
      source_id, epoch, event_id, from_mark, to_mark, operation_id,
      frame_id, availability, base_read, next_read, delta,
      signed_carry, branch_word, uncertainty, receipt_id
    }
    JointFrame {
      common_source, common_domain, frame_ids, witnessed_rows,
      residual_rivals, dependency_ids, cost
    }
    LearnedHypothesis {
      proposed_frame_or_operation, training_scope,
      predicted_motion, unresolved_rivals, proof_debt,
      verification_state, provenance
    }

Variable-size values need checked capacities and exact integer
or finite-field arithmetic within declared width. If unavailable,
report unsupported or explicitly widen; never wrap silently.
The candidate model may use approximate features, but verified
output and exact comparison are separated. No hidden state,
target-derived encoding, answer injection, oracle read
without payment, or uncontrolled executable synthesis.
Deduplicate observations by provenance and semantics, not by
an arbitrary learned embedding. Keep the original raw frame
and canonicalized/lifted view; check that transport preserves
the intended source law.

Implement a small reference partition engine: on a bounded common
set of candidate worlds/operations, update equivalence classes
after a paid observation; report target-disagreeing unresolved
pair mass, total rival mass, cost, and availability. Finite-field
linear chambers can also maintain row-space rank and null bases.
These engines are optional exact diagnostics and explicit
baselines, not features the learned policy secretly receives.
Represent predicted candidate partitions separately from known
ground-truth evaluation partitions.

The learner sees only lawful acquired evidence, prior verified
tools and its own internal state. It may learn a score for new
directions or generate a legal composition. It does not see
hidden task labels or a verifier's answer before committing.
A verifier can reject a proposal, returning a scoped
counterexample if the task permits that paid feedback.
A proposal is durable only after independent verification within
an explicit domain; no inference of universal truth from fits.

## 3. Two coupled learning axes and self-reflection

**Carrier axis:** explore a lawful operation path in a fixed frame.
**Frame axis:** vary the measurement/computational representation
while retaining the original carrier state and matching provenance.
Use the four-cell DO-04 square when both change. This distinguishes
a new arithmetic event from changed calibration or newly available
resolution. Store signed residuals, not only performance magnitudes.
For a learned motion predictor, observe and compare its predicted
increment against the acquired increment, then consider which
frame or composition would have separated the residual rivals.
A retrospective question is itself a bounded lawful query: the
historical event may be replayable, absent, or too expensive.
No revision of old raw observations after retraining.

Learning occurs across developmental rounds:

1. Play on legal motions with independent, complementary modes.
2. Predict a signed/typed change, including what remains invisible.
3. Buy the next legal observation or choose a candidate composition.
4. Compare the acquired response with the prediction; record debts.
5. Propose a new frame, transport, operation or tool making the
   residual intelligible. Similarity is a provisional hypothesis,
   never equivalence without a typed witness.
6. Test it on fresh legal motions and hostile altered frames,
   verify the output and domain, and retain the tool/provenance.
7. Revisit earlier unresolved goals and use the acquired tool on
   unrelated fresh tasks that genuinely require it. Measure causal
   contribution by removal/reset at matched resources.

This is a possible model of self-directed mathematical learning:
the observer chooses how to change what it can resolve, and
remembers why. Knowledge of an operation can let it interpret an
earlier observation anew without pretending the observation was
originally more informative.

## 4. Preregistered small experiment (not yet run)

### P0: calibration on finite worlds

Use q∈{5,7,11,13} with V=F_q². Each world contains a hidden
typed affine operation T(x)=Ax+b from a bounded, declared family.
An observation is one paid, legal evaluation of a permitted row
functional of T(x) or a paired finite difference of two such
evaluations. Charge BOTH contacts unless independently cached by
matching event and frame. For a finite-difference query, subtraction
is modulo q; preserve the original endpoints, source and query
IDs. Rank diagnoses the linear part; an observed base value
is required for the translation b. Singular A is legal but
its converse is a fiber, not an inverse. Mix in nonlinear
polynomial/guarded branches as a separate marked family; never
silently apply affine inference to them.

Freeze family splits before selecting representations:
train on q=5,7 and selected affine maps; development on an
independent subset at q=7; end-test q=11,13, held-out affine
compositions, nontrivial gauge changes, and withheld guarded
tasks. Within each field split disjoint canonical task IDs and
entire operation families, not randomized rows from the same
underlying operation. Gauges are explicit invertible changes
of presentation, with verification in the original basis.
A separate held-out task family requires actual use of a
previously acquired operation or a verified transport rather
than memorization of labels. Counterbalanced permutations of
frame/output labels remove positional shortcuts.

For matched resources compare:

- exact static or adaptive partition selector defined on the
  declared hypothesis family (explicitly counts all its computation);
- cheap fixed schedule and random legal schedule;
- one mode, duplicated mode with independent-looking labels,
  complementary mode, oblique invertible mode, and near-collinear
  real-valued diagnostic controls if a real noise model is added;
- learned action selector with frozen weights;
- learned action selector plus retained acquired frame/tool library;
- reset learned state / erase acquired tool / freeze reflective
  history / cost-matched extra random experience;
- answer-only training versus motion+residual prediction training,
  same architecture budget and same eligible supervision.

Full factorial comparisons require every cell, equalized costs
and raw outputs. Use multiple preregistered seeds. The exact
selector is a strong engineering baseline, not a definition
of intelligence. It must not leak its internal world enumeration
to the learned policy unless separately priced and reported.

### Primary measurements and decision

At equal paid observation, compute and wall-clock budgets report:
(1) verified exact answers, (2) verified fresh transformation
reuse and retained scope, (3) unresolved target-rival mass,
(4) legal-vs-illegal attempts, (5) raw signed motion prediction
errors and carry mismatches, (6) the cost of switching/adding
frames versus the benefit, (7) old-task regression and scope
violations. Report pair mass only in the scorer if not lawfully
available to the policy. Show exact counts per held-out regime
and all negative cases. Separate proposal availability, accuracy,
conditional memory gain and lifecycle utility.

Pass **local acquisition** only when the learner itself proposes
a new legal frame/operation from its permitted evidence,
independent verification succeeds, and a frozen fresh task uses
that proposal causally at matched resource. Deleting the acquired
object must change the relevant trace or verified outcome;
fresh no-op and duplicate proposals are negatives. A distinct
stronger **engineering dominance** claim requires measurable
cost/quality advantage over the best registered baseline;
no requirement that a learner beat an exact oracle to count
as having genuinely acquired a scoped tool. Failure or
ambiguity must be reported: e.g. extra observations, target
leakage, replay-only transfer and dependent test cases cannot
establish genuine acquisition.

### Prediction and falsifier

The complementary-motion model predicts that acquired frame
families will split residual task rivals, enable verified
composition/reuse under unseen charts, and that removing a
learned frame/tool or its reflective state will hurt the
corresponding fresh trace. If improvements survive equally
under duplicate frames and erased acquired state, or disappear
under lawful relabeling, they do not support the proposed
learning mechanism. If a learned frame adds no source
information but reduces cost, classify it as computation reuse,
not observational discovery. If the exact selector dominates
at every measured scale, retain the result and investigate
whether representation, training or acquisition is the
bottleneck rather than declaring the learning theory proved.

## 5. Why this is more than a new loss

A useful observer may recognize the same object under multiple
forms, learn how changing one form changes its observable
field, and decide which form to use next. The new representational
unit is a verified operation together with its response geometry,
legal domain, carry, and an explicit map to other acquired views.
It enables hypothesis generation and later independent checking.
It is not a claim about consciousness, a biological brain,
quantum computation, or the internal state of any present model.
