# Navigating the Research

*Status: π base-16 normality is OPEN; π base-3 normality is OPEN; RH is OPEN. This page teaches you how to find and check any result in the repository. It indexes the research; it certifies no proof.*

Observational SUCC is a large, long-running research repository. Dozens of consolidation
waves, hundreds of claim rows, dozens of research dossiers, Lean receipts, and preserved
counterexamples all live in one tree. If you half-remember a result — "wasn't there a thing
about an echo that turned out to be π?" — you should be able to find exactly where it lives,
read its honest status, and check the source, **without re-reading megabytes of branches**.

This page is the map to the map. It explains the three ways to look something up, what the
arrows between results are allowed to mean, where the authoritative status actually lives, how
the repository is laid out, and how to run the checks yourself. Throughout, each idea is given
in three connected layers: the **plain-terms** picture, **the bridge** to the actual notation,
and **the precise statement** with its honest status label and its boundary.

A note you will see repeated, because the whole repository's culture depends on it: *indexing a
result is not proving it.* The discovery layer makes things findable and checkable. The truth of
each result still lives in its dossier, its ledger entry, and its Lean receipt — and the two
hardest results, **π normality and RH, remain open.**

---

## 1. Why a discovery layer at all — the map is not the territory

**In plain terms.** Imagine a library that grew for months with no catalog: every book is real,
every book is shelved somewhere, but finding "the one about golden ratios and echoes" means
walking every aisle. The *mathematical memory* is the catalog card system laid over that library.
It does not rewrite the books and it does not vouch for whether a book's argument is correct — it
tells you the book exists, what it claims, where it sits, and which other books it leans on. The
shelf of books (the canonical record) stays the authority on what is actually proven.

**The bridge.** Write the body of research as a set of claims $`C = \lbrace c_1, c_2, \dots\rbrace `$, each
with a status $`\sigma(c)`$ (is it classical? proved locally? only finite-tested? open?). The
discovery layer is a map

```math
\mathcal{I} : C \longrightarrow (\text{location}, \text{provenance}, \text{typed relations}),
```

and crucially $`\mathcal{I}`$ **does not compute $`\sigma`$**. It records *where* $`\sigma(c)`$ is
decided and lets you jump there; the value of $`\sigma(c)`$ is read off the canonical record, the
dossier, or a Lean receipt. The index tells you the address; it never signs the deed.

**The precise statement.** The front page states this directly: the mathematical memory is "a
cross-topic *discovery layer* ... it does **not** replace the canonical record ... and it
**certifies no proof** — statuses live in the supplements, proofs in the dossiers/Lean"
([`docs/math_memory/INDEX.md`](../../docs/math_memory/INDEX.md)).
The schema is explicit that this directory is "an **AI/human discovery layer**, NOT a second
canonical theorem registry"
([`docs/math_memory/SCHEMA.md`](../../docs/math_memory/SCHEMA.md)).
Status label of the layer itself: a **navigation tool**, not a proof authority.

---

## 2. Looking something up by half-memory — the topic atlas

**In plain terms.** Most of the time you do not arrive with a precise claim ID. You arrive with a
fuzzy picture: "that lattice that zoomed out into a single point," "the two golden numbers that
turned out not to be the same." The *topic atlas* is built exactly for that. It keeps a table of
vague human phrasings in one column and, in the next, what the thing actually is and where to go.
It is a translation dictionary from half-memory to precise location.

**The bridge.** Formally this is a crosswalk

```math
\text{(natural-language alias)} \longrightarrow \lbrace \text{concept node } MM\text{-}*\rbrace  \cup \lbrace \text{claim family}\rbrace ,
```

a many-to-few lookup that lands you on a node ID or a family of claim rows. Two real rows from
the atlas show the shape:

| If you half-remember… | It is… | Where it lands you |
|---|---|---|
| "the hammer/echo that was secretly π" | the causal Green convolution $`U_n = \sum 16^{s}  r(n-s)`$ and the **LTI delay no-go** that kills the echo shortcut | node `MM-N-039` |
| "the two golden numbers that weren't the same" | $`\varphi^{-1}`$ (Farey/Gauss fixed point) versus $`\varphi^{-2}`$ (the Oily packet) — *distinct lineages, same numeric $`\Omega`$* | `MM-T-004` vs. `MM-T-045` |

Each alias is a door; behind it is a node ID whose provenance and relations you then read. Note
the second row's lesson is baked into *where* it sends you: two different sources that happen to
produce related constants are kept as **two nodes**, not fused into one.

