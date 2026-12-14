# Main XXX · PRINCIPIA MAGNA CUCC: the returning carrier

[Claim audit](CLAIM_AUDIT.md) · [Proof obligations](FRONTIER.md) · [Validation](VALIDATION.md) · [Donors](DONORS.tsv) · [PR dispositions](PR_DISPOSITIONS.tsv) · [Research packet](../../../research/2026-12-14/principia_reditus/README.md) · [EHHS/PONTIS frontier](../../EHHS_PONTIS_FRONTIER.md) · [Registry](../../principia/REGISTRY.md)

**What changed.** Main XXX brings every open research PR into main on top of Main XXIX (`4f36fefe`), audits the donors, and adds one new research packet. There are fourteen donor PRs: #912 and #914–#926. Every donor file arrives byte for byte. No donor manuscript or receipt was edited. Where a donor's wording or status needed correcting, the operative reading is recorded in the [claim audit](CLAIM_AUDIT.md). The new research is [PRINCIPIA REDITUS](../../../research/2026-12-14/principia_reditus/README.md), with three audited tracks: Collatz minimal sources (XC), the PONTIS flywheel (XP) and the BBP zero seed (XB).

Universal Collatz, π base-16 normality, TARGET PS, SUCC-derived Weil positivity, a self-consistent semiclassical solution, physical ER=EPR and quantum gravity remain open. RH has an external machine-checked proof that SUCC did not replay. SUCC's own `RH_PROVED` stays NO ([status](CLAIM_AUDIT.md#external-rh-status)).

## Donor cut

