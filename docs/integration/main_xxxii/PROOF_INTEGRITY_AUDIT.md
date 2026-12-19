# PROOF_INTEGRITY_AUDIT — correctness, gaps, contradictions

Scope: 830 claims read by an investigator (674 in full, 156 at statement level), out of 2,881 registry entries; the rest are catalog rows (machine level only). More than 300 load-bearing identities were rechecked with exact arithmetic (stdlib `fractions`/integers); a handful only in floating point, and those are labelled as corroboration. Per-claim detail: `MASTER_THEOREM_REGISTRY.json`; per-row overlay: `CLAIM_AUDIT.md` (147 rows).

## 1. Headline

- **No refutation, no invalid proof, no failed recheck** among the positive claims examined, on main or off main. The repository's own REFUTED rows (36 among those read) carry receipts.
- **No circular proof**: the `requires` subgraph of the dependency graph (650 typed edges) has no cycle.
- **No contradiction of `RH_PROVED: NO`**; no construction uses nontrivial zero positions (two calibration-only files read zeros).
- The integrity problems are **labelling and citation**, not mathematics.

## 2. Status disagreements with donor labels (107 claims)

| Audited status | Count | Meaning |
|---|---|---|
| CLASSICAL | 81 | Correct proof of known mathematics labelled PROVED / PROVED LOCAL (e.g. Hoeffding/ANOVA TD-01, CM-01; Bost–Connes NC-03; Erdős CM-05; Fejér HI-02; Choi HI-05; polarization DU-04; van der Corput C3; Kraus measurement; Kayalar–Weinert; CRT decoding; BBP tail identity WC-01/HR-01; Rabi MA-06). |
| REDISCOVERY | 9 | Uncited known results: Fermi–Dirac-prime factorization MA-01 (OEIS A050376); Hermite/Schur–Cohn AF-03; small-support Weil positivity CV-05, AR-06F (Connes–Consani); Hamburger TF-03; Terras/Lagarias parity vectors CR-03, AR-04; WBT-01; main's own BC-0 re-proved as VC-01. |
| CONDITIONAL | 6 | Labelled proved but resting on an open premise: TD-04 and TD-05 (on AS-08, TR-01); IP-04 and PA3-U (on TR-04/AS-08); DY-06 (declared couplings); GA-19/20 donor text "unconditional" vs Main XXX audit "conditional on Bourgain–Chang". |
| others | 11 | 4 cases where the audit is *more* generous than the donor label, 2 physical readings labelled theorems, 2 imported results, 1 policy rule labelled a refutation (O15/O35 have no receipt), 1 finite observation, 1 unchecked. |

The large CLASSICAL count is good news: the arguments are right. Relabelling makes the genuinely original results (396 ORIGINAL_PROVED among those read) easy to find.

## 3. Gaps and unpaid assumptions

| Gap | Where | Status |
|---|---|---|
| Global sign on every RH route (CH-07 remainder, S₄ at a = ½, Δ_m ≥ 0) | main RH family | OPEN (correctly labelled) |
| Literal selected bank bound E ≤ B^{o(1)} | #971–#973 | OPEN (correctly labelled) |
| RM-05 margin 1e-14 | #934 | needs interval re-certification |
| SX-02 percentage split measures events after the orbit already dropped below n | `exact_gate_probe.py:101-131` | measurement does not match its description |
| TRANSDUCTIONIS E16 certificate stored on main is exactly 100× too small | donor receipt | numerical error in a stored receipt; the false value is still in the donor (A6 confirmed the ratio) |
| Log-moat entry: wrong ID (PSF-14) and superseded exponent 15/2 (ledger now 8) on the wiki; ledger labels it both PROVED and CONDITIONAL | wiki + ledger | wording conflict |
| PA-05 shorthand "Δ_m ≥ 0 ⇔ RH" omits the range condition b_m ∈ ran K_m | shorthand in summaries | the repo's full statement is correct |
| A.1 presented as a smaller Collatz step | Main XXXI FRONTIER | it is equivalent to Collatz in both directions |
| `formal/scott_omega` Lean files use `native_decide` and are not CI-gated, though a commit says "Lean kernel check" | formal | trust-boundary wording |
| AQ, AR, TD, PA, VA, HB-06 identifier reuse | several | resolved by path (CLAIM_AUDIT.md); HB-06 names two different theorems in PROOF_SPINE and PI_NORMALITY_FRONTIER |

## 4. Duplicates and buried results

- The CUCC layer (Dec 11–14) re-derives, uncited, results kernel-checked in Lean on Oct 13–22 and O210–O222 (Oct 11). Its |R|−1 refinement bound is weaker than O582's n−b.
- The stack re-derives #933 results uncited: IP-03/PA1 ≡ OB-01, IP-05 ≡ OB-58 (same constants 8 ≤ K/β ≤ 2b²), PL-06/AR-06 ≡ OB-05, HR-06 ≡ OB-17, VA-06 ≡ OB-49.
- Inside the stack: AQ-06 and RS-04 match PC-05b (#934 tail), AS-03 matches HM-01, NC-03 matches TA-04.
- UK-2 rederives SP3's 3 − 4 log 2 constant without citing it; DI-05 duplicates the source passport.
- CP-05's complete backward-coverage proof sits inside a row labelled OPEN.

## 5. Equivalent restatements presented as progress

Seven π targets in #934–#945 (IT-06T, TR-04, AS-08, WBT-04, RS-03, TARGET TD, AQ/PC) and nine in #946–#954 (IP, PA, PL, AR, HI, DO, WC, HR, DU) are each **equivalent to base-16 normality of π**. RP-05, LR-05 and MR-04 are one inequality. A.1 is Collatz. These are honest equivalences; the issue is only that later packets present them as narrowing.

## 6. What the audit recommends (implemented by batches B7–B9, without editing any donor file)

1. Publish the overlay (`CLAIM_AUDIT.md`) and a short Main XXXII ledger head that points to it.
2. Add the missing citations (CUCC → Lean layer; AIC → RealityPin.lean:128 and O50; stack → #933 OB results).
3. Fix the README RH line and add the frontier row (B7).
4. Leave relabelling of donor text to the maintainer; donor files stay byte-frozen.
