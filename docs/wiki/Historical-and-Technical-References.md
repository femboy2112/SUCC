# Historical and Technical References

*Status: π base-16 normality is **OPEN**; π base-3 normality is **OPEN**; RH is **OPEN** — RH PROVED: **NO**. This page tells you how to find, check, and trace any result in the repository. It indexes and audits; it certifies no proof.*

Observational SUCC is a large, long-running research repository: dozens of consolidation waves, thousands of claim rows, many research dossiers, Lean receipts, and preserved counterexamples, all in one tree. This page is the map to the map. It explains the two layers of record (discovery versus canonical), where the authoritative status of any claim actually lives, how the repository is laid out, how to run the verification gates yourself, and the provenance of the current state.

The culture rule repeated throughout: **indexing a result is not proving it.** The discovery layer makes things findable and checkable; the truth of each result lives in its dossier, its ledger entry, and its machine-checked receipt — and the two hardest results, π normality and RH, remain **OPEN**.

For how the *concepts* are organized, see **[Navigating the Research](Navigating-the-Research.md)** (the long-form guide this page summarizes) and the **[Encyclopedia of Observational SUCC](Encyclopedia-of-Observational-SUCC.md)**.

---

## 1. Two layers: the discovery layer finds, the canonical record judges

There is a clean separation of powers in the repository.

**The discovery layer** makes results *findable*. It is a cross-topic index — a topic atlas (human half-memories to precise locations), a typed relation graph (concept nodes with provenance-pinned, evidence-bearing arrows), and a machine-built claim catalog (every claim row with its exact file, line, raw text, and content hash). Writing the body of research as a set of claims $`C = \lbrace c_1, c_2, \dots \rbrace`$, each with a status $`\sigma(c)`$, the discovery layer is a map

```math
\mathcal{I} : C \longrightarrow (\mathrm{location},\ \mathrm{provenance},\ \mathrm{typed\ relations})
```

that deliberately **does not compute** $`\sigma`$. It records *where* each status is decided and lets you jump there; it never signs the deed. The claim catalog goes so far as to stamp every entry with the constant authority string `UNCLASSIFIED_RAW; read original text`.

The discovery layer lives under `docs/math_memory/` — the index [`docs/math_memory/INDEX.md`](../../docs/math_memory/INDEX.md), the schema [`docs/math_memory/SCHEMA.md`](../../docs/math_memory/SCHEMA.md), the [`TOPIC_ATLAS.md`](../../docs/math_memory/TOPIC_ATLAS.md), the [`RELATION_GRAPH.json`](../../docs/math_memory/RELATION_GRAPH.json), and the [`CLAIM_CATALOG.json`](../../docs/math_memory/CLAIM_CATALOG.json). Its scope is the current checkout only; it does not see unmerged pull requests or archived commits. The catalog is rebuilt deterministically by [`scripts/build_math_memory.py`](../../scripts/build_math_memory.py) (`--write` to regenerate, `--check` to verify), and the graph's shape is linted by [`scripts/verify_math_memory_graph.py`](../../scripts/verify_math_memory_graph.py) — which checks pin structure, allowed statuses and relations, and acyclicity of dependencies, but explicitly does *not* check mathematical truth.

**The canonical record** *judges*. It is where the real "is this proved?" answer comes from: the status function

```math
\sigma : C \longrightarrow \lbrace \mathrm{CLASSICAL},\ \mathrm{PROVED\ (LOCAL)},\ \mathrm{TESTED\ MODEL},\ \mathrm{HYPOTHESIS},\ \mathrm{CONDITIONAL},\ \mathrm{UNVERIFIED},\ \mathrm{OPEN},\ \mathrm{REFUTED} \rbrace
```

plus a name-resolution from an ambiguous bare prefix to a stable fully-qualified ID. The canonical record is:

- [`docs/CLAIM_LEDGER.md`](../../docs/CLAIM_LEDGER.md) — the historical book of record: theorem IDs, their proof status, and the counterexamples that killed the overclaims.
- [`docs/CLAIM_INDEX.md`](../../docs/CLAIM_INDEX.md) — the convenience index over those claims.
- [`docs/CLAIM_NAMESPACE_REGISTRY.json`](../../docs/CLAIM_NAMESPACE_REGISTRY.json) — the single source of truth for claim-ID names (so two rounds that both used a prefix like `PH-` are not conflated); it carries the top-level constant `RH_PROVED: "NO"`.
- [`docs/principia/`](../../docs/principia/) — the proof-spine and claim supplements for the manuscript-level program, including the π proof spine and the open TARGET PS criterion.

The authority order is explicit: historical authority is the ledger, the index, the namespace registry, the original dossiers, and the actual Lean/kernel/CI receipts — in that order. The ledger is authoritative, the index is a convenience, the catalog is derived.