**The precise statement.** The atlas is
[`docs/math_memory/TOPIC_ATLAS.md`](../../docs/math_memory/TOPIC_ATLAS.md),
"companion to `INDEX.md`." Its own header carries the boundary in bold: "**Nothing here promotes
a status**; π/RH are OPEN." The "echo" door opens onto the LTI delay no-go
([`research/2026-10-27/BBP_ECHO_DELAY_TRANSPORT.md`](../../research/2026-10-27/BBP_ECHO_DELAY_TRANSPORT.md)),
whose node status is **REFUTED** — it is a *negative* result that caps a tempting linear-transport
shortcut, not a step toward π. The "golden numbers" door lands on a `does_not_imply` edge, below.
Status label: the atlas is a **router**, not a verdict.

---

## 3. Looking something up by concept node — the relation graph

**In plain terms.** Once the atlas (or your own knowledge) gives you a node name like `MM-N-039`,
the *relation graph* is where that node's full card lives: a one-line statement, an honest status,
the exact place it came from (which pull request, which commit, which file), and — this is the
valuable part — **typed arrows** to other nodes. The arrows are not decorative "see also" links.
Each arrow carries a specific logical promise, so the graph tells you not just that two ideas are
related but *how* strongly and in which direction.

**The bridge.** The graph is a directed, typed structure

```math
G = (V, E), \qquad V = \lbrace MM\text{-}*\text{ nodes}\rbrace , \qquad E \subseteq V \times \mathcal{R} \times V,
```

where $`\mathcal{R}`$ is a fixed vocabulary of relation types (`reduces_to`, `depends_on`,
`does_not_imply`, `candidate_bridge`, `shares_value_with`, `shares_source_with`, and the
descriptive `formalizes`/`specializes`/`generalizes`/`complements`/`constrains`/`motivates`).
Every node pins its origin as a provenance triple

```math
\mathrm{prov}(v) = (\text{PR number},\ \text{head SHA},\ \text{repo path}),
```

so a node is never a free-floating assertion — it is nailed to an exact state of the tree. For
example, `MM-N-039` pins to PR #323 at head SHA `ae5dad40…` and path
`research/2026-10-27/BBP_ECHO_DELAY_TRANSPORT.md`, with status `REFUTED` and kind `counterexample`.

**The precise statement.** The graph is
[`docs/math_memory/RELATION_GRAPH.json`](../../docs/math_memory/RELATION_GRAPH.json)
(as of this writing, 48 nodes and 56 typed relations; see the current figures in
[`INDEX.md`](../../docs/math_memory/INDEX.md)). A node is a
"**memory referent**, not a historical theorem ID" — it may be an intuition, theorem, defined
comparison, conjecture, counterexample, or open obligation, each with a required `status`,
`scope`, `limitation`, and `next_probe`
([`SCHEMA.md`](../../docs/math_memory/SCHEMA.md)). A
linter,
[`scripts/verify_math_memory_graph.py`](../../scripts/verify_math_memory_graph.py),
checks the pin structure, the allowed statuses and relations, and that the dependency edges form
no cycle — but it explicitly does **not** check "the mathematical truth of a paper result or
remote branch state." Status label: the graph is a **typed cross-reference**, verified for
*shape*, not for *truth*.

---

## 4. What the arrows are allowed to mean — relation-label discipline

**In plain terms.** This is the single most important rule on the page, because it is where
overclaiming would sneak in. In SUCC, an arrow between two results is a *promise*, and different
arrows make very different promises. One arrow says "I have a real proof that this reduces to
that, under stated conditions." A completely different arrow says "I merely noticed these two
numbers are equal." A third says "here is a *proposal* for a bridge that nobody has proved yet."
If you read a weak arrow as a strong one, you will think the research proves more than it does.
The vocabulary is deliberately small and sharply defined so this cannot happen by accident.

**The bridge.** Let $`A`$ and $`B`$ be nodes. The core arrows are:

- $`A \xrightarrow{\text{reduces\_to}} B`$ and $`A \xrightarrow{\text{depends\_on}} B`$: a **proved
  implication with stated hypotheses** — "if $`B`$ (under these conditions) then $`A`$."
- $`A \xrightarrow{\text{does\_not\_imply}} B`$: a **refutation with an explicit counterexample** —
  there is a witness showing $`A \not\Rightarrow B`$.
