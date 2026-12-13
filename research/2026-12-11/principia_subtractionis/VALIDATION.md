# Focused validation, scope and provenance

Executed the standalone JavaScript run() body in V8; probe.js wraps that exact body and emits its receipt. The checks count 61,554 exact integer/rational/discrete matrix assertions, 201 floating diagnostic assertions, and 65,472 additional rational pair terms evaluated (work count, not assertion count). See receipt.json for counts by category. The independent Python/SymPy command ran in a container, using a rational circle parametrization rather than assumed trigonometric cancellation, and a separate Fraction BBP implementation. Its code is reproduced in independent_probe.py (same executable statements, comment/whitespace only adjusted); independent_receipt.txt preserves the actual stdout. It verified 11 symbolic identities plus exact source/lock/cofactor inequalities on five shells. Both implementations agree at the printed Python precision. They are separate implementations by the same assistant, not blind independent investigators.

Reproduction in this directory:
    node probe.js
    python independent_probe.py  # requires SymPy

Exact tests include original four-pole source to 256 clocks, changed rational seed via affine evolution and backward terminal zero, cofactor error, tent ranges and lock lower bound, Mahler residues up to 3^8, universal inverse-fiber conjugacy for y=1,5,7,11, exact signed-permutation frame/echo and telescoping response controls. Floating-only tests cover entropy permutations and seed-aperture sinc estimates. No random sampling assumed for actual source, no fitting of a decay rate. SymPy validates the circular doublet equations and constant stress/Einstein-static algebra, not a full differential-geometry computation of curvature, stability, or a native coupling.

The earlier conversational counts and mixed-amplitude table explicitly withdrawn in BAKER_MAHLER_WEYL.md were not run and are NOT evidence. No root suite, Lean, full provenance campaign, local full checkout, hosted CI pass, independent referee, or proof of source-specific asymptotic cancellation. This packet is additive from pinned Main XXVIII; protected source unchanged. No manual CI dispatch. 