For the per-claim scoreboard built on top of this record, see **[Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md)** and the keystone **[What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md)**.

---

## 2. Where things physically live — the repository layout

The tree partitions by *role*, and the role maps onto the authority hierarchy above: living code and docs (editable), the canonical record (authoritative status), and immutable provenance (byte-frozen origin).

- `observational_succ/` — the installable Python package: the general carrier/observer theory, with no runtime dependency on any RH repository.
- `tests/` — the regression suite plus native SUCC tests and source-integrity checks.
- `scripts/` — reproducible probes and audit tools.
- `docs/` — conceptual architecture, claim status, roadmap, outbound contracts, the `docs/principia/` manuscript program, and the `docs/math_memory/` discovery layer.
- `handoffs/rh/` — reviewed, standalone RH exports, *not* auto-synchronized with any source RH repository.
- `provenance/origins/` — byte-identical founding documents, treated as immutable historical context.
- `provenance/IMPORT_MANIFEST.json` — a content-addressed map of source Git blobs to destination blobs, recording the historical artifacts (mechanically namespaced Python files and unchanged documents) carried into this tree.
- `.github/workflows/ci.yml` — the tested Python CI matrix.

This is the "Repository layout" section of [`docs/ARCHITECTURE.md`](../../docs/ARCHITECTURE.md); the import manifest is [`provenance/IMPORT_MANIFEST.json`](../../provenance/IMPORT_MANIFEST.json). The frozen originals are an integrity anchor — they let anyone confirm the imported historical material was carried over byte-for-byte, not quietly rewritten — not a claim of any result.

---

## 3. Running the checks yourself — the verification gates

The honest answer to "should I trust the index?" is "verify it." The repository ships a small set of commands that re-derive the provenance, run the full test suite, and exercise the foundational probes. Each probe is designed to print its own boundary.

```sh
python -m pip install -e ".[test]"
python scripts/verify_provenance.py                 # SOURCE_PROVENANCE_VERIFIED, truth:false
python -m unittest discover -s tests -p 'test_*.py' # full suite
python scripts/observer_foundations_probe.py        # finite survival != universal proof
python scripts/ordinal_succ_report_probe.py         # positive-definiteness NOT proved
```

The load-bearing detail is the pair returned by the provenance script: source provenance is verified while the mathematical-truth flag stays false. The script attests that the *bytes* match their recorded origin and simultaneously refuses to assert that the *mathematics* is true — the whole epistemic stance of the project compressed into one return value. A passing suite is **TESTED MODEL** evidence at finite scope, never a proof certificate; a colimit or $`\omega`$-limit is an *ideal* limit, not completed infinite elapsed computation.

The development method that turns a proposal into a labeled claim — steelman, then an adversarial crucible *with a receipt*, then a labeled verdict — is documented in [`docs/METHOD.md`](../../docs/METHOD.md). The standing research discipline is in [`AGENTS.md`](../../AGENTS.md).

---

## 4. Main XXIX and the earlier editions

The [origin crosswalk](Bookset-Origin-Crosswalk.md) links the texts used for this edition. Each source link includes its full commit. The [integration dossier](../../docs/integration/main_xxix) distinguishes preservation, review and validation. Earlier page versions remain in the wiki history. The [former scoreboard address](What-We-Have-and-Have-Not-Proved.md) redirects readers to the current guide.

### Previous edition · Main XXVIII

- **Main branch head:** `40a20286`.
- **Integration pull request:** [#855](https://github.com/femboy2112/SUCC/pull/855).
- **Integration record:** [`docs/integration/main_xxviii/`](../../docs/integration/main_xxviii) — the donor dispositions, authority ledger, and synthesis for this wave.

At this integration the source registry was extended with the newly consolidated donor packets, the full suite was recorded green, and the provenance checks passed. None of that changes the truth boundary: the Main XXVIII record consolidates and audits work, but it promotes no conjecture to a theorem. π base-16/base-3 normality, RH, general physical ER=EPR, and quantum gravity remain **OPEN**.

---

## Where to go next

- **[Navigating the Research](Navigating-the-Research.md)** — the long-form guide to the three lookup paths, with worked examples.
- **[Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md)** — the per-claim table of status and primary reference.
- **[The Complete PRINCIPIA Bookset](The-Complete-PRINCIPIA-Bookset.md)** — the manuscript lineage the `docs/principia/` record documents.
- **[Glossary and Notation](Glossary-and-Notation.md)** — the terms and symbols used across every page.
- **[Start Here What Is Observational SUCC](Start-Here-What-Is-Observational-SUCC.md)** — the entrance, if you arrived here first.

*The ledger is authoritative; the index is a convenience; the catalog is derived; and a green suite is TESTED-MODEL evidence at finite scope only. π base-16/base-3 normality: OPEN. RH: OPEN (RH PROVED: NO).*
