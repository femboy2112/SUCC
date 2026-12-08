# INTERFERENTIA — seed tape and two counterfactual automata

Research-only continuation of #725 at ec0e599b0bb05fdee9f80a8e8b230f33b1a1e4b7. The proposed rational blank tape is formalized as the initial seed variable of the original BBP affine program, with a separate growing completed digit register. Inherited #646 supplies the real/2-adic Green functions and zero anchor.

[THEOREMS.md](THEOREMS.md) — ST-01–05: exact source-relative two-sided straightening, corrected digit-memory transducer, and two finite automata that agree on the genuine selected run but have different counterfactual seed semantics. A fixed finite autonomous arithmetic tape cannot by itself emit the full irrational digit sequence. External-clock seed synchronization does not imply uniform binary clock continuity; the ordinal lift remains open.

[VALIDATION.md](VALIDATION.md) — exact finite probes and limitations. The initial internal-seam coverage assertion failed; a targeted rational seed 2/37 then certified the missing witness. No original source modification, normality proof, root/Lean/CI campaign or merge.

