# Validation receipt

Executed exact_rail.py and entropy_phase.py in scratch, Python with NumPy 2.3.5 and mpmath 1.3.0. Both exited 0. The JSON receipts contain raw reported counts, coefficients and numerical values.

Exact: 594 Choi cases; 528 wrong-phase mutations; 330 rational CHSH states; 2,268 prime-bit probability identities; 18 prime families; 64 joint integer addresses; 52 concentration type distributions; 5,200 norm and inverse scattering steps, 2,600 impulse comparisons; 510 exhaustive cut assignments; 2,476 solenoid seam/projection controls. All input Choi simulations include a reference. Classical product, dephased and missing-message controls are explicit. These are exact rational computations, not hardware runs.

Numerical: independent finite Schmidt enumeration (rank 64, 512, 64), sum of individual bond entropies, direct integration of phase susceptibility and finite phase difference. 50 decimal digits working precision, absolute observed entropy discrepancies < 1e-49 (not certified). Full zeta-family phase quantities plus independently truncated prime correction (analytic tail bound, machine roundoff unbounded by the receipt); same-marginal finite dial and symbolic-theorem bounds in double scaling; a mixed pinch example. The exact theorems do not rely on these numeric values. No actual zero coordinates; no backreacting metric run.

The source repo's AGENTS.md and docs/METHOD.md were inspected via connector at the Main XXX base. Root suite was not run here because this workspace has no checkout and the previous direct clone failed TLS. Standalone scripts and checksums are available for integration.

Primary shoulders consulted: Devetak–Winter hashing, Rains relative-entropy upper-bound antecedents, Bennett et al concentration, Maldacena–Susskind, Freedman–Headrick and Gao–Jafferis–Wall. These are cited in the manuscript. Additive research only.
