# A7 report: Collatz, EHHS/physics-facing frontiers and off-main side commits

Snapshot: main 58fc90ef. Outputs: `claims.jsonl` (113), `edges.jsonl` (70), `coverage.json`, plus `collatz_frontier.md`, `ehhs_frontier.md` and `side_branches.md`. Every exact recheck lives in `/home/claude/scratch/A7` (c1–c9, run/). Each is plain Python with integers or Fractions.

## 1. Principal results

- **Collatz (OPEN).** The strongest unconditional results are local obstructions and calibrated instruments, not progress toward termination:
  - Main XXIX record and join-depth theorems: s ≥ r+h+5 (and ≥ r+h+6 once h ≥ 3), with fixed-budget defeat. Sources: `docs/COLLATZ_FRONTIER.md:42–157`.
  - The first-hit wavefront certificate (`:417`).
  - Exact denominator and rotation tests on marked words (DG-129–148).
  - RN-68–71: shadow transport, gap 2/9 and compression exponent γ.
  - OR-01's central 5/6 contraction.
  - OR-04/06 cycle capacity.

  The full ranked list is in `collatz_frontier.md`.
- **EHHS.** Every nonzero arithmetic-driven physical conclusion is vacuous unless W_E > 0, that is, unless some Collatz orbit diverges. What survives:
  - the scattering, all-pass and lossy two-port theorems;
  - the transport and clock-reach estimates;
  - the SC-03 sum rules;
  - the CT-07 Einstein static universe solution;
  - the classical Galileo–Lorentz results.

  The flywheel verdict (cancellation and SNR gain REFUTED within scope) is backed by elementary LTI receipts.

## 2. Status disagreements (3)

1. **A.1 is equivalent to Collatz** (`collatz-frontier:A7-A1-EQUIV`; `docs/integration/main_xxxi/FRONTIER.md:113`).
   - The obligation "every n > 2 has a prefix with exact capture or a source-below gate" follows from Collatz itself. For n > 2 the orbit must pass 8 → 4: 4 is capture, and T²(8) = 2 < n fires the gate.
   - With strong induction it also implies Collatz.
   - The repo presents A.1 as the primary rung and records only the forward implication. Relabel it as a criterion, and state a strictly weaker quantitative target in its place.
2. **SX-02 interpretation** (`research/2026-12-14/principia_synthesis_xxxi/MANUSCRIPT.md`, SX-02).
   - `exact_gate_probe.py:101–131` counts every deep event along the full orbit, including events after the orbit has already dropped below n.
   - So the 89.22 / 2.21 / 8.57 % split does not quantify the RN-73 wall.
   - Fix: report the first deep event before the stopping time.
3. **Side commit 35a7ce61** misattributes an elementary layer identity to BBLT Lemma 2.2. Main already corrects this.

## 3. Gaps and unpaid assumptions

- **Unreplayed inputs:** UC-J1–J3 rest on the unreplayed SV-1 (4).
- **Conditional chain:** XC-C1 rests on FSM_4, and OM-T7 on Tao's Prop 1.14.
- **Unwritten transfer:** UL-05 lacks the RP-02 per-ℓ transfer.
- **Unstated hypothesis:** FW-07's non-atom hypothesis is not stated.
- **Single same-model audit:** NS-03/XP-C1 has had only one such audit.
- **Not rerun by A7:**
  - the DI short_tail certificate, which lives inside diode.tar.gz;
  - the Oily OM-T1–6 large certificate vectors (the repo itself says they need regeneration);
  - the numpy-dependent geometry control, which A7 could not run.

## 4. Circularities

None found in the proofs that were read. Several "routes" are criteria equivalent to the target: XC-03, RO-05, GA-44, RN-69, UA-05, OR-07, A.1 and the W_E witness. The repo labels all of them correctly except A.1.

## 5. Duplicates and collisions

- Identifier collisions (GA, NS, FW, RE prefixes) are handled by the frontier's namespacing.
- Two items are the classical cycle equation D | c(w) in new dress: OR-04's Π0 trace and DG-129's obstruction group.
- The Hurwitz detector is a further relabeling of the same equation (agreeing with the audit).

## 6. Bridges

| Bridge | Relation |
|---|---|
| RN-70 → RN-71 → SX-01 | sharpening chain |
| DG-129 → NV-01 → OR-04 | same integrality condition |
| RO-21 → XC-13 | multiplier analogue F_q |
| W_E ↔ ¬Collatz (divergence half only) | equivalence |
| PBR arithmetic TFD → PX A_info(β) | reuse |

## 7. Off-main verdicts

| Item | Verdict |
|---|---|
| Proof Forge III lanes 35a7ce61, cae35ef9, 4862a913, c8fc7ad9 | Byte-identical to the integration commits (a104ae90 / 5e02e555), which main then corrected: SUPERSEDE. The 4862a913 side code has a P = 2 twin-factor bug, fixed in main. |
| 343f95e5 FULL_RECONCILIATION | Absent from main, yet linked from `SWARM_ATLAS/README.md:23`. Holds KAN-TAG, E40-DELAY and E38-COMPOSE: TRANSCRIBE WITH PROVENANCE at its original path. |
| fa498a61 | Metadata only: ARCHIVE. Optionally apply the one-line footer fix. |
| bbp probe and workflow @1e58c623 | Survive renamed as the births variants: no action. |
| mobius probe @1d5df450 | Survives as mobius_signed_contrasts_probe: no action. |
| FRAMEWORK_CONSOLIDATION_MANIFEST @6283ff68 | Lost from main, but it is a code audit with no mathematics: ARCHIVE. |

## 8. Recommended canonical destinations

- **Collatz:** keep `docs/COLLATZ_FRONTIER.md` as canonical. Add the A.1 equivalence note and the SX-02 caveat there and in `docs/integration/main_xxxi/FRONTIER.md`.
- **Physics:** keep `docs/EHHS_PONTIS_FRONTIER.md` and `docs/GEOMETRY_FRONTIER.md`. Add a one-line note that nontrivial cycles do not activate W_E.
- **Reconciliation file:** restore `research/2026-10-13/SWARM_ATLAS/comparisons/FULL_RECONCILIATION.*` from 343f95e5.

## 9. Open questions

1. What is a weakest quantitative growth/deep-agreement statement that is strictly weaker than finite stopping time and not already covered by density-one stopping-time theory?
2. Can OR-06's O(log n) band be closed for nonmechanical words?
3. FSM_4.
4. The coverage gaps: observer/information-acquisition packets, gauge-matter and arithmetic-chemistry models, the Dec-09 physics donors, and RN-09–67. None of these was audited (see `coverage.json`).
