# Searching the source and theorem registry

Use the [packet directory](PACKETS.md) to open the relevant manuscript and its validation record. Use [the ingredients table](INGREDIENTS.md) for an argument's hypotheses, dependencies, control and next use. The [machine index](SOURCE_INDEX.jsonl) searches the written source at the indicated Git blob and line, including ledger rows with their original status and hostile controls. In packets with informal titles, the title and line locate the statement.

## Finding a source in Main XXIX

The [frozen source table](SOURCES.tsv) distinguishes **262 origins**. Each row pins an authored head and its comparison commit. The [packet register](PACKETS.md) gives **270 reading entries** because the nine manuscripts in [#888](https://github.com/femboy2112/SUCC/pull/888) have separate starting texts, local ledgers and evidence. Open [SOCIETATIS](../../research/2026-12-11/principia_societatis/README.md) for the fellowship and [NORMAE CYCLI](../../research/2026-12-12/principia_normae_cycli/README.md) for the Collatz normalization. Their shared origin does not make the claims interchangeable.

| Source question | Lookup from the repository root |
|---|---|
| What does complete CUCC distinguish? | `python docs/principia/registry.py --pr 905 CP-03` |
| Where is the source-alias counterexample? | `python docs/principia/registry.py --pr 888 SO-R1` |
| How do six-cell interactions first appear? | `python docs/principia/registry.py --pr 900 DG-118` |
| Which source files in COMPLETIONIS cite CONIUNCTIONIS? | `python docs/principia/registry.py --pr 905 --mentions 887` |
| Where are the different ledgers for selected-path and inverse-tree estimates? | `python docs/principia/registry.py --pr 883 --role ledger` and `python docs/principia/registry.py --pr 884 OM-T2` |
| Where are the two recovered manuscripts without PRs? | `python docs/principia/registry.py --origin DIS RD-01` and `python docs/principia/registry.py --origin ML ML-01` |

**Keep three relationships separate.** The comparison commit isolates a Git delta. For instance, #890, #892, #894 and #900 branch from different commits within #888. The `mentions` map records the first matching line for each literal registered PR number in indexed Markdown outside fenced blocks. The filter recognizes bare references such as `#888` and direct repository PR links. It can include self-references and cannot expand ranges or infer unnamed sources. A mathematical dependency needs the actual hypothesis and its use in the proof. Read the linked passage, [ingredients](INGREDIENTS.md) and [proof spine](PROOF_SPINE.md) before carrying a conclusion across that edge.

**Resolve local IDs in their own sources.** The [namespace contract](../CLAIM_NAMESPACE_REGISTRY.json) keys a Principia locator by origin, original path and one-based line. Historical supplement FQIDs still require an exact registered table cell. The following examples explain why a bare text match alone fails.

| Shared label or path | First source | Second source |
|---|---|---|
| AN-01 | [ANGUSTIAE](../../research/2026-12-11/principia_angustiae/FRONTIER.md) examines recovery through a channel | [ANULI](../../research/2026-12-11/principia_anuli/README.md) compares two entropy failure modes |
| IN-01 | [INCERTITUDINIS](../../research/2026-12-11/principia_incertitudinis/README.md) calibrates affine uncertainty | [INSTRUCTIONIS](../../research/2026-12-11/principia_instructionis/CLAIMS.md) defines the instruction algebra |
| DE-01 | [DEALBATIONIS](../../research/2026-12-11/principia_dealbationis/CLAIMS.md) follows the 3-primary digit | [DEBITI](../../research/2026-12-12/principia_debiti/README.md) tests descent of an actual Collatz seed |
| Original folder `principia_matricum` | [#863 MATRICUM](../../research/2026-12-11/principia_matricum/README.md) uses MT | [ML MATRICUM ET LIMINIS](../../research/2026-12-11/principia_matricum_et_liminis/README.md) keeps its complete separate packet at a new directory |

The other recovered branch [DISINTEGRATIONIS](../../research/2026-12-09/principia_disintegrationis/README.md) extends #822. Its frozen catalog delta remains visible at the original head. The [checkout catalog](../math_memory/CLAIM_CATALOG.json) is regenerated from the combined tree. Local manuscript IDs, failed controls and open goals remain searchable without turning them into approved theorem aliases.

## Earlier lookups


```sh
python docs/principia/registry.py --pr 737 GO-01
python docs/principia/registry.py --pr 738 GO-01
python docs/principia/registry.py --pr 746 TA-01
python docs/principia/registry.py --pr 714 TA-01
python docs/principia/registry.py --pr 749 --role probe-or-script
python docs/principia/registry.py --pr 749 --role record
python docs/principia/registry.py --pr 749 --text 'TARGET PS'
python docs/principia/registry.py --origin FQR 'FQR-01'
python docs/principia/registry.py --role formal-source 'ancestral'
python docs/principia/registry.py --check
```

The base index works without a Git history. Full-text search and rebuilding need the pinned objects in a full integration checkout. The result link opens the exact source line. To read a proof or validation file locally at its original commit, use `git show <head>:<original-path>`. To compare two archived versions, look up the respective heads in [SOURCES.tsv](SOURCES.tsv). The siblings have complete locally readable packets as well. [PR #737 version](../../research/2026-12-07/interferentia_global_observer_pr737/README.md) · [PR #738 version](../../research/2026-12-07/interferentia_global_observer_pr738/README.md)

## Coverage and reproducibility

Each row in SOURCES.tsv gives an origin, immutable head, ancestral comparison commit and title. The 93 PR packets from #657 through #749 use their actual comparison merge bases. Main XXVIII added #751–854. Main XXIX adds #857–905, DIS and ML. Integration PRs are tracked in the [integration dossier](../integration/main_xxix/README.md). Earlier origins index the historical bridge (#263), the founding note (#618), the Astra and Fable forges (#619, #620), and the new Tenacious D material above the two-parent join (#622). Additional pins cover #306/#309/#310 (base, named Oily–Macaroni source and two-loop grammar), #417 (the successor carrier), #499/#504 (tap actions and null charts) and #646 (the binary clock). The PR-less FQR research commit is measured against its immediate parent, and its later cross-audit also has a pointer in #664. Other historical work can be searched in [the project-wide claim catalog](../math_memory/CLAIM_CATALOG.json) and [registered supplements](../CLAIM_NAMESPACE_REGISTRY.json).

`registry.py --rebuild` reads each changed, resulting Git object, stores every added/modified path and its blob ID, and indexes Markdown headings and labeled ledger/claim entries in research and Principia manuscripts. It also locates named Lean theorem/lemma/axiom lines. Shared project-wide documents get file pointers. `--text` includes the underlying prose and code for unmarked statements, mathematical expressions and inline dependencies. The default lookup searches filenames and exact source locators. Several origins can carry the same path and blob. A repeated row indicates inherited content or a second presentation and supplies one source of evidence. The complete ref and deleted-path archaeology belongs to the integration manifest.

A locator has three parts: origin, original path and one-based line. `#714/TA-01` concerns a rational normalization event. `#746/TA-01` concerns a typed experiment. `#737/GO-01` derives the connection term of an adaptive frame. `#738/GO-01` defines the positive chronological weight. The independent naming also matters for `RH-01` in #678 (a reflected Haar source result). Search within an origin before importing a theorem into an argument.

The role field identifies a file, while the source statement and its hypotheses determine proof authority. A Lean source or an old kernel receipt identifies the specific declarations checked there. A paper proof can depend on a classical theorem or a source-specific lemma. A finite record supports the precise rounds, arithmetic and bounds stated by its protocol. Source ledgers include conjectures, model calculations, negative controls and open goals. For example PS-04 gives the exact selected carry expression and labels its bound open. A text match in a receipt or two programs replaying one source cannot settle that bound. [Method](../METHOD.md) · [PS proof](../../research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md) · [PS validation](../../research/2026-12-07/principia_talisman_sweep/VALIDATION.md)
