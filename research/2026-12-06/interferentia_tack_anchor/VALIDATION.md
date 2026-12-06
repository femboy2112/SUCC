# Validation and proof scope

Parent #712 at 809785dd3c1e233861363f582f05b6529670bf47. Read AGENTS.md and exact parent REFLECTION, MACHIN_COFACTOR and VALIDATION at that head. This is an additive small research continuation. No modifications to original BBP forcing, literal zero seed, main, prior research, workflow, formal code or archive. Preregistration committed before the exact V8 probe. No long CI campaign initiated.

## Exact executed probe

tack_probe.js was executed in V8, then committed with its standalone Node entrypoint and actual JSON output. Source/receipt text readback exactly matched at caeca228a5c405ae34df07e7930f58981ad6ea25. Run node tack_probe.js to reproduce. No separate full-checkout Node replay asserted.

The script uses exact rational vectors with formal entries for 1, log2, B(1), B(2), where B(k)=2^(k/2)F(k). It builds the sampled radial recurrence, reconstructs the angular samples by TA-4, and checks the angular, mixed, radial and even-reflection relations. All 1592 spectral identities pass. It separately integrates the polynomial boundary multipliers Bp,Bq against exact dyadic moments, compares to the literal four/eight tap sources at n=1..48 (96 comparisons), and independently replays the two rational state recurrences. For n=1..24 it extracts the symbolic radial and two full state binomial sums; 72 comparisons pass, all formal unknown coefficients cancel. The 24 CRT anchors recovered from symbolic null states match the rational state differences, and the selected cofactor is an integer in range. The calibration 4/105 is exact. Both explicit boundary-deletion and sign/orientation mutations are rejected. These are deterministic consistency checks of the stated identities, not independent statistical trials or proof of any all-shell limit.

Separate local SymPy calculation independently simplified the pointwise mixed relation, the angular reconstruction formula and both density identities to zero residual; it also evaluated the literal initial forcing values 47/15 and 65/21. This was run inline, not a second committed script. Separate 45-decimal mpmath quadrature evaluated the positive null integral and the scaled absolute binomial sum for n=1,4,16,64,256; the resulting diagnostic condition number divided by 4^(8n) was respectively 1.200431950160793, 1.924789167345128, 1.996085479132468, 1.999767248350139, 1.999985634716017. These are numerical diagnostics, not certified intervals. TA-8 follows from the endpoint integration proof, not extrapolation.

## Claim ledger

- TA-01/02: exact full-field normalization and complementary CRT anchor formula; requires the literal source class and exact log derivative plus calibration, not finite numerical zeros.
- TA-03: exact mixed-kernel elimination of angular field; J0 and original coupling retained. Normality does not follow.
- TA-04/05: exact source denominator factorization annihilates homogeneous sample contributions from zero-seed finite arithmetic; dyadic rational moment reconstruction. Finite symbolic checks executed.
- TA-06: proved sharp componentwise independent relative error conditioning of the alternating decoder, with a sufficient rational lattice rounding threshold. Not a lower bound for every possible algorithm.
- TA-07: proved enlarged-class even perturbation controls preserving the full radial field, calibration and prescribed finite original history while allowing opposite normality. These real source variants do not preserve the literal fixed four-pole or rational lattice grammar; no formal independence result.
- TARGET HA, selected cofactor heavy-arrival upper bound, G_B=o(1), R0, pi normality and RH remain OPEN.

Full local repository checkout, AGENTS.md root tests, formal Lean validation and independent proof review are not claimed. The classical ingredients and prior SUCC results are used in their stated scopes. No merge/tag/release authorized. The next proof must bound the actual selected residual numerator/injection history with the exact mixed-kernel relation and literal zero seed; spectral reconstruction, full radial positivity, and reduced conductor alone are insufficient.
