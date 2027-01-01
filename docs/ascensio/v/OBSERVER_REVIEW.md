# Ascensio V · Lift, descend and price a finite report

The domain is a finite nonempty set of lawful marked records. Each record has a source, version and basis. A common lift for the displayed coordinate tuple is a record with all those coordinates. The finite implementation uses [CouplingSheet](../../../observational_succ/cucc.py) and [JointFamily](../../../observational_succ/ascensio_observers.py). [AO-1 and the objective observer](../OBSERVERS.md) · [Campaign](../ASCENSIO_V.md)

## Exact cost of a target split

Let \(q:R\to C\) be an observation with \(C=q(R)\), and \(g:R\to T\) be a target. In each fiber of \(q\), group its records by their target value. The observation suffices exactly when there is one target group in every fiber. If there are two groups, their representative records give an equal report and different targets. All records in a target group remain explicit witnesses.

Let \(d=\max_{c\in C}|g(q^{-1}c)|\). With a helper who knows the realized record and a decoder who knows \(q\), any correct auxiliary alphabet must have at least \(d\) symbols. Choose a representative of each target group in a maximal fiber. The encoder must assign distinct symbols to these representatives because their receiver reports agree and their targets differ. Conversely enumerate the target groups of each fiber starting at zero. Send the index of the realized group and use the receiver report to interpret the index. This gives exactly \(d\) symbols and fixed-width bit cost \(\lceil\log_2 d\rceil\). The construction assumes enough helper access to determine the target group. [Zero-error channel with a restricted helper](../../../observational_succ/interobserver_channels.py)

Two-coordinate parity projections can give every compatible pair, even when the full triple has no lift. For even parity the tuple \((1,1,0)\) lifts and \((1,1,1)\) does not. No independent product of the marginals certifies that third coordinate. The [Lean file](../../../formal/AscensioSelected.lean) proves the two-report collision obstruction and injectivity on chosen target-group representatives. Its paid-return rank theorem assumes the signed carry and lower scale inequalities explicitly.

## Continuations, availability and cost

A finite deterministic machine declares a menu, enabled moves and their costs. At depth zero compare the marked output. To refine at depth \(t+1\), use the old output and, for every declared action, its availability, cost when enabled and the depth-\(t\) block of its successor. Induction on word length shows that two states remain together precisely when all such observed continuation traces agree through that depth. Each proper split increases the number of blocks up to the number of states. A stable round is closed under future moves, and every future-stable equivalence preserving the marked output refines it.

The replay uses the existing [future-safe quotient](../../../observational_succ/future_safe_quotient.py) and checks the quotient by literal enumeration on the fixture. Two histories with the same initial report differ after a one-step inspection priced at 8. Preparing both costs 2 each. The next read is available in only one prepared state and costs 3 there. The least separating budget is 5 under the declared availability interface. Each successful move is a performed mark in that trace. Treat a reported refusal as evidence only if the channel actually supplies that distinction.

Use of [MarkedPath](../../../observational_succ/marked_affine.py) and the declared signed Gamma lanes reproduces the two Collatz words ending at the same last arrow. Their unreduced affine carries are 5 and 53. Gamma inversion recovers exactly the delivered lanes on their marked domains. The observer test does not infer a law of the selected starting integer from finite candidate coverage.

## Prepared-state phase control

On the declared \(|00\rangle,|11\rangle\) support, the coherent, dephased and opposite-phase density matrices share the same diagonal populations. Prepare each one independently under the model. A two-sided \(X\otimes X\) read gives expectations \(1,0,-1\). The other three cells of the \(Z/X\) by \(Z/X\) comparison give \(ZZ=1\) and \(ZX=XZ=0\). The phase-sensitive read is jointly supplied, and a reduced state or a squared transition strength cannot identify its sign. The same predeclared read on a separate model with populations \(16/25,9/25\) gives \(24/25,0,-24/25\), including the sign that the native squared strength discards. Both controls use two tensor factors and one prepared joint pair. Physical preparation, calibration, independent production of additional pairs and gravitational response remain separate obligations. [EHHS packet #1204](https://github.com/femboy2112/SUCC/blob/265bdcb7928231e8804c3e0daaf8691cd8ce4044/research/2026-12-31/principia_horizontum_geminorum/README.md) · [Geometry frontier](../../frontiers/GEOMETRY_EHHS.md)

~~~sh
PYTHONPATH=. python docs/integration/ascensio_v/observer_review.py
lean formal/AscensioSelected.lean
~~~
