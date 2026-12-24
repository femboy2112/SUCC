# docs/frontiers/

Seed directory for Main XXXII's **B14 phase 1** (discoverability restructure,
additive seed, 2026-12-24). This directory will hold one page per live
problem, each with a *generated* status block that reads from
`docs/status/STATUS.json`:

| Planned page | Lives under | Current authoritative source |
|---|---|---|
| `COLLATZ.md` | this directory | [`docs/COLLATZ_FRONTIER.md`](../COLLATZ_FRONTIER.md) · [`docs/integration/main_xxxi/FRONTIER.md`](../integration/main_xxxi/FRONTIER.md) |
| `PI_NORMALITY.md` | this directory | [`docs/PI_NORMALITY_FRONTIER.md`](../PI_NORMALITY_FRONTIER.md) |
| `RH.md` | this directory | [`docs/RH_HANDOFF.md`](../RH_HANDOFF.md) |
| `GEOMETRY_EHHS.md` | this directory | [`docs/EHHS_PONTIS_FRONTIER.md`](../EHHS_PONTIS_FRONTIER.md) · [`docs/GEOMETRY_FRONTIER.md`](../GEOMETRY_FRONTIER.md) |
| `CUCC_OBJECTIVE.md` | this directory | [`docs/CUCC.md`](../CUCC.md) |

**Phase 1 (this commit): additive seed only.** No files move; no existing page
is renamed; no currently-reachable link breaks. The authoritative frontier
documents above remain the operative source until phase 2 creates and wires
up the generated status blocks.

**Phase 2 (separate authorization): wire-up.** `scripts/build_math_memory.py`
is extended to produce `docs/status/STATUS.json`; each page here is created,
cites `STATUS.json`, and the links above are updated once. The move set is
specified in [`docs/integration/main_xxxii/MAIN_ARCHITECTURE.md`](../integration/main_xxxii/MAIN_ARCHITECTURE.md).

Until then, treat this directory as a routing stub: its purpose is to hold
the pointer so `docs/ARCHITECTURE.md` and the CI gate can reference a stable
location.
