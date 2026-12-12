# OPERATION OILY-MACARONI — Collatz moonshot: what the SUCC × FUCC apparatus can prove, what it cannot, and where the conjecture actually lives

Research date 2026-12-11. Additive draft on Main XXVIII 129234acb83f00ba3f25647b67b89bcedcc143a2, branch `research/oily-macaroni-collatz-moonshot-2026-12-11`. Read-only predecessors: [CONVOLUTIONIS #879](https://github.com/femboy2112/SUCC/pull/879) @ c4c3efe0, [RECIPROCA COLLATZ #880](https://github.com/femboy2112/SUCC/pull/880) @ 9944b5bb, [SUPERSTITUM #881](https://github.com/femboy2112/SUCC/pull/881) @ 9b071234; earlier MACHINAE, CAVITATIS, DCP, DRCS on main. Author brief: `OPERATION OILY-MACARONI: COLLATZ MOONSHOT` (2026-12-11).

**This packet does not prove the Collatz conjecture, does not exclude nontrivial cycles, and does not exclude divergent trajectories.** It proves that a specific, fully worked-out part of the present apparatus cannot do so (with receipts), and it proves several unconditional theorems of independent value along the way.

## Strongest established results

1. **A Hardy inequality for the reciprocal Collatz Hamiltonian (OM-T4).** For every real 0 < a ≤ 0.84, and at a = 0.86, 0.87, 0.88, 0.8875, the pinned operator L_D = D*D on ℓ²({x ≥ 3}, x^(-a)) has a spectral gap: Σ x^(-a)|f(x) − f(Tx)|² ≥ λ(a) Σ x^(-a)|f(x)|² with explicit λ(a) > 0. Unconditional — valid whether or not cycles or divergent orbits exist. It rests on a strong isoperimetric inequality for the Collatz graph (OM-T3) and exact integer certificates on up to 3^16 = 43 046 721 residue classes.
2. **Uniform inverse-tree growth with exponent 0.8875, for every X (OM-T2).** For every non-periodic y ≥ 3 not divisible by 3 and every real X ≥ y, more than 6.92·10⁻⁴·(X/y)^0.8875 integers n ≤ X have y in their orbit; in particular #{n ≤ X : n reaches 1} > 3.88·10⁻³·(X/4)^0.8875 for all X ≥ 4. Level 11 reproduces the refereed record x^0.84 (Krasikov–Lagarias 2003, "sufficiently large x"); levels 13–16 go beyond it with explicit constants and no largeness condition. (An unrefereed 2026 preprint reportedly claims 0.90; not verified here; no priority claim.)
3. **Phase structure and the critical exponent a = 1 (OM-T6, OM-B3).** a > 1: vacuum normalizable, kernel counts components, Green function finite iff the orbit terminates, but no gap (RECIPROCA). a in the certified range: gap, uniformly bounded Green function, and *no* Collatz information in kernel or Green function. Detection and coercivity are complementary. The endpoint a = 1 is the identity 3 + 1 = 2²: 3x+1 is the unique zx+1 map with mean multiplier exactly one, which is the same fact as "observer variance rail = inverse Collatz rail".
4. **Selected-orbit information theorems (OM-S2–S5).** Orbit values below 2^n carry pairwise distinct n-bit parity windows; hence for an unbounded orbit p_u(n) ≥ N_x(2^n) ≥ (n − log₂(x+1))/log₂(3/2): no divergent trajectory has a Sturmian or otherwise low-complexity parity sequence (lim inf p(n)/n ≥ 1.7095), and growth × complexity ≥ 1. A positive integer can shadow any periodic itinerary (rising run, negative cycles, rational cycles) for at most log₂(x+1) + O(l) steps; sharp.
5. **Boundary theorems (OM-B1, OM-B2).** No Lyapunov function depending on finitely many 2-adic and 3-adic digits and monotonically on size can decrease along any bounded number of steps: descent certificates must read ≥ log₂x − O(1) bits. Every operator-theoretic statement in #879–#881 and in OM-T holds verbatim for 5x+1 (three positive cycles) or for negative integers (three cycles): the apparatus as formulated is z-blind and sign-blind.
6. **Confined-phase structure (OM-G1, OM-G2).** The pinned Green kernel is the ultrametric kernel R_{x∧y}; G_a(x) ≤ Γ_s(a)·O(s^(a/6)) with lim sup exactly Γ_s(a) on the level set of s odd steps, Γ_s(2) = (24/5)(9/4)^(s−1) − 4/5 — one formula from the variance rail (s = 1) to the Mersenne rail.

## Proof dependencies

    OM-T0 (3-adic child lemma)
      └─ OM-T1 (flux lemma) ── exact certificates (om_core / inverse_tree_bigk) ──► OM-T2 (uniform growth, 0.8875)
            └─ OM-T3 (Cheeger; signed subsolution lemma) ── chain certificate ──► OM-T4 (Hardy, 0 < a ≤ 0.84 + 4 points)
                  └─ OM-T5 (uniform Green bound, loss of criteria)
                        └─ OM-T6 (phase structure)  ◄── RCX-03/04/05 (inherited, a > 1)
    OM-S1 (classical LCE) ─► OM-S2 ─► OM-S3 ─► OM-S4;   OM-S1 ─► OM-S5 ◄── CN-05 (inherited)
    OM-B1 (rails) ◄ CN-01;   OM-B3 (criticality) ◄ CN-01/03;   OM-B2 ◄ receipts of probe B, D, G
    OM-G1 ◄ RCX-04;   OM-G2 ◄ RCX-05 calibration

Imported theorems: finite parity bijection (classical), co-area/Cheeger argument (Dodziuk–Kendall), LTE for ν₃(2^j + 1). Nothing depends on #868–#878, on the sibling C repositories, or on any unverified preprint.

## Verdict on the campaign's acceptance criteria

| criterion | outcome |
|---|---|
| 1 proof of Collatz | **not achieved; not claimed** |
| 2 exclusion of an unresolved class of exceptional trajectories | OM-S3a: divergent trajectories with low-complexity (incl. Sturmian) parity sequences — elementary, real, modest |
| 3 new unconditional selected-orbit estimate | OM-S2/S3/S5 (window separation, p ≥ N, shadowing) |
| 4 stronger capture theorem | OM-S5: general, sharp, and shown to be non-distinguishing |
| 5 nontrivial quantitative operator estimate | OM-T3/T4 (isoperimetric + Hardy, certified), OM-G2 (exact stratification) |
| 6 information-geometric instrument | OM-S4 growth–complexity relation; OM-T2 as certified flux |
| 7 decisive impossibility theorem | OM-B1 (full-depth), OM-T6(d) (complementarity), OM-B2 (z/sign-blindness) |

## Residual blockers (exact)

- **Positivity.** No instrument in the repository distinguishes positive from negative integers (OM-B2). Sign enters only through the one-sided carry series of OM-B4.
- **Short boxes.** Everything averaged is at zero margin in the mean (OM-B3); the fluctuation gain δ is ensemble-level (ST-08 remains OPEN).
- **Complexity upper bound.** OM-S3 needs a matching upper bound on the factor complexity of integer parity sequences to bite (OM-S6, OPEN).

## Next verdict-changing attack

A **sign-sensitive selected-orbit estimate** in the confined phase. Target lemma (OPEN; formulated here, not proved): for a positive integer x, bound the real carry sum r_j = Σ_{i<s_j} 2^(d_i)/3^(i+1) of OM-B4 from above using the window structure of the *same* orbit — OM-S2 forbids repeating an n-window while the orbit is below 2^n, which constrains how the odd-step positions d_i can be arranged during a long survival. By design such a bound is (a) not sign-symmetric (r_j enters with the opposite sign for negative integers), (b) dependent on 3/2 < 2 through OM-S2, hence not available for 5x+1, and (c) a statement about one orbit. Whether it is true is unknown; it is the first target in this thread that passes all three hostile filters of OM-B2.

The discriminating probe proposed for the complexity route was run in this session (`tightness_probe.py`): on the 229 long survivors below 2^20 the bound p ≥ N is never within a factor 2.6 of equality (median 5.0), so that route is retired as a path to contradiction and kept as an exclusion filter (SELECTED_ORBIT.md OM-S6).

Cheapest next step: the sign-sensitive quantity is the residue product ∏_{odd x_i}(1 + 1/(3x_i)) = (x + r_j)/x, which is > 1 exactly for positive orbits and decides whether a coefficient crossing 3^(s_j) < 2^j is an actual descent. Tabulate it at the first coefficient crossing against the OM-S2 window data of the same orbit for all x < 2^30 with stopping time ≥ 100, and test whether "no repeated n-window below 2^n" forces the product below 2^j/3^(s_j) with a margin that survives as j grows. A margin that decays to zero retires the target lemma with a receipt; a stable margin is a candidate selected-orbit inequality that is false for negative integers and unavailable for 5x+1.

## Files

- [BOUNDARIES.md](BOUNDARIES.md), [INVERSE_TREE.md](INVERSE_TREE.md), [SELECTED_ORBIT.md](SELECTED_ORBIT.md), [GREEN.md](GREEN.md) — theorem manuscripts with proofs, scope, controls.
- [FRONTIER.md](FRONTIER.md) — repository state, attribution, audit of #879–#881, access gaps. [CLAIMS.md](CLAIMS.md) — scoped ledger. [VALIDATION.md](VALIDATION.md) — what ran.
- `om_core.py` (stdlib exact core), `probe.py` (focused probe → `receipts/receipt.json`), `inverse_tree_bigk.py`, `inverse_tree_chain.py` (numpy proposes, exact integers verify), `spectral_bottom_observed.py` (float diagnostic), `receipts/`.
- `tests/test_oily_macaroni_collatz_moonshot.py` (repository test tree; stdlib; 16 tests).

## Reproduce

    python research/2026-12-11/oily_macaroni_collatz_moonshot/probe.py
    python -m unittest tests.test_oily_macaroni_collatz_moonshot
    python research/2026-12-11/oily_macaroni_collatz_moonshot/inverse_tree_bigk.py 15 22 25     # numpy
    python research/2026-12-11/oily_macaroni_collatz_moonshot/inverse_tree_chain.py              # numpy

No physical calibration, quantum-gravity, ER=EPR or π-normality claim is made or implied. The Einstein–Hilbert–Heisenberg–Schrödinger vocabulary of the brief is used here only where an actual operator with a declared domain exists (L_D on ℓ²(μ_a)); §V of the brief (Berry curvature, action principle, autonomous controller) was **not** advanced in this packet.