At 18:53 UTC on 2026-12-14 the remote held 926 branch heads and fourteen open PRs. All fourteen PRs are draft and target either main or one another. Every remote branch head is an ancestor of the integration result, so nothing outside these PRs is pending. The cut was re-checked immediately before publication. See [validation](VALIDATION.md#final-reconciliation).

## Merge order and dependency graph

Each maximal head was merged once with `--no-ff`. Contained PRs arrive through their container. There were no conflicts. Every donor adds files under its own packet directory, and #926 also adds one handoff file.

| Step | Merge commit | Maximal head | Contains | Packet directories |
|---|---|---|---|---|
| 1 | `44f721dd` | #914 CURVATURAE `bef045fd` | #912 ACTIONIS | research/2026-12-12/principia_actionis, principia_curvaturae |
| 2 | `09587e97` | #920 BIFURCATIONIS BBP `eafa75be` | #916 FIBONACCII RECURSIVA, #917 VACUI, #918 HOLOGRAPHIAE BBP, #919 TRANSDUCTIONIS BBP | research/2026-12-12/principia_{fibonacci_recursiva, vacui, holographiae_bbp, transductionis_bbp, bifurcationis_bbp} |
| 3 | `0b8a92d5` | #915 QUADRATURAE `903a9425` | none | research/2026-12-12/principia_quadraturae |
| 4 | `64c29ac8` | #921 GANDALF `4045a425` | none | research/2026-12-13/principia_gandalf |
| 5 | `e0654f03` | #922 NEGATIVORUM `b2399a22` | none | research/2026-12-13/principia_negativorum |
| 6 | `1ba18dc1` | #923 ROTATIONIS COLLATZ `ec8a50cd` | none | research/2026-12-13/principia_rotationis_collatz |
| 7 | `5fdfa2c3` | #924 MODULATIONIS `75666b5b` | none | research/2026-12-13/principia_modulationis (with NEXUUM, RADICIS, CALORIS) |
| 8 | `cc3c78c8` | #925 PONTIS DYNAMICA `ae37afec` | none | research/2026-12-13/principia_pontis_dynamica |
| 9 | `909100b5` | #926 UNITATIS CUCC `3ee66a92` | none | research/2026-12-14/principia_unitatis_cucc, handoffs/CLAUDE_MAIN_XXX_UNITATIS_CUCC.md |

```text
Main XXIX 4f36fefe
 ├─ #912 ─ #914                      (ACTIONIS → CURVATURAE)
 ├─ #916 ─ #917 ─ #918 ─ #919 ─ #920 (golden tree → vacuum → screens → transduction → bifurcation)
 ├─ #915  ├─ #921  ├─ #922  ├─ #923  ├─ #924  ├─ #925  ├─ #926   (independent leaves)
 └─ Main XXX: nine merges, then PRINCIPIA REDITUS, registry, audit and documentation
```

[verify.py](verify.py) recomputes [DONORS.tsv](DONORS.tsv) from Git objects. It checks that each donor's changes are additive, that every donor blob is unchanged at the integration commit, and that every head is contained. Its output at the research head: `OK: 14 donors, 320 donor files (additive, byte-identical at 0d5e3ec07336), maximal heads #914, #915, #920, #921, #922, #923, #924, #925, #926`. The [PR dispositions](PR_DISPOSITIONS.tsv) record how each PR is integrated.

## Audits

- **Donors #912, #914–#925.** One reader per family mapped every result and re-ran every probe. A second agent tried to refute the most load-bearing proofs. No audited proof was found wrong. The defects are status labels, receipts and identifier collisions: one false receipt value, three documentation numerics and a list of counted checks that cannot fail. See the [claim audit](CLAIM_AUDIT.md).
- **UNITATIS #926.** It arrived during integration and was audited separately in four families. All fourteen probes were replayed with the packet's library versions: twelve are byte-identical and two differ only by floating-point noise. The mathematics survived every refutation attempt. The corrections are wording and status, plus one gap (UL-05) and some non-computed probe fields. See the [UNITATIS section](CLAIM_AUDIT.md#principia-unitatis-926).
- **REDITUS.** Each track was derived by one lead, audited by a proof auditor and a refuter, and repaired. Withdrawn claims remain visible. The tracks were derived blind to UNITATIS and do not contradict it. UNITATIS NS-03 proves the delay asymptotic that REDITUS holds as CONJECTURE XP-C1 ([reconciliation](../../../research/2026-12-14/principia_reditus/RECONCILIATION.md)).

All auditors are same-model agents. Their agreement is a consistency check, not independent human review. The raw maps, audits and research transcripts are in [audits/](audits/) as gzipped JSON and Markdown.

## Identifier collisions

Bare prefixes reused with different meanings are cited with their path and never renumbered: GA, AC, CV, NS, FW, RE and UZ. See the [claim audit](CLAIM_AUDIT.md#identifier-collisions) and the `main_xxx_collisions` note in [CLAIM_NAMESPACE_REGISTRY.json](../../CLAIM_NAMESPACE_REGISTRY.json). The REDITUS prefixes XC, XP and XB were unused before.

## Where the results now live

| Frontier | Canonical document | Main XXX additions |
|---|---|---|
| CUCC and the objective observer | [CUCC.md](../../CUCC.md), [FOUNDATIONS.md](../../FOUNDATIONS.md) | GANDALF operator algebra, UNITATIS UC/UA |
| Collatz | [COLLATZ_FRONTIER.md](../../COLLATZ_FRONTIER.md) | GANDALF, ROTATIONIS, NEGATIVORUM, MODULATIONIS, QUADRATURAE, UNITATIS UC-J, REDITUS XC |
| EHHS/PONTIS | [EHHS_PONTIS_FRONTIER.md](../../EHHS_PONTIS_FRONTIER.md) (new), [GEOMETRY_FRONTIER.md](../../GEOMETRY_FRONTIER.md) | QUADRATURAE PH/EP/RP/PC, PONTIS DYNAMICA PD/PV, UNITATIS NS/UR/FW/UL/UT/QI/RE, REDITUS XP |
| π and BBP | [PI_NORMALITY_FRONTIER.md](../../PI_NORMALITY_FRONTIER.md) | #916–#920, UNITATIS UK, REDITUS XB |
| RH | [RH_HANDOFF.md](../../RH_HANDOFF.md) | External status section; UNITATIS UZ |
| Claims and plans | [CLAIM_LEDGER.md](../../CLAIM_LEDGER.md), [ROADMAP.md](../../ROADMAP.md), [FRONTIER.md](FRONTIER.md) | Main XXX rows and the next campaign |

## Reproduce

From the root of a full clone of main after the merge:

```sh
python docs/integration/main_xxx/verify.py
python docs/principia/registry.py --check
python scripts/build_math_memory.py --check
python scripts/verify_math_memory_graph.py
PY=python bash research/2026-12-14/principia_reditus/collatz/run_all.sh
```

The full command list, exit codes and counts are in [VALIDATION.md](VALIDATION.md).
