# Ascensio V · Integration and acceptance

[Archive acceptance](ARCHIVE.md) · [Live intake and Git pins](LIVE_INTAKE.json) · [Restart record](PROGRESS.md)

[Campaign overview](../../ascensio/ASCENSIO_V.md) · [Pinned intake](intake.json) · [Reproduction](REPLAY.md) · [Previous archive](../ascensio/README.md)

**Objective.** Preserve all unique research after Ascensio IV, reconcile the five active frontiers and get a clean, reproducible main. Deliver the best justified mathematics even where a global estimate stays open. This record is a plan and a frozen comparison set. No donor has been joined by this packet.

## First checkout

Start from a clean worktree with [project instructions](../../../AGENTS.md). Confirm the active main, open PRs, branch rules and the scope of the current maintainer request. If this packet is still in a draft, preserve it as a separate first step. Never take a frozen document as standing permission to change refs. Use draft PRs and ordinary merge commits to retain ancestry. Leave existing donor refs, old drafts, archives, tags and releases alone.

~~~sh
python docs/integration/ascensio_v/verify_intake.py
python docs/integration/ascensio_v/probes.py
~~~

Run the full comparison below after fetching history. If the clone is shallow, first use `git fetch --unshallow origin`. Record a **fresh** manifest next to [intake.json](intake.json) when heads move. Do not regenerate the historical one from live branches. In the fresh record classify each checked pin as already reachable, unchanged and pending, moved with a reviewed delta, superseded with evidence, parked with reason, or inaccessible. Preserve both dated pins when a ref moved. Count each donor once even where several descendants carry it.

## Intake at Ascensio IV

The [Ascensio integration record](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/integration/ascensio/README.md) records the 119 origins from #1015 through #1133. [#1134](https://github.com/femboy2112/SUCC/pull/1134) joined nine tips. [#1135](https://github.com/femboy2112/SUCC/pull/1135) established the topological groupoid and marked observation spine. [#1136](https://github.com/femboy2112/SUCC/pull/1136) and [#1137](https://github.com/femboy2112/SUCC/pull/1137) added the suffix, deck, moving-spectrum and earlier-prefix results. Use the [live ledger](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/ascensio/LEDGER.md) alongside the older audit overrides.