- $`A \xrightarrow{\text{candidate\_bridge}} B`$: an **unproved proposal**, a transport or map that
  is wished-for, not established.
- $`A \xrightarrow{\text{shares\_value\_with}} B`$: the two carry an **equal scalar** — same number,
  *not* a common source, *not* an isomorphism.
- $`A \xrightarrow{\text{shares\_source\_with}} B`$: a **common provenance passport only**, *not*
  independent corroboration.

The "two golden numbers" case is exactly a `does_not_imply`:

```math
MM\text{-}T\text{-}045 \xrightarrow{\ \text{does\_not\_imply}\ } MM\text{-}T\text{-}004,
```

with evidence "Oily $`q^{*}=\varphi^{-2}`$ is NOT the Farey/Gauss fixed point $`\lambda=\varphi^{-1}`$;
distinct lineages." A separate `shares_value_with` edge records that a third construction carries
the *value* $`\Omega = \varphi^{-1}-\gamma`$ without sharing a source with the Farey/Gauss one.

**The precise statement.** The discipline is stated in
[`INDEX.md`](../../docs/math_memory/INDEX.md) and
[`SCHEMA.md`](../../docs/math_memory/SCHEMA.md): edges are
"typed and evidence-bearing," `reduces_to` carries "exact reduction and declared hypotheses,"
`does_not_imply` is a "negative result with counterexample," `candidate_bridge` is an "unproved
transport/map proposal," `shares_value_with` means "two scalar values agree, not a common source
or isomorphism," and `shares_source_with` is a "real common source passport but not independent
characters." The one-line rule to carry away: **"An equivalence is *not* a proof of either side."**
Several nodes `reduce_to` the open gate `MM-O-022`, but those are reductions and restatements —
being equivalent to the open problem does not close it.

---

## 5. Looking something up by exact claim ID — the claim catalog

**In plain terms.** The finest-grained way in is when you already have an exact claim ID — say
`SB-3` or `CAR-07`. The *claim catalog* is an exhaustive, machine-built index of every claim row
in every claim-supplement file across the current checkout. For each row it records the precise
file, the line number, the exact raw text of the row, a content hash, and whether that claim's
prefix is registered in the official namespace list. It is how you go from "I saw claim CAR-07
cited somewhere" to the exact file and line where it is defined — and then onward to the dossier
and the Lean receipt if one exists.

**The bridge.** Each catalog entry is a tuple

```math
\big(\text{bare\_id},\ \text{namespace},\ \text{path},\ \text{line},\ \text{raw\_table\_row},\ \text{authority},\ \text{registered}\big),
```

with a SHA-256 taken per source document so the row is pinned to exact content. Critically, the
`authority` field is the constant string **`UNCLASSIFIED_RAW; read original text`**. In other
words, the catalog deliberately refuses to assign a proof status:

```math
\text{catalog entry} \ \not\Rightarrow\ \sigma(c).
```

Parsing a table row does not certify the claim in it. Two concrete entries make this vivid. `SB-3`
resolves to
[`docs/CLAIM_SUPPLEMENT_SELECTED_BRANCH.md`](../../docs/CLAIM_SUPPLEMENT_SELECTED_BRANCH.md)
line 15, with `namespace: null` and `registered: false` — an intentionally unregistered
π-frontier row. `CAR-07` resolves to
[`docs/CLAIM_SUPPLEMENT_CARRIER.md`](../../docs/CLAIM_SUPPLEMENT_CARRIER.md)
line 15 in namespace `CARRIER`, and its raw row is labeled **`REFUTED AS INFERENCE`** — a
preserved counterexample, not a result.

**The precise statement.** The catalog is
[`docs/math_memory/CLAIM_CATALOG.json`](../../docs/math_memory/CLAIM_CATALOG.json),
rebuilt deterministically by
[`scripts/build_math_memory.py`](../../scripts/build_math_memory.py)
(`--write` to regenerate, `--check` to verify). Its scope is `CURRENT_CHECKOUT_ONLY`: "it does not
see unmerged PRs, external documents or archived orphan commits"
([`SCHEMA.md`](../../docs/math_memory/SCHEMA.md)). As of this
writing it holds on the order of a couple thousand rows with a couple hundred registered namespaces
and a residual set of unregistered rows; **do not treat any count as fixed** — read the current
figures from
[`INDEX.md`](../../docs/math_memory/INDEX.md). The
unregistered rows are expected: the π-frontier supplements for PRs #306–#340 "intentionally mint no
registry namespace," so their local refs stay unregistered by design, alongside legacy
single-letter prefixes. Status label: the catalog is **`UNCLASSIFIED_RAW`** — an address book, not
a referee.

