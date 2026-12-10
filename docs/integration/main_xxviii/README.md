# Main XXVIII integration and research handoff — Principia Magna

This round integrates the open Principia research frontier (23 maximal open-PR
tips subsuming 180 draft donor packets) onto Main XXVII as one coherent,
ancestry-preserving, additive branch. No proved result changes the standing
frontier: base-16 normality of π, the Riemann Hypothesis, a general physical
ER=EPR identification, and quantum gravity all remain **OPEN**. The canonical
π-normality obligation is still Main XXVII's TARGET PS — one signed inequality on
the original four-pole, zero-seeded BBP history, equivalent to normality by a
paper theorem whose arithmetic premise, R0, R1 are open.
[Proof spine](../../principia/PROOF_SPINE.md) · [Frontier](../../PI_NORMALITY_FRONTIER.md) · [RH handoff](../../RH_HANDOFF.md)

## What this integration is, and is not

It **is** an additive union of the current research manuscripts under
`research/2026-12-08|09|10/`, each preserved at its authored content, indexed in
the [source registry](../../principia/REGISTRY.md) (210 packets, 8157 locators).
It is **not** a promotion of any conjecture. Four independent adversarial audits
(arithmetic/π, Gamma/FUCC/ER=EPR, Observational GR, diagrammatic/Gedanken) and a
git/provenance audit found **zero** conjecture-as-theorem breaches and **zero**
touches to protected baselines (`provenance/`, `formal/`, `observational_succ/`,
`scripts/`, `tests/`, `.github/`). The only tracked documents changed outside
`research/` are the claim ledger, the π-normality frontier note, the selected-pair
estimate, and the regenerated math-memory catalog.

## Donor accounting

Every one of the 180 draft donor packets is accounted for; see the
machine-checkable [disposition table](PR_DISPOSITIONS.tsv).

| Disposition | Count | Meaning |
|---|---|---|
| Integrated-tip | 23 | merged directly as an ancestry-minimal maximal tip |
| Inherited | 156 | content present in the integration via a tip's ancestry |
| Superseded | 1 | #852 (its tip role taken by #854, which contains #852 entirely) |
| Quarantined | 0 | — |
| Missing / unresolved | 0 | — |

The 23 tips were verified mutually non-ancestral; all 180 heads are ancestors of
the integration head. PR #854 (`principia_luminis`) appeared after the audit
fan-out and was reviewed directly before inclusion: its claims are equivalences
and `o(N)` targets, honestly labelled, with two-sided adversarial controls; it
promotes nothing.

## Duplicate-named packet disambiguation

Six packet families shared a directory name with a distinct sibling packet (same
path, different content). The trunk packet kept the canonical directory; each
sibling's full file set was relocated to a suffixed directory so no files
co-mingle and no version is silently lost:

| Canonical (trunk) | Relocated sibling |
|---|---|
| `principia_vacui/` (#826) | `principia_vacui_observer_steering/` (#827), `principia_vacui_prime_cuts/` (#775) |
| `principia_explicationis/` (#812) | `principia_explicationis_knowledge_unwrapping/` (#811) |
| `principia_extrusionis/` (#784) | `principia_extrusionis_native_curvature/` (#785) |
| `principia_intertextus/` (#830) | `principia_intertextus_native_field_intertwiner/` (#831) |
| `principia_trinitatis/` (#833) | `principia_trinitatis_embedded_observer/` (#789) |
| `principia_talismanis/` (#821) | `principia_talismanis_airgap/` (#781) |

Claim-ID prefixes that collide across these siblings (e.g. `IX`, `TR`) are
distinguished by the `<BARE>.<TAG>` convention in
[`CLAIM_NAMESPACE_REGISTRY.json`](../../CLAIM_NAMESPACE_REGISTRY.json).

## Status clarifications asserted by this integration (firewall)

The donor manuscripts are preserved verbatim; where an audit found a ledger row
or heading that a skimmer could read as stronger than the body proves, the
**authoritative** status is restated here and in the canonical claim ledger. The
source text is not rewritten.

- **Demonis #853 DM-08** ("PROVED LOCAL"): the detector-charge conclusion is
  **CONDITIONAL** on H1–H4 (a future-complete caustic-free ray, uniform
  `c_h > 0`, cofinal detector coverage, a positive dark detector). No mechanism
  makes `c_h` independent of the shell; that is open.
- **GR #837 IC-07** ("finite-strength all-mode normality equivalence"): a
  **conditional criterion** (conditional on per-shell calibration), not normality
  progress. Its gravitational contrast is **not numerically resolved** (selected-
  vs-dark metric difference ≈ 1e-13 under a stencil floor ≈ 2e-6); it rests on the
  paper identity.
- **GR #831 IX-08** ("Quantizing the gravitational boundary-calibration pairs"):
  **kinematic toy, no constraint quantization**; no quantized metric is claimed.
- **Diagrammatic #843**: what is proved is typed finite tensor contraction plus a
  Gaussian/Wick calculus; the **general SuccGraph compiler (DG-08) is OPEN**.
  "Diagrammatic mathematics" is a proposed program, not an established result.
- **#830 Hardy obstruction**: refuted **only within its hypotheses**
  (NEC-additive, `a=y`, fixed unnormalized Fisher law); not a generic no-go.
- **Gedanken #847/#850**: SUCC-internal research notes; **no repository is
  created** and none is authorized by their text.

## Validation

Focused validation commands and their scope are in [VALIDATION.md](VALIDATION.md).
Per the integration mandate this round runs the mandatory repository gates and key
probes, not the full hosted CI matrix; the integration PR records the frozen head
and the actual results.
