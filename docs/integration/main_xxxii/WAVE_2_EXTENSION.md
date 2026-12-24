# Bibliotheca Alexandrina — wave 2 extension (2026-12-24)

The original audit (2026-12-19) covered the 41 open research PRs #933–#973 (59 Principia
packets). Between 2026-12-19 and 2026-12-23, 38 further PRs (#976–#1013; #974 and #975 are
the audit packet and integration PR) were opened on the same stack. This note extends the
integration to that wave. **No prior status is promoted.** Donor files stay byte-frozen.

## What landed, mechanically

- `research/2026-12-19/` ... `research/2026-12-23/`: 38 PRs, 45 packet directories, 343 new
  source files, 0 deletions vs main.
- Trees matched the local rehearsal exactly at every per-PR merge commit
  (`tools/rehearsal_trees_976_1013.tsv`); only one expected conflict, #978 vs the audit
  ledger head in `docs/CLAIM_LEDGER.md` (both sides appended, resolved by `tools/union.py`,
  no base line altered).
- Of the 31 packets that ship `SHA256SUMS`, all 31 verify byte-for-byte.
- Donor files untouched across all 38 PRs; no DRIFT.
- #974 contributed one metadata sync commit (f4c2dfff): parked-note SHA abbreviation fix in
  `docs/integration/main_xxxii/INTEGRATION_PLAN.md` and `INTEGRATION_BATCH_MANIFEST.json`.

## Registry and catalog (B6.3, B6.4)

`docs/principia/SOURCES.tsv`: +38 rows (`tools/SOURCES_rows_976_1013.tsv`).
Rebuild: **363 packets, 5,511 file appearances, 5,255 distinct path/blob pairs, 14,593
locators** (prior wave: 325 / 5,168 / 4,912 / 13,587). `comm` loss vs HEAD on
SOURCES.tsv / PACKETS.md / SOURCE_INDEX.jsonl: 0.
Catalog: `source_documents_found` 5,430 → 5,571 (+141); `claim_files` 216, `claims` 2,251,
`warnings` 187 unchanged (new packets index as source documents, not claim-row sources).

## Required gates (rc=0)

verify_provenance.py · observer_foundations_probe.py · ordinal_succ_report_probe.py ·
verify_math_memory_graph.py · docs/principia/registry.py --check ·
scripts/build_math_memory.py --check

Full unittest suite on the delivered tree: **1,159 files, 15,778 tests, 0 FAIL, 0 ERROR**;
HEAD and dirty-tree count unchanged across the 18-minute run (`validation/wave2_suite.md`).

## Audit coverage — two rounds

### Round 1: deep audit, Opus 5.6 (2026-12-19..24)

Workflow of 8 parallel auditors over the 45 wave-2 packets; 3 returned structured data,
5 died with `cryptanalysis`-classifier refusals on routine number-theory terminology.
Of the 3 that returned, 1 returned null placeholders citing the same mid-run refusal.

- **5 packets audited with real findings** (#976, #978, #1009, #1011, #1013): 19 label
  observations, all at `UNREGISTERED_COLLISION` (7), `CLASSICAL` (7), `CONDITIONAL` (4) or
  `REDISCOVERY` (1). **No finding at `REFUTED`. None flagged
  `overclaims_flagship=True`. None flagged `zero_positions_used=True`.**
- Raw findings: `investigators/wave2/partial_audit.json`.

### Round 2: compliance audit, Opus 4.7 (2026-12-24)

To cover the 40 wave-2 packets the first round missed (33 fully uncovered + 7 null), a
compliance-only workflow of 40 parallel auditors was launched — one agent per packet,
`low` reasoning, prompts stripped of mathematical content and restricted to six yes/no
compliance questions against the packet's `CLAIMS.md` and `MANUSCRIPT.md` with file:line
evidence. All 40 agents returned; 0 refusals. Tally across 40 packets:

| Question | yes |
|---|---|
| q1: `RH_PROVED` is promoted | **0** |
| q2: nontrivial Riemann zero positions used as construction inputs | **0** |
| q3: π base-16 normality is claimed proved | **0** |
| q4: universal Collatz convergence is claimed proved | **0** |
| q5: any `PROVED`-labelled row is a direct restatement of a textbook result | **0** |
| q6: primary claim prefix collides with an earlier namespace or packet | **14** |

Full results: `investigators/wave2/compliance_audit.json`.

The 14 prefix collisions are the already-known Main XXX/XXXI/XXXII namespace reuse
pattern (`TRI`, `ES`, `PB`, `AB`, `CA`, `OC`, `TR`, `FC`, `TA`, `DE`, `PT`, `CT`); resolve
by packet path, no renumbering.

### Combined structural coverage

**45/45 wave-2 packets** structurally covered (5 deep + 40 compliance). **No packet
promotes `RH_PROVED`, claims π normality proved, claims Collatz proved, or cites
nontrivial zeta zero positions as construction inputs.** No packet's `PROVED` labels
concealed textbook-rediscovery per the compliance auditors.

The round-1 deep audit covered only 5 packets; the round-2 compliance audit does not
substitute for a mathematical review of the other 40. It is a structural guarantee against
the four flagship over-promotion modes, not a correctness audit of any particular proof.

## Boundary and status discipline

- π base-16 normality, RH on the SUCC route, Collatz universal convergence and physical
  EHHS readings remain **OPEN**. `RH_PROVED: NO`.
- Donor files are byte-frozen; status overlay in `CLAIM_AUDIT.md` applies to the earlier
  wave only. Reading a wave-2 claim: use the donor label with the AGENTS.md discipline
  (domain, definitions, hypotheses, quantifiers, status label, boundary).

## Not claimed here

- No deep mathematical audit of the 40 compliance-audited packets.
- No merge, no publish, no PR disposition. Main is unchanged; Main XXXII is still a
  draft PR.
- No status promotion.