---

## 6. Where the status actually lives — canonical record vs. discovery layer

**In plain terms.** If the discovery layer certifies nothing, where does the real "is this proved?"
answer come from? From the *canonical record*: the claim ledger, the claim index, and the namespace
registry. The ledger is the historical book of record — it holds the theorem IDs, their proof
status, and the counterexamples that killed the overclaims. The registry is the single source of
truth for claim-ID names, so that two research rounds that both happened to use the prefix "PH-"
do not get silently conflated. The discipline is a clean separation of powers: the discovery layer
*finds*, the canonical record *judges*.

**The bridge.** Think of two maps over the same claim set $`C`$. The discovery layer gives location
and relations; the canonical record gives the status function

```math
\sigma : C \longrightarrow \lbrace \text{CLASSICAL},\ \text{PROVED (LOCAL)},\ \text{TESTED MODEL},\ \text{HYPOTHESIS},\ \text{CONDITIONAL},\ \text{UNVERIFIED},\ \text{OPEN},\ \text{REFUTED}\rbrace ,
```

plus a name-resolution map from an ambiguous bare prefix to a stable fully-qualified ID (FQID). The
registry even carries a top-level constant you can read in one line: `RH_PROVED: "NO"`.

**The precise statement.** The canonical record is
[`docs/CLAIM_LEDGER.md`](../../docs/CLAIM_LEDGER.md)
(historical IDs, status, counterexamples),
[`docs/CLAIM_INDEX.md`](../../docs/CLAIM_INDEX.md), and
[`docs/CLAIM_NAMESPACE_REGISTRY.json`](../../docs/CLAIM_NAMESPACE_REGISTRY.json),
whose own description notes that "bare claim prefixes ... were historically minted per-supplement
and several bare prefixes are reused across different" supplements — which is exactly why the FQID
scheme exists. The schema states the authority order plainly: "Historical authority remains
docs/CLAIM_LEDGER.md, docs/CLAIM_INDEX.md, docs/CLAIM_NAMESPACE_REGISTRY.json, ... original dossiers
and actual Lean/kernel/CI receipts"
([`SCHEMA.md`](../../docs/math_memory/SCHEMA.md)). Status
label of this section: **CLASSICAL discipline** of the project — the ledger is authoritative, the
index is a convenience, the catalog is derived.

---

## 7. The one obligation the whole map points at — the gate (firewall)

**In plain terms.** All of the π-side navigation eventually converges on a single unpaid bill. The
working moonshot is base-16 normality of π — the statement that π's base-16 digits are, in the
long run, equidistributed. SUCC has *reduced* that question to one concrete estimate about a
signed sum of phases, and has *proved an absolute size bound* on that sum. But the size bound is
not the cancellation the problem needs. The honest headline, stated at the top of the index and
repeated everywhere, is that this cancellation is **unproven**, that π normality is **open in both
base 16 and base 3**, and that RH is a separate open problem. Nothing on this page, and nothing in
this repository, closes them.

**The bridge.** With $`e(x) := e^{2\pi i x}`$, the real four-pole orbit is

```math
U_n = 16^{ n-1}\pi - T_n,
```

whose fractional part carries the base-16 digits of π (this is the authentic source, **not** an
integer carry-recursion — for an integer recursion the sum below is trivially $`N`$ and says
nothing). The gate is the signed Weyl sum condition

```math
\forall  h \neq 0:\qquad S_N(h) = \sum_{n \le N} e \big(h U_n\big) = o(N).
```

"$`o(N)`$" means the sum grows *strictly slower* than $`N`$ — genuine cancellation among the phases.
What is actually *proved* is a far weaker, *absolute-modulus* bound,

```math
\big|S_N(h)\big| \le N - O(\log N) \qquad\Big(\text{with a current coefficient } \tfrac{1}{14}\text{ on the log-count}\Big),
```

which, after normalizing by $`N`$, tends to $`1`$ — it does **not** give $`o(N)`$. A ceiling that sits
just below the trivial maximum is not cancellation. Likewise, carry packing gives $`K_N = O(N/\log N)`$,
again a bound, not the vanishing.