| Verified scope | Finding | Consequence |
|---|---|---|
| Open PRs, paginated by creation time | 224 drafts. All 119 old heads matched their DAG pins. 115 were still open at intake. #1015, #1017, #1025 and #1061 are closed. All nine old tips compared zero commits ahead of main. | Skip unchanged old heads. Reopen review only for an actual new delta or a challenged claim. |
| New work | #1138–1246 inclusive, 109 comparisons. Seven direct main bases. Twelve leaves under exact PR base/head matching. GitHub reported each leaf ahead and zero behind this main. | Confirm transitive reduction locally. A PR base, a Git parent, a citation and a required proof are four different relations. |
| File inventory | 1,308 distinct comparison paths. 1,097 under `research/` in 124 directories, 85 under `observational_succ/`, 121 under `tests/`, four under `docs/`, one root README. 97 SHA256SUMS paths and 93 split parts across 11 directories. | Fetch full history. Three tip comparisons returned exactly 300 files. Build the inventory from local Git objects and per-PR deltas, never those three aggregate lists alone. |
| CI at the twelve incoming tips | The failed push and PR validation runs on every tip stopped both Python jobs at the mathematics catalog check. [Example run](https://github.com/femboy2112/SUCC/actions/runs/53083025043/job/164376959517) reports stale or missing `docs/math_memory/CLAIM_CATALOG.json`. A [successful push run](https://github.com/femboy2112/SUCC/actions/runs/52128007720) exists for the pinned main SHA alongside cancelled runs. | Regenerate after joining. The first failure says nothing about later checks. Do not waive them. |
| Review boundary | GitHub connector metadata, 1,253 branch names, all open PR file lists, one primary record per new research directory, selected proofs, implementations and replays. The intake used a pinned subset of files. | The branch names are an inventory, not reachability evidence. No whole-repo build, Lean check, exhaustive branch audit or blanket proof audit is claimed here. |

### Proposed join order

The incoming PR-relative commit counts sum to 283. Recount unique commits using Git. The table shows new comparisons in each row after earlier rows, with the shared fork made explicit. Short IDs are for reading. Full pins and ordered chains are in the JSON.

| Wave | Tip and head | Comparison chain to preserve | Scientific role |
|---|---|---|---|
| A | [#1149](https://github.com/femboy2112/SUCC/pull/1149) `a8bd58cc6d` | 1146 → 1149 | Cubic local realization, cyclic cokernel and ghost exclusion |
| A | [#1153](https://github.com/femboy2112/SUCC/pull/1153) `07db29f8cc` | 1139–45 → 1148 → 1151 → 1153 | Retrospective jets, waits, Newton lifting, source separation, tail debt, causal diagrams and receiver height |
| A | [#1156](https://github.com/femboy2112/SUCC/pull/1156) `05ad08b716` | 1147 → 1150 → 1152 → 1154–56 | Klein quartic, seven seam, virtual diagrams, ternary Ward current, bipolar staircase order |
| A | [#1195](https://github.com/femboy2112/SUCC/pull/1195) `f1f29f76f4` | 1195 | Differential of an observer frame, rank, learning and intervention |
| A | [#1197](https://github.com/femboy2112/SUCC/pull/1197) `308fcdbde3` | 1194 → 1197 | 7↔11 transport, four oriented sectors, endpoint gauges |
| B | [#1161](https://github.com/femboy2112/SUCC/pull/1161) `63ad984011` | 1138 → 1157 → 1158 → 1160 → 1161 | Valence, Pascal, Fibonacci, continuum addresses, anchor exhaustion |
| B | [#1200](https://github.com/femboy2112/SUCC/pull/1200) `f40c93cf50` | from 1158 via 1159 → 1162 → 1163 → 1193 → 1196 → 1198 → 1200 | Pisot innovation, evaporation, bipolar lag, silent recharge, exterior radiation |
| C | [#1174](https://github.com/femboy2112/SUCC/pull/1174) `96a9aaead9` | 1164–69 → 1171 → 1174 | Talisman common bank, direct carry, activation, predictive geometry |
| C | [#1189](https://github.com/femboy2112/SUCC/pull/1189) `26a90e349c` | from 1169 via 1170 → 1172 → 1173 → 1175–88 → 1189 | Signed pressure, historical selection, congruence exhaustion and Gaussian charged codes |
| D | [#1230](https://github.com/femboy2112/SUCC/pull/1230) `a26a75765a` | from 1188 via 1190–92 → 1199 → 1201–03 → 1205 → 1207 → 1209 → 1211 → 1213 → 1214 → 1216 → 1218 → 1220 → 1224 → 1227 → 1230 | Selector, Zappa, inference, bipolar decoder, Hurwitz, three-clock closure, pole contact and commutators |
| D | [#1244](https://github.com/femboy2112/SUCC/pull/1244) `ea7e350bfc` | from 1203 via 1204 → 1206 → 1208 → 1210 → 1212 → 1215 → 1217 → 1219 → 1222 → 1225 → 1228 → 1232 → 1234 → 1236 → 1238 → 1240 → 1242 → 1244 | EHHS, decoder transport, primitive pair, Chebyshev, stopping budget, Borwein, virtual rank and mantissae |
| D | [#1246](https://github.com/femboy2112/SUCC/pull/1246) `04c51392ed` | from 1219 via 1221 → 1223 → 1226 → 1229 → 1231 → 1233 → 1235 → 1237 → 1239 → 1241 → 1243 → 1245 → 1246 | Impedance, admittance, real and local compatibility, denominator, reflection, replenishment, grounding and toll |

**Three places a mechanical merge loses meaning**

1. [#1138](https://github.com/femboy2112/SUCC/pull/1138) alone contains 121 commits, 121 paths and **15** packets. Index valence, spectral rigidity, chronological closure, affine sign, causal integral, source exhaustion, universal activation, causal and bipolar navigation, regeneration, fundamental clock, ternary odometer, grading, adelic fibration and staircase shield separately. [#1222](https://github.com/femboy2112/SUCC/pull/1222) also contains two distinct packets.
2. [#1211’s provenance note](https://github.com/femboy2112/SUCC/blob/332e7dc292118d970553e4ee99bf849515eae220/research/2026-12-31/principia_decodificationis_bipolaris/PROVENANCE.md) records a transfer from #1204/#1206/#1208 onto #1209. The intake review compared all **30 shared paths outside the documentation directory** with their original PR heads. All matched. Preserve both histories, represent one donor family, and reconcile the reported 60 inserted ledger lines by content and origin. That transfer does not imply Git ancestry. Also record #1193 reading #1192, #1199 reading the recharge line, and #1228/#1232 using sibling AC/CA material.
3. Four repeatedly touched documents need content-aware reconciliation. `docs/CLAIM_LEDGER.md` appears in 8 comparisons, `docs/ascensio/LEDGER.md` in 66, `docs/ascensio/OPERATION_TALISMAN.md` in 27 and `docs/ascensio/README.md` in two. Inspect the one replaced root README row in #1164 and retain the new Talisman navigation alongside the campaign link. Keep unique paragraphs, historical statements and scope. No whole-file “ours” or “theirs” resolution.

## Integration procedure

### A. Establish the baseline before changing it

1. Follow [AGENTS.md](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/AGENTS.md), [CONTRIBUTING](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/CONTRIBUTING.md), the Ascensio handoff, `docs/METHOD.md`, [status guide](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/status/README.md) and nested instructions. Record remote, full commit, worktree status, tool versions, rules and check names. Use a fresh non-main worktree with full history. Preserve unrelated changes.
2. Enumerate all live PRs and refs, including newer work. Check reachability for every old and new SHA. Fetch donor objects by authorized refs if missing. Record changed refs, new work, duplicate content and branch-only commits separately. Compare with the earlier five parked commits in the Ascensio integration record. Keep them parked unless separately reviewed. Missing access is unknown, not absence.
3. Run the baseline validation below and save exact logs keyed by commit, command, environment and exit status. Distinguish inherited problems from new ones. Before modifying any imported path inspect `provenance/IMPORT_MANIFEST.json`, its frozen dossier and originating Git object. Do not change originals.

~~~sh
git status --short --branch
git rev-parse --is-shallow-repository
git fetch origin --no-tags '+refs/heads/*:refs/remotes/origin/*'
git rev-parse origin/main
git for-each-ref --format='%(objectname) %(refname)' refs/remotes/origin
git rev-list --topo-order --reverse --remotes=origin --not origin/main
python docs/integration/ascensio_v/verify_intake.py --git
~~~

Use `git merge-base --is-ancestor` on actual objects. Recompute true maximal heads, independent of PR base labels. For each comparison run `git diff --raw --no-abbrev --no-renames -z BASE HEAD`. Record file mode and old/new object ID. Keep a machine-readable record of comparison base, parents, fork, source directory, test paths, receipts, manifest path, active review, and cross-stack reads. Distinguish merge ancestry, byte identity, citation, mathematical implication, equivalence, control and supersession.

### B. Preserve, then interpret

**PR 1 · Archive and reproducible integration.** Create a draft integration PR against refreshed main. In the integration branch join each verified maximal tip separately with an ancestry-preserving merge commit. Use `git merge --no-ff --no-commit <verified-SHA>` only after confirming the intended comparison. Each intermediate join is a checkpoint. Reproduce previous plus new ledger text at the paragraph level, preserving unique provenance and resolving inserts in context. Compare the live result with each donor tree. A missing or differently scoped payload blocks archival acceptance. Resolve genuine differences with an explicit receipt. Do not resolve a conflict by discarding either side or amending donor history. Preserve source versions and add a compatible live adapter where required.

Use `docs/integration/ascensio/` as precedent for a **new** versioned audit beside this guide in `docs/integration/ascensio_v/`. Include original comparisons, the full reduced graph, disposition, differences, integrity verifier and resumable replay. The source inventory remains distinct from the proof ledger. Verify all donor digests in their original trees with their stated relative roots, all source pins, sorted contiguous part indices, packed hashes, decompressed canonical lengths and raw hashes. Verify equal transported blobs, check the ledger splice separately and explain every exception. Do not use a generated aggregate receipt to certify its own inputs. Run each receipt generator in separate temporary output or a disposable worktree. Some probes overwrite files or remove prior parts. Do not combine results from changing trees.

Append verified rows to `docs/principia/SOURCES.tsv` in its actual four-field format, one source origin and correct comparison base per PR. Retain one-to-many packet IDs and copied-blob aliases. For new work pin a stable preceding source commit to avoid self-reference. Inspect the [registry code](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/principia/registry.py), [catalog builder](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/scripts/build_math_memory.py) and [status generator](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/scripts/source_status.py). The catalog builder has historical hash locks. Use a companion tool for new behavior. Rebuild derived data only after the tree is settled and repeat to a clean second generation. No new donor result outranks a reviewed audit by default.

**PR 2 · One live navigation and claim system.** Build on the merged archive or stack while pending. Update root navigation, `docs/ascensio/README.md`, `LEDGER.md`, `HANDOFF.md`, the Talisman campaign, `docs/CUCC.md`, `docs/ARCHITECTURE.md`, `docs/ROADMAP.md`, the live claim ledger and the current instructions where their routing is stale. Preserve historical page bodies and scope. Update source inputs for the five generated `docs/frontiers/` pages and regenerate. Add a single current route from each problem to its strongest reviewed result, exact missing estimate, nearest failed shortcut and executable next test. Link in both directions. Use the existing atlas and registry.

Key claims by origin PR, SHA, path, local ID and statement locator. Include hypotheses, clock, quantifiers, units, amplitude or probability law, status, proof type, dependencies, correction, control, last check and next discriminator. Distinguish transformations that preserve information from those that improve estimates. Reject bare ambiguous IDs. Examples include RD #1182/#1224, CL #1173/#1220, DO #1195/#1208, CP #1175/#1217/#1243 and IC #1205/#1221/#1225. Keep the earlier 28 unresolved graph destinations, four unresolved registry entries and 187 warnings as dated baselines. Review [locator proposals](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/integration/ascensio/LOCATORS.md) including 210 and 217. Show old, resolved, newly unresolved and remaining items. A matching name is insufficient evidence of equivalence.

**PR 3 · Shared observer machinery and arithmetic probes.** Prefer small additions to existing modules and focused test adapters. Provide explicit source witnesses, lawful descent, refinement cost, the conditional entropy comparison, paired mantissa/conductance clock, signed Weil test, and example command per problem. Retain failed stronger variants. Give the paper proof and its controls before formalizing the smallest stable statements. Good Lean targets are the auxiliary alphabet bound, a two-coordinate descent obstruction, and the paid-return inequality from explicit integer hypotheses. State the precise boundary of any formalization. Do not duplicate old descent declarations or assume a theorem under another name.

**PR 4 · Independent review and closeout.** Recompute checks on the latest integrated head, report remaining assumptions, remap active ancestors, and verify clean checkout and regenerated indexes. Merge only accepted units within explicit authorization. Do not squash away ancestry. Verify the resulting default-branch SHA, final push CI and reachability. Report redundant open drafts in a closure table. Do not close, delete or rewrite donor refs as part of this assignment. If a check or permission blocks a merge, keep useful checked work in the draft, continue safe independent work, and provide the failed command, log and precise next action.

### C. Reproduction and acceptance

Use fresh environments following [CI](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/.github/workflows/ci.yml) on Python 3.10 and 3.13. Check the actual workflow on the current branch. The following commands are the core, not a substitute for all workflow jobs. In a disposable worktree, after registering the inputs, regenerate with the three write commands. Baseline and final checks run without those writes.

~~~sh
python -m pip install -e ".[test]"
python docs/principia/registry.py --rebuild
python scripts/build_math_memory.py --write
python scripts/source_status.py --write
~~~

~~~sh
python scripts/verify_provenance.py
python docs/integration/ascensio/verify.py
python docs/principia/registry.py --check
python scripts/build_math_memory.py --check
python scripts/source_status.py --check
python scripts/verify_math_memory_graph.py
python -m unittest discover -s tests -p 'test_*.py'
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
lean formal/Ascensio.lean
lean formal/AscensioAffine.lean
lean formal/AscensioDeck.lean
git diff --check
git status --short
~~~

Run the new verifier, new Lean files, donor replays, link and locator checks, other CI jobs and full discovery from an installed clean tree. The Ascensio handoff specifies Lean 4.14.0 core for those three files. Check separate Mathlib projects on their actual pins. Preserve both import orders for `pingpong`, `vacuum`, `coherence` and new generic `probe` or `restore_carry` modules. Scope harness repairs to qualified imports and compare assertion bodies. Demonstrate that a dropped carry, mutated source pin, lost archive part, broken range condition, missing ternary guard and ambiguous claim ID each fail the appropriate check.

**Acceptance means** every in-scope comparison is accounted for with verifiable ancestry or a named, justified exception. The new source inventory and all generated views reproduce. No unexplained donor differences, stale links to active entries, silent claim promotions or hidden test exclusions remain. The five frontiers route to precise proof obligations. Required checks pass on the actual landing candidate and final main is verified. If protected rules prevent a merge, say so. A green integrated tree has value even with open mathematics.

### D. Record a restart point after each PR

Keep a short `PROGRESS.md` alongside this guide when execution begins. Include the exact base and tested head, current PR, last joined source, outstanding branches, catalog and receipt deltas, proof review decisions, failing command if any, and the next unblocked operation. Link the final merge SHA and its fresh CI result rather than inferring a landing from a branch name. A newer push needs its own comparison. Keep a failed trial and its refutation visible in the claim ledger.

| Acceptance unit | Evidence to retain | Condition that prevents promotion |
|---|---|---|
| Archive | Verified object IDs, actual reachability, original manifests, decoded carry, test and exception inventory | Any unexplained missing or differing source |
| Navigation | Rebuilt registry, five generated pages, current ledger, audit overrides and working source links | Unqualified claim collision, stale view or upgraded donor label without review |
| Cross-branch work | Matched clocks, source-native checks, proofs or counterexamples and executable controls | An unpaid input or a hidden substitution of averages for selected sources |
| Landing | Clean second generation, mandatory checks, current CI, source ancestry and resulting main | A required check missing, blocked or failed |
