# Frontier recovery, provenance and audit (2026-12-11)

## Repository state actually inspected

- `main` = 129234acb83f00ba3f25647b67b89bcedcc143a2 (merge of #856, Main XXVIII). This branch, `research/oily-macaroni-collatz-moonshot-2026-12-11`, is cut from it; main, core modules, canonical ledgers and earlier packets are untouched.
- Open draft PRs #857–#881 are each based directly on main (not stacked). Read in full at pinned heads: CONVOLUTIONIS #879 @ c4c3efe0, RECIPROCA COLLATZ #880 @ 9944b5bb, SUPERSTITUM #881 @ 9b071234. PARALLAXEOS #878 @ e09fc2fb and VINCULORUM #877 @ 6020440a were consulted only through the statements #879 imports (PX-01/02 matched clock, prime clock labels); #868–#876 were **not** re-read in this session and nothing below depends on them (DARK for this packet).
- On main, the earlier Collatz thread: MACHINAE MC-01 (binary-to-ternary branch return), CAVITATIS CB-01…04 (non-Haar ternary reference, real prior and exceptional-path debt), DCP-01…09, DRCS-01…12, two–three causal transport. Headings and the statements cited by #879/#880 were checked; they are inherited, not re-proved.
- AGENTS.md / CONTRIBUTING.md / docs/METHOD.md read and followed (non-main branch, draft PR, receipts, hostile controls, no status promotion without proof, no license change, no manual CI dispatch).

ACCESS GAPS (documented, not worked around): the sibling repositories femboy2112/collatz and femboy2112/collatz-proof that SUPERSTITUM pins (renewal-v4 ledger, CSTC, C-0363/0366) are outside this session's repository scope and were not read; the ChatGPT-side conversation history is not available here. Claude-side history from July 2026 (accelerated-map/source-tower framework, E + δ = θ, C-0348 no-go, Hankel-rank obstruction, Lemma LD) was consulted as context only; no claim from it is imported.

## Three-way attribution

**Classical (inherited from the literature).** Parity-vector bijection mod 2^m and stopping-time density (Terras 1976; Everett 1977); exponential decay of the stopping-time density with rate η = 1 − H(1/θ) = 0.05004 per shortened step (Lagarias, Amer. Math. Monthly 92 (1985), Thm D) — equal to δ/θ with δ = θ − E(θ) = 0.0793 per accelerated step; 2-adic conjugacy and the series x = −Σ 2^(d_i)/3^(i+1) (Bernstein 1994; Bernstein–Lagarias 1996); rational cycles c/(2^l − 3^s) (Böhm–Sontacchi 1978); residue product x_j = 3^s 2^(-j) x ∏(1 + 1/(3x_i)); Krasikov inequalities (1989), Applegate–Lagarias (1995), Krasikov–Lagarias (2003, x^0.84); Tao (2022, almost all orbits attain almost bounded values); Cheeger-type inequalities for weighted graphs (Dodziuk 1984; Dodziuk–Kendall 1986); Morse–Hedlund complexity theorem.

**Prior SUCC (inherited from the repository).** CN-01…06 (formal convolution P_w(z), covariance rail, three-way identity, ternary odometer, periodic words, reference moments); RCX-01…06 (marked adelic unitary, history shift, vacuum theorem, capacity/Green identity, no-gap theorem, variance-rail calibration, specified Einstein–KG model); ST-01…06 (deficient-word pressure with m^(-3/2) refinement, conditional entropy ledger, capped realizations, survivor entropy barrier).

**New in this packet.** OM-T1…T6 (flux lemma, uniform inverse-tree growth for all X with certified exponent 0.8875, isoperimetric and Hardy inequalities for the reciprocal Hamiltonian at a ≤ 0.84 and four isolated exponents, phase structure); OM-S2…S5 as complexity statements (window separation, p ≥ N, growth–complexity uncertainty, general shadowing bound); OM-B1…B3 (full-depth no-go, z-blindness ledger, first-moment criticality); OM-G1…G2 (full ultrametric kernel, exact stratification Γ_s). "New" means: not found in the repository or in a non-exhaustive literature search; several are elementary. No academic priority claim.

## Independent audit of the predecessors (what was re-derived here)

| claim | action in this session | result |
|---|---|---|
| CN-01 affine identity, P_w(1), P_w(3) | re-implemented from the definition; all residues, m ≤ 10, z ∈ {1,3,5} | CORROBORATED (probe A) |
| CN-03 cylinder x = 1 + 4^n t ↦ 1 + 3^n t | re-derived as a case of OM-S5; n < 40 | CORROBORATED; shown to be non-specific to the trivial cycle |
| CN-05 periodic realizer c/(a − g), negative controls | re-derived; all words l ≤ 6 | CORROBORATED (probe C) |
| CN-06 E R_m = m/4, E R_m² = (7/2)((5/4)^m − 1) − 3m/4 | exact enumeration m ≤ 12 (scratch, not in the committed probe) | CORROBORATED |
| RCX-04 diagonal Green identity | subsumed by OM-G1 (full kernel), exact A·K = I | CORROBORATED and extended |
| RCX-05 G₂(V_n) = 4 + 2/V − 5/V² | exact replay n ≤ 40 | CORROBORATED (probe E) |
| RCX-05 no power-law Lyapunov function | generalized to all finite-place monotone weights | extended (OM-B1) |
| ST-01/02 Z_m(1) = Θ(m^(-3/2) 2^(-δm)) | independent exact DP to m = 240: (−log₂Z_m − 1.5 log₂m)/m = 0.0301, 0.0529, 0.0657 at m = 60, 120, 240, consistent with δ = 0.07932 and an O(1) constant ≈ 3.2 bits | CORROBORATED numerically (OBSERVED); identified as the classical Lagarias exponent, which #881 flags as possible |
| ST-06 survivor KL barrier δ₃ ≈ 0.0288 | arithmetic re-checked (α₃ = log₂(10/3), α − E(α)) | CORROBORATED |

No error was found in #879–#881. One calibration: the "survivor pressure" of #881 is an ensemble statement about parity/valuation words; by OM-B2 it is sign-blind and has a 5x+1 analogue, so the source-conditioned short-box bound it leaves open (ST-08) is where all positivity must enter — consistent with #881's own verdict.

## Recommended reading order

README.md → BOUNDARIES.md (what is ruled out, what is special about 3) → INVERSE_TREE.md (the certified theorems) → SELECTED_ORBIT.md → GREEN.md → CLAIMS.md → VALIDATION.md.