**The precise statement.** The firewall line in
[`INDEX.md`](../../docs/math_memory/INDEX.md) is exact: π
base-16 **and** base-3 normality are **OPEN**; the gate $`\sum_{n\le N} e(hU_n)=o(N)`$ on the
authentic four-pole source "is an **UNPROVEN required cancellation, not an existing bound**"; and
"RH is **OPEN**." The reduction node `MM-T-030` (status **PROVED (LOCAL)**) records the exact
equivalence "base-16 normality **IFF** $`\hat S_N(h)=o(N)`$," and it `reduces_to` the open obligation
`MM-O-022` (**OPEN**), pinned to
[`docs/PI_SELECTED_CATEGORICAL_FRONTIER.md`](../../docs/PI_SELECTED_CATEGORICAL_FRONTIER.md).
The proven moat is nodes `MM-T-031/032`: "$`N-O(\log N)`$, normalizes to 1, never $`o(N)`$." The
echo/LTI and signed-pushforward obstruction maps (`MM-N-039/041`, the latter pinned to
[`docs/CLAIM_SUPPLEMENT_SIGNED_PUSHFORWARD_OBSTRUCTION.md`](../../docs/CLAIM_SUPPLEMENT_SIGNED_PUSHFORWARD_OBSTRUCTION.md))
are **REFUTED** shortcuts — they cap routes, they do not open one. **RH PROVED: NO.** No
construction here yields Weil positivity, and positive physical/semantic/Gram covariance does
**not** equal the completed Weil form — fake arithmetic sources reproduce that cheap positivity.
No nontrivial zero positions of ζ are used as inputs.

---

## 8. Where things physically live — the repository layout

**In plain terms.** Knowing the three ways to search, you still need a mental model of the tree, so
the links make sense. There is the installable code, the tests, the probe/audit scripts, the human
docs, the outbound RH exports, and — set apart and never edited — the frozen founding documents
this project was born from. The frozen originals are important: they let anyone check that the
imported, historical material was carried over byte-for-byte and not quietly rewritten.

**The bridge.** The tree partitions by *role*, and the role maps onto the authority hierarchy from
§6: living code and docs (editable), the canonical record (authoritative status), and immutable
provenance (byte-frozen origin). Concretely:

- `observational_succ/` — the installable Python package (the general carrier/observer theory;
  it has no runtime dependency on any RH repository).
- `tests/` — the regression suite plus native SUCC tests and source-integrity checks.
- `scripts/` — reproducible probes and audit tools.
- `docs/` — conceptual architecture, claim status, roadmap, outbound contracts, and the
  `docs/math_memory/` discovery layer.
- `handoffs/rh/` — reviewed, standalone RH exports, *not* auto-synchronized with the source RH repo.
- `provenance/origins/fuckingrh/` — **17 byte-identical founding documents**, treated as immutable
  historical context.
- `provenance/IMPORT_MANIFEST.json` — a content-addressed map of source Git blobs to destination
  blobs, recording **72 historical artifacts** (55 mechanically namespaced Python files, 17
  unchanged documents).
- `.github/workflows/ci.yml` — the tested Python 3.10/3.13 CI matrix.

