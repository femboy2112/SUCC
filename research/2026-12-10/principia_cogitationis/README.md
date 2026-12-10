# PRINCIPIA COGITATIONIS — Gedanken: typed thought experiments and reality-respecting distillation

2026-12-10. Author's proposal: a general typed language for Gedankenexperiments, from Einstein's train/lightning and the light-speed car/headlights to abstract arithmetic, quantum, causal and philosophical experiments. The language should systematically decompose a narrative into its distilled, reality-respecting truths, preserving the observer's access and the conditions under which each conclusion holds.

**Future project name: Gedanken.git.** The author intends to create that compiler repository later. This packet lives on SUCC.git to develop the theory and use it on current SUCC goals. No new repository, production compiler, dependency, external publication, merge or release is authorized by this note.

Additive child of Diagrammatica #843 at 597866901505d203d1b017b3a232c55279559b03. Read-only live donors Compressionis #844 at ef541fee53af74dcc36061edb1fc7104e0b58415, Spectroscopia #846 at 351831bd79cd31f4bb8fc25ed69a600f5ef42ba7; direct prior gedanken Talisman #746 at 3053fb9dde1c886f6a20cdf0a7bcaa0c66b13a1a and GENIE #57 at b877743765df31e889afce1e2f023c87e674e823. Other foundations: docs/FOUNDATIONS.md, docs/OPERATIONAL_TRIANGLE.md, observational_succ/source_lambda.py, the existing finite Graph QM bridge, source-map and target descent theories. See LINEAGE below. Sibling histories are not merged.

## Design decision

Gedanken is not a universal physical theory or a simulator with an omniscient narrator. It is a domain-independent reasoning language for constructing candidate realities, specifying lawful experiments, checking what observers can access, and returning proof, countermodel, or unresolved obligations.

    narrative -> typed scenario -> admissible histories -> legal interventions
              -> reports -> scoped derivations -> distillation certificate

Use different types for event, observation, report, prediction, hypothesis, proof, actual evidence, coordinate chart and intervention. A model-internal derivation must never authenticate the actual carrier by itself.

Core reasoning:
- What worlds satisfy the setup?
- What follows in every such world, or in only some?
- What can a specified observer recover, given its actual retained record?
- Which assumptions, measurements or source maps are load-bearing?
- What rival or accessible probe can change the verdict?

## Contents

- SEMANTICS.md — base syntax, formal judgments, theorem proofs, observer and intervention semantics, limits and distillation.
- EXAMPLES.md — Einstein train, headlights, GENIE, Bell states, causal intervention, selected BBP proof-gedanken, delayed hidden memory.
- COMPILER.md — architecture, higher notation, proof certificates, integration and future Gedanken.git handoff.
- VALIDATION.md — executed tests, scope and acceptance gates.
- gedanken_probe.js / receipt.json — standalone finite Boolean AST, exhaustive model checking, countermodels, minimal assumption cores, observer fibers, exact rational relativity and finite quantum controls. Run node gedanken_probe.js.

## Local claim ledger

| ID | Claim | Authority |
|---|---|---|
| GC-01 | Nonvacuous model semantics, distinct verdicts, sound finite exhaustive Boolean checker | Paper proof and exact finite probe |
| GC-02 | Observer-target factorization over nonempty report fibers; source-map ambiguity | Prior SUCC/GENIE; paper proof and exhaustive finite control |
| GC-03 | Probe refinement and target-pair reduction | Prior TA-02; paper proof, exhaustive finite controls |
| GC-04 | All inclusion-minimal sufficient premise sets and deletion witnesses in finite complete catalogue | Paper proof and finite executable example |
| GC-05 | Relativity thought experiments with coordinate/reception distinction and null-frame rejection | Classical SR derivations; exact rational probes |
| GC-06 | Conditioning/intervention distinction and quantum observable-law versus report distinction | Classical finite countermodels and exact checks |
| GC-07 | Domain-module and Diagrammatica/Compressionis interface | Specification, not implemented compiler |
| GC-08 | Source-authenticated BBP proof-gedanken preserves selected signed cancellation as open obligation | Prior source identity and same-forcing lock; no new asymptotic result |
| GC-09 | Higher-order thought experiment transformations and certificate-based distillation | Proposed language design; finite core implemented |
| GC-10 | Universal completeness/automatic solution of arbitrary gedanken | NOT claimed; undecidability and model-adequacy barriers |

The local theorem scope is finite or explicitly model-relative unless stated otherwise. No physical truth, human cognition, quantum gravity, RH or pi normality is established merely by adopting this language. Generality means the language can represent new theories through declared modules and explicit unknowns, not that every question in those theories can be decided.
