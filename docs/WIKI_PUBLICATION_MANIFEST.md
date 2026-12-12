# Wiki publication and coverage

## Main XXIX · staged edition

[Read the encyclopedia](wiki/Home.md) · [Bookset](wiki/The-Complete-PRINCIPIA-Bookset.md) · [Manuscript crosswalk](wiki/Bookset-Origin-Crosswalk.md) · [Research sources](principia/REGISTRY.md)

The main-repository edition is browsable directly. **Separate GitHub Wiki publication is pending.** The public wiki was readable at `72256e15ae3dacafd9c2e2de3ea4bc8b62b8b0d2`. The authenticated repository API could not address the wiki repository, Git HTTPS lacked write credentials and the available browser was signed out. The staged commit is a child of that public commit. Do not identify the two versions.

| Object | Verified value |
|---|---|
| Native revision in the [incremental bundle](integration/main_xxix/wiki.bundle) | `509acf9af0c6be5529be551e53d3841ac1a1d32e` |
| Native tree | `d1f6d4095f9dff63bc7d8127b0c7bdfb8255c620` |
| Structure | 57 Markdown files including the sidebar and footer. All previous pages survive. Volumes IV–VII add the fellowship, geometry, Collatz and selected π |
| Navigation | 1,006 links between pages. All pages reachable from the home page and shared navigation |
| Provenance | 269 registered entries across 261 origins. 344 historical links resolve to 274 distinct Git targets. The other 366 links resolve against this edition |
| Rehearsal | Fetched the bundle into a second clean public clone, fast-forwarded, then checked the repository rendering and links |

The [renderer](integration/main_xxix/wiki.py) converts the wiki links for repository browsing. The native commit retains GitHub Wiki syntax. To check the publication using an independent wiki clone, run from the root of a full SUCC clone. Choose an unused destination. A changed remote tip needs reconciliation before publication.

```sh
set -eu
wiki=../SUCC-wiki-xxix
git clone https://github.com/femboy2112/SUCC.wiki.git "$wiki"
test "$(git -C "$wiki" rev-parse HEAD)" = 72256e15ae3dacafd9c2e2de3ea4bc8b62b8b0d2
bundle="$PWD/docs/integration/main_xxix/wiki.bundle"
git -C "$wiki" bundle verify "$bundle"
git -C "$wiki" fetch "$bundle" refs/heads/master
test "$(git -C "$wiki" rev-parse FETCH_HEAD)" = 509acf9af0c6be5529be551e53d3841ac1a1d32e
git -C "$wiki" merge --ff-only FETCH_HEAD
python docs/integration/main_xxix/wiki.py "$wiki"
```

With wiki write access, publish the checked tree using `git -C "$wiki" push origin HEAD:master`. Compare `git -C "$wiki" ls-remote origin refs/heads/master` with the staged revision and check the live Home page before recording publication. Keep the historical record below scoped to its own revision.

## Main XXVIII · historical publication

| Field | Value |
|---|---|
| Repository main | `40a202864ff718d6b09cfa8765c636d49a64b394` (Main XXVIII, PR #855) |
| Wiki remote | `github.com/femboy2112/SUCC.wiki.git` (`master`) |
| Wiki revision (Main XXVIII) | `6a0025100d9d9261ac5ff2a9c7ef01c59a8333d5` |
| Previous wiki revision | `ed0b1717f62eb11e890a42a847d7348ca67b5d56` |
| Pages published | 53 |
| Portability | all pages pass SMPTeX `math_guard.py --strict-portable` (0 issues) |
| Internal links | 0 broken (502 links) |
| Truth-boundary audit | 6 adversarial auditors; firewall intact (1 low label-consistency nit fixed) |

### Coverage
- **Encyclopedia:** 20 articles across the 9 Observational domains + domain index entrances.
- **Complete PRINCIPIA bookset:** Vol 0 (Ancestral Root) · Vol I (Principia Observatoris) ·
  Vol II (Genesis → Proof Spine) · Vol III (Gamma-coupled program) · physics-metaphor supplement ·
  210-origin crosswalk. Every registry origin is accounted for through a volume/chapter/supplement
  (see the wiki page `Bookset-Origin-Crosswalk`).
- **Truth boundary:** keystone `What-SUCC-Has-and-Has-Not-Proved` + `Theorem-Status-and-Open-Problems`.

### Standing frontier (unchanged by publication)
base-16 π normality, RH, general physical ER=EPR, and quantum gravity remain **OPEN**;
TARGET PS is **OPEN** (its equivalence to normality is a conditional theorem); SP3 is sharp
but insufficient; physics-named manuscripts are declared **MODELS**.

### Concept map
The machine-side dependency/concept crosswalk is `docs/integration/main_xxviii/CONCEPT_CROSSWALK.md`.