**The precise statement.** This is the "Repository layout" section of
[`docs/ARCHITECTURE.md`](../../docs/ARCHITECTURE.md); the
import manifest is
[`provenance/IMPORT_MANIFEST.json`](../../provenance/IMPORT_MANIFEST.json),
and the repo was launched from the historical program
[femboy2112/FuckingRH](https://github.com/femboy2112/FuckingRH) pinned to commit `ba075348`
(README, "Historical source and future exchange"). The theory is developed first here; only a
reviewed, status-labeled, adversarially tested export belongs in `handoffs/rh/`. Status label:
**CLASSICAL repository hygiene** — the frozen originals are an integrity anchor, not a claim of any
result.

---

## 9. Running the checks yourself — the verification gates

**In plain terms.** The honest answer to "should I trust the index?" is "verify it." The repository
ships a small set of commands that re-derive the provenance, run the full test suite, and exercise
the two foundational probes. Each probe is designed to *print its own boundary*: the provenance
check reports that source provenance is verified while the mathematical *truth* flag stays false;
the observer probe reminds you that finite survival is not a universal proof; the ordinal probe
reminds you that positive-definiteness is not proved. The tools are built to resist the very
overclaim the rest of the repository guards against.

**The bridge.** The gates, from the README's "Run it" section:

```sh
python -m pip install -e ".[test]"
python scripts/verify_provenance.py                 # SOURCE_PROVENANCE_VERIFIED, truth:false
python -m unittest discover -s tests -p 'test_*.py' # full suite
python scripts/observer_foundations_probe.py        # finite survival != universal proof
python scripts/ordinal_succ_report_probe.py         # positive-definiteness NOT proved
```

The load-bearing detail is the pair `(SOURCE_PROVENANCE_VERIFIED, \text{truth}=\textsf{false})`:
the provenance script attests that the *bytes* match their recorded origin, and simultaneously
refuses to assert that the *mathematics* is true. That is the whole epistemic stance of the project
compressed into one return value.

**The precise statement.** The commands are in the "Run it" block of the
[README](../../README.md); the scripts are
[`scripts/verify_provenance.py`](../../scripts/verify_provenance.py),
[`scripts/observer_foundations_probe.py`](../../scripts/observer_foundations_probe.py),
and
[`scripts/ordinal_succ_report_probe.py`](../../scripts/ordinal_succ_report_probe.py),
run under Python 3.10+. The project's research discipline is blunt about what a green suite does and does not mean:
"Finite numerical precision is not a proof certificate unless backed by independently derived
rigorous error bounds"
([`AGENTS.md`](../../AGENTS.md)), and a colimit/ω-limit is an
*ideal* limit, "not a claim that all infinite truths are unprovable"
([`docs/ARCHITECTURE.md`](../../docs/ARCHITECTURE.md)). The
development method that turns a proposal into a labeled claim — steelman, then an adversarial
crucible with a *receipt*, then a verdict — is
[`docs/METHOD.md`](../../docs/METHOD.md). Status label: a
passing suite is **TESTED MODEL** evidence at finite scope, never a proof.

---

## 10. A worked lookup — putting the three paths together

**In plain terms.** Suppose you remember only "there was something about an echo that was secretly
π, and I think it got shot down." Here is the full round trip. (1) By half-memory: open the topic
atlas, find the row "the hammer/echo that was secretly π," which names node `MM-N-039`. (2) By
concept node: open the relation graph, read `MM-N-039` — "LTI delay no-go (echo)," status
**REFUTED**, pinned to PR #323 and a dated research dossier, with a `does_not_imply` arrow telling
you it blocks a transport route rather than proving π anything. (3) By exact ID: if that dossier
cites a claim row, drop its bare ID into the claim catalog to get the precise file, line, and raw
text, then read the dossier and any Lean receipt. You began with a fuzzy memory and ended at a
pinned, status-labeled source — and the status you found was *REFUTED*, which is exactly the point.

**The bridge.** The three entry points are three functions into the same pinned source set:

```math
\text{alias} \xrightarrow{\text{atlas}} MM\text{-}* \xrightarrow{\text{graph}} (\text{PR}, \text{SHA}, \text{path}) \qquad\text{and}\qquad \text{claim ID} \xrightarrow{\text{catalog}} (\text{path}, \text{line}, \text{raw}).
```

They compose: the human query and the machine ID land in the same place, by design, so that
"human topic pages and AI graph ... resolve to the same historical proofs"
([`SCHEMA.md`](../../docs/math_memory/SCHEMA.md)).

**The precise statement.** Start from
[`TOPIC_ATLAS.md`](../../docs/math_memory/TOPIC_ATLAS.md) §
Natural-language aliases, cross to
[`RELATION_GRAPH.json`](../../docs/math_memory/RELATION_GRAPH.json)
for provenance and typed edges, and resolve exact IDs through
[`CLAIM_CATALOG.json`](../../docs/math_memory/CLAIM_CATALOG.json)
into the supplements and the ledger. The routing table and these three steps are written out in
[`INDEX.md`](../../docs/math_memory/INDEX.md) under "How to
query." Status label: a **navigation protocol**, verified for shape; the verdict at the end is
whatever the dossier and ledger honestly say — here, **REFUTED**.

---

## Where to go next

- [What Is SUCC](What-Is-SUCC.md) — the theory this research map indexes.
- [The Pi Normality Program](The-Pi-Normality-Program.md) — the gate $`S_N(h)=o(N)`$ in full, and why
  it is still open.
- [Proof Access and Method](Proof-Access-and-Method.md) — the steelman → crucible → verdict
  discipline and what each status label commits to.
- [Glossary](Glossary.md) — the terms (carrier, FUCC, $`U_n`$, $`\Omega`$, FQID, gate) collected in one
  place.
