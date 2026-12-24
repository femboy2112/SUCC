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

## Partial audit — explicit coverage

A workflow of 8 parallel auditors was launched over the 45 wave-2 packets. 3 returned
structured data; 5 died with cryptanalysis-classifier refusals on routine number-theory
terminology (Weil, Mellin, Fourier, Gaussian, cyclotomic, elliptic). Of the 3 that
returned, 1 returned null placeholders citing the same refusal mid-run.

- **5 packets audited with real findings:** #976 (`principia_elliptica_spectralis`),
  #978 (`principia_phase_space`), #1009 (`principia_nexus_geometrici`), #1011
  (`principia_interstitii_gamma`), #1013 (`principia_reciprocitatis_geometricae`).
- **7 packets covered with null** (auditor refused mid-run): #990–#996.
- **33 packets without any swarm coverage**: #977's 8 inner packets, and #979–#989,
  #997–#1008, #1010, #1012.

Across the 5 audited packets, 19 observations against donor labels were recorded, broken
down as: `UNREGISTERED_COLLISION` (7; prefixes ES, SS, RAD, LL, TZ, NG, IG, RG), `CLASSICAL` (7),
`CONDITIONAL` (4), `REDISCOVERY` (1). **No finding at `REFUTED`. None flagged
`overclaims_flagship=True`. None flagged `zero_positions_used=True`.** Raw auditor
findings archived at `investigators/wave2/partial_audit.json`; they are observations, not
status changes.

The strongest-looking auditor result (a8cf, on #976): *"The stated targets are EQUIVALENT
to base-16 normality of pi, not smaller steps: the packet says so for the LADDER family
(LAG_LADDER.md:57), for absence of the zero atom over all h (LAG_LADDER.md:65) and for
maximal entropy."* This matches wave-1 CURRENT_FRONTIER.md §1.3's firewall: an equivalent
restatement of normality is not progress on it.

The 33 unaudited packets cannot inherit this signal. **Reading a wave-2 claim: use the
donor label with the AGENTS.md discipline** (domain, definitions, hypotheses,
quantifiers, status label, boundary). The partial audit does not substitute for a
per-packet review of the unaudited 33.

## Not claimed here

- No test suite completion certificate. Full unittest suite was launched after the merges;
  final count will be recorded in a follow-up commit, not inferred.
- No merge, no publish, no PR disposition. Main is unchanged; Main XXXII is still a draft
  PR.
- No status promotion. π base-16 normality, RH on the SUCC route, Collatz universal
  convergence and physical EHHS readings remain **OPEN**. `RH_PROVED: NO`.

## Collision risk

Wave-2 packets reuse several bare claim prefixes already minted elsewhere (ES, SS, RAD, LL,
TZ, NG, IG, RG, HV, UM, RE, RL, FM, TA, DE, PT, FC, EJ). Cite by packet path per the Main
XXX/XXXI/XXXII convention; no renumbering. The partial audit catalogues the 9 collisions
it could reach; the other 24+ expected collisions are not individually listed, pending the
unaudited packet audit.
