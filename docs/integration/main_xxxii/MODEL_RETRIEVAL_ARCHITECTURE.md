# MODEL_RETRIEVAL_ARCHITECTURE — how a new agent finds what we already proved

Goal: a model entering main answers "what have we already proved that is relevant to problem X?" with claim IDs, operative status and source lines, in a few reads, without rereading the repository.

## 1. Measured today (B3, five test questions on main)

| Question | Result |
|---|---|
| Where is TARGET PS defined and what is its status? | PASS (README routing table, 2–4 reads) |
| What is proved toward RH on the SUCC route? | PASS |
| What is the objective observer? | PASS |
| What is proved toward Collatz? | PARTIAL: the November Collatz packets appear in no index |
| What is known about mixed second differences of carry functionals? | FAIL: grep over about 35 files, no summary anywhere |

Other findings: AGENTS.md (last changed Oct 10) never points to the routing table; `docs/math_memory` stopped at Main XII (Oct 27) and has no CUCC coverage; the catalog reads only supplement tables and contains no Principia or Main XXIX–XXXI IDs; it silently skipped 244 IDs (fixed in B8).

## 2. Design (all layers derive from the canonical corpus; no second knowledge base)

| Layer | Artifact | Built from | When |
|---|---|---|---|
| 0 Entry | `AGENTS.md` "Where to look" → README routing table → `docs/integration/main_xxxii/README.md` | hand-written, 15 lines | B9.2 |
| 1 Registry | `docs/integration/main_xxxii/MASTER_THEOREM_REGISTRY.json` (2,881 rows: donor status, audited status, examined level, origin path:line, dependencies) | `tools/build_registry.py` over investigator outputs + `CLAIM_CATALOG.json` | B9.1 (now); regenerated as STATUS.json in B14 |
| 2 Graph | `MATHEMATICAL_DEPENDENCY_GRAPH.json` (2,977 nodes, 650 typed edges, cycle report, unregistered endpoints) | same tool + `RELATION_GRAPH.json` | B9.1 |
| 3 Source lookup | `python docs/principia/registry.py --pr <origin> <ID>` (325 origins after B6) | git objects | exists; B6 extends |
| 4 Frontier packets | `CURRENT_FRONTIER.md` (one section per problem: proved, equivalent, refuted, open, missing arrow, hostile controls) | reconciled audit | B9.1 |
| 5 Bridges | `THEOREM_COMPOSITION_ATLAS.md` | reconciled audit | B9.1 |
| 6 Dictionary | `investigators/A4/dictionary.md` + A1 §6 translation table | audit | B9.1 |

## 3. Retrieval recipe (to be printed in AGENTS.md "Where to look")

1. Read `docs/integration/main_xxxii/CURRENT_FRONTIER.md` for the problem family.
2. Query the registry: `python3 -c "import json;d=json.load(open('docs/integration/main_xxxii/MASTER_THEOREM_REGISTRY.json'));[print(c['id'],c['audited_status'],c['origin']['path']) for c in d['claims'] if 'KEYWORD' in (c.get('statement') or '')]"`.
3. Follow `depends_on` and graph edges; open the source at `origin.path:origin.line`; confirm the donor text with `docs/principia/registry.py`.
4. Check `CLAIM_AUDIT.md` for an overlay row before quoting a status.
5. Before inventing a phenomenon, search the dictionary and the registry for older names (the CUCC core had eight names in two months).

## 4. Minimal proof-context bundle (template)

For any claim C: statement, hypotheses, quantifiers (from the registry row); its `requires` closure in the graph; the hostile controls listed with it; donor and audited status; the exact source line. The frontier packets in `CURRENT_FRONTIER.md` are hand-made instances of this bundle for the four live problems.

## 5. Determining the canonical representation of a result

1. If the ledger head or an integration `CLAIM_AUDIT.md` has an overlay row, that row's operative status governs; the donor text stays the statement of record.
2. Otherwise the earliest donor with a proof is the origin; later restatements are linked as `equivalent_to` or `generalizes` in the graph (example: Lean `observation_pair_universal` is the origin of CNJ-01).
3. Path-qualified IDs only (`research/2026-12-17/principia_rigiditatis_mahler_radialis MR-04`), never bare prefixes when a collision exists.

## 6. Automated checks

Existing: `verify_provenance.py`, `registry.py --check`, `build_math_memory.py --check`, `verify_math_memory_graph.py`. Added by B8: the catalog and registry checks run in `ci.yml`, and the catalog warns on under-catalogued namespaces. Proposed for B14: STATUS lint, Principia prefix-collision lint, stale-pointer check (doc text naming a Main edition that is not the ledger head), dead-reference check that excludes frozen archives.
