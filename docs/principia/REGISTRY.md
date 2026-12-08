# Searching the source and theorem registry

Use the [packet directory](PACKETS.md) to open the relevant manuscript and its validation record. Use [the ingredients table](INGREDIENTS.md) for an argument's hypotheses, dependencies, control and next use. The [machine index](SOURCE_INDEX.jsonl) searches the written source at the indicated Git blob and line, including ledger rows with their original status and hostile controls. In packets with informal titles, the title and line locate the statement.

From the repository root:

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

Each row in SOURCES.tsv gives an origin, immutable head, ancestral comparison commit and title. The 93 PR packets from #657 through #749 use their actual comparison merge bases. Earlier origins index the historical bridge (#263), the founding note (#618), the Astra and Fable forges (#619, #620), and the new Tenacious D material above the two-parent join (#622). Additional pins cover #306/#309/#310 (base, named Oily–Macaroni source and two-loop grammar), #417 (the successor carrier), #499/#504 (tap actions and null charts) and #646 (the binary clock). The PR-less FQR research commit is measured against its immediate parent, and its later cross-audit also has a pointer in #664. Other historical work can be searched in [the project-wide claim catalog](../math_memory/CLAIM_CATALOG.json) and [registered supplements](../CLAIM_NAMESPACE_REGISTRY.json).

`registry.py --rebuild` reads each changed, resulting Git object, stores every added/modified path and its blob ID, and indexes Markdown headings and labeled ledger/claim entries in research and Principia manuscripts. It also locates named Lean theorem/lemma/axiom lines. Shared project-wide documents get file pointers. `--text` includes the underlying prose and code for unmarked statements, mathematical expressions and inline dependencies. The default lookup searches filenames and exact source locators. Several origins can carry the same path and blob. A repeated row indicates inherited content or a second presentation and supplies one source of evidence. The complete ref and deleted-path archaeology belongs to the integration manifest.

A locator has three parts: origin, original path and one-based line. `#714/TA-01` concerns a rational normalization event. `#746/TA-01` concerns a typed experiment. `#737/GO-01` derives the connection term of an adaptive frame. `#738/GO-01` defines the positive chronological weight. The independent naming also matters for `RH-01` in #678 (a reflected Haar source result). Search within an origin before importing a theorem into an argument.

The role field identifies a file, while the source statement and its hypotheses determine proof authority. A Lean source or an old kernel receipt identifies the specific declarations checked there. A paper proof can depend on a classical theorem or a source-specific lemma. A finite record supports the precise rounds, arithmetic and bounds stated by its protocol. Source ledgers include conjectures, model calculations, negative controls and open goals. For example PS-04 gives the exact selected carry expression and labels its bound open. A text match in a receipt or two programs replaying one source cannot settle that bound. [Method](../METHOD.md) · [PS proof](../../research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md) · [PS validation](../../research/2026-12-07/principia_talisman_sweep/VALIDATION.md)
