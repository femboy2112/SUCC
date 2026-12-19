# Main XXXI claim audit

This is the authoritative reading of the Main XXXI donor claims. Where a donor's
wording, status label or receipt needs qualification, the operative statement is
here; no donor manuscript or receipt was edited. PR descriptions are navigation
aids, not mathematical authorities.

## Method

Three donors (#928 NUMMI, #929 PONTIS EX CUCC, #930 RENORMALIZATIONIS) fork
cleanly off Main XXX `4830c1ee`, each add-only under `research/`, with zero
mutual path overlap; all three merged `--no-ff` with byte-identical trees
(verified by restricted-path diff against each donor head). Every one of the
52 standalone probes across the 21 donor packets reproduces at exit code 0 on
the integration tree (slowest 19.9 s), and all 11 `SHA256SUMS` manifests verify
(80 entries, 0 failures). The five load-bearing central results were re-derived
by hand (see each strand below). A per-packet adversarial audit (21 independent
reviewers, one per packet, plus a verifier pass gated on any flag) returned
**ledger-matches-theorems = true and zero overclaim or caution flags for all 21
packets**. The Main XXXI research round adds one new packet, SYNTHESIS XXXI.

The headline problems — universal positive Collatz convergence, pi base-16
normality, the Riemann hypothesis, and physical ER=EPR / quantum gravity —
remain OPEN. Nothing below promotes any of them.

## #930 RENORMALIZATIONIS — Collatz and arithmetic boundary geometry (prefix RN, RN-01–74)

Reciprocal-peeling, whole-block convolution and Chebyshev-shadow analysis of the
shortened Collatz map. Central results re-derived by hand:

- **RN-01–07 (block compiler, Haar gain).** Exact carry–valuation–unit
  convolution and the whole-block compiler `N((1+z)^r D_q - 1) = z^s D_m`;
  Haar block gain with `E[g]=1`, `E[g^2]=infinity`. PROVED LOCAL. RN-06 **REFUTES**
  universal one-block descent: for odd `r>=3`, `n=2^r-1` is an expanding
  endpoint-minimal Mersenne source (`31 -> 121`, `F(31)=31`), not a Collatz
  counterexample.
- **RN-68–74 (Chebyshev shadow descent).** The orientation-selected layer-one
  Chebyshev residual is bi-comparable to the 2-adic distance to the reference,
  giving the constant height-weighted gap `u*|2 x_phase(u)-1| >= 2/9` (odd),
  so `u*|...| < 2/9` implies `u = 4`. Hand-check: odd case binds via
  `2^r <= 3u-1 < 3u`. The exact transport `T^r(u) = t + 3^floor(...) k` yields
  compression exponent `gamma = 1 - (log2 3)/2` and the integer-only
  source-below gate `(n-2)^2 4^r > 9 u^2 3^r` (r>=2), re-derived by squaring
  `3u(sqrt3/2)^r < n-2`. Controls reproduced exactly: `107` at r=6 grows to
  `137` (so the r>=7 threshold cannot drop to r>=6); `27` and `31` both reach
  `u=2308` at r=8 with an 8-step shadow landing at `244` — local descent but
  **not** source-below (`244 > 27, 31`); Mersenne prefixes hold shadow depth 2
  and never fire. PROVED LOCAL; universal selected-source coverage OPEN.
- **Boundary discipline preserved:** smaller-unit descent is not smaller-root
  descent (RN-20 root-only induction guard retained); local descent is not
  descent below the original source. Universal Collatz remains OPEN.

## #929 PONTIS EX CUCC — EHHS/ER=EPR, BBP and Collatz cycles (prefixes PX, OR, CY, DI, DS, PU, LA, CJ, IF, VA, GA, MI, TA, PY)

A single donor spanning three disjoint research applications.

- **EHHS / ER=EPR (PX-01–11, with IF, VA).** PX-01 states the identifiability
  obstruction: a bipartite density alone cannot fix a directed physical bridge.
  PX-02 is the exact relative-entropy-of-entanglement cut via Devetak–Winter
  (classical). PX-04 **REFUTES** a universal fidelity/entropy exchange constant.
  PX-05's CHSH realization is explicitly "not a loophole-free Bell experiment
  ... not a signal through a gravitational wormhole." PX-06 gives the arithmetic
  thermofield cut `A_info(beta) = log zeta(beta) - beta zeta'(beta)/zeta(beta)`
  with "no implication for RH ... no use of zeta zeros." PX-09 is a hard negative
  result (fixed-background throat area is not the resource cut times any constant);
  PX-10's causal solenoid is a topological flow, not a Riemannian manifold.
  Maldacena–Susskind and Gao–Jafferis–Wall are cited as motivation only. **No
  physical ER=EPR, traversability, smooth-spacetime emergence or mass calibration
  is claimed; all OPEN.** PROVED LOCAL / PROVED boundary throughout.
- **Collatz cycles (OR-01–07, CY).** OR-01 proves the **universal** central-node
  result: at every central Pascal node `n=2k`, exactly the two seeds 1 and 2 fail
  to descend; all other positive-integer lifts descend (superseding the earlier
  finite "exact-two through height 80"), with sharp contraction
  `x_{2k} <= (5/6) x_0` for `x_0 > 2`. OR-04 proves
  `Tr(Pi_0 E_l) = #{primitive positive INTEGER cycles at (n,k)}` via the
  integrality projector `Pi_0 = 1_{D | c(w)}`. **The operation's caution is
  respected:** rational periodic-word counts are NOT identified with integer-cycle
  counts — the `19/5` five-state example has residue collisions yet no integral
  point ("a repeated residue creates an integer difference, not an integer
  point"). OR-05 recovers Knight's 2026 high-cycle exclusion; OR-06 gives the
  canonical capacity bound. OR-07 leaves the uniform projector-vanishing (hence
  no nontrivial cycle) OPEN; `31` never reaches the central line, so central
  descent alone is not a convergence criterion. PROVED LOCAL; universal Collatz
  OPEN.
- **BBP / pi normality (DI, DS, PU, LA, CJ).** DI-05 derives the genuine BBP
  source orbit and proves it equidistribution-equivalent to the true pi base-16
  digit orbit ("no zero positions or random digits used"), but the required Weyl
  decay / source-matched entropy debt is OPEN; DI-04 gives the exact normality
  criterion (cofinal `D_{N,L}/L -> 0`). The `a*Haar + (1-a)*delta_0` countermodel
  kills "affinity implies normal." **No normality claim; no claim from marginal
  mixing or reference entropy.** base-16 normality implies base-2 only. PROVED
  LOCAL (criteria); decay OPEN.
- **Supporting (MI, TA, PY, GA, IF, VA).** Fibonacci/minimal support, tangent
  Gamma-relative modular overlap, offset-Pascal pyramid, Gamma seam action, Haar
  interface stress and modular-obstruction/half-sided inclusion. All PROVED
  LOCAL with physical/global extensions OPEN. Tangent modular overlap is "not a
  physical geometry proof"; interface Hessian is not a native Einstein solution.

## #928 NUMMI — Riemann hypothesis and completed zeta (prefixes PV, PA, NM, MM, CH, FP)

- **PV-01–11 (positive reachability).** The Báez-Duarte strengthening of the
  Nyman–Beurling criterion: `RH iff sum |<e_n|chi>|^2 = 1`, with positivity
  already paid and total reachability OPEN. PV-06 gives **rigorous outward-integer
  enclosures** of the finite distances (e.g. `N=200`:
  `0.00892072538346996 <= d_N^2 <= ...97`), not floating certificates. PV-10's
  off-line-zero witness is explicitly the **necessity** direction only
  (`d_N^2 >= c > 0`), and uses a hypothetical zero as a witness, never actual
  zero positions as construction inputs. PV-11 **REFUTES** "innovations vanish at
  squareful n" as an exact law (step 6 buys a strictly positive gain). "RH is not
  proved."
- **PA-01–06 (completed Weil / Yoneda pinbed).** The finite prime-deficit form is
  a compatible Yoneda section whose global positivity is EQUIVALENT to RH
  (Bombieri 2000, Thm 2) — explicitly a cofinal **test** reduction, "not a new
  weaker RH criterion ... a proof must bound the signed remainder, not rename
  Weil positivity as Yoneda." **The operation's caution is respected:** no
  completed-Weil positivity is inferred from the positive exterior/Poisson form
  ("inverse Poisson transport is not a positive operation on arbitrary positive
  exterior signals"). The REFUTED control — a synthetic off-axis pair with
  positive diagonals yet eigenvalue `-1/2` — kills "diagonal positivity implies
  RH." PROVED LOCAL / CONDITIONAL; independent RH proof OPEN.
- **NM, MM, CH, FP.** Marked optical/theta ledger, reciprocal reversible-write
  memory, first-prime mean-square moving-shell with signed pair-cancellation
  wall, and Haar phase packets with Báez-Duarte digamma/trigamma Gram. PROVED
  LOCAL; the signed source-complete cancellation is unpaid. Fake-conductor and
  off-line witness controls are load-bearing.

**External RH status.** As recorded in Main XXX and re-affirmed here: a Lean
formal proof of RH was announced and community-certified in November 2026; it is
not refereed in human form and SUCC did not replay it. SUCC's `RH_PROVED` status
stays **NO**. SUCC results above are independent of that external claim and feed
no zero positions into any construction. Verify external status against current
primary sources before altering canonical documentation.

## Caution compliance (explicit)

| Operation caution | Finding |
|---|---|
| Universal Collatz OPEN; rational-word counts not integer-cycle counts | Respected (RN-74 OPEN; OR-04 `Pi_0` integrality; `19/5` countermodel). |
| Local/central descent is not original-source descent; smaller-unit not smaller-root | Respected (RN-20 guard, RN-72 `27/31` controls, OR `31`-off-central). |
| pi base-16 normality OPEN; no normality from mixing/entropy/affinity | Respected (DI-04/05/07; countermodels retained). |
| RH stays NO; no completed Weil from a positive auxiliary form; no zero positions as inputs | Respected (PV-10 necessity-only; PA "not rename Weil positivity"; hypothetical-zero witness only). |
| No physical ER=EPR, traversability, spacetime emergence, mass calibration | Respected (PX-01/09/10 negative results; all OPEN). |

Across 21 independent per-packet audits: 0 overclaim flags, 0 caution flags,
21/21 ledger-matches-theorems.

## Errata

No new false receipt was found; every ledger's status labels are consistent with
what the manuscripts prove, and every probe reproduces at rc 0. The Main XXX
erratum (TRANSDUCTIONIS E16 corrected by a factor of 100) stands unchanged and is
not re-opened here. One standing documentation gap is inherited and noted, not
fixed by a donor: the top-level README edition header still read "Main XXIX" at
base `4830c1ee`; Main XXXI reconciles it (see the integration README).

## Identifier collisions (resolve by packet path; no renumbering)

Main XXXI renumbers no identifier. Sixteen of the new packet prefixes reuse a
prefix already in the registry; cite them by packet path and resolve within the
origin via the [namespace contract](../../CLAIM_NAMESPACE_REGISTRY.json). Six new
prefixes are collision-free: **NM, MI, PU, PY** (donors) and **RN**, plus **SX**
(the research round).

| Prefix | Main XXXI source | Earlier or parallel source(s) |
|---|---|---|
| PA | acuum (#928) | principia_observatoris (PA) |
| CH | chebyshevi (#928) | operation_causal_vacuum (CH); GEOMETRY_FRONTIER |
| MM | memoriae (#928) | gamma_prybar, mobius_mirror (MM) |
| PV | perventionis (#928) | principia_pontis_dynamica (#925, PV); EHHS_PONTIS_FRONTIER / ROADMAP |
| FP | phasis (#928) | four_pole_path_interference (FP); prime_window_interferometry |
| CJ | coniunctionis (#929) | the earlier principia_coniunctionis (2026-12-09, CJ) |
| CY | cyclorum (#929) | principia_cyclotronis (CY); COLLATZ_FRONTIER |
| DS | descensionis (#929) | principia_disclosure (DS) |
| DI | discriminis (#929) | principia_directionis (DI); CUCC / COLLATZ_FRONTIER |
| GA | gammae (#929) | GANDALF (#921), abiogenesis (#693), golden_aperture_fejer, rotationis_ternariae — a busy prefix |
| IF | interfaciei (#929) | principia_duorum (IF) |
| LA | laminarum (#929) | PI_LAG_ARITHMETIC_TRACK (LA) |
| OR | orbitarum (#929) | principia_originis (OR); CLAIM_SUPPLEMENT_ORDINAL_RANKED_SUCC |
| PX | pontis_ex_cucc (#929) | principia_convolutionis (PX); GEOMETRY_FRONTIER / ER-EPR wiki |
| TA | tangentis (#929) | interferentia_tack_anchor (TA); #714/#746 TA-01 (already recorded) |
| VA | vacui (#929) | the earlier principia_vacui (2026-12-09, VA); PI_NORMALITY_FRONTIER |

For example `python docs/principia/registry.py --pr 929 OR-01` returns the
orbitarum central-descent theorem, while `--origin ...principia_originis OR-01`
returns the unrelated prehistory note. Search within an origin before importing.

## Main XXXI research round — SYNTHESIS XXXI (prefix SX)

The integration session's own research, [principia_synthesis_xxxi](../../../research/2026-12-14/principia_synthesis_xxxi/MANUSCRIPT.md):

- **SX-01 (PROVED LOCAL).** An exact-transport source-below gate `T^r(u) < n`
  computed from RN-70's closed form, which **strictly dominates** the RN-71
  integer gate (6) (every (6)-firing is an SX-firing) and extends it to `r = 1`.
  The closed form equals direct iteration on all `u <= 4000` (0 mismatches);
  across 10,566,359 deep-shadow events on odd seeds `3..500000` there are **0
  dominance violations**; strict-sharpening witness `n=3, u=8, r=2` gives
  `T^2(8)=2<3` while (6) asks the false `16 > 5184`.
- **SX-02 (OBSERVED, range-bounded).** Of those deep near-miss events, 89.22%
  give source-below descent, 2.21% local-only, 8.57% no descent (the odd
  small-`r` RN-70 gap) — quantifying the RN-73 joint growth/deep-agreement
  tension at scale.
- **SX-03 / SX-04.** Controls `27/31/107`/Mersenne reproduced; the proposed rank
  "every `n>2` is source-below-certified at its first deep near-miss" is
  **REFUTED** (local-only and Mersenne witnesses). Universal firing, hence
  Collatz, remains OPEN. The gate is a sound, sharper, exact local certificate,
  not a convergence proof.
