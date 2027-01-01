# Ascensio V · The selected source

[Finite observer review](v/OBSERVER_REVIEW.md) · [BBP aperture comparison](v/PI_REVIEW.md) · [Paid Collatz review](v/COLLATZ_PAID_REVIEW.md) · [Signed Weil and RM-05 review](v/WEIL_REVIEW.md)

**Campaign plan** · Research intake through [#1246](https://github.com/femboy2112/SUCC/pull/1246) against [Ascensio IV](https://github.com/femboy2112/SUCC/commit/52ae61d28721afcf42dc6316aaab008d1ef2da91). The intake records draft work as of 2026-12-31. The [reviewed ledger](LEDGER.md) and its cited audits continue to govern theorem status.

**Which differences between histories survive the observations we can actually make, and what does one selected history do with those differences over time?**

Consider $195\to293\to55$ and $1041\to781\to293\to55$. The last arrow agrees. Only one history has paid for the older ternary clock. Its return starts at 293, while the first history's return starts at 195. The [resulting scale bounds](v/COLLATZ.md) give a concrete way to falsify the claim that observing the last arrow suffices.

This is the organizing problem of **SUCC × FUCC ∼ CUCC**. An exact decoder tells us what information an observation retains. Determining how often that information appears or how much it costs over an entire trajectory needs a further estimate on the authentic source.

## Start here

1. Open the [integration guide](../integration/ascensio_v/README.md). Pin the live main and donor refs. Reconcile the 109 incoming PR comparisons and 12 candidate tips against actual Git history. Preserve the previous 119 origins.
2. Run [the independent probes](../integration/ascensio_v/REPLAY.md). Read the [observer construction](#one-theory-of-a-lawful-observation) below and the research pages in the table. Use existing modules and declarations before adding new ones.
3. Work through the [research queue](#one-research-queue) and four proposed PRs in the integration guide. Check the archive, reconcile active claims, test the cross-branch arguments and certify the resulting tree. Keep the open boundaries explicit.

| Workstream | Next decision | Decisive control |
|---|---|---|
| [π in base 16](v/PI.md) | Can a paid coarse descendant observation reduce the residual in OT-08? | A fine near-return screen misses 450 of 516 selected residuals on the first fixture. |
| [Collatz](v/COLLATZ.md) | Recover the paid return scale, then control gross refill between events and the live-free cases. | The same final arrow has two different legal histories. Remove the clock guard and the scale claim fails. |
| [Native Weil form](v/WEIL.md) | Carry the invisible mixed terms through a signed extension and audit the finite-to-continuum step. | A zero diagonal with a nonzero hidden cross term defeats a scalar Schur check. |
| [Objective observer](../CUCC.md) | Give a common lift or exhibit the smallest missing operation. | All proper marginals of parity triples can agree. |
| [Geometry and EHHS](../frontiers/GEOMETRY_EHHS.md) | Specify the preparation, paid channel, recovered algebra, phase and independent factors. | Compare coherent and dephased preparations on the same reported data. |

**Status convention.** A main ledger verdict applies only on the declared domain. Draft proofs must be checked against their source pins. An observed finite replay establishes implementation behavior on its fixtures. The proposed deductions below are review targets. Named Lean declarations determine formal coverage. No headline conjecture changes status in this plan.

## One theory of a lawful observation

Read the [categorical atlas](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/CATEGORICAL_OBSERVER_ATLAS.md), [CUCC](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/CUCC.md), [genealogy](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/integration/main_xxxii/MATHEMATICAL_GENEALOGY.md) and [AO-1 through AO-5](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/ascensio/OBSERVERS.md). The kernel-pair idea predates the name CUCC. Reuse `formal/EODCS_CausalDescent.lean` and the Ascensio files before adding declarations.

### What the three names mean

Let $R$ be a common domain of lawful marked histories. Each record identifies the source, version, preparation, clock, action, basis, orientation, precision, cost, boundary data, raw observations and signed carry. Record unavailable outcomes explicitly when availability is observable. Keep predictions and counterfactual interventions separate from performed observations.

- **SUCC** is the successive realization. A word of legal operations takes an actual source through ordered states. Concatenation must respect the intermediate state and its marks. Positive steps form paths. Inverting a path in a groupoid is a reconstruction operation that may require a witness.
- **FUCC** is a reciprocal report of the same history. It can be a pullback on functions, a set of admissible predecessors, a Fourier character bank or a posterior under a specified law. These have different types. A lossy pushforward, its adjoint and an inverse do not automatically coincide.
- **CUCC** records which combinations have a shared witness and which distinctions they retain. For reports $s:R\to S$ and $f:R\to F$ the precise reading of the slogan in sets is

$$
 C=\operatorname{im}(s,f)\ \cong\ R/(\operatorname{Eq}s\cap\operatorname{Eq}f)
 \ \hookrightarrow\ S\times F.
$$

Here $q:R\twoheadrightarrow C$ is the coarsest common refinement. Every function constant on its fibers factors uniquely through it. For partial reports over a shared base, the corresponding map into the fiber product is onto exactly when every compatible pair has a common lift. The stronger group-theoretic matched-pair interpretation requires actual mutual actions and coherent factorization. Reserve it for examples with those laws proved.

A transformation $a:R\to R'$ descends to $C\to C'$ exactly when $q(r)=q(r')$ implies $q'(ar)=q'(ar')$. Check enabledness and successors for partial actions. A failed square needs two explicit histories, a missing mark and a repaired or provably insufficient aperture. In a topological statement also check the quotient topology and continuity. For $I\subseteq J$ on one common domain, restriction $C_J\to C_I$ is surjective and can identify distinct reports. The realized joint image embeds into the compatible tuples. Pairwise full parity projections still miss half the triples. The coherent point $-1\bmod 2^k$ need never come from a natural number. The ideal complete observer distinguishes everything reachable by the declared probes and continuations. Separating those classes, having a physical joint sensor, and realizing every inverse-limit point are three different assertions.

### A common executable question

For a finite family, a prescribed operation or future report $g$ and an observer $q$, compute

$$
 d(g\mid q)=\max_{c\in q(R)}|g(q^{-1}c)|.
$$

On a nonempty finite source, $d=1$ exactly when $g$ descends. With a helper that knows the realized history and a decoder that already knows $q$, the exact worst-case auxiliary alphabet has size $d$. One fiber forces the lower bound. Enumerating its distinct outputs locally in each fiber gives an encoder and decoder with that many symbols. The fixed-length bit cost is $\lceil\log_2 d\rceil$. This counts side information. It does not supply an affordable causal method to obtain it.

**Proposed synthesis.** Apply this to full response tables of all legal continuations through depth $t$ including availability. Use a fixed finite action menu and refine by the first distinguishing action. On a finite deterministic system, split a block whenever a reported output, enabled action or successor block differs. Each strict refinement increases block count. Stabilization therefore gives the coarsest future-stable refinement. Store one shortest distinguishing continuation per split. On unbounded arithmetic histories report the tested depth and unresolved fibers. Compare with restricted Yoneda detection, #1208’s side index, #1209’s acquisition rank, #1211’s decoder and #1222’s hidden signed direction before claiming novelty.

A useful acceptance test is to ask for the smallest extra mark that changes a verdict, then remove it. The π case needs the actual origin, winding and completed shift. Collatz needs the paid clock and the return start. Weil positivity needs all signed mixed terms with invisible directions. A common implementation can produce witnesses for each case without asserting a theorem transfers between problems.

### From the ℕ rail to operators

Write a finite marked source as the formal sum $\sum_n a_n\delta_n$. The labels include multiplicity, order and units. The empty past records zero accumulated history. It can still have a nonempty set of legal continuations. Maintain the distinction between a generator, a formal linear combination and a realizable positive path. In the Collatz chart $x=2z+1$ is the odd atom. In BBP the four signed forces are separate lanes. In the Weil chart the coefficients at prime powers have a prescribed normalization. “`J*0`” does not authorize switching those meanings silently.

For a zero-padded shift $L$ with $L^{N+1}=0$ over a characteristic-zero field, the chronological Gamma operator is

$$
 G_s(\rho,L)=\sum_{j=0}^{N}\binom{s+j-1}{j}\rho^j L^j.
$$

Multiplication of truncated binomial series gives $G_sG_t=G_{s+t}$ and inverse $G_{-s}$ for a fixed rate and shift. A lawful intertwiner of shifts also intertwines these polynomials. A finite inverse recovers the supplied lanes, never a forgotten decomposition. Reversing direction changes the shift and requires the other endpoint. Passing to a paid prime mask requires checking the kernel-pair test again. Distinguish chronological Gamma, Euler’s gamma function, its log derivative and an actual gamma-distributed law by type.

For a marked affine step $P y=H x+C$, composition in chronological order gives $(P_1P_2,H_1H_2,H_2 C_1+P_1C_2)$. Retain the path, divisibility, both endpoint addresses, signed frame corrections and every raw denominator. A solenoid quotient can erase the very integer translation that identifies the source. Use [AX1–7](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/ascensio/AFFINE.md) and [AS-5](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/ascensio/WINDOW.md) for the cost of representation changes. A fixed-operator spectral limit cannot silently follow growing conductors.

### The newer branches as operations on this one object

| Operation | Source and contribution | What must remain visible |
|---|---|---|
| Change the observer | #1195, #1222, #1225. Differential of a smooth report, finite differences on integer arrows, Chebyshev and signed chirality | Local rank may miss a distant branch. A bit resolving the next sign need not close every future. Keep integer and real topologies separate. |
| Resolve a boundary | #1224 → #1227 → #1230. On the stated fixed support the remaining contact dimension is $\max(0,h-q-L)$ under the independence hypotheses. Complementary projectors $K=I-P,L'=I-Q$ have $[K,L']=[P,Q]$. | A commutator can factor through joint inputs and land in the joint blind space. Store both orders, unwrapped outputs, pivot conditions, integer seam and a detector of the output. Noncommutation alone cannot certify entanglement. |
| Attach a law | #1205 → #1207 → #1209. Forward and reciprocal conditionals of the same joint law on positive support. Under regularity and a fixed observation channel, Fisher loss is the conditional score variance. | Declare prior, null fibers, performed intervention and any channel derivative. An expected posterior budget does not bound one chosen orbit. A recombination of existing statistics need not increase experimental rank. |
| Decode a history | #1204/06/08/10 alongside #1209/11/13/14/16. Offset and word reports can be joined on a common source. On the ordered co-terminal cover, $u+v,u-v$ invert with matching parity. | Store the ordered cover, antisymmetric tape, integer carries and exact cost of the next query. A finite congruence bank can admit different futures. Spectral recombination cannot create extra precision. |
| Observe a changing partition | #1192, #1199, #1200, #1212. Riemann–Zappa measures marked pair changes by lag, shell and epoch. Signed net change can vanish during positive activity. | For a binary membership indicator $b_t$, keep both $\sum\Delta b_t$ and $\sum\lvert\Delta b_t\rvert$ on the same pairs. Price entries and exits at moving boundaries. Retain the actual shell weights. The Dirichlet construction has no automatic Euler product. |
| Realize a prepared model | #1199, #1201–04, #1206. Carry-dependent ranks, erasure trees, reconstruction, Rényi cuts, phase-sensitive codes and bridge motion. | Specify state preparation, independent factors, logical algebra, entropy order, cut capacities and recoverable inputs. Compare Bell and dephased preparations, identical coarse spectra with unequal reconstruction, and a collapsed conductor. No physical ER=EPR, gravity or radiation inference. |

**Implication for Nous.** A useful lesson is to ask which operation splits the highest-cost unresolved fiber on a held-out source. Log what was available before choosing it, prediction, recovery, cost, counterexample and later transfer. Test the case where individually useless reads become jointly decisive. Keep the negative RZ clock transfer from #1207/#1209. This is a proposed experiment. The SUCC cleanup does not authorize changing Nous.

### A concrete implementation contract

Start with [cucc.py](../../observational_succ/cucc.py) and [ascensio_observers.py](../../observational_succ/ascensio_observers.py). Use `Context`, `CouplingSheet` and `JointFamily` for source marks and joint reads. Use `MarkedPath` for lawful affine histories. Extend an existing type if a feature is missing.

| Query | Required output | Hostile check |
|---|---|---|
| Does an operation descend? | Induced map and its domain, or two equal reports with different outputs or enabled actions. | Delete the word, switch the source or silently move an endpoint. |
| What changes under refinement? | The actual split of each old fiber, a separating continuation, earliest epoch, price, and residual alternatives. | Use an unavailable read, allow an unpaid next digit or glue independently sampled marginals. |
| Which carries survive? | Before and after marks, signed lanes, frame change, exact reconstruction or an explicit lost coordinate. | Sum lanes before inversion, suppress winding, or swap a chronological and a spectral operation. |
| What is learned? | The affordable menu before the read, the chosen read, its prediction and holdout result. | Include a known wrong model that matches every training report. |

Implement and compare against literal enumeration on small sources. Check identities, restriction triangles, partial domains, composition and solver-independent mutant witnesses. State precisely when the helper can construct the side information at the required time.

## One research queue

| Priority | Deliverable | Pass | Fail or unresolved |
|---|---|---|---|
| 1 | Witness-preserving observer API over existing `CouplingSheet`, `JointFamily`, `MarkedPath` and Gamma | Emit a common lift or a pair of colliding histories, exact missing mark, cost, and replayable distinction. Test triples, partial menus and data-dependent availability. | Matching names, product marginals, a free future read or a hidden basis change fail. No accessible test means unresolved. |
| 2 | π tag-refinement theorem and RD residual table | Prove the exact information price. Restore both orientations and prime weights, then bound a real subclass or falsify a candidate with a surviving family. | A low same-descendant count alone leaves the omitted charge unpriced. Keep OT-08 open. |
| 3 | Paid-live theorem and complete interval ledger | Jointly replay the two histories, the 47-toll witness and silent cases. Check the proof independently, including event boundaries. | Contradiction on an authentic paid history refutes the lemma. A bound only on live events leaves the other cases open. |
| 4 | RM-05 audit and mixed-term verifier | Independently verify residual arithmetic, source dictionary and tail transfer. Show that the mutation fails. | Float-only evidence, interval overrun or an unsupported continuum transfer blocks a status upgrade. |
| 5 | Geometry and knowledge acquisition | A declared channel predicts a fresh read or distinguishes two prior aliases on held-out data. A prepared-state claim lists a preparation and a phase-sensitive test. | Moving priors, hidden labels, repeated evidence, or the same marginals with a different state remain separate negative controls. |

In every result table separate the observer’s ability to distinguish candidates from whether the candidate set contains the true source. Report contact, accessible probes, provenance families, shared dependencies, unresolved pairs and scope separately. For a proposed interaction of two interventions require all four factorial cells. For a phase comparison record the transport, sign, lag, orientation and winding. For any held-out source keep its data out of selector design. A repeated calculation using the same code is a replay. A different implementation checks arithmetic, while a new source family tests transfer.
